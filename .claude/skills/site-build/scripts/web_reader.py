#!/usr/bin/env python3
"""웹판 읽기 편의: build_web.py가 부른다. 표준 라이브러리만 쓴다.

enhance(h, m, out, title, site) -> (h, stats)
  - 장별 고정 주소: 장 ch01~chNN, 서문 preface, 맺음말 epilogue, 부 part-N, 부록 appendix-a…, 저자 소개 author, 판권 colophon.
    pandoc이 만든 옛 id는 빈 <span id="옛id">로 남기고, 문서 안 링크는 새 id로 바꾼다. h1~h3에 마우스를 올리면 # 링크가 보인다.
  - 읽기 진행 바, 목차(넓은 화면은 고정, 좁은 화면은 버튼으로 여는 서랍, 닫힌 서랍은 visibility:hidden이라 탭 순서에서 빠진다), 라이트/다크 토글, 페이지 안 검색.
  - @media print 인쇄 스타일.
  - canonical, JSON-LD Book, 파비콘, meta description 160자 안팎, robots.txt·sitemap.xml(site 주소가 있을 때).
  - <img> loading="lazy"(표지 제외)와 실제 width/height.
  - 참고문헌 번호 항목에 id ref-N, 본문의 저자-연도 인용을 그 항목으로 잇는 링크, 참고문헌 절에 "인용하는 법", repo_url이 있으면 푸터에 오류 제보 링크.
매니페스트에 필요한 정보가 없으면 그 항목만 조용히 건너뛴다.
"""
import re, html, json, struct, pathlib

_KEYS = [
    (re.compile(r'^(\d+)\s*장\.'), lambda mt: 'ch%02d' % int(mt.group(1))),
    (re.compile(r'^(\d+)\s*부\.'), lambda mt: 'part-%d' % int(mt.group(1))),
    (re.compile(r'^부록\s*([A-Za-z])(?:[.\s]|$)'), lambda mt: 'appendix-' + mt.group(1).lower()),
    (re.compile(r'^부록$'), lambda mt: 'appendix'),
    (re.compile(r'^(?:서문|머리말|들어가며|프롤로그)(?:[.\s:]|$)'), lambda mt: 'preface'),
    (re.compile(r'^(?:맺음말|맺는 장|나가며|에필로그)(?:[.\s:]|$)'), lambda mt: 'epilogue'),
    (re.compile(r'^참고문헌$'), lambda mt: 'references'),
    (re.compile(r'^저자 소개$'), lambda mt: 'author'),
    (re.compile(r'^판권$'), lambda mt: 'colophon'),
    (re.compile(r'^(?:차례|목차)$'), lambda mt: 'toc'),
]


def _text(s):
    s = html.unescape(re.sub(r'<[^>]+>', '', s))
    return re.sub(r'\s+', ' ', s).strip()


def _stable(t):
    for rx, fn in _KEYS:
        mt = rx.match(t)
        if mt:
            return fn(mt)
    return None


# ---------- 이미지 크기 (PNG·JPEG·GIF·WebP·SVG 헤더만 읽는다) ----------
def _img_size(p):
    try:
        b = p.read_bytes()[:65536] if p.suffix.lower() != '.svg' else p.read_bytes()
    except OSError:
        return None
    try:
        if b[:8] == b'\x89PNG\r\n\x1a\n':
            return struct.unpack('>II', b[16:24])
        if b[:6] in (b'GIF87a', b'GIF89a'):
            return struct.unpack('<HH', b[6:10])
        if b[:4] == b'RIFF' and b[8:12] == b'WEBP':
            if b[12:16] == b'VP8X':
                return 1 + int.from_bytes(b[24:27], 'little'), 1 + int.from_bytes(b[27:30], 'little')
            if b[12:16] == b'VP8 ':
                w, hh = struct.unpack('<HH', b[26:30]); return w & 0x3fff, hh & 0x3fff
            if b[12:16] == b'VP8L':
                v = int.from_bytes(b[21:25], 'little'); return (v & 0x3fff) + 1, ((v >> 14) & 0x3fff) + 1
        if b[:2] == b'\xff\xd8':
            data = p.read_bytes(); i = 2
            while i + 9 < len(data):
                if data[i] != 0xFF:
                    i += 1; continue
                mk = data[i + 1]
                if mk in (0xD8, 0x01) or 0xD0 <= mk <= 0xD7:
                    i += 2; continue
                ln = struct.unpack('>H', data[i + 2:i + 4])[0]
                if mk in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                    hh, w = struct.unpack('>HH', data[i + 5:i + 9]); return w, hh
                i += 2 + ln
            return None
        if p.suffix.lower() == '.svg':
            head = b.decode('utf-8', 'ignore')
            tag = re.search(r'<svg\b[^>]*>', head, re.S)
            if not tag:
                return None
            tag = tag.group(0)
            def num(a):
                mt = re.search(r'\b' + a + r'="\s*([\d.]+)\s*(?:px)?\s*"', tag)
                return float(mt.group(1)) if mt else None
            w, hh = num('width'), num('height')
            if w and hh:
                return round(w), round(hh)
            vb = re.search(r'viewBox="\s*[-\d.]+[\s,]+[-\d.]+[\s,]+([\d.]+)[\s,]+([\d.]+)\s*"', tag)
            if vb:
                return round(float(vb.group(1))), round(float(vb.group(2)))
    except (struct.error, ValueError, IndexError):
        return None
    return None


