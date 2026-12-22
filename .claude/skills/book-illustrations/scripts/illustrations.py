#!/usr/bin/env python3
"""장마다 삽화 한 점: 로컬 Draw Things, Codex CLI 또는 젠스파크(gsk) 이미지 생성으로 그리고, 원고에 캡션·alt와 함께 넣는다.

사용법:
  python3 illustrations.py draw   <slug 폴더> [--only ch03,ch07] [--jobs 4] [--engine auto|drawthings|codex|gsk]
                                                                             plan.json의 그림을 그린다(있는 것은 건너뜀)
    --engine: auto(기본, BOOK_IMAGE_ENGINE로도 지정)는 로컬 Draw Things(무료, 그림이 맥 밖으로 안 나감)를 먼저 쓰고,
              API 서버가 꺼져 있으면 Codex, 그다음 gsk로 다시 그린다.
  python3 illustrations.py sheet  <slug 폴더>                                  접촉 시트 illustrations/sheet.jpg
  python3 illustrations.py insert <slug 폴더>                                  04_manuscript.md에 삽화 줄을 넣는다(이미 있으면 건너뜀)

{slug}/illustrations/plan.json:
  {"style": "(선택) 책 전체 화풍 한 문단. 없으면 기본 화풍",
   "init": "(선택) 모든 장에 쓸 바탕 그림, illustrations/ 기준 경로. Draw Things img2img로 톤·배경을 맞춘다",
   "strength": 0.55,  (선택) 바탕 그림에서 바꾸는 정도 0~1. 항목마다 "init"·"strength"로 덮어쓸 수 있다
   "items": [{"file": "ch01.jpg", "anchor": "이 문단의 첫 30자 안팎(원고에서 한 번만 나와야 함)",
              "caption": "삽화 캡션 한 문장.", "alt": "그림에 보이는 것만", "scene": "그릴 장면(영어 또는 한국어)"}]}
- 삽화 줄은 anchor로 시작하는 문단 바로 뒤에 빈 줄을 두고 들어간다:
  ![삽화. {caption} 상상으로 그린 장면으로, 특정 인물이나 조직이 아니다.](illustrations/ch01.jpg){alt="{alt}"}
- 그림은 1536×1024로 받아 1400×933 JPEG로 줄인다. 원본·로그는 illustrations/raw/에 남는다.
"""
import argparse, concurrent.futures as cf, json, os, pathlib, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
CODEX_IMAGE = HERE.parent.parent / 'cover-design/scripts/codex_image.sh'
GSK_IMAGE = HERE.parent.parent / 'cover-design/scripts/gsk_image.sh'
DT_IMAGE = HERE.parent.parent / 'cover-design/scripts/drawthings_image.py'
NOTE = '상상으로 그린 장면으로, 특정 인물이나 조직이 아니다.'
STYLE = ("Photorealistic editorial illustration for a Korean business book, landscape 3:2 (1536x1024). "
         "Modern office interiors at dusk: deep navy-blue evening light through large windows, warm desk-lamp light, calm cinematic mood, "
         "natural colors, shallow depth of field. People are anonymous ordinary office workers of varied ages, shown from the side, back or at a distance; "
         "they must not resemble any real or famous person. Strictly no readable text anywhere: no letters, numbers, logos, brand names, signage or UI text; "
         "screens and papers show only soft abstract shapes. No identifiable landmarks. No watermark.")


def load(book):
    P = book / 'illustrations'
    return P, json.load(open(P / 'plan.json'))


def run_engine(name, prompt, png, init=None, strength=None):
    if name == 'drawthings':
        cmd = ['python3', str(DT_IMAGE), str(prompt), str(png), '1400x933^']
        if init:
            cmd += ['--init', str(init), '--strength', str(strength or 0.95)]
    elif name == 'codex':
        cmd = ['bash', str(CODEX_IMAGE), str(prompt), str(png), '1400x933^']
    else:
        cmd = ['bash', str(GSK_IMAGE), str(prompt), str(png), '1400x933^', '3:2']
    r = subprocess.run(cmd, capture_output=True, text=True)
    ok = r.returncode == 0 and png.exists()
    if not ok and png.exists():
        png.unlink()  # 실패한 엔진의 반쪽 결과를 남기지 않는다(다음 엔진이 덮어쓰기 거부로 멈추지 않게)
    return ok, f"{r.stdout.strip()[-200:]} {r.stderr.strip()[-200:]}"


