#!/usr/bin/env python3
"""발표 영상: 발표자료 슬라이드 + 내레이션 + 넘김 모션 → {slug}/talk/talk.mp4·talk.srt·talk.jpg

실행(edge-tts·numpy가 필요하므로 uv로 부른다):
  uv run --no-project --with edge-tts --with numpy --with pillow python talk_video.py <slug 폴더> [--steps ...] [--label "11분 요약 발표"]

단계(기본은 전부, 순서대로):
  voice    talk/script.json의 줄마다 녹음(바뀐 줄만). edge(기본, 무료·키 없음) 또는 eleven(ElevenLabs, 크레딧 사용)
  plan     장면 계획(전환 종류·시각·자막 큐) → talk/motion/plan.json, 배경 패드·차임 합성
  capture  site/presentation/index.html에서 원고에 쓰는 슬라이드와 부 구분 슬라이드를 1920×1080으로 찍는다
  mix      내레이션 + 아주 작은 배경 패드(말할 때 덕킹) + 부 구분 차임 → talk/motion/audio/mix.wav (-16 LUFS)
  render   showreel 엔진으로 모션 렌더(--sub 2, 오래 걸림) → talk/motion/out/video.mp4
  finish   영상+믹스 합치기 → talk/talk.mp4, talk.srt, talk.jpg, 섬광 점검

talk/script.json:
  {"engine": "edge", "voice": "ko-KR-HyunsuMultilingualNeural",
   "lines": [{"id": "s01", "ch": "O", "text": "자막 문장.", "tts": "읽을 문장."}, ...]}
  - 줄 하나 = 슬라이드 하나(id = 발표자료 슬라이드 번호). 부 구분 슬라이드(class="slide div")는 줄을 두지 않는다.
    그 앞뒤 줄 사이에 있으면 3초짜리 화면으로 자동으로 끼운다.
  - ch: 장 표시("O" 여는 부분, "1"~"N" 장, "C" 맺음). ch가 바뀌는 곳에 장 전환(강조색 닦기)이 걸린다.
  - text와 tts는 문장 수가 같아야 자막 시각이 문장마다 맞는다(다르면 글자 수 비례로 나눈다).
  - engine "eleven"이면 voice는 ElevenLabs 보이스 ID, "model"·"settings"도 쓸 수 있다.

전환 규칙(「코드 너머의 리더」 발표 영상에서 정함): 같은 장 push 0.55초, 장 바뀜 chapter 0.8초, 부 구분 3초(차임 -24dB),
첫 장면 페이드 0.8초, 말은 전환 뒤 0.25초(첫 장면 0.35초)에 시작, 말 끝나고 0.55초 머묾(마지막 2.8초).
"""
import argparse, asyncio, hashlib, json, os, re, shutil, subprocess, sys, pathlib

HOME = pathlib.Path.home()
SR = HOME / '.claude/skills/showreel/scripts'
HERE = pathlib.Path(__file__).resolve().parent
SPLIT = re.compile(r'(?<=[.?!])\s+')


def sh(*a, **k):
    print('$', ' '.join(str(x) for x in a)[:200], flush=True)
    return subprocess.run([str(x) for x in a], check=True, **k)


def dur_of(f):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(f)],
                                capture_output=True, text=True, check=True).stdout.strip())


def sentences(s):
    return [x for x in SPLIT.split(s.strip()) if x]


def load(book):
    T = book / 'talk'
    d = json.load(open(T / 'script.json'))
    html = (book / 'site/presentation/index.html').read_text()
    divs = sorted(int(n) for n in re.findall(r'<section class="slide div"[^>]*id="s(\d+)"', html))
    return T, d, divs


def theme(book):
    """색은 렌더된 발표자료의 CSS 변수(--bg, --coral)에서 읽는다. slides.py가 setup(theme=...)로 덮어쓴 색까지 맞는다."""
    css = (book / 'site/presentation/index.html').read_text()
    bg = re.search(r'--bg:(#[0-9a-fA-F]{6})', css); ac = re.search(r'--coral:(#[0-9a-fA-F]{6})', css)
    return {'bg': bg.group(1) if bg else '#0c1433', 'accent': ac.group(1) if ac else '#e8b84c'}


