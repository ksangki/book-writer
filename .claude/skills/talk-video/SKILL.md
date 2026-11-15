---
name: talk-video
description: Phase 6 — turn the book's presentation deck into a narrated ~11-minute summary talk video, the same way every time. Writes a per-slide narration script from the accepted manuscript (no "쉽게 말하면" analogies), records it (edge-tts Hyunsu by default, free and keyless; ElevenLabs optional), captures the slides, animates restrained slide transitions (push within a chapter, accent-color wipe between chapters, part-divider cards with a soft chime), mixes a quiet ducked pad, and outputs talk/talk.mp4 + talk.srt + talk.jpg for the web edition next to the opening video. Triggers on "발표 영상", "내레이션 발표", "발표자료로 영상", "요약 발표 영상", "talk video".
---

# 발표 영상 (talk video)

발표자료(`site/presentation/index.html`)를 내레이션과 함께 넘기는 약 11분짜리 요약 발표 영상이다. 오프닝 영상(showreel, 60~90초)과 역할이 다르다. 오프닝은 책의 인상을 남기고, 발표 영상은 책의 논지를 장 순서대로 말로 전한다. 「코드 너머의 리더」에서 처음 만들었고(2026-11), 그 규칙을 이 스킬로 고정했다.

## 언제

Phase 6에서 `site-builder`(발표자료)와 오프닝 영상이 끝난 뒤 매번 만든다. 발표자료가 없으면 만들지 않는다. 내레이션 엔진이 막히면(네트워크·크레딧) 원고까지만 만들고 완료 보고에 적는다.

## 순서

```bash
B={slug 폴더}; S=~/source/github/book-writer-harness/.claude/skills/talk-video/scripts
# 1. 원고: 에이전트가 talk/script.json과 talk/발표원고.md를 쓴다(아래 "원고 규칙")
# 2. 녹음 → 계획 → 캡처 → 믹스 (몇 분)
uv run --no-project --with edge-tts --with numpy --with pillow python $S/talk_video.py $B --steps voice,plan,capture,mix
# 3. 렌더(11분 영상에 수십 분, 백그라운드로) → 마감
uv run --no-project --with edge-tts --with numpy --with pillow python $S/talk_video.py $B --steps render,finish
```

산출물은 `{slug}/talk/`에 남는다: `talk.mp4`(웹용 crf 25), `talk.srt`·`talk.vtt`, `talk.jpg`(포스터), `발표원고.md`, `script.json`, 작업 폴더 `motion/`(showreel 엔진 프로젝트), `audio/vo/`(줄마다 녹음과 문장 시각).

웹판에 싣는다: `talk.mp4`·`talk.jpg`를 `site/media/`로 복사하고, 자막 `talk.vtt`(finish 단계가 만든다)도 함께 복사한다. 매니페스트 `web_videos`에 오프닝 다음 항목으로 넣고 웹을 다시 빌드한다.

```json
{"src": "media/talk.mp4", "poster": "media/talk.jpg", "track": "media/talk.vtt", "caption": "발표 영상 (11분, 슬라이드 29장 요약) · 내레이션 음성: Microsoft Edge 읽어 주기(ko-KR-Hyunsu)", "label": "발표 영상"}
```

## 원고 규칙 (`talk/script.json`)

