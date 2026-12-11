#!/usr/bin/env bash
# 원고 파일 하나를 젠스파크 Gemini DM으로 보내 다듬은 마크다운을 받아 온다 (manuscript-qa §2.6).
#
# 사용법: gemini_polish.sh <원고.md> <받을파일.md> [지시문.md]
#   - 지시문을 주지 않으면 같은 폴더의 gemini_polish_prompt.md를 쓴다.
#   - 채널: GEMINI_DM_CHANNEL_ID가 있으면 그것을, 없으면 `gsk genteam dm --op list`에서
#     표시 이름이 GEMINI_DM_NAME(기본 Gemini)인 DM을 찾는다. 워크스페이스는 GENTEAM_SERVER(기본 genspark).
#   - 기다림: GEMINI_POLL(기본 20초) 간격, GEMINI_MAX_WAIT(기본 1200초)까지. Gemini는 진행 안내를 먼저 보내고
#     결과 파일을 나중에 붙이므로, 첨부가 달린 Gemini 메시지가 올 때까지 기다린다.
# 종료 코드: 0 성공 · 1 전송·응답 실패 · 2 사용법 · 3 gsk 또는 jq 없음(하네스는 이 단계를 건너뛴다)
# 이 스크립트는 원고를 외부 서비스로 보낸다. 오케스트레이터는 저자가 그 책의 외부 다듬기를 허락했을 때만 부른다.
set -euo pipefail

IN="${1:-}"; OUT="${2:-}"
HERE="$(cd "$(dirname "$0")" && pwd)"
PROMPT_FILE="${3:-$HERE/gemini_polish_prompt.md}"
[[ -n "$IN" && -n "$OUT" && -f "$IN" && -f "$PROMPT_FILE" ]] || { echo "사용법: $0 <원고.md> <받을파일.md> [지시문.md]" >&2; exit 2; }
command -v gsk >/dev/null && command -v jq >/dev/null || { echo "gsk 또는 jq가 없어 건너뜀" >&2; exit 3; }

SERVER="${GENTEAM_SERVER:-genspark}"
NAME="${GEMINI_DM_NAME:-Gemini}"
POLL="${GEMINI_POLL:-20}"
MAX_WAIT="${GEMINI_MAX_WAIT:-1200}"

CH="${GEMINI_DM_CHANNEL_ID:-}"
if [[ -z "$CH" ]]; then
  CH=$(gsk genteam dm --op list --server_slug "$SERVER" | jq -r --arg n "$NAME" \
       '[.data.dms[]? | select(.display_name==$n or .peer.display_name==$n) | .channel_id] | first // empty')
fi
[[ -n "$CH" ]] || { echo "'$NAME' DM 채널을 찾지 못함 (GEMINI_DM_CHANNEL_ID로 지정)" >&2; exit 1; }

# 1. 업로드 → 파일 주소
UP=$(gsk upload "$IN")
URL=$(printf '%s' "$UP" | jq -r '[.. | strings | select(test("^https?://"))] | first // empty' 2>/dev/null || true)
[[ -n "$URL" ]] || { echo "업로드 실패: $UP" >&2; exit 1; }

# 2. 지시문과 함께 전송 (지시문은 따옴표·줄바꿈이 많아 --args-file로 넘긴다)
NAME_IN="$(basename "$IN")"
ARGS=$(mktemp); trap 'rm -f "$ARGS"' EXIT
jq -n --arg ch "$CH" --arg fp "$URL" --arg fn "$NAME_IN" --rawfile c "$PROMPT_FILE" \
   '{channel_id:$ch, file_path:$fp, file_name:$fn, content:($c + "\n\n대상 파일: " + $fn)}' > "$ARGS"
SENT=$(gsk genteam send --yes --args-file "$ARGS")
SID=$(printf '%s' "$SENT" | jq -r '[.. | objects | .comet_message_id? // empty | tostring] | first // empty' 2>/dev/null || true)
[[ -n "$SID" ]] || { echo "전송 실패: $SENT" >&2; exit 1; }
echo "보냄: $NAME_IN (message $SID) — 결과 파일을 기다린다"

# 3. 이 파일의 결과가 첨부된 Gemini 메시지를 기다린다.
#    Gemini는 같은 DM에 연달아 온 파일을 한 답에 묶어 '{이름}(1).md'처럼 붙이므로, 파일 이름(확장자 앞 줄기)으로 자기 첨부만 고른다.
#    이름이 맞는 첨부가 없고 첨부가 하나뿐인 답이면 그것을 쓴다(이름을 바꿔 돌려준 경우).
STEM="${NAME_IN%.*}"
ELAPSED=0; REF=""
while (( ELAPSED < MAX_WAIT )); do
  sleep "$POLL"; ELAPSED=$((ELAPSED + POLL))
  R=$(gsk genteam read --channel_id "$CH" --after_message_id "$SID" --limit 50 2>/dev/null || true)
  REF=$(printf '%s' "$R" | jq -r --arg stem "$STEM" '
    [ .data.items[]? | .data | select(.sender_actor_type=="agent" and ((.attachments // []) | length > 0)) ]
    | map(. as $m | [ ($m.attachments | to_entries[])
        | {ref: (.value.attachment_ref // ($m.comet_message_id + ":" + (.key|tostring))),
           fn: (.value.file_name // .value.name // ""), n: ($m.attachments|length)} ])
    | flatten
    | ( map(select(.fn | startswith($stem)) | select(.fn | test("\\.(md|markdown|txt)$"; "i"))) | last | .ref )
      // ( map(select(.n == 1)) | last | .ref ) // empty' 2>/dev/null || true)
[[ -n "$REF" ]] && break
done
[[ -n "$REF" ]] || { echo "${MAX_WAIT}초 안에 결과 파일이 오지 않음 (message $SID)" >&2; exit 1; }

# 4. 내려받기
mkdir -p "$(dirname "$OUT")"
gsk genteam download --channel_id "$CH" --attachment_ref "$REF" --local_file "$OUT" >/dev/null
[[ -s "$OUT" ]] || { echo "내려받은 파일이 비어 있음: $OUT" >&2; exit 1; }
echo "받음: $OUT"
