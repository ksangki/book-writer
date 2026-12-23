"""초안의 그림 자리를 채워 final을 만들고 통합 원고를 묶는다."""
import re, json, pathlib
R = pathlib.Path(__file__).parent
m = json.load(open(R/'book_manifest.json'))
CAP = {
 '1-1': '2026년 4월에 겹친 네 가지 일: 바뀜, 뚫림, 막힘, 떠남',
 '2-1': '세 변경이 살아 있던 기간: 겹쳐 보인 저하의 원인',
 '3-1': '모델 이름 아래에 쌓인 다섯 층: 내 손에 가까운 층과 먼 층',
 '4-1': '하루라는 눈금 위의 노출 시간: 두 사건과 하루의 기다림',
 '5-1': '연결을 타고 이어진 길: 바깥 도구에서 환경 변수까지',
 '6-1': '수정이 이용자에게 닿기까지 지나는 길: 끊긴 두 자리',
 '7-1': '똑같이 병합 완료로 보인 두 결과: 평소와 4월 23일',
 '8-1': '반나절 이사 연습의 한 바퀴: 막힌 곳을 적는 자리'}
ch, ln = [], []
for n in range(1, 9):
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

이 책은 [book-writer](https://github.com/ksangki/book-writer) 하네스 v{m['harness_version']}로 AI의 도움을 받아 썼다. 본문의 그림 8개는 하네스의 그림 스크립트로 그린 도식이다. 장마다 실린 삽화 8점은 저자의 컴퓨터에서 Draw Things 앱의 이미지 생성 모델로 그린 상상 장면이다. 표지 그림도 같은 방법(FLUX.2 [klein] 4B 모델)으로 그렸다.

이 책은 2026년 4월에 알려진 일을 다룬다. 그 뒤에 달라진 것을 확인한 경우에는 해당 자리에 적었다."""
toc = '## 차례\n\n- 서문\n' + '\n'.join('- ' + c.split('\n')[0][2:] for c in ch) + '\n- 맺음말\n- 참고문헌'
f = (R/'chapters/00_front.md').read_text().strip(); b = (R/'chapters/99_back.md').read_text().strip()
(R/'04_manuscript.md').write_text('\n\n---\n\n'.join([f"# {m['title']}\n\n**{m['subtitle']}**\n\n{m['author']}", colophon, f, toc, *ch, b]) + '\n')
plan = {1:3800,2:4000,3:4000,4:4200,5:4000,6:4200,7:4200,8:4200}
t = sum(p for _, p in ln)
(R/'length_report.md').write_text('# 분량 (제목, 표, 그림 제외 산문, 공백 포함)\n\n| 장 | 계획 | 실제 | 비율 |\n|---|---|---|---|\n' + ''.join(f'| {n} | {plan[n]:,} | {p:,} | {p/plan[n]:.0%} |\n' for n, p in ln) + f'| 합계 | 32,600 | {t:,} | {t/32600:.0%} |\n')
print(ln, t)
import subprocess, sys
subprocess.run([sys.executable, str(R.parent/'.claude/skills/book-illustrations/scripts/illustrations.py'), 'insert', str(R)], check=True)
