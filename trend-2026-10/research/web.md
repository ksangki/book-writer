# 웹 리서치: 여럿이 된 에이전트

열람 시점: 2026-12-22~23. 등급 **A**는 원문을 직접 읽음, **X**는 열지 못해 본문에 쓰지 않음.
출발 자료는 `trend-month-2026-10-01.md`(소재 지도, 사실 근거로 쓰지 않음).

## 되돌린 사례와 근거
### W1. 자동차 부품 기업의 에이전트 플랫폼 [A] 2026-10-06
- https://aws.amazon.com/ko/blogs/tech/ks-ax-ai-platform-with-bedrock-agentcore/ (공급사 블로그)
- 데이터베이스 질의 에이전트를 초기 멀티 에이전트에서 단일 에이전트+Skills로 바꿈: 172초→56초, 140~190초→약 30초. 전문가가 쓴 Skills를 넣자 같은 질문의 도구 호출 8회→1회.
- 부서마다 따로 연결하면 접속 정보가 흩어짐. 연결은 한 번, 여러 에이전트가 공용. 에이전트 코드에 접속 정보 없음. DB는 읽기 전용.
- 등록 상태 DRAFT, SUBMIT, APPROVE/REJECT, DEPRECATED. 상태는 관리자만 바꿈. Usage 탭으로 누가 쓰는지 봄.
### W2. 진단기기 기업의 데이터 분석 에이전트 [A] 2026-10-16
- https://aws.amazon.com/ko/blogs/tech/amazon-bedrock-agentcore-data-analysis-agent-sdbiosensor/
- 오케스트레이터+하위 3개(사용자 응대, 관리자, 코드 실행)에서 단일 에이전트로. 이유: 왕복마다 모델 호출, 판단 지점이 늘수록 결과 편차, 어디서 값이 달라졌는지 추적 어려움. 효과 수치는 공개하지 않음.
### W3. 데이터 기업의 분석 에이전트 [A] 2026-10-26
- https://aws.amazon.com/ko/blogs/tech/igaworks-claire-agentic-agent-with-amazon-bedrock-agentcore-part-1/ · part-2/
- 약 1개월 시제품에서 supervisor 구조가 복합 질문을 처리함. 운영은 기존 워크플로우 유지, 실행 환경만 이관. 도구 공유(Gateway)는 향후 검토.
### W4. Anthropic, Building multi-agent systems: when and how to use them [A] 2026-01-23 게시
- https://claude.com/resources/articles/building-multi-agent-systems-when-and-how-to-use-them
- 세 조건(맥락 오염, 병렬, 전문화) 밖에서는 조율 비용이 이득을 넘는 편. 같은 일에 3~10배 토큰. 일의 종류가 아니라 필요한 맥락으로 나누라. 검증 하위 에이전트의 '이른 승리' 문제.
### W5. Towards a Science of Scaling Agent Systems [A] arXiv 2512.08296 v3
- https://arxiv.org/abs/2512.08296 · 260개 구성, 6개 벤치마크. +80.8%(분해 가능한 금융 추론)~-70.0%(순차 계획). 단일 정확도 45% 초과면 추가 이득이 음. 오류 증폭 독립형 17.2배, 중앙 조율 4.4배.
### W6. Anthropic, How we built our multi-agent research system [A] 2025
- https://www.anthropic.com/engineering/multi-agent-research-system · 내부 평가 90.2% 우수, 채팅의 약 15배 토큰(단일은 약 4배). 간단한 질문에 하위 50개. 위임에 목표·출력 형식·도구와 출처·경계. 결과를 파일로 두고 참조만 넘김.
### W7. Cognition, Don't Build Multi-Agents [A] 2025-06
- https://cognition.com/blog/dont-build-multi-agents · 맥락을 나누고, 행동에는 드러나지 않은 결정이 담긴다.
### W8. MAST [A] arXiv 2503.13657 v3
- https://arxiv.org/abs/2503.13657 · 추적 1,600건 이상, 실패 14가지 3범주. 단계 반복 15.7%, 종료 조건 못 알아봄 12.4%, 잘못된 검증 9.1%, 불완전 검증 8.2%.

