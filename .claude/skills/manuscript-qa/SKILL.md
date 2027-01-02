---
name: manuscript-qa
description: Proofreading pass for the integrated manuscript — runs manuscript-ci static checks and the writing-deslop 11-pattern AI-slop review, fixes what they confirm without touching facts or the author's voice, and logs every change. Also runs manuscript-ci check-build on the built EPUB. Invoked by the orchestrator after editor integration (before the Phase 4.5 gate) and again after the EPUB build. Triggers on "교정 패스", "CI 돌려", "deslop", "슬롭 점검", "원고 교정".
---

# Manuscript QA (교정 패스)

editor가 `04_manuscript.md`를 만든 뒤, 수락 게이트(4.5)로 넘기기 전에 한 번 돈다. 목적은 두 가지다. 기계가 잡을 수 있는 결함(중복 문단, 과한 단정어, 빌드 결함)을 사람 눈보다 먼저 잡고, AI가 쓴 글에 흔히 남는 문형(인질 협상식 반전, "X가 아니다. Y다.", 원룸 문장 등)을 걷어낸다. 사실·인용·수치·저자 장면은 이 패스의 대상이 아니다. 그건 fact-checker와 수락 게이트가 본다.

## 1. 원고 CI 정적 점검

```bash
.claude/skills/manuscript-qa/scripts/run_ci.sh check {slug}/04_manuscript.md
```

- 결과는 `{slug}/ci_report.md`에 저장된다. 종료 코드 3은 manuscript-ci가 설치돼 있지 않다는 뜻이다. 그러면 건너뛰고, 건너뛰었다는 사실을 `proofread_log.md`와 완료 보고에 적는다.
- 규칙별로 처리한다.
  - `duplicate-within-file`: 같은 문장·문단이 되풀이된 곳이다. 콜백이나 의도한 반복이 아니면 한쪽을 줄인다.
  - `strong-claim-word`("모두·반드시·유일한·전부·저절로" 등): 권고성 표시다. 근거가 그 강도를 받치지 못하는 문장만 고친다. 표·체크리스트·원문 인용·"~는 아니다" 같은 부정 문맥은 그대로 둔다. 건수를 0으로 만드는 것이 목표가 아니다.
  - 그 밖의 규칙은 메시지를 읽고 판단한다. 오탐이면 로그에 이유를 한 줄 적는다.

## 2. writing-deslop — AI 글 문형 11가지

writing-deslop 스킬을 Skill 도구로 부르거나 그 `SKILL.md`를 찾아 읽는다. 위치는 `~/.claude/skills/writing-deslop/` 또는 플러그인 캐시다. 거기 정의된 11가지 패턴으로 원고 전체를 훑는다. 보통은 장 단위로 끊어 읽는다.

- **기본은 직접 점검이다.** 원고를 외부로 보내지 않는다.
- **`--jev`(TypeSafe 트리아지)는 기본으로 쓰지 않는다.** `--jev`는 문단을 외부 API로 보낸다. 두 조건이 모두 맞을 때만 쓴다. 첫째, 사용자가 이 세션에서 외부 전송을 명시적으로 허락했다. 둘째, 원고의 비식별 검토가 끝났다. 여기에 `TYPESAFE_API_KEY`가 이미 환경에 있어야 한다. 쓰면 로그에 "Jev 사용: 사용자 허락 {날짜}"를 남긴다. 기밀·미공개 내용이 섞일 수 있는 원고를 외부 서비스로 보내지 않기 위해서다. 키는 파일이나 대화에 쓰지 않는다.
- 찾은 것은 후보로 다루고, 판결로 삼지 않는다. 잘 다듬어진 책 원고에서는 대부분이 오탐이다. 흔한 오탐은 세 가지다.
  - 요약 문장에 걸린 p5
  - 원문 인용 안의 문형
  - 진짜 질문 뒤에 실제 분석이 이어지는 경우
