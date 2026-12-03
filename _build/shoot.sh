#!/bin/bash
# Screenshot every sample slide (final state) into $1
OUT="$1"; mkdir -p "$OUT"; cd "$(dirname "$0")/.."
base="file:///$(pwd -W | sed 's/ /%20/g')/samples"
for f in ${FILES:-A-sellside-navy B-editorial-paper C-swiss-data D-silicon-whiteprint E-midnight-keynote}; do for n in ${PAGES:-1 2 3}; do
"/c/Program Files/Google/Chrome/Application/chrome.exe" --headless=new --disable-gpu --hide-scrollbars --allow-file-access-from-files --window-size=1920,1080 --virtual-time-budget=3000 --screenshot="$OUT/$f-$n.png" "$base/$f.html?preview=$n" 2>/dev/null; done; done
