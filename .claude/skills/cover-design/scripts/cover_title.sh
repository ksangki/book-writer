#!/usr/bin/env bash
# 글자 없는 배경 그림 위에 한글 제목·부제·저자를 얹어 1600x2560 표지를 만든다(로컬 모델은 한글을 못 쓰므로).
# 사용: cover_title.sh <배경.png> <out.png> "<제목 첫 줄>" "<제목 둘째 줄>" "<부제>" "<저자>" [dark|light]
#   dark(기본): 위가 어두운 그림. 밝은 글자 + 위·아래 남색 그러데이션
#   light: 위가 밝은 그림. 남색 글자, 그러데이션 없음
# 제목 둘째 줄을 비우려면 "" 를 넘긴다. 글꼴은 macOS 기본 Apple SD 산돌고딕 Neo.
# 종료 코드: 0 성공 · 2 인자·입력 오류 · 3 ImageMagick 없음
set -euo pipefail
[ $# -ge 6 ] || { sed -n '2,7p' "$0" | sed 's/^# \{0,1\}//'; exit 2; }
bg=$1; out=$2; t1=$3; t2=$4; sub=$5; author=$6; tone=${7:-dark}
command -v magick >/dev/null || { echo "ImageMagick 없음"; exit 3; }
[ -f "$bg" ] || { echo "배경 없음: $bg"; exit 2; }
[ -e "$out" ] && { echo "이미 있음, 덮어쓰지 않음: $out"; exit 2; }
if [ "$tone" = light ]; then fg='#1f2a44'; accent='#b8532e'; shade=(); else
  fg='#f4efe4'; accent='#f2a36b'
  shade=( \( -size 1600x1000 'gradient:rgba(10,18,40,0.75)-rgba(10,18,40,0)' \) -gravity north -composite
          \( -size 1600x420 'gradient:rgba(10,18,40,0)-rgba(10,18,40,0.8)' \) -gravity south -composite ); fi
args=( -font Apple-SD-Gothic-Neo-Bold -fill "$fg" -gravity north -pointsize 140 -annotate +0+220 "$t1" )
y=660
if [ -n "$t2" ]; then args+=( -pointsize 200 -annotate +0+390 "$t2" ); else y=430; fi
args+=( -font Apple-SD-Gothic-Neo-Medium -pointsize 66 -fill "$accent" -annotate +0+$y "$sub"
        -pointsize 56 -fill "$fg" -gravity south -annotate +0+110 "$author" )
magick "$bg" -resize '1600x2560^' -gravity center -extent 1600x2560 ${shade[@]+"${shade[@]}"} "${args[@]}" "$out"
echo "표지 완료: $out"
