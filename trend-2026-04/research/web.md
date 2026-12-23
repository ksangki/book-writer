# 웹 리서치: 남의 도구 위에서 일하기

열람 시점: 2026-12-22~23. 확인 등급: **A** 원문을 직접 읽음. 본문에 쓴 것은 모두 A다.

## 출발 자료
- `trend-month-2026-04-01.md`: 제목과 링크 모음. 소재 지도로만 쓰고 근거로 쓰지 않는다. 요약 글 링크는 원 출처로 따라갔다.

## 원문을 못 열어 쓰지 않은 것
- VeraCrypt 포럼 글(403), 구독 정책을 다룬 VentureBeat(429)와 The New Stack(403) 기사, Context.ai 자체 공지(404).

## 자료별 사실

### W1. Anthropic. 코딩 도구 품질 저하 경위서. 2026-04-23. (1장·2장, 당사자 설명) [A]
- https://www.anthropic.com/engineering/april-23-postmortem
- 3/4→4/7 추론 강도 기본값, 3/26→4/10 생각의 기록을 비우는 버그, 4/16→4/20 답 길이 제한(25/100단어). 한 평가에서 3% 하락. 처음에는 내부에서 재현하지 못했고 원인을 찾는 데 1주 넘게 걸림. 주의: 회사 자신의 설명.

### W2. Anthropic. Claude Code 설치 문서. (2장) [A]
- https://code.claude.com/docs/en/setup
- 자동 갱신과 안정 채널, 버전 고정 방법.

### W3. Anthropic. Claude Code 모델 설정 문서. (3장) [A]
- https://code.claude.com/docs/en/model-config
- 별칭은 새 버전을 따라가고 전체 이름은 고정됨.

### W4. Anthropic. Claude Opus 4.7 소개. 2026-04. (3장, 당사자 설명) [A]
- https://www.anthropic.com/news/claude-opus-4-7
- 같은 글이 1.0~1.35배 토큰이 될 수 있음. 지시를 글자 그대로 따르는 경향.

### W5. Simon Willison. 토큰 수 비교. 2026-04-20. (3장) [A]
- https://simonwillison.net/2026/Apr/20/claude-token-counts/
- 같은 글에서 7,335 대 5,039 토큰. PDF는 1.08배.

### W6. Simon Willison. 시스템 프롬프트의 변화. 2026-04-18. (3장) [A]
- https://simonwillison.net/2026/Apr/18/opus-system-prompt/
- 공개된 시스템 프롬프트의 앞뒤 버전 비교.

### W7. OpenRouter. Opus 4.7의 토큰 계산과 비용. 2026-04-27. (3장, 자기 서비스 자료) [A]
- https://openrouter.ai/blog/insights/opus-47-tokenizer-analysis/
- 실제 요청 100만 건 이상 비교. 비용 증가 폭이 길이대마다 다르고, 128K 이상에서는 캐시가 대부분 흡수(93%). 주의: 자기 서비스의 자료.

### W8. Moonshot AI. Kimi Vendor Verifier. 2026-04. (3장, 당사자 설명) [A]
- https://www.kimi.com/blog/kimi-vendor-verifier
- 같은 가중치라도 제공자마다 결과가 달라 여섯 가지 점검을 공개.

### W9. axios 유지관리자. 공급망 침해 경위서. 2026-04-02. (1장·4장, 당사자 설명) [A]
- https://github.com/axios/axios/issues/10636
- 3/31 00:21~03:15 UTC. 유지관리자의 컴퓨터에서 시작. 01:38 협력자의 연락. 자동 탐지가 없었음을 인정.

### W10. Socket. Bitwarden CLI 침해 분석. 2026-04. (4장) [A]
- https://socket.dev/blog/bitwarden-cli-compromised
- 악성 버전의 동작과 받는 쪽의 대처.

### W11. JFrog. Bitwarden CLI 탈취 분석. 2026-04. (4장) [A]
- https://research.jfrog.com/post/bitwarden-cli-hijack/
- 같은 사건의 다른 분석.

### W12. Bitwarden. 공급망 사건 안내. 2026-04. (1장·4장, 당사자 설명) [A]
- https://community.bitwarden.com/t/bitwarden-statement-on-checkmarx-supply-chain-incident/96127
- 4/22 21:57~23:30 UTC 노출. 금고 자료에 접근한 증거는 없다는 설명.

