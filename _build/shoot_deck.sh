#!/bin/bash
# Screenshot slides of index.html (final state). Usage: shoot_deck.sh OUTDIR "4 5 6"
OUT="$1"; mkdir -p "$OUT"; cd "$(dirname "$0")/.."
base="file:///$(pwd -W | sed 's/ /%20/g')/index.html"
for n in $2; do
"/c/Program Files/Google/Chrome/Application/chrome.exe" --headless=new --disable-gpu --hide-scrollbars --allow-file-access-from-files --window-size=1920,1080 --virtual-time-budget=3000 --screenshot="$OUT/deck-$n.png" "$base?preview=$n" 2>/dev/null; done