- 고칠 때는 활성 프로필(`profiles/{genre}/voice.md`)의 문체를 지킨다. tech-book의 평어체, 질문으로 열고 바로 답하는 구성, 장당 대구 상한처럼 프로필이 허용한 장치는 슬롭으로 보지 않는다.
- 고치는 곳은 두 군데다.
  - `04_manuscript.md`
  - 그 문장의 원천: `chapters/{NN}_final.md`, 또는 editor가 부속 원고를 따로 둔 경우 그 파일
  
  둘 다 고쳐야 재통합 때 수정이 사라지지 않는다.

## 2.5 문장 호흡 다듬기 (tech-book, v2.4.4)

tech-book에서는 앞 단계에서 writing-deslop을 건너뛰어도 이 절차를 진행한다. editor는 초고의 말투와 근거를 보존하며 `profiles/tech-book/voice.md` §8을 적용한다. 뜻 대조는 새 컨텍스트의 fact-checker가 맡는다.

**선별할 문단 찾기.** 통합 원고에서 서문, 본문, 맺음말, 부록 설명을 함께 읽는다. 아래 명령으로 자주 되풀이되는 표현의 줄 번호를 찾을 수 있다. 인용·코드·양식까지 검색되므로 산문만 추린다. 검색 결과가 없어도 명사 나열, 주체 전환, 같은 말이 겹치는 문장, 설명 없는 비유를 직접 읽는다.

```bash
grep -nE ' (것이다|것입니다|셈이다|셈입니다)([.!?]|$)|자리|빈칸|이것|그것|이 장에서 살펴|답은 간단' "{slug}/04_manuscript.md"
```

1. **다듬기 (editor).** 장을 고치기 전에 `chapters/{NN}_final.md`를 `{slug}/_polish/{NN}_before.md`로 복사한다. 재교정이면 회차별로 별도 보관한다. 서문 등 부속 원고는 해당 원천과 고유한 이름을 쓴다. 아래 명령의 파일 경로도 실제 원천과 백업에 맞춘다. 삽화 계획이 없으면 `--anchors`와 그 인자를 생략한다. 합본에만 있는 부분은 해당 구간을 보관하고 재통합 뒤에도 반영됐는지 본다.
   - 앞뒤 문단에서 주체·대상·동작을 확인한다. 예고·반복 요약을 덜고, 명사를 동사로 풀고, 주체나 판단이 바뀌면 문장을 나눈다. 연결할 때 새 인과가 생기지 않아야 한다. 실제 위치·계산·전망·전언은 보존한다. §8-8의 예를 참고한다.
   - 산문 문단 안에서만 고친다. 문단 수·순서, 제목·표·그림·목록·인용·코드·양식, 링크·각주·근거 표시·삽화 위치는 유지한다. 단어 일괄 치환과 목표 건수는 없다. §8-5·§8-6이 우선이다.
2. **기계 대조.**
   ```bash
   python3 .claude/skills/manuscript-qa/scripts/polish_check.py {slug}/_polish/{NN}_before.md {slug}/chapters/{NN}_final.md \
     --anchors {slug}/illustrations/plan.json --pairs {slug}/_polish/{NN}_pairs.md
   ```
   종료 코드 1이면 표시된 항목(숫자, 근거 표시, 표·그림 줄, 고유명, 인용, 금지어, 삽화 anchor)을 원래대로 돌리고 다시 돌린다. "강조 부사 증가"는 경고다. 3번에서 문장마다 본다.