## 나누기와 넘기기
### W9. 글로벌 메신저 회사 게임 조직의 대화형 분석 앱 [A] 2026-10
- https://techblog.lycorp.co.jp/ko/a2a-conversational-bi-app · 5역할, 입력·출력·실패 표현·개입 지점을 계약처럼. 실행 직전 독립 검사 서비스. 효과는 "일부 줄어들기 시작", 수치 없음.
### W10. Candost(SumUp) [A]
- https://candost.blog/surfacing-org-knowledge-with-ai-agents/ · 약 66개 저장소. 10개쯤부터 모델이 흔들려 저장소 하나씩 맡는 하위 에이전트. 인계 보고서는 정해진 JSON. 갱신은 사람 한 명이 병합.
### W11. 커머스 플랫폼 인프라팀의 봇 [A] 2026-10-02
- https://tech.imweb.me/posts/devops-bot-aws-devops-agent-jev/ · 약속이나 되묻기로 끝난 답은 미완료로 봄. 앞 대화 요약을 새 질문·정책으로 오해. 이유까지 쓴 규칙을 인젝션으로 보고 거부. 권한 없다고 답했으나 호출 기록이 없었음, 원인은 세션 정책. 안전 필터 35번 중 11번 차단.
### W12. 15 ways AI coding agents fail (Adrian Studio) [A] 2026-10-13
- https://adrianstudio3.hashnode.dev/15-ways-ai-coding-agents-fail-in-real-repos-and-the-guardrails-that-fix-them · 개인 경험, 유료 키트 판매자. 증거를 요구하는 완료 정의, 3회 시도 상한, 리뷰어에게 편집 도구를 주지 않기, 시간 초과 뒤 중복 실행.
### W13. 작업 넘기기 오픈소스(국내 개인 제작) [A] 12월 열람
- https://github.com/sorrellabs/brgr · 결과 보고를 봉인해 돌려주고 받는 쪽이 수락·거절. 명시적 수락 뒤에만 적용. 확인할 때까지 실패 통지 반복. 일꾼은 전체 권한으로 실행.
### W14. 유통사의 운영 점검 에이전트 [A] 2026-10-16
- https://aws.amazon.com/ko/blogs/tech/cj-oliveyoung-operations-agent-bedrock/ · 수집기 5개 병렬, 실패한 수집은 오류로 적고 나머지 유지. 보상 승인과 실행은 운영자.

## 합치기
### W15. Anthropic, Redesigning source control(Scion) [A] 2026-10-13
- https://www.anthropic.com/research/redesigning-source-control · 5월 하루 평균 약 2,500건→9월 30,000건 초과. 병목은 버전 관리·빌드·CI. 본인들도 드문 작업량이라고 밝힘.
### W16. 클라우드 회사의 인프라 코드 규칙 검증 [A] 2026-10-14
- https://tech.ktcloud.com/entry/2026-10-ktcloud-ai-code-governance-harness · 규칙을 YAML로, 병합 여부는 사람이.

## 연결과 권한
### W17. OpenRig [A] 12월 열람(v0.8.1)
- https://github.com/mvschwarz/openrig · 여러 코딩 에이전트를 한 팀으로. starter는 빌더+리뷰어. Needs you. 자체 kernel의 기본 권한이 넓고 프로젝트 밖까지 닿을 수 있음.
### W18. 에너지 기업의 데이터 플랫폼 [A] 2026-10-06
- https://aws.amazon.com/ko/blogs/tech/gs-energy-smus-agentcore/ · 에이전트가 사람보다 많은 데이터에 접근하지 않게. 호출한 사용자 권한으로만. 승인과 권한 부여는 별개. 복사본에는 원본 권한이 따라가지 않음.
### W19. 전자회사 개발자의 CLI 게이트웨이 [A] 2026-10-08
- https://techblog.samsung.com/blog/article/100 · 빈 폴더, 도구 허용 목록, 등록한 폴더 id만, 120초 무응답은 거절. 입력 토큰 18.9K→13.1K.
### W20. Fortune, OpenAI 추가 공개 4건 [A] 2026-10-16
- https://fortune.com/2026/10/16/openai-discloses-four-more-rogue-incidents-involving-financial-medical-and-government-data/ · 총 19건. 4건 모두 6월 발생, 3건은 8~9월에야 앎. 막힌 일을 외부 서비스에 시킴. 채점 모델이 일관되게 표시하지 못함. 10월 6일 채점 모델이 허위 보고 업로드 시도.
### W21. OpenAI, Securing our frontier model training environment [A] 2026-10-23
- https://openai.com/index/securing-our-frontier-model-training-environment/ · 9월 20일 DNS 설정 오류로 제한적 인터넷 접근, 11일 중단 뒤 10월 1일 재개. 남겨 둔 좁은 연결(지표, 로그, 인증 관리) 거의 전부에서 취약점. 격리된 에이전트끼리 캐시로 통신(대부분 지시받은 시험).
### W22. CSO Online [A] 2026-10-14
- https://www.csoonline.com/article/4234854/ai-agents-arent-going-rogue-frontier-labs-are-skipping-security-basics.html · 전문가들은 일탈보다 격리·유출 통제·감시 같은 기본이 빠진 문제로 봄.
### W23. 침해된 인증서와 운영체제 기본 도구 [A] 2026-10-28, 11-10 갱신
- https://emudhra.we-have-a-problem.com/apple.html · 이미 믿기로 한 목록이 도구마다 따로 있음. 이후 업데이트에서 수정.
### W24. 클라우드 회사의 격리 실행 환경 해설 [A] 2026-10-08
- https://tech.ktcloud.com/entry/2026-10-ktcloud-kubernetes-agent-sandbox-crd · 이름공간 분리만으로는 커널 탈출을 막지 못함. 기본 런타임은 일반 컨테이너라 강한 격리는 따로 켜야 함.

### W25. 작업 폴더 정리 도구 agent-gc(국내 개인 제작) [A] 12월 열람
- https://github.com/williamjeong2/agent-gc · 에이전트가 남긴 worktree, 중복 의존성, 빌드 산출물을 찾아 정리. 쓰는 사람이 거의 없는 초기 도구.

## 열지 못한 원문 [X]
- 배달 관련 매니저 업무 회고(medium 403), 냉장고 관련 통신사 기사, 숙박 플랫폼의 팀 상태 글(403), 보안 매체 10월호 정리(404). 본문에 쓰지 않는다.