# ── capture ──────────────────────────────────────────────
def capture(book, T, d, divs, label):
    out = T / 'slides'; out.mkdir(exist_ok=True)
    ids = sorted({int(L['id'][1:]) for L in d['lines']} | set(divs))
    sh('node', HERE / 'capture.cjs', book / 'site/presentation/index.html', out, label, *ids)


# ── voice ────────────────────────────────────────────────
async def edge_one(text, voice, mp3, rate):
    import edge_tts
    c = edge_tts.Communicate(text, voice, rate=rate, boundary='SentenceBoundary')
    bounds = []
    with open(mp3, 'wb') as f:
        async for ch in c.stream():
            if ch['type'] == 'audio':
                f.write(ch['data'])
            elif ch['type'] == 'SentenceBoundary':
                bounds.append((ch['offset'] / 1e7, (ch['offset'] + ch['duration']) / 1e7, ch['text']))
    return bounds


def eleven_one(L, d, mp3):
    args = ['python3', SR / 'eleven.py', 'tts', L['tts'], mp3, '--voice', d['voice'],
            '--model', d.get('model', 'eleven_multilingual_v2'), '--timestamps']
    for k, flag in (('stability', '--stability'), ('similarity_boost', '--similarity'), ('style', '--style'), ('speed', '--speed')):
        if k in d.get('settings', {}):
            args += [flag, str(d['settings'][k])]
    sh(*args)
    al = json.load(open(str(mp3).replace('.mp3', '.align.json')))
    chars, st, en = al['characters'], al['character_start_times_seconds'], al['character_end_times_seconds']
    full = ''.join(chars); pos = 0; bounds = []
    for s in sentences(L['tts']):
        k = full.find(s[:6], pos); k = pos if k < 0 else k
        e = min(k + len(s) - 1, len(st) - 1)
        bounds.append((st[k], en[e], s)); pos = k + len(s)
    return bounds


def voice(T, d):
    vo = T / 'audio/vo'; vo.mkdir(parents=True, exist_ok=True)
    eng = d.get('engine', 'edge'); rate = d.get('rate', '+0%')
    for L in d['lines']:
        key = hashlib.sha1(f"{eng}|{d['voice']}|{rate}|{L['tts']}".encode()).hexdigest()[:12]
        mp3, meta = vo / f"{L['id']}.mp3", vo / f"{L['id']}.json"
        if meta.exists() and json.load(open(meta)).get('key') == key and mp3.exists():
            continue
        if eng == 'edge':
            for attempt in range(7):   # 무료 엔드포인트는 가끔 소리 없이 끝나거나 잠시 막는다(NoAudioReceived) → 점점 길게 쉬고 다시
                try:
                    bounds = asyncio.run(edge_one(L['tts'], d['voice'], mp3, rate)); break
                except Exception as e:
                    if attempt == 6: raise
                    print(f"  … {L['id']} 다시 시도({type(e).__name__})"); import time; time.sleep(min(90, 8 * 2 ** attempt))
        else:
            bounds = eleven_one(L, d, mp3)
        tx = sentences(L['text'])
        if len(tx) == len(bounds):
            cues = [(a, b, t) for (a, b, _), t in zip(bounds, tx)]
        else:   # 문장 수가 다르면 말한 구간을 글자 수 비례로 나눈다
            a0, b0 = bounds[0][0], bounds[-1][1]; n = sum(map(len, tx)); c = 0; cues = []
            for t in tx:
                cues.append((a0 + (b0 - a0) * c / n, a0 + (b0 - a0) * (c + len(t)) / n, t)); c += len(t)
            print(f"  ! {L['id']}: 문장 수 다름(text {len(tx)} / 음성 {len(bounds)}) → 비례 배분")
        speech_end = min(bounds[-1][1] + 0.12, dur_of(mp3))
        json.dump({'key': key, 'file': mp3.name, 'dur': round(speech_end, 3), 'cues': cues}, open(meta, 'w'), ensure_ascii=False, indent=1)
        print(f"  ✓ {L['id']} {speech_end:.1f}s")


