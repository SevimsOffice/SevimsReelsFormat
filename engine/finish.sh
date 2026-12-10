#!/usr/bin/env bash
# Finish a render: optional film look + two-pass loudnorm (-14 LUFS, -1.5 dBTP).
# Usage: engine/finish.sh raw.mp4 out.mp4 [film1954]
set -euo pipefail
in="$1"; out="$2"; look="${3:-}"
J=$(ffmpeg -hide_banner -i "$in" -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
g() { echo "$J" | python3 -c "import json,sys;print(json.load(sys.stdin)['$1'])"; }
AF="loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true"
if [ "$look" = "film1954" ]; then
  # 1954 print: gate weave, partial sepia, faded blacks, exposure flicker, grain, vignette, scratches and dust.
  VF="scale=1104:1962,crop=1080:1920:x='12+3*sin(n*0.9)+2*sin(n*2.3)':y='21+3*sin(n*1.3)+2*sin(n*0.31)',"
  VF+="split[a][b];[b]colorchannelmixer=.393:.769:.189:0:.349:.686:.168:0:.272:.534:.131[s];[a][s]blend=all_mode=normal:all_opacity=0.55,"
  VF+="curves=all='0/0.07 0.5/0.5 1/0.93',eq=eval=frame:brightness='0.03*(random(1)-0.5)',noise=alls=20:allf=t,vignette=angle=PI/5,"
  # Scratches and dust: fixed positions, each flashing on for a few frames on its own prime cycle.
  for k in 0 1 2 3 4 5; do x=$(( (k*397+140) % 1000 + 40 )); p=$(( 13 + k*6 )); c=$([ $((k%2)) = 0 ] && echo "0xF0EBD4@0.28" || echo "black@0.4")
    VF+="drawbox=x=$x:y=0:w=$(( k%3==0 ? 2 : 1 )):h=ih:color=$c:t=fill:enable='lt(mod(n+$((k*7)),$p),2)',"; done
  for k in 0 1 2 3 4 5 6 7 8 9; do x=$(( (k*733+90) % 1040 + 10 )); y=$(( (k*541+260) % 1860 + 20 )); p=$(( 11 + k*4 )); c=$([ $((k%3)) = 0 ] && echo "0xF0EBD4@0.55" || echo "black@0.65")
    VF+="drawbox=x=$x:y=$y:w=$(( 3 + k%4 )):h=$(( 3 + k%3 )):color=$c:t=fill:enable='eq(mod(n+$((k*5)),$p),0)',"; done
  VF+="format=yuv420p"
  ffmpeg -loglevel error -y -i "$in" -filter_complex "[0:v]$VF[v]" -map "[v]" -map 0:a -c:v libx264 -crf 20 -maxrate 14M -bufsize 28M -preset medium -tune grain -c:a aac -b:a 192k -ar 48000 -af "$AF" -movflags +faststart "$out"
else
  # Re-encode with a bitrate cap (grain/halftone layers can push raw renders past 25 Mbit/s, which phone and
  # in-app players stall on) and put the moov atom first so the file streams.
  ffmpeg -loglevel error -y -i "$in" -c:v libx264 -crf 20 -maxrate 10M -bufsize 20M -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -af "$AF" -movflags +faststart "$out"
fi
