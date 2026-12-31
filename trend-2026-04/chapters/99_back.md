## 맺음말

4월의 기록을 끝까지 읽고 나서 뜻밖에 먼저 든 인상은 회사들의 솔직함이었다. 코딩 도구가 나빠진 까닭을 만든 회사가 직접 털어놓았고, 뚫린 유지관리자는 자기 컴퓨터가 시작점이었다고 밝혔으며, 병합을 망가뜨린 회사도 자기 감시가 놓친 일을 고객이 먼저 알려 주었다고 적었다. 이처럼 빌려 준 쪽의 이야기는 꽤 상세히 남아 있다.

반면 빌려 쓰는 쪽의 이야기는 찾아보기 어려웠다. 이 책을 쓰며 살핀 자료 가운데 그날 일이 얼마나 막혔는지, 무엇으로 버텼는지, 어디에서 결국 떠났는지를 적은 글은 드물었고 하시모토의 일지가 유독 눈에 띈 것도 그래서다. 이 책의 표들이 그런 기록의 첫 줄이 될 수 있다면 좋겠다. 거창한 보고서일 필요 없이 달력에 친 X 하나, 버전 번호 옆의 한 문장만으로도 다음 사람에게는 훌륭한 단서가 된다.

이 책이 답하지 못한 것들도 솔직히 남겨 둔다. 하루를 기다리는 규칙이 실제로 얼마나 많은 사고를 막는지 집계한 숫자는 찾지 못했고, 반나절 이사 연습의 효과 역시 가상의 팀에 대어 설명했을 뿐 실제 팀에서 검증한 것은 아니다. 작은 도구가 받아 간 넓은 권한을 끊었을 때 일이 얼마나 불편해지는지도 저마다 겪어 보아야 안다. 직접 써 보고 맞지 않는 칸은 과감히 지워도 좋다.

다음 달에도 누군가의 도구는 바뀌고, 뚫리고, 멈출 것이다. 그날 아침에 놀라는 일까지 막을 방법은 없지만, 놀란 다음에 펼칠 종이 한 장은 오늘 만들어 둘 수 있다.

---

## 참고문헌

괄호 안은 그 자료를 쓴 장이다. 회사가 자기 일을 설명한 글에는 "당사자 설명"이라고 적었다. 웹 문서는 2026년 12월에 읽은 내용을 따랐다.

### 도구와 모델이 달라진 일