3. **뜻 대조 (fact-checker, 새 컨텍스트).** `{NN}_pairs.md`의 [원문]/[수정본] 짝을 읽고 뜻이 바뀐 문장만 원문 쪽으로 되돌린다. 기준은 다음과 같다.
   - 연구 결과의 내용·범위·주체가 바뀌었는가. 누구의 주장인지 빠졌는가. 한 연구의 결과를 여러 연구 공통으로 묶었는가.
   - 추론·제안을 단정으로 키웠는가("~기 쉽다"→"~한다", "반드시", "정확히", "자연스럽게 ~된다", "비로소").
   - 원문에 없는 사실·기간·대사·감정·저자의 속마음이 들어갔는가. 저자 1인칭 문장은 저자 사실 출처와 대조한다.
   - 근거 표시가 빠지거나 다른 문장으로 옮겨 갔는가. "이 책의 추론"이 "내 추론"이 되었는가.
   - 장·표·그림 참조, 규칙의 숫자 조건, 직접 인용의 뜻과 화자가 바뀌었는가.
   - 동사로 풀면서 행위 주체나 승인 권한이 바뀌었는가? 조사 응답과 실제 측정, 계획과 실행, 추정과 확정을 바꿔 쓰지 않았는가?
   - 대조 파일에 빠질 수 있는 여러 줄 문단·강조로 시작하는 문단은 원천의 전후 차이로 직접 확인한다. 문제가 없는 수정만 남긴다.
4. editor가 확정된 원천에서 `04_manuscript.md`를 다시 만든다. 재통합한 원고에서 같은 검색을 반복하고, 수정한 대목과 유지한 용례가 의도대로 남았는지 대조한다. `_polish/`는 지우지 않고 남긴다(다음 판에서 같은 대조를 다시 할 수 있게).

외부 모델이나 사람이 다듬은 원고를 받아 넣을 때도 같은 1~4를 쓴다. 받은 파일이 EPUB에서 뽑은 것이라면 목록·굵은 글씨·표 제목·상자가 풀려 있으니, 산문 문단만 받고 구조는 원고 쪽을 따른다.

## 2.6 외부 모델 다듬기: 젠스파크 Gemini (선택, v2.4.6)

§2.5의 1번(다듬기)을 editor 대신 젠스파크 Gemini에게 맡기는 방식이다. 2~4번(기계 대조·뜻 대조·재통합)은 그대로 한다. 원고 파일을 외부 서비스로 보내므로 **저자가 그 책에 대해 허락했을 때만** 쓴다. 허락은 매니페스트 `"external_polish": "genspark-gemini"`로 남기거나, 저자가 이 세션에서 "Gemini로 다듬어" 같이 직접 말한 경우다. 개인정보·인증정보·미공개 사업정보가 섞인 원고는 보내지 않는다.

준비(한 번): `gsk`(젠스파크 CLI) 로그인과 `jq`. 채널은 스크립트가 `gsk genteam dm --op list --server_slug genspark`에서 이름이 "Gemini"인 DM을 찾는다. 다른 채널을 쓰려면 `GEMINI_DM_CHANNEL_ID`를 둔다.

대상은 산문이 있는 원천 파일이다: `chapters/{NN}_final.md`, 서문·맺음말·부록·저자 소개 같은 부속 원고(`parts/*.md` 등). 판권·참고문헌·도구 양식만 있는 파일은 보내지 않는다.

장마다(여러 장은 백그라운드로 2~3개씩 나눠 돌린다):

```bash
Q=.claude/skills/manuscript-qa/scripts
mkdir -p {slug}/_polish
cp {slug}/chapters/{NN}_final.md {slug}/_polish/{NN}_before.md
$Q/gemini_polish.sh {slug}/_polish/{NN}_before.md {slug}/_polish/{NN}_gemini.md          # 보내고 · 기다리고 · 받기
python3 $Q/polish_merge.py {slug}/_polish/{NN}_before.md {slug}/_polish/{NN}_gemini.md \
  {slug}/chapters/{NN}_final.md --report {slug}/_polish/{NN}_merge.json                    # 산문만 받아 넣기
python3 $Q/polish_check.py {slug}/_polish/{NN}_before.md {slug}/chapters/{NN}_final.md \
  --anchors {slug}/illustrations/plan.json --pairs {slug}/_polish/{NN}_pairs.md            # §2.5의 2번
```