### W13. npm. 설정 문서의 min-release-age 항목. (4장) [A]
- https://docs.npmjs.com/cli/v11/using-npm/config
- min-release-age 설정.

### W14. pnpm. 공급망 보안 문서. (4장) [A]
- https://pnpm.io/supply-chain-security
- 새 버전 기다림 기본 1일.

### W15. Vercel. 2026년 4월 보안 사고 공지. 2026-04-19, 10-16 갱신. (1장·5장, 당사자 설명) [A]
- https://vercel.com/kb/bulletin/vercel-april-2026-security-incident
- 4/19 공지, 10/16 종결 갱신. 침해가 바깥 AI 도구의 허락 증표에서 시작.

### W16. Wiz. Context.ai 허락 증표 침해 분석. 2026-04. (5장) [A]
- https://www.wiz.io/blog/contextai-oauth-token-compromise
- Context.ai의 설명을 옮김: Vercel 직원 적어도 한 명이 넓은 권한을 모두 허용. 주의: Context.ai 자체 공지는 404라 직접 보지 못함.

### W17. Vercel. 민감한 환경 변수 문서. (5장) [A]
- https://vercel.com/docs/environment-variables/sensitive-environment-variables
- 민감 표시한 값은 다시 읽을 수 없음.

### W18. Copy Fail 공개 페이지. 2026-04-29. (6장) [A]
- https://copy.fail/
- 3/23 보고, 4/1 본류 수정, 4/22 CVE, 4/29 공개. 주의: 공격 방법은 싣지 않음.

### W19. CERT-EU. 보안 권고 2026-005. 2026-04-29. (6장) [A]
- https://cert.europa.eu/publications/security-advisories/2026-005/
- 발표 때 수정 꾸러미를 낸 배포판이 없었음. Kubernetes 노드와 CI/CD 러너를 먼저 권고.

### W20. oss-security 메일링 리스트의 Copy Fail 논의. 2026-04-29~05-01. (6장) [A]
- https://www.openwall.com/lists/oss-security/2026/05/01/2
- 4/25에 168개 취약점이 한꺼번에 점수를 받음, 이 건은 7.8. 일부 기업용 커널에서 완화책이 통하지 않는다는 글.

### W21. The Register. 드라이버 개발자 계정 정지 보도. 2026-04-09. (1장·6장) [A]
- https://www.theregister.com/2026/04/09/microsoft_dev_account_deactivations/
- 확인 절차를 마치지 못한 계정의 정지 보도.

### W22. TechCrunch. WireGuard 계정 정지 보도. 2026-04-08. (6장) [A]
- https://techcrunch.com/2026/04/08/wireguard-vpn-developer-cant-ship-software-updates-after-microsoft-locks-account/
- WireGuard 개발자가 Windows용 갱신을 내지 못함.

### W23. WireGuard 메일링 리스트. Windows용 새 버전 공지. 2026-04-10. (6장) [A]
- https://lists.zx2c4.com/pipermail/wireguard/2026-April/009561.html
- 새 버전 공지. 악의나 음모로 볼 일이 아니라는 설명.

### W24. heise. 드라이버 서명 문제 보도. 2026-04. (6장) [A]
- https://www.heise.de/en/news/VeraCrypt-and-WireGuard-Driver-Signing-Troubles-Solution-in-Sight-11250034.html
- 해결 전망 보도.

### W25. Microsoft. 하드웨어 프로그램 계정 확인 공지. 2025-10-01, 2026-04-13 갱신. (6장, 당사자 설명) [A]
- https://techcommunity.microsoft.com/blog/hardware-dev-center/action-required-account-verification-for-windows-hardware-program-begins-october/4455452
- 계정 확인 일정과 4/13 임시 복구 절차.

### W26. VeraCrypt. 배포 기록. (6장) [A]
- https://veracrypt.io/en/Release%20Notes.html
- 1.26.29가 6/9에 나옴.