# ── plan ─────────────────────────────────────────────────
def plan(book, T, d, divs):
    M = T / 'motion'; (M / 'audio/sfx').mkdir(parents=True, exist_ok=True)
    order = [L for L in d['lines']]
    segs = []; t = 0.0; prev = None
    for i, L in enumerate(order):
        n = int(L['id'][1:])
        lo = int(order[i - 1]['id'][1:]) if i else 0
        for dv in [x for x in divs if lo < x < n]:
            if i == 0:
                continue   # 첫 줄 앞의 부 구분은 넣지 않는다
            segs.append({'img': f's{dv:02d}.png', 'kind': 'part', 'tin': 0.9, 'start': round(t, 3), 'dur': 3.0}); t += 3.0; prev = 'part'
        meta = json.load(open(T / 'audio/vo' / f"{L['id']}.json"))
        if prev is None: kind, tin = 'first', 0.8
        elif prev == 'part': kind, tin = 'fromPart', 0.9
        elif L['ch'] != prev['ch']: kind, tin = 'chapter', 0.8
        else: kind, tin = 'push', 0.55
        lead = tin + (0.35 if prev is None else 0.25)
        tail = 2.8 if i == len(order) - 1 else 0.55
        D = lead + meta['dur'] + tail
        segs.append({'n': n, 'ch': L['ch'], 'img': f's{n:02d}.png', 'kind': kind, 'tin': tin, 'start': round(t, 3), 'dur': round(D, 3),
                     'vo': 'vo/' + meta['file'], 'vo_at': round(t + lead, 3), 'vo_dur': meta['dur'],
                     'cues': [(round(t + lead + a, 3), round(t + lead + b, 3), x) for a, b, x in meta['cues']]})
        t += D; prev = L
    P = {'total': round(t, 3), 'theme': theme(book), 'segs': segs}
    json.dump(P, open(M / 'plan.json', 'w'), ensure_ascii=False, indent=1)
    kinds = {}
    for s in segs: kinds[s['kind']] = kinds.get(s['kind'], 0) + 1
    print(f"  total {t:.1f}s ({t/60:.1f}분)", kinds)
    py = ['uv', 'run', '--no-project', '--with', 'numpy', '--with', 'pillow', 'python', SR / 'synth_music.py']
    spec = {"duration": round(t, 3), "mood": "soft", "bpm": 70, "key": "D", "minor": False, "progression": ["I", "vi", "IV", "V"],
            "global_styles": ["warm ambient pad", "very soft", "instrumental", "no drums"],
            "sections": [{"name": "Bed", "start": 0, "energy": 0.1}], "events": [], "fade_in": 2.0, "fade_out": 3.0}
    json.dump(spec, open(M / 'audio/bed_spec.json', 'w'), indent=1)
    sh(*py, 'music', M / 'audio/bed_spec.json', M / 'audio/bed.wav')
    if not (M / 'audio/sfx/chime.wav').exists():
        sh(*py, 'sfx', M / 'audio/sfx', '--names', 'chime')


# ── mix ──────────────────────────────────────────────────
def mix(T):
    M = T / 'motion'; P = json.load(open(M / 'plan.json')); segs, total = P['segs'], P['total']
    inputs, filt, vo, ch, k = [], [], [], [], 0
    for g in segs:
        if 'vo' in g:
            inputs += ['-i', T / 'audio' / g['vo']]; ms = int(g['vo_at'] * 1000)
            filt.append(f'[{k}:a]aresample=48000,adelay={ms}|{ms}[a{k}]'); vo.append(f'[a{k}]'); k += 1
    for g in segs:
        if g['kind'] == 'part':
            inputs += ['-i', M / 'audio/sfx/chime.wav']; ms = int((g['start'] + 0.15) * 1000)
            filt.append(f'[{k}:a]aresample=48000,volume=-24dB,adelay={ms}|{ms}[a{k}]'); ch.append(f'[a{k}]'); k += 1
    inputs += ['-i', M / 'audio/bed.wav']; bed = k
    filt.append(''.join(vo) + f'amix=inputs={len(vo)}:normalize=0:duration=longest,apad,atrim=0:{total:.3f},asplit=2[voA][voSC]')
    filt.append(f'[{bed}:a]aresample=48000,volume=-27dB,atrim=0:{total:.3f}[bedraw]')
    filt.append('[bedraw][voSC]sidechaincompress=threshold=0.02:ratio=4:attack=80:release=900[bedd]')
    filt.append('[voA][bedd]' + ''.join(ch) + f'amix=inputs={2 + len(ch)}:normalize=0:duration=longest,atrim=0:{total:.3f},'
                'loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[o]')
    sh('ffmpeg', '-loglevel', 'error', '-y', *inputs, '-filter_complex', ';'.join(filt), '-map', '[o]', '-ac', '2', M / 'audio/mix.wav')

    def ts(x):
        return f'{int(x // 3600):02d}:{int(x % 3600 // 60):02d}:{x % 60:06.3f}'.replace('.', ',')
    cues = [c for g in segs for c in g.get('cues', [])]
    with open(T / 'talk.srt', 'w') as f:
        for n, (a, b, t) in enumerate(cues, 1):
            f.write(f'{n}\n{ts(a)} --> {ts(b)}\n{t}\n\n')
    print(f'  mix.wav, talk.srt {len(cues)}개 자막')


