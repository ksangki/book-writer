#!/usr/bin/env python3
"""로컬 Draw Things 앱의 HTTP API로 표지·삽화 한 장을 그린다. 그림이 이 맥 밖으로 나가지 않고 크레딧도 들지 않는다.

사용: drawthings_image.py <prompt.md> <out.png> [WxH] [--init 배경.png] [--strength 0.55] [--seed N] [--steps N]
  <prompt.md>  그림 지시문(영어 권장). 모델이 한글을 못 쓰므로 글자는 넣지 말고 제목은 cover_title.sh로 얹는다
  <out.png>    결과 경로(부모 폴더가 있어야 한다). 이미 있으면 덮어쓰지 않고 멈춘다
  [WxH]        마지막 크기(기본 1600x2400, ImageMagick 문법 그대로 '1400x933^'도 된다).
               생성 크기는 비율에 맞춰 832x1216(세로)·1216x832(가로)·1024x1024(정사각) 중에서 고른다
  --init       img2img: 이 그림을 바탕으로 다시 그린다(저자가 준 배경·이전 삽화의 톤 맞추기)
  --strength   img2img에서 바꾸는 정도(0~1, 기본 0.95). 4단계 고속 모델이라 0.85 아래는 거의 그대로 나온다
원본은 <out>에 _raw를 붙여 함께 남긴다. 시드는 <out>.json에 기록해 같은 그림을 다시 뽑을 수 있게 한다.

준비: Draw Things(App Store 무료) → 모델 FLUX.2 [klein] 4B (8-bit S)(Apache 2.0) → 설정에서 API 서버(HTTP, 7860) 켜기.
주소는 DRAWTHINGS_URL(기본 http://127.0.0.1:7860). 앱에서 고른 모델로 그린다.
종료 코드: 0 성공 · 2 인자·입력 오류 · 3 서버 없음(앱이 꺼졌거나 API 서버가 꺼짐, 다른 도구로 넘어감) · 4 생성 실패
"""
import argparse, base64, json, os, pathlib, random, shutil, subprocess, sys, urllib.error, urllib.request

URL = os.environ.get('DRAWTHINGS_URL', 'http://127.0.0.1:7860').rstrip('/')
NEG = 'text, letters, numbers, words, caption, logo, watermark, signature, deformed hands, extra fingers'


def call(path, body, timeout):
    req = urllib.request.Request(URL + path, data=json.dumps(body).encode(), headers={'Content-Type': 'application/json'})
    return json.load(urllib.request.urlopen(req, timeout=timeout))


def gen_size(size):
    w, h = (int(x) for x in size.rstrip('^!<>').split('x'))
    if abs(w - h) < min(w, h) * 0.1:
        return 1024, 1024
    return (1216, 832) if w > h else (832, 1216)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('prompt'); ap.add_argument('out'); ap.add_argument('size', nargs='?', default='1600x2400')
    ap.add_argument('--init'); ap.add_argument('--strength', type=float, default=0.95)
    ap.add_argument('--seed', type=int, default=-1); ap.add_argument('--steps', type=int, default=int(os.environ.get('DRAWTHINGS_STEPS', 4)))
    a = ap.parse_args()
    prompt, out = pathlib.Path(a.prompt), pathlib.Path(a.out)
    if not prompt.is_file(): sys.exit(print(f'지시문 없음: {prompt}') or 2)
    if not out.parent.is_dir(): sys.exit(print(f'출력 폴더 없음: {out.parent}') or 2)
    if out.exists(): sys.exit(print(f'이미 있음, 덮어쓰지 않음: {out}') or 2)
    try:
        urllib.request.urlopen(URL + '/sdapi/v1/options', timeout=5).read()
    except Exception:
        sys.exit(print(f'Draw Things API 서버에 닿지 않음({URL}). 앱을 열고 API 서버를 켠다. 다른 도구로 넘어감') or 3)

    w, h = gen_size(a.size)
    seed = a.seed if a.seed >= 0 else random.randint(0, 2**31 - 1)
    body = {'prompt': prompt.read_text().strip(), 'negative_prompt': NEG, 'width': w, 'height': h,
            'steps': a.steps, 'guidance_scale': float(os.environ.get('DRAWTHINGS_CFG') or os.environ.get('DRAWTHINGS_GUIDANCE') or 1.0), 'seed': seed}
    path = '/sdapi/v1/txt2img'
    if a.init:
        init = pathlib.Path(a.init)
        if not init.is_file(): sys.exit(print(f'바탕 그림 없음: {init}') or 2)
        tmp = out.with_name(out.stem + '_init.png')   # 생성 크기에 맞춰 잘라 보낸다
        subprocess.run(['magick', str(init), '-resize', f'{w}x{h}^', '-gravity', 'center', '-extent', f'{w}x{h}', str(tmp)], check=True)
        body |= {'init_images': [base64.b64encode(tmp.read_bytes()).decode()], 'strength': a.strength}
        tmp.unlink(); path = '/sdapi/v1/img2img'
    try:
        r = call(path, body, int(os.environ.get('DRAWTHINGS_TIMEOUT', 900)))
        img = base64.b64decode(r['images'][0])
    except (urllib.error.URLError, KeyError, IndexError, ValueError) as e:
        sys.exit(print(f'생성 실패: {e}') or 4)

    raw = out.with_name(out.stem + '_raw.png'); raw.write_bytes(img)
    if shutil.which('magick'):
        subprocess.run(['magick', str(raw), '-filter', 'Lanczos', '-resize', a.size, '-gravity', 'center',
                        '-extent', a.size.rstrip('^!<>'), '-strip', str(out)], check=True)
    else:
        shutil.copy(raw, out); print('ImageMagick 없음, 원본 크기로 저장')
    meta = {k: v for k, v in body.items() if k != 'init_images'} | {'init': a.init, 'engine': 'drawthings'}
    out.with_suffix('.json').write_text(json.dumps(meta, ensure_ascii=False, indent=1))
    print(f'생성 완료: {out} (원본 {raw}, 시드 {seed})')


if __name__ == '__main__':
    main()