- 줄 하나가 슬라이드 하나다. `id`는 발표자료 슬라이드 번호(`s07`), 순서대로. 부 구분 슬라이드(`class="slide div"`)는 줄을 두지 않는다. 도구가 그 앞뒤 사이에 3초짜리 화면으로 끼운다. 45장 덱이면 대개 28~32장을 쓴다.
- `ch`: 장 표시. 여는 부분 `"O"`, 장 `"1"`~`"N"`, 맺음 `"C"`. `ch`가 바뀌는 곳에 장 전환이 걸리므로 정확해야 한다.
- `text`(자막)와 `tts`(읽을 문장)는 문장 수가 같아야 한다. 문장은 `.`·`?`·`!`로 끝낸다. 오독 우려가 있는 숫자·약어만 `tts`에서 한글로 푼다.
- **장·부 번호는 `tts`에서 한자어로 적는다**: "1장" → "일장", "6장" → "육장", "16장" → "십육장", "7부" → "칠부"처럼 띄우지 않고 붙여 쓴다(띄우면 "이 장"이 "this chapter"처럼 읽힌다, 2026-11-15 저자 지적). 숫자 그대로 두면 Hyunsu가 "여섯 장"처럼 고유어로 읽는다(2026-11 저자 지적). 매수를 뜻하는 "카드 2장"은 "두 장"으로 둔다.
- 분량: `tts` 공백 제외 3,600~3,900자(Hyunsu 기준 약 11분).
- 발표자료의 "쉽게 말하면" 비유는 읽지 않는다. 2026-11 저자가 "쉽게 말하면은 내레이션에 안 넣으면 좋겠다"고 했다. 화면의 비유 상자는 그대로 둔다.
- 사실·수치는 슬라이드와 수락된 원고에 있는 것만 쓴다. 출처 성격(벤더 보고서, 자기 응답 등)과 근거/이 책의 제안 구분을 말로도 살린다. 저자 경험을 지어내지 않는다. 엠대시 금지, 아라비아 숫자, "재다" 대신 "측정".
- 첫 줄은 "안녕하세요. {제목}, {부제}를 소개합니다."로 열고, 마지막 줄은 웹에서 읽을 수 있다는 정도로 닫는다(주소는 읽지 않는다).

## 화면·소리 규칙 (`scripts/scenes.js`, `talk_video.py`)

- 글자가 읽히는 것이 먼저다. 머무는 동안은 1.2% 이하로 아주 느리게 당긴다. 켄 번스 확대·3D 넘김은 쓰지 않는다(글자가 흔들려 읽기 나쁘다).
- 같은 장 안: 오른쪽에서 140px 밀려 들어옴(0.55초). 장이 바뀔 때: 강조색 세로선이 닦음(0.8초). 부 구분: 바탕색에서 떠오르며 3.5% 확대에서 가라앉음(3초), 차임 -24dB 한 번. 처음은 페이드, 끝은 바탕색으로 닫음. 색은 매니페스트 `theme.deck`의 `bg`·`accent`.
- 말은 전환 뒤 0.25초(첫 장면 0.35초)에 시작하고, 끝난 뒤 0.55초 머문다. 슬라이드가 넘어갈 때 소리가 뚝 끊기지 않게 아주 작은 배경 패드(-27dB, 말할 때 덕킹)를 깐다. 2026-11 저자가 "넘길 때 약간 뚝 끊기는 느낌"을 짚어 넣었다.
- 음량 -16 LUFS(말 중심 영상).
- 캡처는 1440×810 뷰포트에 배율 4/3으로 찍는다. 1920 폭에서 찍으면 덱의 반응형 레이아웃이 달라진다. 표지의 "1시간 발표"는 "N분 요약 발표"로 바꿔 찍는다.

## 내레이션 엔진

| engine | voice | 비용 | 비고 |
|---|---|---|---|
| `edge`(기본) | `ko-KR-HyunsuMultilingualNeural` | 무료, 키 없음 | 2026-11 저자가 샘플 비교로 골랐다. 문장마다 말한 시각을 같이 주므로 받아쓰기 없이 자막이 맞는다. 비공식 엔드포인트라 막힐 수 있고, 원고가 Microsoft 서버로 간다 |
| `eleven` | ElevenLabs 보이스 ID(예: Brian `nPczCjzI2devNBz1zQrb`) | 11분에 약 3,900자 | 무료 요금제는 월 1만 자라 한 권도 빠듯하다. showreel `eleven.py`를 쓴다(키는 출력하지 않는다) |

바뀐 줄만 다시 녹음한다(`audio/vo/{id}.json`의 해시). 웹 캡션에 쓴 음성 엔진을 밝힌다.

## 확인

- `talk_video.py`가 끝에 길이·크기·섬광 점검 결과를 찍는다. 섬광 ✗가 있으면 고친다.
- `contact_sheet.py --video talk/talk.mp4 --every 20`으로 시트를 만들어 직접 본다. 장 전환·부 구분 위치가 원고 `ch`와 맞는지, 표지 라벨이 바뀌었는지.
- Claude는 소리를 들을 수 없다. 음성·이음새·차임 크기는 저자에게 들어 봐 달라고 한다.
