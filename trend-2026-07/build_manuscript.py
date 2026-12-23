"""초안의 그림 자리를 채워 final을 만들고 통합 원고를 묶는다."""
import re, json, pathlib
R = pathlib.Path(__file__).parent
m = json.load(open(R/'book_manifest.json'))
CAP = {
 '1-1': '검사만 하는 고리에서는 판정이, 참여하는 고리에서는 다음 생각이 쌓인다',
 '2-1': '저마다 옳은 세 변경과 두 가지로 갈라진 48시간',
 '3-1': '검토 줄의 세 갈래: 애매하거나 놀라우면 위로만 올라간다',
 '4-1': '코드 대신 어긋남을 읽는 고리: 옛 프로그램이 정답 기준이 된다',
 '5-1': '뒤로 갈수록 바로잡는 값이 커지는 순서',
 '6-1': '틀린 전제에서 실제 피해까지: 길을 끊을 수 있는 세 자리',
 '7-1': '신호가 멈춤이 되기까지의 다섯 칸과 두 회사가 끊긴 자리',
 '8-1': '열려 있다는 말 안의 다섯 층과 답을 찾을 곳',
 '9-1': '일이 지나는 길에 놓인 다섯 문: 일의 종류에 따라 기다리는 곳'}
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

이 책은 [book-writer](https://github.com/ksangki/book-writer) 하네스 v{m['harness_version']}로 AI의 도움을 받아 썼다. 본문의 그림 9개는 하네스의 그림 스크립트로 그린 도식이다. 장마다 실린 삽화 9점은 저자의 컴퓨터에서 Draw Things 앱의 이미지 생성 모델로 그린 상상 장면이다. 표지 그림도 같은 방법(FLUX.2 [klein] 4B 모델)으로 그렸다. 삽화와 표지 속 인물은 실재하는 사람이 아니다.

### 다루는 시점

이 책은 2026년 7월에 공개된 글과 사건을 중심으로 썼다. 자료는 2026년 12월에 다시 열어 확인했다. 8월에 나온 오픈AI와 METR의 보고서, 8월 2일의 글 한 편, 6월 말의 글 한 편, 그리고 2월의 글 두 편은 7월의 일을 이해하는 데 필요해 함께 썼다. 5장에서 인용한 파로스의 보고서는 그 뒤 새 분기 보고서가 나왔다. 모델과 제품, 이용 조건은 계속 바뀌므로 쓰기 전에 원문을 다시 보기 바란다."""
toc = '## 차례\n\n- 서문\n' + '\n'.join('- ' + c.split('\n')[0][2:] for c in ch) + '\n- 맺음말\n- 참고문헌'
f = (R/'chapters/00_front.md').read_text().strip(); b = (R/'chapters/99_back.md').read_text().strip()
(R/'04_manuscript.md').write_text('\n\n---\n\n'.join([f"# {m['title']}\n\n**{m['subtitle']}**\n\n{m['author']}", colophon, f, toc, *ch, b]) + '\n')
plan = {n:3400 for n in range(1,10)}
t = sum(p for _, p in ln)
(R/'length_report.md').write_text('# 분량 (제목, 표, 그림 제외 산문, 공백 포함)\n\n| 장 | 계획 | 실제 | 비율 |\n|---|---|---|---|\n' + ''.join(f'| {n} | {plan[n]:,} | {p:,} | {p/plan[n]:.0%} |\n' for n, p in ln) + f'| 합계 | 30,600 | {t:,} | {t/30600:.0%} |\n')
print(ln, t)
import subprocess, sys
subprocess.run([sys.executable, str(R.parent/'.claude/skills/book-illustrations/scripts/illustrations.py'), 'insert', str(R)], check=True)