def _license_url(lic):
    mt = re.match(r'^CC\s+(BY(?:-(?:NC|ND|SA))*)\s+(\d\.\d)', lic or '', re.I)
    if mt:
        return f'https://creativecommons.org/licenses/{mt.group(1).lower()}/{mt.group(2)}/'
    if re.match(r'^CC0', lic or '', re.I):
        return 'https://creativecommons.org/publicdomain/zero/1.0/'
    return lic or None


def _short_desc(s, limit=160):
    s = re.sub(r'\s+', ' ', s or '').strip()
    if len(s) <= limit:
        return s
    out = ''
    for sent in re.findall(r'[^.!?。]+[.!?。]?\s*', s):
        if len(out) + len(sent) > limit:
            break
        out += sent
    out = out.strip()
    if len(out) >= limit // 2:
        return out
    cut = s[:limit - 1]   # 첫 문장이 너무 짧으면 어절 경계에서 자르고 말줄임표를 붙인다
    return (cut.rsplit(' ', 1)[0] if ' ' in cut else cut).rstrip(' ,·') + '…'


CSS = """<style id="reader-css">
[id]{scroll-margin-top:64px}
.alias{display:block;height:0}
.anchor{margin-left:.35em;color:var(--muted);text-decoration:none;font-weight:400;opacity:0;transition:opacity .15s}
h1:hover>.anchor,h2:hover>.anchor,h3:hover>.anchor,.anchor:focus{opacity:1}
@media (hover:none){.anchor{opacity:.35}}
#read-progress{position:fixed;top:0;left:0;height:3px;width:0;background:var(--accent);z-index:60}
.reader-bar{position:fixed;top:10px;right:10px;z-index:55;display:flex;gap:6px}
.reader-bar button{font:inherit;font-size:.82rem;line-height:1;padding:.5rem .7rem;border-radius:999px;border:1px solid var(--line);background:var(--bg);color:var(--text);cursor:pointer;box-shadow:0 2px 8px rgba(0,0,0,.12)}
.reader-bar button:hover,.reader-bar button[aria-expanded="true"]{border-color:var(--accent);color:var(--accent)}
body{padding-top:56px}
#reader-toc{position:fixed;top:0;left:0;bottom:0;width:min(320px,86vw);background:var(--bg);border-right:1px solid var(--line);z-index:58;overflow-y:auto;padding:16px 14px 40px;box-sizing:border-box;transform:translateX(-105%);visibility:hidden;transition:transform .2s,visibility 0s .2s;font-size:.9rem;line-height:1.5}
#reader-toc.open{transform:none;visibility:visible;transition:transform .2s,visibility 0s;box-shadow:0 0 40px rgba(0,0,0,.3)}
#reader-toc .toc-h{font-weight:800;margin:0 0 8px;font-size:.95rem}
#reader-toc ol{list-style:none;margin:0;padding:0}
#reader-toc li a{display:block;padding:.28rem .5rem;border-radius:6px;text-decoration:none;color:var(--text)}
#reader-toc li.part a{color:var(--muted);font-weight:700;margin-top:.5rem;font-size:.82rem}
#reader-toc li a:hover{background:var(--panel)}
#reader-toc li a.on{color:var(--accent);background:var(--panel);font-weight:700}
a.cite{color:inherit;text-decoration:underline dotted;text-underline-offset:3px}a.cite:hover{color:var(--accent)}
#reader-shade{position:fixed;inset:0;background:rgba(0,0,0,.35);z-index:57;display:none}
#reader-shade.open{display:block}
@media (min-width:1360px){#reader-toc{transform:none;visibility:visible;top:56px;bottom:auto;max-height:calc(100vh - 72px);left:max(12px,calc(50% - 410px - 296px));width:270px;border:1px solid var(--line);border-radius:10px;box-shadow:none}#reader-toc.open{box-shadow:none}#btn-toc{display:none}#reader-shade{display:none!important}}
#reader-search{position:fixed;top:52px;right:10px;left:10px;max-width:520px;margin-left:auto;z-index:59;background:var(--bg);border:1px solid var(--line);border-radius:12px;padding:12px;box-shadow:0 12px 36px rgba(0,0,0,.25);display:none;box-sizing:border-box}
#reader-search.open{display:block}
#reader-search input{width:100%;box-sizing:border-box;font:inherit;font-size:1rem;padding:.5rem .7rem;border:1px solid var(--line);border-radius:8px;background:var(--panel);color:var(--text)}
#reader-search .s-count{color:var(--muted);font-size:.8rem;margin:.5rem 0 .2rem}
#reader-search ol{list-style:none;margin:0;padding:0;max-height:min(60vh,520px);overflow-y:auto}
#reader-search li a{display:block;padding:.45rem .5rem;border-radius:6px;text-decoration:none;color:var(--text);font-size:.88rem;line-height:1.5;border-bottom:1px solid var(--line)}
#reader-search li a:hover,#reader-search li a:focus{background:var(--panel)}
#reader-search li b{display:block;color:var(--accent);font-size:.8rem}
#reader-search mark{background:color-mix(in srgb,var(--accent) 30%,transparent);color:inherit;border-radius:2px}
.cite-how{background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:.8rem 1rem;font-size:.92rem}
.site-foot{margin-top:4rem;padding-top:1.2rem;border-top:1px solid var(--line);color:var(--muted);font-size:.88rem;text-align:center}
.site-foot a{margin:0 .4rem}
@media print{
 @page{margin:18mm 16mm}
 :root,:root[data-theme="dark"]{--bg:#fff;--text:#000;--muted:#333;--line:#bbb;--accent:#000;--panel:#f3f3f3;--code:#f3f3f3}
 body{max-width:none;padding:0;font-size:11pt;line-height:1.6;background:#fff;color:#000}
 #read-progress,.reader-bar,#reader-toc,#reader-shade,#reader-search,.web-video,.dl,.paths,.anchor,.alias,.site-foot,video{display:none!important}
 a{color:#000;text-decoration:underline}
 .cover-hero{display:block;text-align:center}.cover-hero img{box-shadow:none;max-width:200px}
 h1{page-break-before:always;break-before:page;border-bottom-color:#000}
 h1,h2,h3{break-after:avoid;page-break-after:avoid}
 figure,table,pre,blockquote{break-inside:avoid;page-break-inside:avoid}
 .tbl{overflow:visible;border-color:#999} tbody tr:nth-child(even) td{background:none}
 figure img{background:#fff}
}
</style>"""

