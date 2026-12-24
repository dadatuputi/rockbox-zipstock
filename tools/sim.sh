#!/bin/sh
# Drive a Rockbox Clip Zip simulator under Xvfb, for screenshots.
#   tools/sim.sh start | key NAME [N] | shot NAME | stop
# RB_SIM: a simulator build folder (configure --target=sansaclipzip --type=s).
# SHOTS: where shot saves screen dumps (default ./shots).
set -u
export DISPLAY=:99
B=${RB_SIM:-$HOME/rb/bs}
SHOTS=${SHOTS:-$PWD/shots}
win() { xdotool search --name "Sansa Clip Zip" | head -1; }
case ${1:-} in
start)
  pgrep -x Xvfb >/dev/null || (Xvfb :99 -screen 0 640x480x24 >/dev/null 2>&1 &)
  sleep 1
  (cd "$B" && SDL_AUDIODRIVER=dummy ./rockboxui --nobackground --debugwps > "$B/sim.log" 2>&1 &)
  sleep 6 ;;
key)
  : "${2:?usage: $0 key NAME [N]}"
  n=${3:-1}
  for _ in $(seq "$n"); do
    W=$(win); xdotool windowfocus "$W" 2>/dev/null
    xdotool keydown --window "$W" "$2"; sleep 0.12
    xdotool keyup --window "$W" "$2"; sleep 0.6
  done ;;
shot)
  : "${2:?usage: $0 shot NAME}"
  rm -f "$B"/simdisk/dump*.bmp
  W=$(win); xdotool windowfocus "$W"; xdotool key --window "$W" F5; sleep 1.2
  f=$(ls -t "$B"/simdisk/dump*.bmp 2>/dev/null | head -1); mkdir -p "$SHOTS"
  if [ -n "$f" ]; then mv "$f" "$SHOTS/$2.bmp" && echo "saved $2"; else echo "no dump"; fi ;;
stop)
  # Stops every rockboxui on this machine: ask first, then force.
  pkill -x rockboxui; sleep 2
  pkill -9 -x rockboxui 2>/dev/null; sleep 1 ;;
*)
  echo "usage: $0 start | key NAME [N] | shot NAME | stop" >&2; exit 2 ;;
esac
