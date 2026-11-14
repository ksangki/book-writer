#!/usr/bin/env python3
"""저자 용어 목록(docs/author-terms.tsv) 검사: 원고·덱·발표 원고·영상 화면 글자·그림에 쓰지 않을 말이 남았는지 본다.
사용법: python3 term_check.py <slug 폴더>   (남으면 종료 코드 1)
판권의 판 이력 줄("판 이력")과 매니페스트의 edition_history는 옛 이름을 인용하므로 검사하지 않는다."""
import re, sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent
TERMS = HERE.parents[3] / 'docs/author-terms.tsv'
book = pathlib.Path(sys.argv[1]).resolve()
rules = []
for line in TERMS.read_text().splitlines():
    if line.strip() and not line.startswith('#'):
        bad, good, why = (line.split('\t') + ['', ''])[:3]
        rules.append((re.compile(bad), good, why))
files = [book / '04_manuscript.md', book / 'deck/slides.py', book / 'talk/script.json', book / 'video/reel/scenes.js',
         book / 'video/script.json', book / 'site/BOOK.md', book / 'site/README.md', *sorted((book / 'figures').glob('fig-*.svg'))]
hits = 0
for f in files:
    if not f.exists():
        continue
    for n, line in enumerate(f.read_text().splitlines(), 1):
        if '판 이력' in line or (f.suffix in ('.js', '.py') and line.lstrip().startswith(('/*', '*', '//', '#'))):
            continue   # 판 이력은 옛 이름 인용, 코드 주석은 화면에 나오지 않음
        for rx, good, why in rules:
            for m in rx.finditer(line):
                hits += 1
                print(f"{f.relative_to(book)}:{n}: '{m.group(0)}' → {good}  ({why})  …{line[max(0, m.start()-20):m.end()+20]}…")
print(f"용어 점검: {hits}건" + ("" if hits else " (통과)"))
sys.exit(1 if hits else 0)
