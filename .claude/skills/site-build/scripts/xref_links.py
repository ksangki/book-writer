"""본문 상호참조 → 웹판 안 링크. 책에서 "9-2", "4장", "표 10-1", "그림 7-1", "부록 B"처럼 다른 곳을 가리키면
웹판에서는 그 절·장·표·그림·부록으로 바로 가게 링크를 건다(EPUB은 건드리지 않는다).

- 대상 id는 빌드된 HTML에서 찾는다: 절은 "<h2>N-k. 제목" 섹션, 장은 "<h1>N장." 섹션, 부록은 "<h1>부록 X." 섹션.
  표는 "표 N-k." 캡션 문단, 그림은 "그림 N-k." 캡션이 달린 figure에 id(tbl-N-k, fig-N-k)를 새로 붙인다.
- 책에 실제로 있는 번호만 링크한다(없는 번호·날짜·범위 숫자는 그대로).
- 제목(h1~h6), 이미 있는 링크, 코드, 캡션 자기 번호, 차례 섹션 안은 건드리지 않는다.
- "3-4명", "1-2주"처럼 뒤에 단위가 붙은 숫자는 절 번호로 보지 않는다. "카드가 8장쯤", "3부 10장"처럼 매수·장 수를 뜻하는 "N장"도 건너뛴다.
"""
import html as _html
import re

_SKIP = ('a', 'code', 'pre', 'script', 'style', 'svg', 'title', 'head', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'figcaption')
_UNIT = r'(?:개|명|주|일|월|년|시|분|초|%|배|회|건|점|단계|차|살|쪽|장|권|번|위|세)'
_PAT = re.compile(
    r'(?P<kind>표|그림) (?P<tf>\d{1,2}-\d{1,2})(?![\d-])'
    r'|부록 (?P<ap>[A-Z])(?![A-Za-z])'
    r'|(?<![\d\-.])(?P<sec>\d{1,2}-\d{1,2})(?![\d-])(?!\s?' + _UNIT + r')'
    r'|(?<![\d\-.])(?<!부 )(?P<ch>\d{1,2})장(?!\d|쯤|씩|이상|이하|가량|정도|짜리)')


def _targets(h):
    sec, ch, ap = {}, {}, {}
    for m in re.finditer(r'<section id="([^"]+)"[^>]*>\s*<h([12])[^>]*>(?:<[^>]+>)*\s*([^<]*)', h):
        sid, lvl, t = m.group(1), m.group(2), _html.unescape(m.group(3)).strip()
        if lvl == '2' and (mm := re.match(r'(\d{1,2}-\d{1,2})\.', t)):
            sec.setdefault(mm.group(1), sid)
        elif lvl == '1' and (mm := re.match(r'(\d{1,2})장\.', t)):
            ch.setdefault(mm.group(1), sid)
        elif lvl == '1' and (mm := re.match(r'부록 ([A-Z])\.', t)):
            ap.setdefault(mm.group(1), sid)
    return sec, ch, ap


def _add_ids(h):
    tbl, fig = set(), set()

    def _t(m):
        n = m.group(2); tbl.add(n)
        return f'<p class="tcap" id="tbl-{n}"><b>{m.group(1)}'
    h = re.sub(r'<p class="tcap"><b>(표 (\d{1,2}-\d{1,2})\.)', _t, h)

    def _f(m):
        n = m.group(3)
        if n in fig:
            return m.group(0)
        fig.add(n)
        return f'<figure id="fig-{n}"{m.group(1)}>{m.group(2)}'
    h = re.sub(r'<figure(?![^>]*\bid=)([^>]*)>((?:(?!</figure>).)*?<figcaption[^>]*><b>그림 (\d{1,2}-\d{1,2})\.)', _f, h, flags=re.S)
    return h, tbl, fig


def link(h):
    h, tbl, fig = _add_ids(h)
    sec, ch, ap = _targets(h)
    toc = re.search(r'<section id="[^"]*(?:toc|차례|목차)"[^>]*>.*?</section>', h, flags=re.S)
    toc_span = toc.span() if toc else (-1, -1)
    parts, depth, n, pos = re.split(r'(<[^>]+>)', h), {t: 0 for t in _SKIP}, 0, 0

    def _sub(m):
        nonlocal n
        g = m.groupdict()
        if g['kind']:
            tid = ('tbl-' if g['kind'] == '표' else 'fig-') + g['tf']
            ok = g['tf'] in (tbl if g['kind'] == '표' else fig)
        elif g['ap']:
            tid, ok = ap.get(g['ap']), g['ap'] in ap
        elif g['sec']:
            tid, ok = sec.get(g['sec']), g['sec'] in sec
        else:
            tid, ok = ch.get(g['ch']), g['ch'] in ch
        if not ok:
            return m.group(0)
        n += 1
        return f'<a class="xref" href="#{_html.escape(tid, quote=True)}">{m.group(0)}</a>'

    for i, p in enumerate(parts):
        start = pos; pos += len(p)
        if p.startswith('<'):
            mt = re.match(r'<(/?)([a-zA-Z0-9]+)', p)
            if mt and mt.group(2).lower() in depth and not p.endswith('/>'):
                depth[mt.group(2).lower()] = max(0, depth[mt.group(2).lower()] + (-1 if mt.group(1) else 1))
            continue
        if any(depth.values()) or toc_span[0] <= start < toc_span[1] or not re.search(r'\d|부록', p):
            continue
        parts[i] = _PAT.sub(_sub, p)
    return ''.join(parts), n
