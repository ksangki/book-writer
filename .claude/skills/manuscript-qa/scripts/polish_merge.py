#!/usr/bin/env python3
"""외부에서 다듬은 원고를 원래 원고 구조에 맞춰 넣는다 (manuscript-qa §2.6).

사용법: python3 polish_merge.py <원본.md> <다듬은.md> <결과.md> [--report 보고.json]

- 두 파일을 빈 줄 단위 블록으로 나눠 맞춘다. 제목은 글자 그대로, 그림 줄은 캡션으로, 나머지는 블록 종류로 줄을 세운다.
- 산문 문단은 다듬은 쪽을 받는다. 원문의 **굵은 글씨**가 풀렸으면 되살리고, 둥근 작은따옴표는 곧은 것으로 바꾼다.
- 제목·표·그림·::: 블록·HTML은 언제나 원본을 둔다. 목록과 인용 상자는 줄 수가 같을 때만 다듬은 쪽을 받는다
  (EPUB에서 뽑은 원고는 여러 줄이 한 줄로 합쳐져 오기 때문이다).
- 맞춰지지 않은 구간(블록이 더해지거나 빠진 곳)은 원본을 둔다.
- 다듬은 쪽이 원본 앞부분(판권 등)을 빠뜨리고 시작하면, 첫 블록이 원본에서 처음 나오는 곳 앞은 원본을 그대로 둔다.
보고(JSON)에는 바뀐 문단(changed: 숫자·영문·「」·괄호 토큰이 사라지거나 생긴 것 lost/added), 원문과 많이 다른 문단(LOWSIM),
원본을 지킨 구조 블록(keep-struct), 표가 달라진 곳(tbl-diff), 맞춰지지 않은 구간(unaligned-*)이 들어간다.
뜻이 바뀌었는지는 이 도구가 판정하지 않는다. 다음 단계의 polish_check.py와 fact-checker 대조가 본다.
"""
import sys, re, difflib, pathlib, json


def blocks(t):
    return [b for b in re.split(r'\n\s*\n', t.strip('\n')) if b.strip()]


def kind(b):
    s = b.lstrip()
    if s.startswith('#'): return 'h'
    if s.startswith('!['): return 'fig'
    if s.startswith('|'): return 'tbl'
    if s.startswith('>'): return 'q'
    if re.match(r'(\d+\.|[-*+]) ', s): return 'list'
    if s.startswith(':::') or s.startswith('<') or s.startswith('```'): return 'raw'
    return 'p'


def junk(b):   # EPUB 추출본에만 생기는 줄: pandoc media 경로 그림, 떨어져 나온 그림 캡션·삽화 캡션
    t = b.strip()
    if t.startswith('![') and re.search(r'media/(media/)?file\d+\.(jpe?g|png|svg)', t): return True
    if re.match(r'그림 \d+(-\d+)?\. ', t) and '\n' not in t and len(t) < 200: return True
    if t.startswith('삽화. ') and '\n' not in t: return True
    return False


def key(b):
    k = kind(b)
    if k == 'fig': return 'fig:' + re.sub(r'\]\(.*', '', b, flags=re.S)
    if k == 'h': return 'h:' + re.sub(r'\s+', ' ', b.strip())
    return k


def norm_q(s):
    return s.replace('‘', "'").replace('’', "'").replace('“', '"').replace('”', '"')


def restore(o, n):
    n = norm_q(n) if ('“' not in o and '‘' not in o) else n
    if '...' in o and '…' not in o: n = n.replace('…', '...')
    for seg in re.findall(r'\*\*(.+?)\*\*', o):
        if '**' + seg + '**' not in n and seg in n:
            n = n.replace(seg, '**' + seg + '**', 1)
    return n


def toks(s):
    return set(re.findall(r'\d[\d,.]*%?|[A-Za-z][A-Za-z\-\.]+|「[^」]*」|\([^)]*\)|"[^"]*"|가상|추론|제안|설정|측정값|약 ?\d', s))


def main():
    a = sys.argv[1:]
    rep_path = None
    if '--report' in a:
        i = a.index('--report'); rep_path = a[i + 1]; del a[i:i + 2]
    if len(a) != 3:
        print(__doc__); sys.exit(2)
    old = pathlib.Path(a[0]).read_text(encoding='utf-8')
    new = pathlib.Path(a[1]).read_text(encoding='utf-8')
    nb_all = blocks(new)
    dropped = [b for b in nb_all if junk(b)]
    nb = [b for b in nb_all if not junk(b)]
    ob_all = blocks(old)
    idx = next((i for i, b in enumerate(ob_all) if nb and b.strip() == nb[0].strip()), 0)
    prefix, ob = ob_all[:idx], ob_all[idx:]
    sm = difflib.SequenceMatcher(None, [key(b) for b in ob], [key(b) for b in nb], autojunk=False)
    merged, rep = [], []
    for op, a1, a2, b1, b2 in sm.get_opcodes():
        if op != 'equal':
            merged.extend(ob[a1:a2])
            rep.append({'type': 'unaligned-' + op, 'old': ob[a1:a2], 'new': nb[b1:b2]})
            continue
        for o, n in zip(ob[a1:a2], nb[b1:b2]):
            k = kind(o)
            if k in ('p', 'list', 'q'):
                if k != 'p' and o.count('\n') != n.count('\n'):
                    merged.append(o); rep.append({'type': 'keep-struct', 'kind': k, 'old': o, 'new': n}); continue
                n2 = restore(o, n)
                merged.append(n2)
                if n2 != o:
                    r = difflib.SequenceMatcher(None, o, n2, autojunk=False).ratio()
                    if r < 0.6: rep.append({'type': 'LOWSIM', 'ratio': round(r, 2), 'old': o, 'new': n2})
                    rep.append({'type': 'changed', 'kind': k, 'old': o, 'new': n2,
                                'lost': sorted(toks(o) - toks(n2)), 'added': sorted(toks(n2) - toks(o))})
            else:
                merged.append(o)
                if k == 'tbl' and norm_q(o) != norm_q(n): rep.append({'type': 'tbl-diff', 'old': o, 'new': n})
    pathlib.Path(a[2]).write_text('\n\n'.join(prefix + merged) + '\n', encoding='utf-8')
    if rep_path:
        pathlib.Path(rep_path).write_text(json.dumps(rep, ensure_ascii=False, indent=1), encoding='utf-8')
    ch = [r for r in rep if r['type'] == 'changed']
    other = {}
    for r in rep:
        if r['type'] != 'changed': other[r['type']] = other.get(r['type'], 0) + 1
    print(f"{pathlib.Path(a[0]).name}: 바뀐 문단 {len(ch)} (토큰 변화 {sum(1 for r in ch if r['lost'] or r['added'])}), "
          f"원본 유지 앞부분 {len(prefix)}블록, 버린 추출 잔여 {len(dropped)}, 기타 {other}")


if __name__ == '__main__':
    main()