# ── render ───────────────────────────────────────────────
def render(T):
    M = T / 'motion'; P = json.load(open(M / 'plan.json'))
    if not (M / 'reel/engine.js').exists():
        sh('python3', SR / 'new_project.py', M, '--ratio', '16:9', '--duration', str(int(P['total']) + 1))
    (M / 'assets/slides').mkdir(parents=True, exist_ok=True)
    for f in (T / 'slides').glob('s*.png'):
        shutil.copy2(f, M / 'assets/slides' / f.name)
    (M / 'reel/scenes.js').write_text('window.PLAN=' + json.dumps(P, ensure_ascii=False) + ';\n' + (HERE / 'scenes.js').read_text())
    (M / 'out').mkdir(exist_ok=True)
    sh('node', SR / 'render.mjs', '--dir', M / 'reel', '--out', M / 'out/video.mp4', '--sub', '2', '--format', 'png')


# ── finish ───────────────────────────────────────────────
def finish(T):
    M = T / 'motion'
    sh('ffmpeg', '-loglevel', 'error', '-y', '-i', M / 'out/video.mp4', '-i', M / 'audio/mix.wav', '-map', '0:v', '-map', '1:a',
       '-c:v', 'libx264', '-preset', 'slow', '-crf', '25', '-tune', 'stillimage', '-pix_fmt', 'yuv420p', '-g', '300',
       '-c:a', 'aac', '-b:a', '128k', '-shortest', '-movflags', '+faststart', T / 'talk.mp4')
    srt = (T / 'talk.srt').read_text()
    (T / 'talk.vtt').write_text('WEBVTT\n\n' + re.sub(r'(\d\d:\d\d:\d\d),(\d\d\d)', r'\1.\2', srt))
    sh('ffmpeg', '-loglevel', 'error', '-y', '-ss', '4', '-i', T / 'talk.mp4', '-frames:v', '1', '-q:v', '3', T / 'talk.jpg')
    r = subprocess.run(['uv', 'run', '--no-project', '--with', 'numpy', '--with', 'pillow', 'python', SR / 'motion_check.py', T / 'talk.mp4'],
                       capture_output=True, text=True)
    print('\n'.join(l for l in r.stdout.splitlines() if '섬광' in l or '✗' in l) or '  motion_check: 섬광·오류 없음')
    print(f"  talk.mp4 {dur_of(T / 'talk.mp4'):.1f}s, {os.path.getsize(T / 'talk.mp4') / 1e6:.0f}MB")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('book'); ap.add_argument('--steps', default='voice,plan,capture,mix,render,finish')
    ap.add_argument('--label', default=None, help='표지의 "1시간 발표"를 바꿀 말(기본: 길이로 "N분 요약 발표")')
    a = ap.parse_args(); book = pathlib.Path(a.book).resolve()
    T, d, divs = load(book)
    for st in a.steps.split(','):
        print(f'── {st}', flush=True)
        if st == 'capture':
            label = a.label
            if not label:   # plan의 실제 길이로 "N분 요약 발표"
                label = f"{round(json.load(open(T / 'motion/plan.json'))['total'] / 60)}분 요약 발표"
            capture(book, T, d, divs, label)
        elif st == 'voice': voice(T, d)
        elif st == 'plan': plan(book, T, d, divs)
        elif st == 'mix': mix(T)
        elif st == 'render': render(T)
        elif st == 'finish': finish(T)


if __name__ == '__main__':
    main()
