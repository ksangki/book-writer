# 웹 리서치: 판단을 맡기는 문제 (2026년 9월)

열람: 2026-12-23. 등급 **A**는 원문을 직접 읽은 자료, **X**는 원문을 못 읽어 쓰지 않는 자료다. 트렌드 기록과 요약 글은 원 출처를 찾는 데만 썼다.

## 판단 모델
- **J1 [A]** TypeSafe, Introducing System One Models and Jev, 2026-09-15. https://typesafe.ai/blog/introducing-system-one-models-and-jev . 글을 만들지 않고 정해 둔 유형의 값과 확률을 낸다. "can't hallucinate"는 형식 보장에 관한 말. 70~500ms. "95%를 맞혀도 언제 5%인지 말하지 않으면 그 일은 자동화할 수 없다." 자체 평가의 기준은 큰 모델 둘의 평균이라 정답률이 아니라 일치도다.
- **J2 [A]** Archer Hume, Jev's Architecture Unmasked, 2026-09-17. https://archerhume.com/posts/jevs-architecture-unmasked/ . 외부인의 실험과 추정. 무관한 선택지 추가로 두 선택지의 로그 오즈 +0.38→+0.11(10묶음 모두 감소). 순서를 뒤집자 0.84~0.89→0.93~0.96. MMLU 1,200문항 ECE 0.0313. 세 자리 곱셈 30문항 정확도 86.7%·평균 확률 0.83, 두 단계 문장제 25문항 32%·0.30, 모듈러 거듭제곱 56%·35%. API의 confidence는 맞을 확률이 아니다. 비용 1 대 9이면 p>0.1에서 상향.
- **J3 [A]** Arcturus Labs, Will OpenAI Eat Jev's Lunch?, 2026-09-21. 회사만의 기준을 배운 적 없는 즉각 판단에 대한 의문.
- **J4 [A]** OpenAI, Decisions API, 2026-10-22. https://openai.com/index/decisions-api/ . 이후 상황.
- **J5 [A]** 개인 개발자의 위키 선별 실험(국내), 2026-09 측정, 11-02 덧붙임. https://alfadur7.github.io/llm-wiki-newsroom/ko/scooping-stones/ . 34페이지 결함 6, AUC 0.685(하한 0.38). 현 방식 62페이지 결함 4(6.5%), AUC 0.491(0.20~0.79), 결함 순위 14·16·41·57. 비공개 위키: 새 15페이지 중 9 결함, 짚은 페이지 94%·안 짚은 페이지 67% 결함, 한국어 보정 오차 0.17~0.20. 라벨은 AI가 붙였고 비공개 수치는 검증할 수 없다고 스스로 밝힘. 10-18부터 사용 중단.
- **J6 [A, 초록]** Guo 외, On Calibration of Modern Neural Networks, 2017. arXiv 1706.04599.

## 모른다고 말하게 하기
- **K1 [A]** 전자 기업의 시계 결함 초도 분석(국내), 2026-09-11. https://techblog.samsung.com/blog/article/95 . 456건 중 172건 내부 해결, 로그 없는 48건 중단, 불충분 23건 보완·종결 권고, 분석 불가 오판 0건(자체 발표). 담당자 추천 16건 전건 할당.
- **K2 [A]** 메신저 기업의 경보 원인 분석(국내). https://techblog.lycorp.co.jp/ko/building-sre-observer-for-alert-root-cause-analysis . 다섯 가설 의무 열거, 근거 없으면 '원인 미특정'으로 강등, 확정 고정.
- **K3 [A]** 메신저 기업의 광고 리포트(국내). https://techblog.lycorp.co.jp/ko/ai-agent-ad-report-automation . 계산은 코드, 근거 3등급, 요약에는 확정 원인만.

