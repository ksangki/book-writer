# 웹 조사 기록 (조사일 2026-12-22~23)

등급 A는 원문을 직접 읽은 자료, B는 원문을 열지 못한 자료다. B는 본문에 쓰지 않는다.

| 번호 | 자료 | 발행 | 등급 | 쓰는 장 | 확인한 요점과 한계 |
|---|---|---|---|---|---|
| W1 | James Shore, You Need AI That Reduces Maintenance Costs. https://www.jamesshore.com/v2/blog/2026/you-need-ai-that-reduces-your-maintenance-costs | 2026-05-10 | A | 1·3·9 | 코드 1개월분당 첫해 10일, 이후 해마다 5일이라는 가정의 모형. 2년 반 뒤 절반 넘게 유지보수. 실측 아님 |
| W2 | Debt Behind the AI Boom, arXiv 2603.28592v2 | 2026-04-26 | A | 2 | 저장소 6,299개, AI 커밋 302.6k, 이슈 484,366개, 최신판 잔존 22.7%. 표시된 AI 커밋만, 사람 커밋과 비교 없음 |
| W3 | arXiv 2601.13597v2 (저장소 도입 전후 비교) | 2026-01-27 | A | 2 | 첫 도구 저장소 커밋 +36.3%·줄 +76.6%, 이미 쓰던 곳 +3.1%·-6.3%, 경고 약 18%·인지 복잡도 약 39% 증가 |
| W4 | AI-Generated Smells, arXiv 2605.02741v1 | 2026-05-04 | A | 2 | 줄 수와 구조 문제의 상관 0.94, 작은 실험 |
| W5 | The Register, Bun 포팅 시험 보도. https://www.theregister.com/software/2026/05/05/anthrophics-bun-team-trials-port-from-zig-to-rust/5222094 | 2026-05-05 | A | 3 | "버려질 가능성이 매우 높다" |
| W6 | The Register, Bun 병합 보도. https://www.theregister.com/devops/2026/05/14/anthropics-bun-rust-rewrite-merged-at-speed-of-ai/5240381 | 2026-05-14 | A | 3·4 | 99.8%, 백만 줄 이상, 검토 불가 지적 |
| W7 | Bun PR #30412. https://github.com/oven-sh/bun/pull/30412 | 2026-05-14 병합 | A | 3 | canary 단계, 정리 남음 |
| W8 | Bun PORTING.md. https://raw.githubusercontent.com/oven-sh/bun/46d3bc29f270fa881dd5730ef1549e88407701a5/docs/PORTING.md | 2026-05 | A | 3 | 두 단계, 자신 없으면 표시, 구조 유지 |
| W9 | Bun 이슈 #30719. https://github.com/oven-sh/bun/issues/30719 | 2026-05-14 | A | 4 | 안전해 보이는 함수의 메모리 문제 |
| W10 | Bun PR #30728 / #30876. https://github.com/oven-sh/bun/pull/30876 | 2026-05 | A | 4 | #30876이 검사 도구를 크레이트 14개에 추가하고 이슈를 닫음. 한 번도 돈 적 없는 테스트. #30728은 합쳐지지 않고 닫힘(함수가 뒤에 삭제됨) |
| W11 | Bun 제작자 글. https://bun.com/blog/bun-in-rust | 2026-07-08 | A | 3·4·5 | 뒤에 나온 기록. 11일, 회귀 19건, 비용 약 16만 5천 달러. 이해관계자 글 |
| W12 | Andrew Kelley 글. https://andrewkelley.me/post/my-thoughts-bun-rust-rewrite.html | 2026-07-09 | A | 4·5 | 반론. 경쟁 언어 제작자 |
| W13 | Ladybird, Adopting Rust. https://ladybird.org/posts/adopting-rust/ | 2026-02-23 | A | 5 | 2만 5천 줄, 약 2주, 바이트 단위 같은 출력 |
| W14 | Fish 4.0 이식 기록. https://fishshell.com/blog/rustport/ | 2024-12 | A | 5 | 조각씩 이전, 예상 반년에서 14개월 |
| W15 | Joel Spolsky, Things You Should Never Do. https://www.joelonsoftware.com/2000/04/06/things-you-should-never-do-part-i/ | 2000-04-06 | A | 5 | 재작성 반대의 고전 |
| W16 | Garry Tan, Complexity Ratchet. https://youmind.com/landing/x-viral-articles/ai-agent-complexity-ratchet-testing | 2026-05-12 | A(재게시본) | 6 | 본인 수치. 시험된 표면만 보장 |
| W17 | arXiv 2603.13724 (테스트 커밋 조사) | 2026-03 | A | 6 | 테스트 추가 커밋의 16.4%가 AI 작성 |
| W18 | 국내 인사관리 서비스 회사 연재 1·2·3·5편. https://flex.team/blog/2026/05/20/backend15/ 외 | 2026-05-20~06-04 | A | 7 | 빌드로 규칙 지키기. 자체 평가 |
| W19 | Anthropic, 큰 코드베이스 모범 사례. https://claude.com/blog/how-claude-code-works-in-large-codebases-best-practices-and-where-to-start | 2026-05-14 | A | 8 | 공급자 글 |
| W20 | arXiv 2602.11988v1 (안내 파일 효과) | 2026-02-12 | A | 8 | 성공률 낮추는 경향, 비용 20% 이상 증가. 9월 v3은 표현을 누그러뜨림 |
| W21 | arXiv 2604.07502 (의미 밀도) | 2026-04-08 | A | 8 | 입력 17% 감소, 총비용 67% 증가. 작은 실험 |
| W22 | arXiv 2601.02200 (Code for Machines, Not Just Humans) | 2026-01-05 | A | 8 | 읽기 좋은 코드와 AI 수정 성공의 연관 |
| W23 | The bottleneck was never the code. https://www.thetypicalset.com/blog/thoughts-on-coding-agents | 2026-04-29 | A | 8·9 | 의견 글 |
| W24 | Simon Willison. https://simonwillison.net/2026/May/6/vibe-coding-and-agentic-engineering/ | 2026-05-06 | A | 9 | 써 본 사람이 신호 |
| W25 | DORA, ROI of AI-Assisted Software Development 2026.1 | 2026 봄 | A | 9 | 예시 계산. 첫해만 다룸 |
| W26 | Mitchell Hashimoto 인용. https://simonwillison.net/2026/May/14/mitchell-hashimoto/ | 2026-05-14 | A | 3 | 언어가 묶어 두는 힘이 약해졌다는 의견 |
| W27 | 파이썬 선택 이유를 묻는 Medium 글 | 2026-05 | B | 제외 | 원문 접근 거부(403) |