- `gemini_polish.sh`는 지시문 `gemini_polish_prompt.md`(산문만, 문단 수 유지, 숫자·근거 표시·굵은 글씨 유지, 사실·세기 추가 금지, 엠 대시·금지어)를 붙여 보낸다. Gemini는 진행 안내를 먼저 보내고 파일을 나중에 붙이므로, 첨부가 달린 응답이 올 때까지 기다린다(기본 20분, `GEMINI_MAX_WAIT`). 종료 코드 3은 `gsk`·`jq`가 없다는 뜻이다. 이 단계를 건너뛰고 §2.5를 editor가 한다.
- `polish_merge.py`는 받은 파일과 원본을 블록 단위로 맞춰 산문 문단만 받는다. 제목·표·그림·HTML은 언제나 원본을 두고, 목록·인용 상자는 줄 수가 같을 때만 받는다. 풀린 굵은 글씨는 되살린다. `unaligned`나 `LOWSIM`이 나오면 그 문단을 열어 보고 원본을 둘지 정한다.
- 이어서 §2.5의 3번(새 컨텍스트 fact-checker의 뜻 대조)을 반드시 한다. 외부 모델은 강조 부사("완전히·전혀·가장"), 판단 덧붙이기("관행처럼"), 화자의 말 바꾸기("말했다"→"털어놓았다")를 자주 넣는다. 2026-12 axedu에서 약 24곳, ax-hr에서 약 17곳을 되돌렸다. 반대 방향의 과잉도 있다. 2026-12 한 책에서는 문장 수가 1,109에서 858로 줄고 연결 어미 4개 이상 문장이 5에서 32로 늘어 수락 게이트 (d)가 BLOCK했다. 병합 뒤 연결 어미 4개 이상 문장 수를 다듬기 전과 비교하고, 늘었으면 v1 마침표 자리에서 나눈다.
- `proofread_log.md`의 문장 호흡 줄에 "다듬기: Gemini(젠스파크) {날짜}, 허락 근거"를 적는다.

## 3. 기록

`{slug}/proofread_log.md`에 한 파일로 append한다.

```markdown
## 교정 패스 — {날짜} (04_manuscript.md sha256 앞 12자리: 전 → 후)
- CI: {규칙별 건수} → 고친 곳 N, 그대로 둔 곳 M(이유 요약)
- deslop: 후보 N(직접 점검 / Jev), 확정 K — 장·패턴·전후 한 줄씩
- 문장 호흡 다듬기: 장별 다듬은 문단 N, 기계 대조 되돌림 M, 뜻 대조 되돌림 K(유형별)
- tech-book 선별 교정에서 대표적인 수정·유지·보류 사례와 이유(해당할 때만), 재통합 확인 결과
- 건너뛴 도구와 이유
```

수정이 끝나면 수락 게이트가 이 로그를 읽는다. 교정 패스는 사실을 바꾸지 않는다. 문형을 고치다가 문장의 주장이 달라질 것 같으면 고치지 말고 로그에 "보류"로 남긴다.

## 4. 빌드 뒤 점검 (Phase 5)

EPUB을 빌드한 뒤 한 번 더 돌린다.

```bash
.claude/skills/manuscript-qa/scripts/run_ci.sh check-build {책-제목}-v{version}.epub
```

- `No build findings.`가 기준이다. 결함이 나오면 editor가 원인(원고의 마크다운이나 빌드 설정)을 고치고 같은 버전으로 다시 빌드한다. 이 단계의 수정은 마크다운 구문으로 한정하고 문장은 바꾸지 않는다. 수정은 `proofread_log.md`에 append한다. 두 번 고쳐도 남으면 사용자에게 묻는다.
- 흔한 원인은 `[라벨](날짜 문구)`처럼 대괄호 바로 뒤에 괄호가 붙어 링크로 해석되는 경우다. 대괄호와 괄호 사이를 한 칸 띄우면 된다.
