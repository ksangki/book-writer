---
name: local-image
description: Draw book covers and illustrations for free on this Mac with the local Draw Things app (FLUX.2 [klein] 4B, Apache 2.0) through its HTTP API — nothing leaves the machine and no credits are spent. drawthings_image.py does text-to-image and image-to-image (restyle from an author-supplied background or an earlier illustration), cover_title.sh lays the Korean title, subtitle and author over a text-free background. book-illustrations uses it as the first engine. Triggers on "로컬 모델로 그려", "Draw Things", "무료로 그림", "크레딧 없이 그림", "배경 줄테니 바꿔", "img2img", "표지 배경", "사진처럼 다시".
---

# 로컬 이미지 생성 (Draw Things)

Codex와 젠스파크 크레딧이 바닥난 2026-12, 저자가 "무료로 그림 그릴 수 있는 곳이 없나"고 물어 맥에서 도는 공개 모델로 옮겼다. M5 Pro 24GB에서 832×1216 한 장이 20~30초 걸린다. 그림과 지시문이 이 맥 밖으로 나가지 않으므로 외부 서비스에 원고를 보내지 않는다는 원칙과도 맞는다.

## 준비 (저자가 한 번)

1. App Store에서 Draw Things를 설치한다(무료).
2. 모델은 **FLUX.2 [klein] 4B (8-bit S)**를 받는다. 라이선스가 Apache 2.0이라 표지와 공개 책에 쓸 수 있다. 같은 FLUX.2라도 [klein] 9B와 [dev]는 비상업 라이선스라 쓰지 않는다. Base가 붙은 판은 학습용이라 단계가 많이 든다.
3. 설정에서 **API 서버**를 켠다(HTTP, 포트 7860, 127.0.0.1). 앱이 열려 있고 이 모델이 골라져 있어야 한다.
4. 확인: `curl -s http://127.0.0.1:7860/sdapi/v1/options | head -c 200`에 `"model":"flux_2_klein_4b_i8x.ckpt"`가 보이면 된다.

## 그리기

```bash
S=.claude/skills/cover-design/scripts
# 글자 없는 그림 한 장(세로 표지 배경). WxH 비율로 생성 크기 832x1216·1216x832·1024x1024를 고른다
python3 $S/drawthings_image.py prompt.md out.png 1600x2400
# 가로 삽화
python3 $S/drawthings_image.py prompt.md ch03.png '1400x933^'
# 저자가 준 배경·이전 그림을 바탕으로 다시 그리기(img2img). strength가 낮을수록 원본에 가깝다
python3 $S/drawthings_image.py prompt.md out.png 1600x2400 --init 배경.jpg --strength 0.95
# 같은 그림을 다시 뽑기: out.json에 적힌 seed를 --seed로 준다
```

- img2img 바꾸는 정도: 이 모델(4단계 고속)은 0.85 아래면 원본과 거의 같게 나온다. 0.93은 빛·시간대만 바꾸고 원본의 흐린 부분이 남는다. 0.97은 구도는 두고 화면·소품·빛을 새로 그린다(2026-12-21 저자 책상 사진으로 확인). 기본 0.95.
- 바탕이 실제 사진이면 먼저 화면·이름표·스티커·상표를 흐리게 한 사본을 만들어 쓰고 원본은 커밋하지 않는다. 알아볼 수 있는 랜드마크가 남는지 본다.
- 바탕 사진에서 물건을 빼려면("책상에 노트북과 노트만") 지울 영역을 크게 흐린 사본을 바탕으로 쓰고, 지시문에 남길 것과 뺄 것을 모두 적은 뒤 1.0으로 그린다. 0.97이면 흐린 덩어리가 얼룩으로 남는다. 1.0이어도 창틀·산·타워 같은 큰 구도는 바탕을 따른다.
- 기본값: 4단계, 텍스트 가이드 1.0(고속 모델 값). 흐리면 `DRAWTHINGS_STEPS=8`. 다른 주소는 `DRAWTHINGS_URL`.
- 결과 옆에 원본 `_raw.png`와 설정·시드를 적은 `.json`이 남는다. 이미 있는 파일은 덮어쓰지 않는다.
- 종료 코드 3이면 앱이나 API 서버가 꺼진 것이다. 저자에게 켜 달라고 하거나 다음 도구(Codex, gsk)로 넘어간다.
- 한 번에 하나씩 처리하는 서버라 동시에 여러 개를 보내도 차례로 그린다.

## 지시문

- 영어로 쓴다. 장면·인물 수·구도·빛·색만 적고 끝에 `no text`를 붙인다. 스크립트가 글자·로고·손 변형을 막는 부정 지시문을 붙인다.
- 이 모델은 한글을 쓰지 못하고, 숫자 같은 글자를 멋대로 그려 넣기도 한다(시안에 "2026"이 들어간 적이 있다). 글자가 보이면 시드를 바꿔 다시 그린다.
- 시리즈 삽화 톤(Codex로 그린 앞 책들): 사진풍, 한국인 직장인, 해 질 녘 남색 창밖과 따뜻한 스탠드 조명, 눈높이 비스듬한 구도, 화면은 글자 없는 파스텔 추상, 책상에 포스트잇. 표지는 위 3분의 1을 어두운 하늘이나 벽으로 비워 제목 자리를 만든다.
- 삽화 여러 장을 그릴 때 plan의 공통 `style`에 배경(창밖 풍경·사무실 인원·노트북)을 넣지 않는다. 이 모델은 공통 문장을 장면보다 세게 따라 31점이 모두 "창가에 여럿이 노트북 앞"으로 나왔다(2026-12-21). 공통 문장에는 "장면에 적은 것만, 사람·노트북을 더하지 말 것"과 금지 사항만 두고, 풍경은 장 첫머리 그림의 scene에만 적는다. 소절 그림은 손·사물 근접 구도로 쓰면 서로 달라진다.
- 종이에 손글씨가 나오면 한글처럼 보이는 가짜 글자가 생긴다. "빈 상자, 상자 안에 글씨 없음"처럼 적는다.
- 실명, 사내 정보, 원고 문장은 넣지 않는다. 로봇이나 사람 모양의 AI는 그리지 않는다.

## 표지에 제목 얹기

```bash
bash $S/cover_title.sh 배경.png cover.png "제목 첫 줄" "제목 둘째 줄" "부제" "저자"          # 위가 어두운 그림
bash $S/cover_title.sh 배경.png cover.png "제목 한 줄" "" "부제" "저자" light                                      # 위가 밝은 그림
```

1600×2560으로 맞추고, dark는 위·아래에 남색 그러데이션을 깔아 글자를 읽히게 한다. 시안은 3~4장을 나란히 붙여(`magick a.png b.png -resize 400x +append sheet.png`) Read로 직접 보고 저자에게 보인다.

## 판권 고지

"표지와 삽화는 로컬에서 FLUX.2 [klein] 4B 모델(Apache 2.0, Draw Things)로 생성한 이미지다." 삽화는 `illustrations.py draw` 출력의 `(drawthings)` 표시로 실제 도구를 확인해 맞춘다.
