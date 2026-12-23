"""초안의 그림 자리를 채워 final을 만들고 통합 원고를 묶는다."""
import re, json, pathlib
R = pathlib.Path(__file__).parent
m = json.load(open(R/'book_manifest.json'))
CAP = {
 '1-1': '6월의 모델 하나가 지나온 날짜: 출시에서 복귀까지',
 '2-1': '모델을 둘러싼 여섯 자리: 가운데는 자주 바뀌고 둘레는 남는다',
 '3-1': '새 지시 한 줄이 거치는 갈림길: 지시문에 닿기 전의 세 물음',
 '4-1': '자주 도는 안쪽 검사와 드물게 도는 바깥 확인',
 '5-1': '두 겹의 되풀이와 세 출구: 완료, 중단, 사람에게 넘김',
 '6-1': '네 물음으로 나누는 리뷰의 깊이',
 '7-1': '모델이 있는 곳만 바꾸는 구조: 그대로 두는 것과 갈아 끼우는 것',
 '8-1': '점수 하나가 만들어지는 길: 자리마다 물어볼 것',
 '9-1': '모델이 빠져도 서 있어야 할 겹: 자리와 장 번호'}
ch, ln = [], []
for n in range(1, 10):
    s = (R/f'chapters/0{n}_draft.md').read_text()
    s, k = re.subn(r'<!-- 그림 (\d-\d):.*?-->', lambda x: f'![그림 {x[1]}. {CAP[x[1]]}](figures/fig-{x[1]}.svg)', s)
    assert k == 1, n
    (R/f'chapters/0{n}_final.md').write_text(s); ch.append(s.strip())
    p = len(''.join(l for l in s.split('\n') if not l.startswith(('|', '![', '**표', '#'))))
    ln.append((n, p))
colophon = f"""## 판권

**{m['title']}: {m['subtitle']}**\\
**판본:** v{m['version']} (초안, 저자 검토 전)\\
**작성일:** {m['pub_date']}\\
**저자:** {m['author']}\\
**식별자:** {m['identifier']}

### 라이선스

이 책은 **CC BY-NC-SA 4.0** 라이선스로 배포한다. 전문은 [Creative Commons 저작자표시-비영리-동일조건변경허락 4.0 국제](https://creativecommons.org/licenses/by-nc-sa/4.0/)에서 볼 수 있다.

### 시점

이 책은 2026년 6월에 알려진 일을 그 시점의 눈으로 다룬다. 사례를 고른 창은 5월 중순부터 7월 초까지 공개된 글이고, 그 글이 인용한 자료 가운데에는 3월에 나온 것도 있다. 모델과 도구의 성능, 이름, 접근 정책은 그 뒤에 바뀌었을 수 있고, 6월 이후의 변화는 따로 추적해 싣지 않았다. 판권의 작성일은 글을 쓴 날이다.

### 출처

이 책은 [book-writer](https://github.com/ksangki/book-writer) 하네스 v{m['harness_version']}로 AI의 도움을 받아 썼다. 본문의 그림 9개는 하네스의 그림 스크립트로 그린 도식이다. 장마다 실린 삽화 9점은 저자의 컴퓨터에서 Draw Things 앱의 이미지 생성 모델로 그린 상상 장면이다. 표지 그림도 같은 방법(FLUX.2 [klein] 4B 모델)으로 그렸다."""
toc = '## 차례\n\n- 서문\n' + '\n'.join('- ' + c.split('\n')[0][2:] for c in ch) + '\n- 맺음말\n- 참고문헌'
f = (R/'chapters/00_front.md').read_text().strip(); b = (R/'chapters/99_back.md').read_text().strip()
(R/'04_manuscript.md').write_text('\n\n---\n\n'.join([f"# {m['title']}\n\n**{m['subtitle']}**\n\n{m['author']}", colophon, f, toc, *ch, b]) + '\n')
plan = {n: 3600 for n in range(1, 10)}
t = sum(p for _, p in ln)
(R/'length_report.md').write_text('# 분량 (제목, 표, 그림 제외 산문, 공백 포함)\n\n| 장 | 계획 | 실제 | 비율 |\n|---|---|---|---|\n' + ''.join(f'| {n} | {plan[n]:,} | {p:,} | {p/plan[n]:.0%} |\n' for n, p in ln) + f'| 합계 | 32,400 | {t:,} | {t/32400:.0%} |\n')
print(ln, t)
import subprocess, sys
subprocess.run([sys.executable, str(R.parent/'.claude/skills/book-illustrations/scripts/illustrations.py'), 'insert', str(R)], check=True)