HEAD_JS = ("<script>try{var t=localStorage.getItem('book-theme');"
           "if(t==='dark'||t==='light')document.documentElement.setAttribute('data-theme',t)}catch(e){}</script>")

BODY_JS = r"""<script>
(function(){
var d=document,root=d.documentElement,bar=d.getElementById('read-progress');
var toc=d.getElementById('reader-toc'),shade=d.getElementById('reader-shade'),bToc=d.getElementById('btn-toc');
var sp=d.getElementById('reader-search'),bS=d.getElementById('btn-search'),inp=d.getElementById('reader-q'),res=d.getElementById('reader-res'),cnt=d.getElementById('reader-count');
var bT=d.getElementById('btn-theme'),mq=window.matchMedia?matchMedia('(prefers-color-scheme: dark)'):null;
function dark(){var t=root.getAttribute('data-theme');return t?t==='dark':!!(mq&&mq.matches)}
function label(){bT.textContent=dark()?'밝게':'어둡게';bT.setAttribute('aria-label',dark()?'밝은 화면으로 바꾸기':'어두운 화면으로 바꾸기')}
bT.onclick=function(){var t=dark()?'light':'dark';root.setAttribute('data-theme',t);try{localStorage.setItem('book-theme',t)}catch(e){}label()};
if(mq&&mq.addEventListener)mq.addEventListener('change',label);label();
function setToc(o){toc.classList.toggle('open',o);shade.classList.toggle('open',o);bToc.setAttribute('aria-expanded',o?'true':'false')}
bToc.onclick=function(){setToc(!toc.classList.contains('open'))};shade.onclick=function(){setToc(false)};
toc.addEventListener('click',function(e){if(e.target.closest('a'))setToc(false)});
var links=[].slice.call(toc.querySelectorAll('a[href^="#"]')),targets=links.map(function(a){return d.getElementById(a.getAttribute('href').slice(1))});
var tick=false,last=-1;function onScroll(){if(tick)return;tick=true;requestAnimationFrame(function(){tick=false;
 var h=root.scrollHeight-innerHeight;bar.style.width=(h>0?Math.min(100,scrollY/h*100):0)+'%';
 var cur=-1;for(var i=0;i<targets.length;i++){if(targets[i]&&targets[i].getBoundingClientRect().top<120)cur=i}
 for(var j=0;j<links.length;j++)links[j].classList.toggle('on',j===cur);
 if(cur!==last&&cur>=0){last=cur;var a=links[cur],top=a.offsetTop,nb=toc.clientHeight;if(top<toc.scrollTop+40||top>toc.scrollTop+nb-60)toc.scrollTop=Math.max(0,top-nb/3)}})}
addEventListener('scroll',onScroll,{passive:true});addEventListener('resize',onScroll);onScroll();
var idx=null;function build(){idx=[];[].forEach.call(d.querySelectorAll('section[id]'),function(s){
 var hd=null,txt='';[].forEach.call(s.children,function(c){if(c.tagName==='SECTION'||c.classList.contains('alias'))return;
  if(!hd&&/^H[1-6]$/.test(c.tagName)){hd=c;return}txt+=' '+c.textContent});
 if(!hd)return;var ht='';[].forEach.call(hd.childNodes,function(n){if(!(n.classList&&n.classList.contains('anchor')))ht+=n.textContent});
 idx.push({id:s.id,h:ht.trim(),t:txt.replace(/\s+/g,' ').trim()})})}
function esc(s){return s.replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function run(){var q=inp.value.trim();res.innerHTML='';if(q.length<2){cnt.textContent='두 글자 이상 입력하면 소절 목록이 나옵니다.';return}
 if(!idx)build();var ql=q.toLowerCase(),out=[],n=0;
 for(var i=0;i<idx.length;i++){var e=idx[i],tl=e.t.toLowerCase(),p=tl.indexOf(ql),hh=e.h.toLowerCase().indexOf(ql)>=0;if(p<0&&!hh)continue;n++;
  if(out.length>=60)continue;var sn='';if(p>=0){var a=Math.max(0,p-40);sn=(a>0?'…':'')+esc(e.t.slice(a,p))+'<mark>'+esc(e.t.substr(p,q.length))+'</mark>'+esc(e.t.slice(p+q.length,p+q.length+60))+'…'}
  out.push('<li><a href="#'+encodeURIComponent(e.id)+'"><b>'+esc(e.h)+'</b>'+sn+'</a></li>')}
 cnt.textContent=n?('일치하는 소절 '+n+'곳'+(n>60?' (앞 60곳만 보입니다)':'')):'일치하는 소절이 없습니다.';res.innerHTML=out.join('')}
var tm;inp.addEventListener('input',function(){clearTimeout(tm);tm=setTimeout(run,150)});
function setS(o){sp.classList.toggle('open',o);bS.setAttribute('aria-expanded',o?'true':'false');if(o){inp.focus();inp.select()}}
bS.onclick=function(){setS(!sp.classList.contains('open'))};
res.addEventListener('click',function(e){if(e.target.closest('a'))setS(false)});
var shut=[];addEventListener('beforeprint',function(){shut=[].filter.call(d.querySelectorAll('details.toc-part:not([open])'),function(x){x.open=true;return true})});
addEventListener('afterprint',function(){shut.forEach(function(x){x.open=false});shut=[]});
d.addEventListener('keydown',function(e){if(e.key==='Escape'){setS(false);setToc(false)}
 else if(e.key==='/'&&!/INPUT|TEXTAREA/.test((d.activeElement||{}).tagName||'')){e.preventDefault();setS(true)}});
})();
</script>"""