## 수학과 증명
- **M1 [A]** OpenAI, On the Navier-Stokes Millennium Prize Problem, 2026-09-08(9-10 갱신). https://openai.com/index/navier-stokes-solution/ . 약 88시간, 형식화와 검증 17시간, 에이전트 약 1만, 메시지 270만, 출력 약 1,300억 토큰. 상금을 청구할 뜻이 없다고 밝힘.
- **M2 [A]** Clay Mathematics Institute, 2026-09-11. https://www.claymath.org/news/navier-stokes-announcement/ . "apparently been settled", "deliberately unhurried".
- **M3 [A]** Tristan Buckmaster 성명. https://cims.nyu.edu/~tristanb/statement.pdf . 8-15 결과, 8-22 Lean 확인, 읽을 수 있게 바꾸는 작업. OpenAI와의 갈등은 당사자 주장이라 쓰지 않는다.
- **M4 [A]** 필즈상 수상자 25명, A Severe Misalignment of AI in Mathematics, 2026-09-11. https://terrytao.wordpress.com/2026/09/11/a-severe-misalignment-of-ai-in-mathematics/
- **M5 [A]** Timothy Gowers, Why I didn't sign the Fields medallists' letter, 2026-09-17. https://gowers.wordpress.com/2026/09/17/why-i-didnt-sign-the-fields-medallists-letter/
- **M6 [A]** Daniel Litt, A beginning for mathematics, 2026-09-13. https://www.daniellitt.com/blog/2026/9/13/a-beginning-for-mathematics/ · The End of Mathematics, 2026-08-11. https://www.daniellitt.com/blog/2026/8/11/the-end-of-mathematics/
- **M7 [A]** Grant Sanderson, If math is more than proof, we need to better celebrate the rest of it, 2026-09-18. https://terrytao.wordpress.com/2026/09/18/if-math-is-more-than-proof-we-need-to-better-celebrate-the-rest-of-it/ . 에르되시 1196번, Thurston 인용.
- **M8 [A]** Terence Tao, Mastodon, 2026-09-03. https://mathstodon.xyz/@tao/117207856734787448
- **M9 [A]** Clay Mathematics Institute, Millennium Prize Problems Update, 2026-12-04. https://www.claymath.org/news/millennium-prize-problems-update/ . 이후 상황.

## 코드 읽기와 채점
- **C1 [A]** zanlib, "Do You Still Read the Code?", 2026-09-14. https://zanlib.dev/blog/do-you-still-read-the-code/ . Naur 1985 인용은 이 글을 통한 재인용.
- **C2 [A]** Dan Luu, There's no point at which turning your brain off will work, 2026-09. https://danluu.com/brain-off/
- **C3 [A]** One month without AI, 2026-09-25. https://blog.bustikiller.com/2026/09/25/one-month-without-ai.html
- **C4 [A]** Yedhu Krishnan, Commit Description as a Thinking Tool, 2026-09-30. https://yedhu.me/posts/commit-description-as-a-thinking-tool/
- **C5 [A]** Earendil, Measuring the Sloppiness of Code, 2026-09-10. https://earendil.com/posts/measuring-code-sloppiness/
- **C6 [A, 초록]** SlopCodeBench, arXiv 2603.24755.
- **C7 [A]** 인사 관리 서비스 기업의 테스트 격리(국내), 2026-09-08. https://flex.team/blog/2026/09/08/backend41
- **C8 [A]** 소프트웨어 개발사의 테스트 역할 글(국내), 2026-09-18. https://www.nextree.io/ai-koding-sidae-teseuteuyi-yeoghal/
- **C9 [A]** Mark Seemann, On learning programming in an age of LLMs, 2026-09-16. https://blog.ploeh.dk/2026/09/16/on-learning-programming-in-an-age-of-llms/
- **C10 [A]** Lisanne Bainbridge, Ironies of Automation, Automatica 19(6), 1983, 775~779쪽. https://ckrybus.com/static/papers/Bainbridge_1983_Automatica.pdf

## 쓰지 않는 자료
- **X** AI와 과학 이해를 다룬 학술지 기사: 원문 403.
- **X** 코딩 에이전트에 보낸 메시지 분석: 요약 글에 원 출처 주소가 없음.
- **X** Haskell 관련 글: 본문을 받지 못함.
- **X** 당사자끼리 말이 엇갈리는 학습 자료 접근 논란: 확인할 수 없어 뺌.