### W27. GitHub. 병합 대기열 사고 보고. 2026-04-23. (1장·7장, 당사자 설명) [A]
- https://www.githubstatus.com/incidents/zsg1lk7w13cf
- 4/23 16:05~20:43 UTC, 병합 요청 2,092건 영향, 19:38 인지, 19:50 첫 게시.

### W28. GitHub. 가용성에 관한 글. 2026-04-28. (7장, 당사자 설명) [A]
- https://github.blog/news-insights/company-news/an-update-on-github-availability/
- 영향 저장소 658개, 용량 계획을 10배에서 30배로 고침.

### W29. GitHub. 2026년 4월 가용성 보고서. 2026-05-14. (1장·7장, 당사자 설명) [A]
- https://github.blog/news-insights/company-news/github-availability-report-april-2026/
- 4월 장애 10건.

### W30. GitHub. Copilot 개인 요금제 변경. 2026-04-20. (1장·7장, 당사자 설명) [A]
- https://github.blog/news-insights/company-news/changes-to-github-copilot-individual-plans/
- 새 가입 중단, Pro에서 Opus 제거, 5/20 전 환불.

### W31. GitHub. 쓴 만큼 내는 요금으로 전환. 2026-04-27. (7장, 당사자 설명) [A]
- https://github.blog/news-insights/company-news/github-copilot-is-moving-to-usage-based-billing/
- 6/1부터 쓴 만큼 내는 요금. 한도 뒤 저가 모델로 넘어가던 방식이 없어짐.

### W32. GitHub. 개인 요금제 가입 재개. 2026-06-17. (7장, 당사자 설명) [A]
- https://github.blog/changelog/2026-06-17-copilot-individual-plan-sign-ups-are-reopening/
- 6/17 가입 재개.

### W33. TechCrunch. Claude 구독과 바깥 도구 보도. 2026-04-04. (7장) [A]
- https://techcrunch.com/2026/04/04/anthropic-says-claude-code-subscribers-will-need-to-pay-extra-for-openclaw-support/
- 구독 한도를 바깥 도구에 쓰지 못하게 됨.

### W34. Anthropic. 구독으로 Agent SDK 쓰기 안내. 2026-10-30 갱신. (7장, 당사자 설명) [A]
- https://support.claude.com/en/articles/15036540
- 6/15 시행 보류, 그때까지처럼 Agent SDK와 바깥 앱 사용량을 구독 한도에서 셈. 10/7 글은 Agent SDK와 claude -p만 다시 확인. 문서 날짜는 10/30. 4월에 막은 도구가 다시 열렸는지는 확인하지 못함.

### W35. Zed. Anthropic 구독 변경에 관한 글. 2026-05. (7장) [A]
- https://zed.dev/blog/anthropic-subscription-changes
- 같은 정책을 바깥 도구 회사가 설명한 글.

### W36. 한 개발자의 구독 재배치 기록. 2026-04-06. (7장) [A]
- https://braw.dev/blog/2026-04-06-reallocating-100-month-claude-spend/
- 개인이 월 100달러를 다시 나눈 기록.

### W37. Mitchell Hashimoto. Ghostty의 이전 발표. 2026-04-28. (1장·7장·8장, 당사자 설명) [A]
- https://mitchellh.com/writing/ghostty-leaving-github
- 18년 이용자의 이전 발표와 장애 일지. 발표 글은 전날의 큰 장애 전에 작성.

### W38. Cal.com. 비공개 전환 발표. 2026-04-14. (1장·8장, 당사자 설명) [A]
- https://cal.com/blog/cal-com-goes-closed-source-why
- 5년 만의 비공개 전환과 이유.

### W39. Discourse. 공개를 유지한다는 글. 2026-04-16. (8장, 당사자 설명) [A]
- https://blog.discourse.org/2026/04/discourse-is-not-going-closed-source/
- 같은 이유에 반대해 공개를 유지.

### W40. Warp. 공개 소스 전환 발표. 2026-04-28. (8장, 당사자 설명) [A]
- https://www.warp.dev/blog/warp-is-now-open-source
- 4/28 공개 소스 전환.

### W41. GitHub 문서. 저장소 복제하기. (8장) [A]
- https://docs.github.com/en/repositories/creating-and-managing-repositories/duplicating-a-repository
- 저장소 전체 복제 방법.
