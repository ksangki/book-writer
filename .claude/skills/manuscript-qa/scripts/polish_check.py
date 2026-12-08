#!/usr/bin/env python3
"""문체 다듬기 전후 원고를 대조한다 (하네스 v2.4.4).

다듬기는 문장 잇기·어미·부사만 바꿔야 한다. 이 스크립트는 기계로 잡히는 이탈을 찾는다.
  - 숫자(장·부 번호 제외) 개수 차이
  - 근거 표시("이 책의 추론/제안/계산", "가상", "동료 검토 전", "프리프린트", "벤더", "자기 보고", "초록 기준") 개수 차이
  - 제목, 표 줄, 그림 줄(![...]) 차이, 인용 상자로 바뀐 그림
  - 영문 고유명(연구자·회사) 감소, 따옴표 인용 변경
  - 금지어·엠대시 증가, 강조 부사 증가(자연스럽게·비로소·반드시·금세·결국·오히려·정확히)
  - 삽화 anchor(illustrations/plan.json)로 시작하는 문단이 사라짐
--pairs 를 주면 바뀐 산문 문단을 [원문]/[수정본] 짝으로 써 둔다. 뜻 대조(사람 또는 fact-checker)는 이 파일로 한다.

사용: polish_check.py OLD.md NEW.md [--anchors plan.json] [--pairs pairs.md]
종료 코드: 기계 이탈이 있으면 1, 없으면 0.
"""
import argparse, collections, json, pathlib, re, sys

TAGS = ['이 책의 추론', '이 책의 제안', '이 책의 계산', '가상', '사실 확인 필요', '동료 검토 전',
        '프리프린트', '벤더', '자기 보고', '초록 기준', '빈칸']
BANNED = ['—', '루브릭', '장부', '원장', '1:1', '재다', '잰다', '내 추론', '내 짐작', '내 판단']
INTENS = ['자연스럽게', '자연스레', '비로소', '반드시', '금세', '결국', '오히려', '정확히', '언제나', '늘 ']


def norm(s):
    return s.replace('“', '"').replace('”', '"').replace('’', "'").replace('‘', "'")


def blocks(s):
    return [b for b in re.split(r'\n\s*\n', s.strip()) if b.strip()]


def prose(b):
    return '\n' not in b.strip() and not re.match(r'(#|\||!\[|- |\* |\d+\. |>|\*|_)', b.strip())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('old'); ap.add_argument('new')
    ap.add_argument('--anchors'); ap.add_argument('--pairs')
    a = ap.parse_args()
    o, n = norm(pathlib.Path(a.old).read_text()), norm(pathlib.Path(a.new).read_text())
    rep = []
    nums = lambda s: collections.Counter(re.findall(r'\d[\d,.]*\d|\d', re.sub(r'\d+(?=장|부)', '', s)))
    no, nn = nums(o), nums(n)
    d = {k: (no[k], nn[k]) for k in set(no) | set(nn) if no[k] != nn[k]}
    if d: rep.append(f'숫자 개수 차이 {d}')
    for t in TAGS:
        if o.count(t) != n.count(t): rep.append(f'근거 표시 "{t}" {o.count(t)}→{n.count(t)}')
    grab = lambda p, s: re.findall(p, s, re.M)
    if grab(r'^#+ .*$', o) != grab(r'^#+ .*$', n): rep.append('제목 차이')
    sep = lambda L: [re.sub(r'\|\s*:?-+:?\s*(?=\|)', '|---', re.sub(r'\|\s+\|', '| |', l)) for l in L]
    if sep(grab(r'^\|.*$', o)) != sep(grab(r'^\|.*$', n)): rep.append('표 줄 차이 (표는 다듬기 대상이 아니다)')
    if grab(r'^!\[.*$', o) != grab(r'^!\[.*$', n): rep.append('그림 줄 차이')
    if re.search(r'^> \*\*(그림|삽화)', n, re.M): rep.append('그림·삽화가 인용 상자로 바뀜')
    cap = lambda s: collections.Counter(re.findall(r"[A-Z][A-Za-z'&.-]+", s))
    lost = [k for k, v in cap(o).items() if cap(n)[k] < v]
    if lost: rep.append(f'영문 고유명 감소 {lost}')
    qn = set(re.findall(r'"[^"\n]{4,}"', n))
    ql = [q for q in re.findall(r'"[^"\n]{4,}"', o) if q not in qn]
    if ql: rep.append(f'따옴표 인용 변경 {len(ql)}: ' + ' | '.join(q[:40] for q in ql[:5]))
    for w in BANNED:
        if n.count(w) > o.count(w): rep.append(f'금지어 증가 "{w}" +{n.count(w) - o.count(w)}')
    inc = {w.strip(): n.count(w) - o.count(w) for w in INTENS if n.count(w) > o.count(w)}
    if inc: rep.append(f'강조 부사 증가 {inc} (주장이 세졌는지 문장마다 확인)')
    if a.anchors:
        paras = n.split('\n\n')
        for it in json.load(open(a.anchors))['items']:
            if it['anchor'] in o and not any(p.lstrip().startswith(it['anchor']) for p in paras):
                rep.append(f'삽화 anchor 사라짐: {it["anchor"][:30]}')
    if a.pairs:
        ob, nb = blocks(o), blocks(n)
        out = []
        if len(ob) == len(nb):
            for i, (x, y) in enumerate(zip(ob, nb)):
                if x != y and prose(x): out.append(f'### 문단 {i}\n[원문]\n{x}\n[수정본]\n{y}\n')
        else:
            rep.append(f'문단 수 {len(ob)}→{len(nb)} (짝 파일은 문단 수가 같을 때만 만든다)')
        pathlib.Path(a.pairs).write_text('\n'.join(out))
    print(f'{pathlib.Path(a.old).name}: {len(o)}→{len(n)}자')
    for r in rep: print('  ' + r)
    sys.exit(1 if [r for r in rep if not r.startswith('강조 부사')] else 0)


if __name__ == '__main__':
    main()
