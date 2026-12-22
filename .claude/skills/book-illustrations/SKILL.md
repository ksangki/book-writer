---
name: book-illustrations
description: Phase 5 — give every chapter one imagined-scene illustration, the same way every time. An agent writes {slug}/illustrations/plan.json (anchor paragraph, caption, alt, scene) from the accepted manuscript; illustrations.py draws each with the local Codex CLI image generation (cover-design/scripts/codex_image.sh, parallel), falling back to Genspark `gsk img` (gsk_image.sh) when Codex fails, crops to 1400×933 JPEG, builds a contact sheet for visual review, and inserts the 삽화 lines with the fixed fiction notice into 04_manuscript.md before the EPUB build. Triggers on "삽화", "일러스트", "장마다 그림", "Codex로 삽화", "젠스파크로 삽화".
---

# 삽화 (장마다 한 점)

본문 그림(Phase 4.2 SVG 도식)은 자료를 보여 주고, 삽화는 그 장의 장면을 보여 준다. 시리즈 앞 책들은 삽화를 저자가 따로 요청해 Phase 7에서 넣었고, 2026-11 자율 모드로 만든 두 권에는 한 점도 없었다. 저자가 "삽화가 하나도 없구나, Codex한테 시키면 되는데"라고 짚어 Phase 5의 표준 단계로 올렸다.

## 언제

Phase 4.5 수락 뒤, Phase 5에서 표지와 함께 그린다(둘 다 Codex 이미지 생성이고 시간이 걸리므로 백그라운드로 동시에). EPUB 빌드 전에 원고에 넣는다. 장르별 기본값: tech-book·practical·essay는 장마다 1점, narrative는 계획이 정한 장면만. 그리는 도구는 `--engine`(또는 `BOOK_IMAGE_ENGINE`)으로 정한다. 기본 `auto`는 로컬 Draw Things(`local-image` 스킬, 무료, 한 장 20~30초, 그림이 맥 밖으로 나가지 않음)를 먼저 쓰고, 앱이나 API 서버가 꺼져 있으면 Codex를, 실패하면(미설치·기능 꺼짐·구독 해지 403 등) 같은 지시문으로 젠스파크 `gsk img`(`cover-design/scripts/gsk_image.sh`, 모델 `GSK_IMAGE_MODEL` 기본 `gpt-image-2.5`, 3:2)로 다시 그린다. 한 장 30초~1분이다. 지시문은 화풍과 장면 묘사뿐이지만 외부 서버로 가므로 사내 이름·실명·수치를 넣지 않는다. 두 도구가 모두 없으면 건너뛰고 완료 보고에 적는다.

## 순서

```bash
B={slug 폴더}; S=~/source/github/book-writer-harness/.claude/skills/book-illustrations/scripts
# 1. 계획: 에이전트가 $B/illustrations/plan.json을 쓴다(아래 규칙). 원고는 고치지 않는다
# 2. 그리기: 한 장 3~4분, 4장씩 동시(run_in_background)
python3 $S/illustrations.py draw $B --jobs 4            # Draw Things → Codex → gsk. 하나만: --engine drawthings
# 3. 보기: 접촉 시트를 Read로 직접 본다. 글자·로고·손가락·실존 인물 닮음이 보이면 그 장만 지우고 다시 그린다
python3 $S/illustrations.py sheet $B          # → illustrations/sheet.jpg
rm $B/illustrations/ch04.jpg $B/illustrations/raw/ch04*; python3 $S/illustrations.py draw $B --only ch04
# 4. 넣기: anchor 문단 뒤에 삽화 줄(이미 있으면 건너뜀). 고유하지 않은 anchor가 있으면 종료 코드 1
python3 $S/illustrations.py insert $B
```

그다음 EPUB을 빌드하고, Phase 6에서 `site/media/illustrations/`로 복사된 것을 웹판·덱·오프닝 영상이 쓴다. EPUB 빌드는 원고의 `illustrations/` 상대 경로를 그대로 읽는다.

## plan.json 규칙

```json
{"items": [{"file": "ch01.jpg", "anchor": "본문 문단의 첫 25~40자", "caption": "한 문장.", "alt": "그림에 보이는 것만", "scene": "English scene, 2-4 sentences"}]}
```

- **anchor**: 삽화를 바로 뒤에 둘 산문 문단의 첫 글자들. 원고에서 그 글자로 시작하는 문단이 정확히 한 곳이어야 한다. 표·그림·제목 줄은 안 된다.
- **caption**: 그 장의 핵심 장면 한 문장. 원고에 있는 사실·장면 범위만. 도구가 "상상으로 그린 장면으로, 특정 인물이나 조직이 아니다."를 붙인다.
- **alt**: 보이는 것만(cross-review 규칙과 같다).
- **scene**: 인물 수·행동·소품·구도만. 화풍(해 질 녘 사무실, 남색 저녁빛과 따뜻한 스탠드 조명, 사진풍, 읽히는 글자·로고·실존 인물·랜드마크 금지)은 도구의 기본 화풍이 붙인다. 책마다 화풍을 바꾸려면 `"style"`에 한 문단을 쓴다.
- **init**(선택): 저자가 준 배경 그림이나 마음에 든 삽화를 바탕으로 다시 그리려면 plan 최상위나 항목에 `"init": "bg.jpg"`(illustrations/ 기준)와 `"strength": 0.95`를 둔다. Draw Things만 받으므로 init이 있으면 다른 도구로 넘어가지 않는다. 이 모델은 0.85 아래면 거의 그대로 나오고, 0.93은 빛만, 0.97은 화면·소품까지 새로 그린다.
- 장마다 구도·인원·장소·시간대를 바꿔 서로 다른 그림으로 보이게 한다. 로봇이나 사람 모양의 AI는 그리지 않는다.

## 확인

- 접촉 시트를 직접 본다. 화면·종이에 읽히는 글자, 로고, 이상한 손, 실존 인물처럼 보이는 얼굴이 있으면 다시 그린다.
- 원고의 `![삽화.` 수가 plan의 항목 수와 같고, 삽화 줄 앞뒤가 빈 줄인지 본다. 붙어 있으면 pandoc이 그림으로 인식하지 못한다.
- 판권에 생성 이미지 고지가 있는지 본다(cross-review의 판권 규칙). 예: "삽화는 OpenAI 이미지 모델(Codex CLI)로 생성한 상상 장면이다." 젠스파크로 그렸으면 "장마다 실린 삽화 N점은 Genspark 이미지 생성 기능(gpt-image-2.5 모델)으로 그린 상상 장면이다." `draw`의 출력 줄 `✓ ch01.jpg (gsk)`에서 실제로 쓴 도구를 확인해 고지를 맞춘다.