def draw_one(P, style, it, engine, plan):
    out = P / it['file']
    if out.exists():
        return f"= {it['file']} 있음"
    raw = P / 'raw'; raw.mkdir(exist_ok=True)
    prompt = raw / (out.stem + '.prompt.md')
    prompt.write_text(f"{style}\n\nScene: {it['scene']}\n\nGenerate exactly one landscape image (3:2).\n")
    png = raw / (out.stem + '.png')
    msgs = []
    init = it.get('init') or plan.get('init')          # img2img 바탕 그림(Draw Things만). illustrations/ 기준 상대 경로
    init = (P / init) if init else None
    strength = it.get('strength') or plan.get('strength')
    order = ['drawthings', 'codex', 'gsk'] if engine == 'auto' else [engine]
    for name in order:
        if init and name != 'drawthings':
            msgs.append(f"{name}: 바탕 그림(init)은 Draw Things만 받음, 건너뜀"); continue
        ok, msg = run_engine(name, prompt, png, init, strength)
        if ok:
            subprocess.run(['magick', str(png), '-gravity', 'center', '-extent', '1400x933', '-quality', '86', '-strip', str(out)], check=True)
            return f"✓ {it['file']} ({name})"
        msgs.append(f"{name}: {msg}")
    return f"✗ {it['file']}: " + ' | '.join(msgs)


def draw(book, only, jobs, engine):
    P, plan = load(book); style = plan.get('style') or STYLE
    items = [it for it in plan['items'] if not only or it['file'].split('.')[0] in only]
    with cf.ThreadPoolExecutor(jobs) as ex:
        for msg in ex.map(lambda it: draw_one(P, style, it, engine, plan), items):
            print(msg, flush=True)


def sheet(book):
    P, plan = load(book)
    files = [str(P / it['file']) for it in plan['items'] if (P / it['file']).exists()]
    subprocess.run(['magick', 'montage', *files, '-tile', '4x', '-geometry', '560x373+6+6', '-background', '#222',
                    str(P / 'sheet.jpg')], check=True)
    print(P / 'sheet.jpg')


def insert(book):
    P, plan = load(book); ms = book / '04_manuscript.md'; text = ms.read_text()
    paras = text.split('\n\n'); bad = 0
    for it in plan['items']:
        ref = f"illustrations/{it['file']}"
        if ref in text:
            print(f"= {it['file']} 이미 들어 있음"); continue
        hits = [i for i, p in enumerate(paras) if p.lstrip().startswith(it['anchor'])]
        if len(hits) != 1:
            print(f"✗ {it['file']}: anchor가 {len(hits)}곳에서 맞음 → {it['anchor'][:30]}"); bad += 1; continue
        cap = it['caption'].rstrip()
        line = f'![삽화. {cap} {NOTE}]({ref}){{alt="{it["alt"]}"}}'
        paras.insert(hits[0] + 1, line); text = '\n\n'.join(paras)
        print(f"✓ {it['file']} → {it['anchor'][:24]}…")
    ms.write_text('\n\n'.join(paras))
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('cmd', choices=['draw', 'sheet', 'insert']); ap.add_argument('book')
    ap.add_argument('--only', default=''); ap.add_argument('--jobs', type=int, default=4)
    ap.add_argument('--engine', choices=['auto', 'drawthings', 'codex', 'gsk'], default=os.environ.get('BOOK_IMAGE_ENGINE', 'auto'))
    a = ap.parse_args(); book = pathlib.Path(a.book).resolve()
    {'draw': lambda: draw(book, set(filter(None, a.only.split(','))), a.jobs, a.engine), 'sheet': lambda: sheet(book), 'insert': lambda: insert(book)}[a.cmd]()
