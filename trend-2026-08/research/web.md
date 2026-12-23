# 웹 자료 (열람 2026-12-23)
확인 등급 A = 원문을 직접 읽음. 본문에는 A만 쓴다.

### W1. 코딩 에이전트 세션의 값 [A]
https://claude.com/blog/maximizing-the-value-of-your-claude-code-sessions (2026-08-14)
- 출력은 입력의 약 5배, 캐시 읽기 0.1배, 쓰기 최대 2배. 테스트 하나 고치는 데 요청 5번, 매번 대화 전체를 다시 보냄. 비용 = 컨텍스트 토큰 × 머문 턴 × 동시에 도는 컨텍스트 수.
- 캐시를 깨는 일: 모델 변경, effort 변경, 빠른 모드, 압축, 시간(구독 1시간, API 키 5분). 40번째 턴은 앞의 39턴을 다시 읽음. 400줄 테스트 통과 기록은 남은 턴 내내 실림. 반복 실행도 전체 대화를 실은 한 턴.
- 주의: 도구를 만드는 회사의 안내 글.
### W2. 토큰 비용 1·2부 [A]
https://aws.amazon.com/ko/blogs/tech/claude-code-token-economy-01/ , .../claude-code-token-economy-02/ (페이지 표시일 2026-09-02, 본문은 8월 기준이라 밝힘)
- 에이전트 팀은 계획 모드 기준 일반 세션의 약 7배 토큰. 중간 게이트웨이가 캐시 표시를 지우면 전체 이력이 캐시 없이 과금. 순서: 측정 → 컨텍스트 → 모델·effort → 캐시 → 구조.
### W3. 상담 서비스의 모델 교체 [A, 국내라 일반화]
https://tech.channel.io/kr/articles/d1671db1 (2026-08-24)
- 통과율 40.4→51.8, 재발 방지 70.1→71.4, 비용 약 1/13. 탈락 순서로 고름. effort만 바꿔 33.3~53.5. 메인 응답은 A/B 단계. 운영 성과가 아닌 자체 시험.
### W4. OpenAI 가격과 지출 관리 [A]
https://openai.com/index/advancing-the-price-performance-frontier-with-gpt-5-6/ (2026-07-30), https://developers.openai.com/api/docs/changelog , https://developers.openai.com/api/docs/guides/spend-limits
- 7-30 Luna 80%, Terra 20% 인하. 7-22 조직·프로젝트 월 하드 한도(도달 시 429). 8-4 API 키별 비용 필터와 집계. 8-20 캐싱 대시보드. 8-21 Sol 판촉 가격(적어도 11-21까지). 9-22 후속 Luna 더 낮은 가격.
- 하드 한도는 즉시 적용이 아니라 약간 넘을 수 있고 운영 트래픽을 끊을 수 있음(12월 문서).
### W5. 작은 일의 값 [A]
https://calv.info/small-models-have-arrived (2026-08-26, Calvin French-Owen) 개인 뉴스 사이트 약 $1 → 약 $0.10. 공동창업자의 일 약 95%는 최고 모델이 필요 없는 쪽이라는 견해.
### W6. Qwen 3.8 27B 사용기 [A]
https://simonwillison.net/2026/Aug/16/qwen-38-27b/ 기본 effort xhigh로 그림 한 장에 21분, 추론 22,276토큰, 결과 3,223토큰. 추론을 끄면 137초, 3,715토큰.
### W7. 패션 기업의 게이트웨이 [A, 국내라 일반화]
https://aws.amazon.com/ko/blogs/tech/fnf-llm-gateway-on-amazon-bedrock/ (8월 수집, 현재 표시일 2026-10-18)
- 최상위 모델 이틀 시험에 기존의 몇 배 비용. 클라우드 예산은 알림만. 포털+게이트웨이. 사용자·키 일 예산, 프로젝트 월 예산, 초과 429, 80% 경고·100% 통보. 최상위 모델 승인제(403). 발급에서 첫 호출까지 3분. 전환 완료 3조건.
### W8. 게이트웨이 뒤의 호출자 [A]
https://aws.amazon.com/ko/blogs/tech/amazon-bedrock-litellm-integration/ (2026-08-18)
- 클라우드 기록에는 게이트웨이 역할 하나만 남음. 요청 메타데이터에 사용자·팀·키·호출 번호를 실어 대사. 단가 매핑이 없으면 예산과 청구가 어긋남. 호출은 되는데 로깅만 실패하는 경우. 퇴사 처리 순서. 운영 부담.
### W9. 게이트웨이 없는 예산 통제 [A, 국내라 일반화]
https://aws.amazon.com/ko/blogs/tech/gsneotek-bedrock-budget-with-athena-and-iam/ (2026-08-21)
- 1~15분마다 로그 집계, 초과자 거부 정책. 약 200명 규모나 시범 도입에 적합. 게이트웨이가 필요한 조건 셋. 수 분의 공백. 전제는 모든 호출이 한 경로로.
### W10. 비용 이상 조사 에이전트 [A, 가상 회사 예시]
https://aws.amazon.com/ko/blogs/tech/aws-frontier-agents-part3-finops-agent-cost-anomaly-investigation/ (2026-08-27)
- 이상 3건 합산 $1,567.92, 단일 사용자, 요율은 그대로, 캐시 쓰기 토큰 +24,111%. 읽기 전용. 탐지 지연 하루 안팎, 새 모니터 약 10일. 계정과 팀을 잇는 파일이 품질을 좌우.
### W11. 자동 모드를 기본값으로 [A]
https://claude.com/blog/auto-mode-default-in-claude-code (2026-08-07, 10-22 갱신)
- 권한 창 97% 승인, 계획 39% 거절. 1,053명 시험: 사람 13.6%, 자동 89%. 초반 약 17% → 프롬프트 50개 뒤 약 5%. 6월 활성 사용자 49.5% Bash 허용 규칙, 62% 우회 또는 다시 묻지 않기, 대화형 세션 25% 우회로 시작. 의도치 않은 해 6.3% 대 2.4%(걸러진 세션 중). 미탐 12%→7%. 3연속 또는 20회 차단 시 수동 복귀.
- 회사 자체 자료. 문서: https://code.claude.com/docs/en/permission-modes "안전을 보장하지 않음"(12월 확인)
### W12. 예산을 읽지 않는 에이전트 [A]
https://labs.ramp.com/research/coding-agents-ignore-spend/ (2026-04-21)
- 50,000토큰 예산, 14,000개 넘는 메시지에서 언급 0회, 증액 도구 5,000턴 넘게 0회. 기본이 승인이면 97%, 중립이면 79%. 통제 모델도 6개 중 4개가 거의 항상 승인. 지출 관리 회사(이해관계).
### W13. 하드 한도 반론 [A]
https://blog.kilo.ai/p/stop-looking-for-ai-coding-spending (2025-12-18, 코딩 도구 회사), https://leaddev.com/ai/cut-ai-coding-costs-without-slowing-down (2026-09-08, 비용 분석 회사 CTO)
### W14. OpenRouter의 Stripe 합류 [A]
https://openrouter.ai/blog/announcements/openrouter-is-joining-stripe/ (2026-08-19)
### W15. 자동화의 역설 [A]
Bainbridge, Ironies of Automation, Automatica 19(6), 1983. https://doi.org/10.1016/0005-1098(83)90046-8
### W16. 대장내시경 관찰 연구 [A]
https://wrap.warwick.ac.uk/id/eprint/191005/ (Lancet Gastroenterol Hepatol 2025) 28.4%(226/795)→22.4%(145/648). 도입 전후 3개월. 원인 단정 불가.
### W17. AI와 새 기술 학습 시험 [A]
https://www.anthropic.com/research/AI-assistance-coding-skills (2026-01-29) 52명, 퀴즈 50% 대 67%, 약 2분 빠름(유의하지 않음).
### W18. 코딩 에이전트와 전문성 [A]
https://www.anthropic.com/research/claude-code-expertise (2026-06-16) 약 40만 세션. 검증된 성공 초보 15%, 중급 이상 28~33%. 문제 생긴 세션 4% 대 15%. 포기 19% 대 5~7%.
### W19. 에이전트와 기량 저하 [A]
https://addyo.substack.com/p/agentic-skill-decay (2026-08-31)
### W20. 장애 대응과 연습 [A]
https://www.sylvainkalache.com/blog/ai-handles-incidents-engineers-lose-touch-with-their-systems (표시일 2026-09-04, 장애 관리 회사 소속)
### W21. AI 없는 금요일 [A]
https://noaifridays.com
### W22. 뜨개질 일화 [A]
https://thoughtbot.com/blog/is-ai-ruining-my-brain
