#!/usr/bin/env bash
# Render every cut, then loudnorm/bitrate-cap with engine/finish.sh.
set -uo pipefail
cd "$(dirname "$0")"; OUTD="$PWD/out"
ROOT=$(cd ../.. && pwd); HF="npx --prefix $ROOT/poc hyperframes"
for d in reel/*/; do n=$(basename "$d")
  [ -f "out/$n.mp4" ] && continue
  (cd "$d" && $HF render . --quality delivery --fps 30 --workers 2 -o "$OUTD/$n.raw.mp4") > "out/$n.log" 2>&1 \
    && $ROOT/engine/finish.sh "out/$n.raw.mp4" "out/$n.mp4" && rm -f "out/$n.raw.mp4" && echo "OK $n" || echo "FAIL $n"
done
