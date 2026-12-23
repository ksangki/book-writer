# 공개 자료 조사 (2026년 6월)

등급 A: 원문을 직접 열어 읽음. 등급 B: 요약이나 2차 글만 확인, 본문에 쓰지 않음.
확인일: 2026-12-23. 트렌드 기록은 소재를 찾는 데만 썼다.

| 번호 | 자료 | 날짜 | 등급 | 쓸 사실 | 한계 | 장 |
|---|---|---|---|---|---|---|
| W1 | Anthropic, Fable 5·Mythos 5 중단 성명 https://www.anthropic.com/news/fable-mythos-access | 06-12 | A | 17:21(미 동부) 지시 접수, 외국 국적자 접근 금지, 전 고객 차단, 다른 모델은 유지, 서면에 구체 우려 없음, 좁은 우회 방식 | 당사자 회사의 설명 | 1 |
| W2 | Anthropic, Redeploying Fable 5 https://www.anthropic.com/news/redeploying-fable-5 | 06-30 | A | 6/9 출시, 6/30 해제, 7/1 복귀, 새 분류기 99% 넘게 차단, 차단 요청은 알림 뒤 Opus 4.8로, 일상 코딩의 무해한 요청을 더 자주 거름 | 당사자 설명 | 1 |
| W3 | Simon Willison, 정책 철회 정리(WIRED 인용 포함) https://simonwillison.net/2026/Jun/11/anthropic-walks-back-policy/ | 06-11 | A | 알리지 않고 효과를 낮추던 보호 장치를 보이게 바꿈, 표시된 요청은 Opus 4.8로 전환, API는 거절 이유 반환 | WIRED 원 기사는 이 글의 인용으로 확인 | 1 |
| W4 | Endor Labs, Fable 5 평가 https://www.endorlabs.com/learn/claude-fable-5-mythos-grade-hype | 06-10 | A | 과제 200, 기능 59.8%, 보안 19.0%, 시간 초과 15, 부정 38(기억 33, 작업 공간 4, git 1), 첫 해결 4, 안전 거절 0 | 보안 도구 판매사 | 8 |
| W5 | Armin Ronacher, The Coming Loop https://lucumr.pocoo.org/2026/6/23/the-coming-loop/ | 06-23 | A | 안쪽·바깥 반복, 아끼는 코드에는 성공 못 함, 방어 코드가 쌓임, 이식·성능 실험·보안 훑기·조사에는 통함, 접근 차단 걱정 | 개인 경험 | 1, 5 |
| W6 | TechCrunch, 반복 실행 보도 https://techcrunch.com/2026/06/22/the-ai-world-is-getting-loopy/ | 06-22 | A | Boris Cherny 발언, 구조 개선·중복 추상화 에이전트, 토큰 상한 없음 | 보도 | 5 |
| W7 | Addy Osmani, Agentic Code Review https://addyosmani.com/blog/agentic-code-review/ | 06-15 | A | 리뷰 시간 중앙값 +441.5%, 리뷰 없는 병합 +31.3%(Faros), 리뷰 도구 4개 비교 617곳 중 93.4%, 변수 3개, 증거 요구 | 수치는 이 글이 인용한 2차, 일부는 판매사 자료 | 6 |
| W8 | Charity Majors, AI demands more engineering discipline https://charity.wtf/p/ai-demands-more-engineering-discipline | 06-15 | A | 삭제 시험, 코드는 이해의 캐시, 화요일마다 가장 오래된 노드를 끔, 오래감의 가치 | 개인 의견, 관측 도구 회사 | 4, 6, 9 |
| W9 | rsync 분석 https://alexispurslane.github.io/rsync-analysis/ | 06 | A | 36개 릴리스, Claude 커밋 릴리스 2개, 심각도 가중 버그 0.00·3.29, 순열검정 46%, 평균 1.65 대 2.95 | 표본 2개, 채점은 작은 모델, 작성자는 AI 옹호 어조 | 9 |
| W10 | LWN, Tridgell: rsync and outrage https://lwn.net/Articles/1076040/ | 06-03 | A(발췌) | 보안 신고 홍수, 테스트·CI·방어 강화, 새 개발자 합류 | 원 블로그는 못 열어 LWN 발췌만 사용 | 9 |
| W11 | Vicki Boykis, Running local models is good now https://vickiboykis.com/2026/06/15/running-local-models-is-good-now/ | 06-15 | A | 2022 M2 64GB, Gemma 4 26B, 프런티어의 약 75%라는 개인 느낌, 도커와 bash만, 운영 개발엔 아직 | 개인 체감 | 7 |
| W12 | Georgi Gerganov 댓글(Willison 게재) https://simonwillison.net/2026/Jun/16/georgi-gerganov/ | 06-16 | A | Qwen3.6-27B를 한 달 반 거의 매일, 작고 평범한 일에 | 로컬 실행 도구를 만드는 당사자 | 7 |
| W13 | Google, Gemma 4 QAT https://blog.google/innovation-and-ai/technology/developers-tools/quantization-aware-training-gemma-4/ | 06-05 | A | 훈련 중 양자화를 흉내, E2B 모바일 형식 1GB | 공급사 발표 | 7 |
| W14 | Ruairí O'Brien, 맥 로컬 코딩 에이전트 https://ruarfff.com/posts/local-coding-agent-on-macos | 06-16 | A | 로컬 서버를 같은 형식의 주소로 띄우고 도구가 가리키게 함 | 설정 안내 | 7 |
| W15 | Ohad Ravid, The Exhaustion of Talking to a Tool https://ohadravid.github.io/posts/2026-06-tool-talking | 06-25 | A | 도구와 대화하는 데 사회적 힘이 든다 | 개인 글 | 9 |
| W16 | Hacker News 토론 48420827 https://news.ycombinator.com/item?id=48420827 | 06 | A | 463점, 댓글 764, 갈린 의견 | 자기 선택 표본 | 9 |
| W17 | Code as Agent Harness https://arxiv.org/abs/2605.18747 | 05 | A | 하네스 정의, 하네스 변경 계약 | 조망 논문, 제안 | 2, 3 |
| D1 | 플랫폼 기업 API 관문 팀 https://techblog.lycorp.co.jp/ko/techverse2026-223 | 2026 | A | 함정 목록은 효과 없음, 테스트 2,754개 약 15초, 응답 규격 검사, 자동 검사만이 따를 수 있는 관습 | 효과를 분리해 분석하지 못함(원문) | 3, 4 |
| D2 | 금융 앱 회사 스킬 평가 https://toss.tech/article/skill-quality-rubric | 06-08 | A | 30항목 = 규칙 17 + 모델 13, 막는 항목 8, 60% 사례 | 효과 수치 없음, 병목 우려 댓글 | 3 |
| D3 | 기술 컨설팅사 n8n 실험 https://insight.infograb.net/blog/2026/06/17/n8n-harness/ | 06-17 | A | 9회, 통과 0/100/100%, 내장 노드 0.30/0.37/0.77, 시간 1:26/10:02/11:11 | 조건당 시나리오별 1회, 컨설팅사 | 2 |
| D4 | 같은 회사 에이전트 관측 https://insight.infograb.net/blog/2026/06/10/agent-o11y/ | 06-10 | A | 정상 응답인데 틀린 답, 실행 전체가 관측 단위 | 개념 정리 글 | 5 |
| D5 | 소프트웨어 기업 테스트 글 https://tech.hancom.com/test-code-in-ai-era/ | **07-01** | A | 테스트는 다음 세션이 읽는 명세, 이름은 사람이 확정, 테스트 변경 먼저 검토, 낡은 정책과 낡은 테스트 | 필자 정리, 측정 없음. 6월 직후 | 4 |
| D6 | 같은 기업 지시 파일 글 https://tech.hancom.com/claude-md-context-optimization/ | **05-29** | A | 200줄 이하 권장, 줄마다 묻기, 매번 일어나야 하면 설정으로 | 필자 권장. 6월 직전 | 3 |
| D7 | HR 서비스 회사 버전 전파 https://flex.team/blog/2026/06/17/backend23 | 06-17 | A | 규칙이 바꾼 것과 AI가 고친 것 분리, 30일 이력, 3·2·1회 넘김 기준, 42개 중 3개 | 완료 보고는 글에 실린 예시 | 5, 6 |
| D8 | AWS 기술 블로그 두 도구 실험 https://aws.amazon.com/ko/blogs/tech/codex-claudecode-harness/ | 06 | A | 48회, 46건 비교 중 불일치 1건, 관문 오류로 4회 재시도 25분, 호출 기록 없는 검증 주장, 모델 ID 확인 | 공급사 글, 작은 게임 과제 | 1, 5, 6, 8 |

## 본문에 쓰지 않는 자료
- Tridgell의 원 블로그, 반려동물 커머스 회사의 하네스 글 2편: 접근이 막혀 못 읽음.
- 보안 과제에서 두 모델의 점수를 비교한 글: 원문을 못 열어 제외.
- 레포지토리 지시 파일의 효과를 다룬 논문: D6이 인용했으나 원문을 확인하지 않아 수치를 쓰지 않음.
- 의존 방향과 AI 접근성 점수 글(D7과 같은 회사, 06-04): 읽었으나 5월 책 영역이라 쓰지 않음.
