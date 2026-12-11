#!/usr/bin/env bash
# 젠스파크 CLI(gsk img)의 이미지 생성으로 표지·삽화 한 장을 그린다. codex_image.sh와 같은 인자를 받는다.
# 사용: gsk_image.sh <prompt.md> <out.png> [WxH] [비율]
#   <prompt.md> 그림 지시문(영어 권장). 공개될 글자와 그림 묘사만 넣는다 (사내 정보·실명·미공개 수치 금지)
#   <out.png>   결과를 둘 경로 (부모 폴더가 있어야 한다). 이미 있으면 덮어쓰지 않고 멈춘다
#   [WxH]       Lanczos 크기 (기본 1600x2400, ImageMagick 기하 그대로: 1400x933^ 등). 원본은 _raw로 남긴다
#   [비율]      gsk의 aspect_ratio (기본 2:3 표지, 삽화는 3:2)
# 모델은 GSK_IMAGE_MODEL(기본 gpt-image-2.5). 지시문은 젠스파크 서버로 전송된다.
# 종료 코드: 0 성공 · 2 인자·입력 오류 · 3 gsk·jq 미설치 · 4 이미지가 만들어지지 않음
set -euo pipefail
usage() { sed -n '2,8p' "$0" | sed 's/^# \{0,1\}//'; exit 2; }
[ $# -ge 2 ] || usage
prompt=$1; out=$2; size=${3:-1600x2400}; ratio=${4:-2:3}
model=${GSK_IMAGE_MODEL:-gpt-image-2.5}
command -v gsk >/dev/null 2>&1 && command -v jq >/dev/null 2>&1 || { echo "gsk 또는 jq 없음, 다른 도구로 넘어감"; exit 3; }
[ -f "$prompt" ] || { echo "지시문 없음: $prompt"; exit 2; }
[ -d "$(dirname "$out")" ] || { echo "출력 폴더 없음: $(dirname "$out")"; exit 2; }
[ -e "$out" ] && { echo "이미 있음, 덮어쓰지 않음: $out"; exit 2; }

raw="${out%.*}_raw.png"; log="${out%.*}.log"; args=$(mktemp)
trap 'rm -f "$args"' EXIT
jq -n --rawfile q "$prompt" --arg m "$model" --arg r "$ratio" '{query:$q, model:$m, aspect_ratio:$r}' > "$args"
gsk img --args-file "$args" -o "$raw" > "$log" 2>&1 || true
[ -s "$raw" ] || { echo "이미지가 만들어지지 않음. 로그: $log"; exit 4; }
if command -v magick >/dev/null 2>&1; then
  magick "$raw" -filter Lanczos -resize "$size" -strip "$out"
else
  cp "$raw" "$out"; echo "ImageMagick 없음, 원본 크기로 저장"
fi
echo "생성 완료: $out (원본 $raw, 로그 $log, 모델 $model)"