def enhance(h, m, out, title, site):
    st = {}
    # ---- 1. 장별 고정 id ----
    used, remap, entries = set(re.findall(r'\bid="([^"]+)"', h)), {}, []
    sec_rx = re.compile(r'<section\s+id="([^"]+)"([^>]*)>(\s*)<h([1-3])([^>]*)>(.*?)</h\4>', re.S)
    for mt in sec_rx.finditer(h):
        old, lv, t = mt.group(1), int(mt.group(4)), _text(mt.group(6))
        new = _stable(t)
        if new and new not in used:
            used.add(new); remap[old] = new
        entries.append((remap.get(old, old), lv, t))

    def _sec(mt):
        old, rest, sp, lv, hattr, inner = mt.groups()
        new = remap.get(old, old)
        alias = f'<span id="{old}" class="alias"></span>' if new != old else ''
        a = f'<a class="anchor" href="#{new}" aria-label="이 제목 주소">#</a>'
        return f'<section id="{new}"{rest}>{alias}{sp}<h{lv}{hattr}>{inner}{a}</h{lv}>'
    h = sec_rx.sub(_sec, h)
    for old, new in remap.items():
        h = h.replace(f'href="#{old}"', f'href="#{new}"')
    # 차례 안의 "부록 A." 같은 항목이 부록 전체로만 가던 것을 해당 부록으로 바로 잡는다
    ids = set(remap.values())
    tm = re.search(r'<section id="toc"[^>]*>.*?</section>', h, re.S)
    if tm:
        def _fix(a):
            k = _stable(_text(a.group(2)))
            return f'<a href="#{k}">{a.group(2)}</a>' if k in ids and k != a.group(1) else a.group(0)
        h = h[:tm.start()] + re.sub(r'<a href="#([^"]+)">(.*?)</a>', _fix, tm.group(0)) + h[tm.end():]
    st['고정 id'] = len(remap)

    # ---- 2. 목차 패널 항목 ----
    want = re.compile(r'^(?:ch\d+|part-\d+|preface|epilogue|appendix(?:-[a-z])?|references)$')
    items = [(i, lv, t) for i, lv, t in entries if want.match(i)]
    if any(i.startswith('appendix-') for i, _, _ in items):
        items = [x for x in items if x[0] != 'appendix']
    if not items:   # 고정 id를 못 붙인 책: 첫 h1(제목면)을 뺀 h1 전부
        items = [x for x in entries if x[1] == 1][1:]
    toc_li = ''.join(f'<li class="{"part" if i.startswith("part-") else ""}"><a href="#{html.escape(i, quote=True)}">{html.escape(t)}</a></li>'
                     for i, lv, t in items)

    # ---- 3. 참고문헌 번호 앵커와 인용하는 법 ----
    n_ref = 0
    rs = None
    for mt in re.finditer(r'<section id="([^"]+)"[^>]*>(?:<span[^>]*class="alias"></span>)?\s*<h[1-3][^>]*>(.*?)</h[1-3]>', h, re.S):
        if '참고문헌' in _text(mt.group(2)).replace('#', ''):
            rs = mt; break
    if rs:
        # 그 절의 끝: 같은 깊이의 </section>을 센다
        depth, i = 0, rs.start()
        for tg in re.finditer(r'<(/?)section\b[^>]*>', h[rs.start():]):
            depth += -1 if tg.group(1) else 1
            if depth == 0:
                i = rs.start() + tg.end(); break
        body = h[rs.start():i]
        refs_used = set()

        def _ol(om):
            nonlocal n_ref
            stm = re.search(r'\bstart="(\d+)"', om.group(1))
            k = int(stm.group(1)) if stm else 1

            def _li(_):
                nonlocal k, n_ref
                rid = f'ref-{k}'; k += 1
                if rid in refs_used or rid in used:
                    return '<li>'
                refs_used.add(rid); n_ref += 1
                return f'<li id="{rid}">'
            return f'<ol{om.group(1)}>' + re.sub(r'<li>', _li, om.group(2)) + '</ol>'
        body = re.sub(r'<ol([^>]*)>(.*?)</ol>', _ol, body, flags=re.S)
        author, ver, date = m.get('author', ''), m.get('version', ''), m.get('pub_date', '')
        if author and m.get('title'):
            parts = [html.escape(author), f'『{html.escape(title)}』'] + ([f'v{html.escape(ver)}'] if ver else []) + ([html.escape(date)] if date else [])
            url = f'<a href="{html.escape(site, quote=True)}">{html.escape(site)}</a>' if site else ''
            cite = (f'<p class="cite-how"><b>인용하는 법</b><br />{", ".join(parts)}' + (f'. {url}' if url else '.')
                    + ('<br />장을 가리킬 때는 주소 끝에 <code>#ch03</code>처럼 장 번호를 붙이고, 참고문헌 항목은 <code>#ref-20</code>처럼 번호를 붙인다.' if n_ref else
                       '<br />장을 가리킬 때는 주소 끝에 <code>#ch03</code>처럼 장 번호를 붙인다.') + '</p>')
            sub = re.search(r'<section\b', body[6:])   # 절 머리 안내문 뒤, 첫 하위 절 앞에 둔다
            body = (body[:6 + sub.start()] + cite + '\n' + body[6 + sub.start():]) if sub else re.sub(r'(</h[1-3]>)', lambda x: x.group(1) + '\n' + cite, body, count=1)
            st['인용하는 법'] = 1
        h = h[:rs.start()] + body + h[i:]
        # 본문의 저자-연도 인용(Bayus(2013), Bayus 2013, Nolte 외 2020, Helic·Santos 2026, Wenger와 Snyder(2000))을
        # 첫 저자·연도가 한 항목에만 맞을 때 그 항목으로 잇는다
        keys = {}
        for lm in re.finditer(r'<li id="(ref-\d+)">(.*?)</li>', body, re.S):
            em = re.match(r'(?:\[[^\]]*\]\s*)?([A-Z][A-Za-z\'’-]+)(?:[^()]*?)\((\d{4})[a-z]?\)', _text(lm.group(2)))
            if em:
                keys.setdefault((em.group(1), em.group(2)), []).append(lm.group(1))
        keys = {k: v[0] for k, v in keys.items() if len(v) == 1}
        n_cite = 0
        if keys:
            names = sorted({a for a, _ in keys}, key=len, reverse=True)
            crx = re.compile(r'(?<![A-Za-z])(' + '|'.join(re.escape(a) for a in names) + r')((?:(?:·|,\s|\s&amp;\s|와\s|과\s)[A-Z][A-Za-z\'’-]+)*(?:\s외)?)(?:(\()(\d{4})\)|(\s)(\d{4}))(?![0-9])')

            def _cite(cm):
                nonlocal n_cite
                rid = keys.get((cm.group(1), cm.group(4) or cm.group(6)))
                if not rid:
                    return cm.group(0)
                n_cite += 1
                return f'<a class="cite" href="#{rid}">{cm.group(0)}</a>'
            head, tail = h[:rs.start()], h[rs.start():]
            # 태그 밖 글자만 바꾸고, 링크·코드·제목 안은 건드리지 않는다
            out_, skip = [], 0
            for tok in re.split(r'(<[^>]+>)', head):
                if tok.startswith('<'):
                    tm2 = re.match(r'<(/?)(a|code|pre|h[1-6]|script|style|title)\b', tok)
                    if tm2:
                        skip += -1 if tm2.group(1) else 1
                        skip = max(skip, 0)
                    out_.append(tok)
                else:
                    out_.append(crx.sub(_cite, tok) if not skip else tok)
            h = ''.join(out_) + tail
        st['본문 인용 링크'] = n_cite
    st['참고문헌 앵커'] = n_ref

    # ---- 4. 이미지 lazy·크기 ----
    n_dim = 0
    first = [True]

    def _img(im):
        nonlocal n_dim
        tag = im.group(0)
        src = re.search(r'\bsrc="([^"]+)"', tag)
        add = ''
        if 'loading=' not in tag:
            if first[0] and src and src.group(1) == 'cover.png':
                add += ' fetchpriority="high"'
            else:
                add += ' loading="lazy" decoding="async"'
        first[0] = False
        if src and not re.search(r'\b(?:width|height)=', tag) and not re.match(r'(?:[a-z]+:|//)', src.group(1)):
            p = (out / html.unescape(src.group(1))).resolve()
            sz = _img_size(p) if p.is_file() else None
            if sz and sz[0] > 0 and sz[1] > 0:
                add += f' width="{sz[0]}" height="{sz[1]}"'; n_dim += 1
        if not add:
            return tag
        return re.sub(r'\s*/?>$', lambda e: add + (' />' if e.group(0).strip().endswith('/>') else '>'), tag)
    h = re.sub(r'<img\b[^>]*>', _img, h, flags=re.S)
    st['이미지 크기'] = n_dim

    # ---- 5. head: description·canonical·JSON-LD·파비콘 ----
    desc = _short_desc(m.get('share_description') or m.get('description') or m.get('subtitle', ''))
    h = re.sub(r'\s*<meta name="description"[^>]*>', '', h, flags=re.S)
    acc = (m.get('theme') or {}).get('light_accent', '#9a6b1c')
    ch = html.escape((m.get('title') or '책')[:1])
    svg = (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'><rect width='64' height='64' rx='12' fill='{acc}'/>"
           f"<text x='32' y='44' font-size='34' text-anchor='middle' fill='white' font-family='sans-serif' font-weight='700'>{ch}</text></svg>")
    from urllib.parse import quote
    head = ''
    if desc:
        head += f'<meta name="description" content="{html.escape(desc, quote=True)}" />\n'
    head += f'<link rel="icon" href="data:image/svg+xml,{quote(svg)}" />\n'
    if site:
        head += f'<link rel="canonical" href="{html.escape(site, quote=True)}" />\n'
    ld = {'@context': 'https://schema.org', '@type': 'Book', 'name': title, 'inLanguage': m.get('language', 'ko')}
    if m.get('author'):
        ld['author'] = {'@type': 'Person', 'name': m['author']}
    if m.get('version'):
        ld['bookEdition'] = m['version']
    if m.get('pub_date'):
        ld['datePublished'] = m['pub_date']
    if _license_url(m.get('license')):
        ld['license'] = _license_url(m.get('license'))
    if desc:
        ld['description'] = desc
    if site:
        ld['url'] = site; ld['image'] = site + 'cover.png'
    head += ('<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace('</', '<\\/') + '</script>\n')
    head += CSS + '\n' + HEAD_JS + '\n'
    h = h.replace('</head>', head + '</head>', 1)

    # ---- 6. 화면 도구(진행 바·버튼·목차·검색)와 푸터 ----
    ui = ('<div id="read-progress" aria-hidden="true"></div>\n'
          '<div class="reader-bar" role="toolbar" aria-label="읽기 도구">'
          '<button type="button" id="btn-toc" aria-expanded="false" aria-controls="reader-toc">목차</button>'
          '<button type="button" id="btn-search" aria-expanded="false" aria-controls="reader-search">검색</button>'
          '<button type="button" id="btn-theme">어둡게</button></div>\n'
          f'<nav id="reader-toc" aria-label="목차"><p class="toc-h">목차</p><ol>{toc_li}</ol></nav><div id="reader-shade"></div>\n'
          '<div id="reader-search" role="search"><input id="reader-q" type="search" placeholder="본문에서 찾기 (예: 접수 양식)" aria-label="본문 검색" />'
          '<p class="s-count" id="reader-count" aria-live="polite">두 글자 이상 입력하면 소절 목록이 나옵니다.</p><ol id="reader-res"></ol></div>\n')
    h = re.sub(r'(<body[^>]*>)', lambda x: x.group(1) + '\n' + ui, h, count=1)
    foot = ''
    if m.get('repo_url'):
        r = m['repo_url'].rstrip('/')
        foot = (f'<footer class="site-foot">오류 제보: <a href="{html.escape(r + "/issues", quote=True)}">GitHub Issues</a>'
                + (f' · {html.escape(m["license"])}' if m.get('license') else '') + ' · <a href="#">맨 위로</a></footer>\n')
    h = h.replace('</body>', foot + BODY_JS + '\n</body>', 1)

    # ---- 7. robots.txt · sitemap.xml ----
    robots = 'User-agent: *\nAllow: /\n' + (f'Sitemap: {site}sitemap.xml\n' if site else '')
    (out / 'robots.txt').write_text(robots, encoding='utf-8')
    if site:
        urls = [site] + ([site + 'presentation/'] if (out / 'presentation' / 'index.html').exists() else []) + ([site + 'about/'] if (out / 'about' / 'index.html').exists() else [])
        lm = f'<lastmod>{html.escape(m["pub_date"])}</lastmod>' if m.get('pub_date') else ''
        (out / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                         + ''.join(f'<url><loc>{html.escape(u)}</loc>{lm}</url>\n' for u in urls) + '</urlset>\n', encoding='utf-8')
        st['sitemap'] = len(urls)
    return h, st
