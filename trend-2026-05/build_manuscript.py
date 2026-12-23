"""초안의 그림 자리를 채워 final을 만들고 통합 원고를 묶는다."""
import re, json, pathlib
R = pathlib.Path(__file__).parent
m = json.load(open(R/'book_manifest.json'))
CAP = {
 '1-1': '새 코드 산출의 변화: 첫 달에는 겹치고 여섯 달이면 갈라진다',
 '2-1': '갈래별로 들어온 문제와 사라진 문제: 보안 문제는 나간 수가 적다',
 '3-1': '같은 질문을 옛 코드와 새 코드에 던지는 순환',
 '4-1': '네 개의 창: 창마다 보이는 것이 다르다',
 '5-1': '조각씩 가는 길과 한꺼번에 가는 길: 어느 쪽이든 떠안는 구간은 남는다',
 '6-1': '한 칸씩 올라가는 품질의 바닥: 고치고, 되돌려 보고, 잠근다',
 '7-1': '답이 없는 고리와 답이 돌아오는 고리',
 '8-1': '정보가 놓일 네 자리: 아래에 둘 수 있으면 위로 올리지 않는다',
 '9-1': '요청에서 결정까지: 이름이 없으면 다른 길을 찾는다'}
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

### 출처

이 책은 [book-writer](https://github.com/ksangki/book-writer) 하네스 v{m['harness_version']}로 AI의 도움을 받아 썼다. 본문의 그림 9개는 하네스의 그림 스크립트로 그린 도식이다. 장마다 실린 삽화 9점은 저자의 컴퓨터에서 Draw Things 앱의 이미지 생성 모델(FLUX.2 [klein] 4B)로 그린 상상 장면이며, 실제 사람이나 장소를 그린 것이 아니다. 표지 그림도 같은 방법으로 그렸다.

### 시점

이 책은 2026년 5월에 알려진 일을 중심으로 썼고 자료는 2026년 12월에 다시 확인했다. 5월 뒤에 나온 기록(3장부터 5장까지의 Bun 제작자와 비평가의 7월 글, 8장 논문의 9월 개정판)은 해당 자리에서 뒤에 나왔다고 밝혔다. Bun의 새 구현은 5월에는 미리보기 판에만 들어갔고, 6월 17일 판부터 Claude Code가 먼저 썼으며, 정식 판은 8월에 나왔다."""
toc = '## 차례\n\n- 서문\n' + '\n'.join('- ' + c.split('\n')[0][2:] for c in ch) + '\n- 맺음말\n- 참고문헌'
f = (R/'chapters/00_front.md').read_text().strip(); b = (R/'chapters/99_back.md').read_text().strip()
(R/'04_manuscript.md').write_text('\n\n---\n\n'.join([f"# {m['title']}\n\n**{m['subtitle']}**\n\n{m['author']}", colophon, f, toc, *ch, b]) + '\n')
plan = {1:4200,2:4200,3:4300,4:4300,5:4300,6:4200,7:4300,8:4200,9:4000}
t = sum(p for _, p in ln)
(R/'length_report.md').write_text('# 분량 (제목, 표, 그림 제외 산문, 공백 포함)\n\n| 장 | 계획 | 실제 | 비율 |\n|---|---|---|---|\n' + ''.join(f'| {n} | {plan[n]:,} | {p:,} | {p/plan[n]:.0%} |\n' for n, p in ln) + f'| 합계 | 38,000 | {t:,} | {t/38000:.0%} |\n')
print(ln, t)
import subprocess, sys
subprocess.run([sys.executable, str(R.parent/'.claude/skills/book-illustrations/scripts/illustrations.py'), 'insert', str(R)], check=True)
