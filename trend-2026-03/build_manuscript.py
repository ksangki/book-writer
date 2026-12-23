"""초안의 그림 자리를 채워 final을 만들고 통합 원고를 묶는다."""
import re, json, pathlib
R = pathlib.Path(__file__).parent
m = json.load(open(R/'book_manifest.json'))
CAP = {
 '1-1': '한 문장에서 갈리는 세 길: 물음 두 개로 고르는 스크립트, 모델 한 번, 에이전트',
 '2-1': '아침 7시를 지나는 두 시간선: 잠드는 노트북과 켜져 있는 서버',
 '3-1': '도어맨의 두 상자: 세 가지 요청만 지나는 좁은 통로',
 '4-1': '안쪽에 적은 멈춤과 바깥에 건 멈춤',
 '5-1': '늘어나는 판단과 늘지 않는 확인: 여러 단계가 한 사람에게 모이는 모양'}
ch, ln = [], []
for n in range(1, 6):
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

이 책은 [book-writer](https://github.com/ksangki/book-writer) 하네스 v{m['harness_version']}로 AI의 도움을 받아 썼다. 본문의 그림 5개는 하네스의 그림 스크립트로 그린 도식이다. 장마다 실린 삽화 5점은 저자의 컴퓨터에서 Draw Things 앱의 이미지 생성 모델로 그린 상상 장면이다. 표지 그림도 같은 방법(FLUX.2 [klein] 4B 모델)으로 그렸다.

### 시점

본문은 2026년 3월까지 알려진 일을 바탕으로 썼다. 그 뒤에 바뀐 것 가운데 확인한 것은 다음과 같다. 디지털 도어맨은 2026년 6월에 내려갔다(5장). 예약 실행 서비스와 모델 지출 한도의 설명은 2026년 12월에 확인한 문서를 따랐다(2장, 4장). 회의 기록 도구와 화면 부품 도구의 설명도 2026년 12월에 본 저장소를 따랐다(2장, 3장)."""
toc = '## 차례\n\n- 서문\n' + '\n'.join('- ' + c.split('\n')[0][2:] for c in ch) + '\n- 맺음말\n- 참고문헌'
f = (R/'chapters/00_front.md').read_text().strip(); b = (R/'chapters/99_back.md').read_text().strip()
(R/'04_manuscript.md').write_text('\n\n---\n\n'.join([f"# {m['title']}\n\n**{m['subtitle']}**\n\n{m['author']}", colophon, f, toc, *ch, b]) + '\n')
plan = {1:3500,2:3500,3:3600,4:3600,5:3500}
t = sum(p for _, p in ln)
(R/'length_report.md').write_text('# 분량 (제목, 표, 그림 제외 산문, 공백 포함)\n\n| 장 | 계획 | 실제 | 비율 |\n|---|---|---|---|\n' + ''.join(f'| {n} | {plan[n]:,} | {p:,} | {p/plan[n]:.0%} |\n' for n, p in ln) + f'| 합계 | 17,700 | {t:,} | {t/17700:.0%} |\n')
print(ln, t)
import subprocess, sys
subprocess.run([sys.executable, str(R.parent/'.claude/skills/book-illustrations/scripts/illustrations.py'), 'insert', str(R)], check=True)
