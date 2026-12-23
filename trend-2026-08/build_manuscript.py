"""장별 최종 원고(0N_final.md)를 통합 원고로 묶는다."""
import re, json, pathlib
R = pathlib.Path(__file__).parent
m = json.load(open(R/'book_manifest.json'))
ch, ln = [], []
for n in range(1, 10):
    s = (R/f'chapters/0{n}_final.md').read_text()
    assert len(re.findall(r'^!\[그림 \d-\d\. ', s, re.M)) == 1, n
    ch.append(s.strip())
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

이 책은 [book-writer](https://github.com/ksangki/book-writer) 하네스 v{m['harness_version']}로 AI의 도움을 받아 썼다. 본문의 그림 9개는 하네스의 그림 스크립트로 그린 도식이다. 장마다 실린 삽화 9점은 Draw Things 앱의 이미지 생성 모델로 그린 상상 장면이다. 표지 그림도 같은 방법(FLUX.2 [klein] 4B 모델)으로 그렸다. 모두 생성 이미지이며 실제 장소나 인물이 아니다.

### 시점

이 책은 2026년 8월에 알려진 일을 중심으로 썼고, 원문은 2026년 12월에 다시 확인했다. 그사이 바뀐 것을 확인한 만큼 적는다. 코딩 에이전트의 자동 승인 모드는 기본값으로 쓰이는 범위가 더 넓어졌다. 가벼운 모델은 9월에 더 싼 후속 모델이 나왔다. 모델 회사의 지출 한도는 12월 문서에서 API 키 단위로도 걸 수 있다. 8월에 처음 알게 된 글 가운데 지금 페이지에는 9월이나 10월 날짜가 적힌 것이 있어, 참고문헌에는 현재 표시일을 적었다. 7장의 학습 시험은 11월에 논문의 숫자가 고쳐져 고친 값을 썼다."""
toc = '## 차례\n\n- 서문\n' + '\n'.join('- ' + c.split('\n')[0][2:] for c in ch) + '\n- 맺음말\n- 참고문헌'
f = (R/'chapters/00_front.md').read_text().strip(); b = (R/'chapters/99_back.md').read_text().strip()
(R/'04_manuscript.md').write_text('\n\n---\n\n'.join([f"# {m['title']}\n\n**{m['subtitle']}**\n\n{m['author']}", colophon, f, toc, *ch, b]) + '\n')
plan = {1:4300,2:4300,3:4600,4:4300,5:4300,6:4600,7:4600,8:4300,9:4000}
t = sum(p for _, p in ln)
(R/'length_report.md').write_text('# 분량 (제목, 표, 그림 제외 산문, 공백 포함)\n\n| 장 | 계획 | 실제 | 비율 |\n|---|---|---|---|\n' + ''.join(f'| {n} | {plan[n]:,} | {p:,} | {p/plan[n]:.0%} |\n' for n, p in ln) + f'| 합계 | 39,300 | {t:,} | {t/39300:.0%} |\n')
print(ln, t)
import subprocess, sys
subprocess.run([sys.executable, str(R.parent/'.claude/skills/book-illustrations/scripts/illustrations.py'), 'insert', str(R)], check=True)
