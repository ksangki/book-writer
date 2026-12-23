"""초안의 그림 자리를 채워 final을 만들고 통합 원고를 묶는다."""
import re, json, pathlib
R = pathlib.Path(__file__).parent
m = json.load(open(R/'book_manifest.json'))
CAP = {
 '1-1': '답을 만든 시간과 확인에 걸리는 시간: 수학 난제와 한 개발자의 작은 일',
 '2-1': '말한 확률과 실제로 맞은 비율: 외부 실험의 세 가지 문제',
 '3-1': '같은 도구에 1,000건씩 넣었을 때: 문제 비율 3%와 40%',
 '4-1': '결론이 나가기 전에 지나는 두 개의 문: 재료와 직접 증거',
 '5-1': '확인의 네 계단: 이어짐, 들어맞음, 이해, 수용',
 '6-1': '물음에서 답으로 가는 두 길: 답만 남는 길과 과정이 남는 길',
 '7-1': '정하고 가는 두 길과 정하지 않은 샛길: 끝에 받침이 있는가',
 '8-1': '채점 기준이 오는 두 길: 답을 보고 만들 때와 따로 만들 때',
 '9-1': '맡긴 뒤에 도는 두 고리: 줄어드는 고리와 지키는 고리'}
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

이 책은 [book-writer](https://github.com/ksangki/book-writer) 하네스 v{m['harness_version']}로 AI의 도움을 받아 썼다. 본문의 그림 9개는 하네스의 그림 스크립트로 그린 도식이다. 장마다 실린 삽화 9점은 저자의 컴퓨터에서 Draw Things 앱의 이미지 생성 모델로 그린 상상 장면이다. 표지 그림도 같은 방법(FLUX.2 [klein] 4B 모델)으로 그렸다."""
toc = '## 차례\n\n- 서문\n' + '\n'.join('- ' + c.split('\n')[0][2:] for c in ch) + '\n- 맺음말\n- 참고문헌'
f = (R/'chapters/00_front.md').read_text().strip(); b = (R/'chapters/99_back.md').read_text().strip()
(R/'04_manuscript.md').write_text('\n\n---\n\n'.join([f"# {m['title']}\n\n**{m['subtitle']}**\n\n{m['author']}", colophon, f, toc, *ch, b]) + '\n')
plan = {n: 4000 for n in range(1, 10)}
t = sum(p for _, p in ln)
(R/'length_report.md').write_text('# 분량 (제목, 표, 그림 제외 산문, 공백 포함)\n\n| 장 | 계획 | 실제 | 비율 |\n|---|---|---|---|\n' + ''.join(f'| {n} | {plan[n]:,} | {p:,} | {p/plan[n]:.0%} |\n' for n, p in ln) + f'| 합계 | 36,000 | {t:,} | {t/36000:.0%} |\n')
print(ln, t)
import subprocess, sys
subprocess.run([sys.executable, str(R.parent/'.claude/skills/book-illustrations/scripts/illustrations.py'), 'insert', str(R)], check=True)