1. Anthropic. 코딩 도구 품질 저하 경위서. 2026-04-23. (1장·2장, 당사자 설명) [원문 보기](https://www.anthropic.com/engineering/april-23-postmortem)
2. Anthropic. Claude Code 설치 문서. (2장) [원문 보기](https://code.claude.com/docs/en/setup)
3. Anthropic. Claude Code 모델 설정 문서. (3장) [원문 보기](https://code.claude.com/docs/en/model-config)
4. Anthropic. Claude Opus 4.7 소개. 2026-04. (3장, 당사자 설명) [원문 보기](https://www.anthropic.com/news/claude-opus-4-7)
5. Simon Willison. 토큰 수 비교. 2026-04-20. (3장) [원문 보기](https://simonwillison.net/2026/Apr/20/claude-token-counts/)
6. Simon Willison. 시스템 프롬프트의 변화. 2026-04-18. (3장) [원문 보기](https://simonwillison.net/2026/Apr/18/opus-system-prompt/)
7. OpenRouter. Opus 4.7의 토큰 계산과 비용. 2026-04-27. (3장, 자기 서비스 자료) [원문 보기](https://openrouter.ai/blog/insights/opus-47-tokenizer-analysis/)
8. Moonshot AI. Kimi Vendor Verifier. 2026-04. (3장, 당사자 설명) [원문 보기](https://www.kimi.com/blog/kimi-vendor-verifier)

### 공급망과 연결이 뚫린 일

9. axios 유지관리자. 공급망 침해 경위서. 2026-04-02. (1장·4장, 당사자 설명) [원문 보기](https://github.com/axios/axios/issues/10636)
10. Socket. Bitwarden CLI 침해 분석. 2026-04. (4장) [원문 보기](https://socket.dev/blog/bitwarden-cli-compromised)
11. JFrog. Bitwarden CLI 탈취 분석. 2026-04. (4장) [원문 보기](https://research.jfrog.com/post/bitwarden-cli-hijack/)
12. Bitwarden. 공급망 사건 안내. 2026-04. (1장·4장, 당사자 설명) [원문 보기](https://community.bitwarden.com/t/bitwarden-statement-on-checkmarx-supply-chain-incident/96127)
13. npm. 설정 문서의 min-release-age 항목. (4장) [원문 보기](https://docs.npmjs.com/cli/v11/using-npm/config)
14. pnpm. 공급망 보안 문서. (4장) [원문 보기](https://pnpm.io/supply-chain-security)
15. Vercel. 2026년 4월 보안 사고 공지. 2026-04-19, 10-16 갱신. (1장·5장, 당사자 설명) [원문 보기](https://vercel.com/kb/bulletin/vercel-april-2026-security-incident)
16. Wiz. Context.ai 허락 증표 침해 분석. 2026-04. (5장) [원문 보기](https://www.wiz.io/blog/contextai-oauth-token-compromise)
17. Vercel. 민감한 환경 변수 문서. (5장) [원문 보기](https://vercel.com/docs/environment-variables/sensitive-environment-variables)

### 수정이 늦게 온 일

18. Copy Fail 공개 페이지. 2026-04-29. (6장) [원문 보기](https://copy.fail/)
19. CERT-EU. 보안 권고 2026-005. 2026-04-29. (6장) [원문 보기](https://cert.europa.eu/publications/security-advisories/2026-005/)
20. oss-security 메일링 리스트의 Copy Fail 논의. 2026-04-29~05-01. (6장) [원문 보기](https://www.openwall.com/lists/oss-security/2026/05/01/2)
21. The Register. 드라이버 개발자 계정 정지 보도. 2026-04-09. (1장·6장) [원문 보기](https://www.theregister.com/2026/04/09/microsoft_dev_account_deactivations/)
22. TechCrunch. WireGuard 계정 정지 보도. 2026-04-08. (6장) [원문 보기](https://techcrunch.com/2026/04/08/wireguard-vpn-developer-cant-ship-software-updates-after-microsoft-locks-account/)
23. WireGuard 메일링 리스트. Windows용 새 버전 공지. 2026-04-10. (6장) [원문 보기](https://lists.zx2c4.com/pipermail/wireguard/2026-April/009561.html)
24. heise. 드라이버 서명 문제 보도. 2026-04. (6장) [원문 보기](https://www.heise.de/en/news/VeraCrypt-and-WireGuard-Driver-Signing-Troubles-Solution-in-Sight-11250034.html)
25. Microsoft. 하드웨어 프로그램 계정 확인 공지. 2025-10-01, 2026-04-13 갱신. (6장, 당사자 설명) [원문 보기](https://techcommunity.microsoft.com/blog/hardware-dev-center/action-required-account-verification-for-windows-hardware-program-begins-october/4455452)
26. VeraCrypt. 배포 기록. (6장) [원문 보기](https://veracrypt.io/en/Release%20Notes.html)

### 서비스가 멈추고 규칙이 바뀐 일

27. GitHub. 병합 대기열 사고 보고. 2026-04-23. (1장·7장, 당사자 설명) [원문 보기](https://www.githubstatus.com/incidents/zsg1lk7w13cf)
28. GitHub. 가용성에 관한 글. 2026-04-28. (7장, 당사자 설명) [원문 보기](https://github.blog/news-insights/company-news/an-update-on-github-availability/)
29. GitHub. 2026년 4월 가용성 보고서. 2026-05-14. (1장·7장, 당사자 설명) [원문 보기](https://github.blog/news-insights/company-news/github-availability-report-april-2026/)
30. GitHub. Copilot 개인 요금제 변경. 2026-04-20. (1장·7장, 당사자 설명) [원문 보기](https://github.blog/news-insights/company-news/changes-to-github-copilot-individual-plans/)
31. GitHub. 쓴 만큼 내는 요금으로 전환. 2026-04-27. (7장, 당사자 설명) [원문 보기](https://github.blog/news-insights/company-news/github-copilot-is-moving-to-usage-based-billing/)
32. GitHub. 개인 요금제 가입 재개. 2026-06-17. (7장, 당사자 설명) [원문 보기](https://github.blog/changelog/2026-06-17-copilot-individual-plan-sign-ups-are-reopening/)
33. TechCrunch. Claude 구독과 바깥 도구 보도. 2026-04-04. (7장) [원문 보기](https://techcrunch.com/2026/04/04/anthropic-says-claude-code-subscribers-will-need-to-pay-extra-for-openclaw-support/)
34. Anthropic. 구독으로 Agent SDK 쓰기 안내. 2026-10-30 갱신. (7장, 당사자 설명) [원문 보기](https://support.claude.com/en/articles/15036540)
35. Zed. Anthropic 구독 변경에 관한 글. 2026-05. (7장) [원문 보기](https://zed.dev/blog/anthropic-subscription-changes)
36. 한 개발자의 구독 재배치 기록. 2026-04-06. (7장) [원문 보기](https://braw.dev/blog/2026-04-06-reallocating-100-month-claude-spend/)

### 떠나고, 닫고, 연 일

37. Mitchell Hashimoto. Ghostty의 이전 발표. 2026-04-28. (1장·7장·8장, 당사자 설명) [원문 보기](https://mitchellh.com/writing/ghostty-leaving-github)
38. Cal.com. 비공개 전환 발표. 2026-04-14. (1장·8장, 당사자 설명) [원문 보기](https://cal.com/blog/cal-com-goes-closed-source-why)
39. Discourse. 공개를 유지한다는 글. 2026-04-16. (8장, 당사자 설명) [원문 보기](https://blog.discourse.org/2026/04/discourse-is-not-going-closed-source/)
40. Warp. 공개 소스 전환 발표. 2026-04-28. (8장, 당사자 설명) [원문 보기](https://www.warp.dev/blog/warp-is-now-open-source)
41. GitHub 문서. 저장소 복제하기. (8장) [원문 보기](https://docs.github.com/en/repositories/creating-and-managing-repositories/duplicating-a-repository)

### 이어 읽을 책

- 김상기, 「에이전트와 함께 일한 뒤에 남는 일」: 내가 만든 에이전트를 점검하고, 바꾸고, 내리는 법
- 김상기, 「에이전트 성적표」: 평가 문항과 합격선을 제대로 갖추고 싶을 때
