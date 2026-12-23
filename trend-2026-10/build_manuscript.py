"""초안의 그림 자리를 채워 final을 만들고 통합 원고를 묶는다."""
import re, json, pathlib
R = pathlib.Path(__file__).parent
m = json.load(open(R/'book_manifest.json'))
CAP = {
 '1-1': '여섯으로 나눈 길과 하나가 도구를 부르는 길',
 '2-1': '직함으로 자른 선과 자료로 자른 선',
 '3-1': '넘길 때 사라지는 것과 쪽지가 붙드는 것',
 '4-1': '만드는 쪽의 폭과 받는 쪽의 폭',
 '5-1': '검토 에이전트에게 열린 길과 끊은 길',
 '6-1': '팀마다 따로 이은 선과 한 곳에 모은 선',
 '7-1': '각자의 막힌 길이 부탁으로 이어질 때',
 '8-1': '허락한 연결 하나로 두 요청이 지나가는 모습',
 '9-1': '에이전트 셋과 사람, 공용 연결의 자리'}
ch, ln = [], []
for n in range(1, 10):
    s = (R/f'chapters/0{n}_draft.md').read_text()
    s, k = re.subn(r'<!-- 그림 (\d-\d).*?-->', lambda x: f'![그림 {x[1]}. {CAP[x[1]]}](figures/fig-{x[1]}.svg)', s)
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

이 책은 [book-writer](https://github.com/ksangki/book-writer) 하네스 v{m['harness_version']}로 AI의 도움을 받아 썼다. 본문의 그림 9개는 하네스의 그림 스크립트로 그린 도식이다. 장마다 실린 삽화 9점은 저자의 컴퓨터에서 Draw Things 앱의 이미지 생성 모델로 그린 상상 장면이다. 표지 그림도 같은 방법(FLUX.2 [klein] 4B 모델)으로 그렸다. 삽화와 표지 속 인물은 실재하는 사람이 아니다.

### 시점

2026년 10월에 알려진 일을 중심으로 썼고, 원문은 2026년 12월에 다시 열어 확인했다. 8장의 인증서 문제는 11월에 운영체제 업데이트로 고쳐졌다. 공개 도구의 설명은 12월에 본 내용이라 10월과 다를 수 있다."""
toc = '## 차례\n\n- 서문\n' + '\n'.join('- ' + c.split('\n')[0][2:] for c in ch) + '\n- 맺음말\n- 참고문헌'
f = (R/'chapters/00_front.md').read_text().strip(); b = (R/'chapters/99_back.md').read_text().strip()
(R/'04_manuscript.md').write_text('\n\n---\n\n'.join([f"# {m['title']}\n\n**{m['subtitle']}**\n\n{m['author']}", colophon, f, toc, *ch, b]) + '\n')
plan = {1:4300,2:4300,3:4800,4:4200,5:4300,6:4200,7:4500,8:4700,9:3800}
t = sum(p for _, p in ln)
(R/'length_report.md').write_text('# 분량 (제목, 표, 그림 제외 산문, 공백 포함)\n\n| 장 | 계획 | 실제 | 비율 |\n|---|---|---|---|\n' + ''.join(f'| {n} | {plan[n]:,} | {p:,} | {p/plan[n]:.0%} |\n' for n, p in ln) + f'| 합계 | 39,100 | {t:,} | {t/39100:.0%} |\n')
print(ln, t)
import subprocess, sys
subprocess.run([sys.executable, str(R.parent/'.claude/skills/book-illustrations/scripts/illustrations.py'), 'insert', str(R)], check=True)
