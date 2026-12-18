#!/bin/zsh
# grab.sh dest.jpg : move the newest Gemini download made in the last 3 minutes
f=$(find ~/Downloads -maxdepth 1 -name 'Gemini_Generated_Image*' -mmin -10 -type f -print0 | xargs -0 ls -t 2>/dev/null | head -1)
[ -z "$f" ] && { echo "NO NEW FILE"; exit 1; }
mv "$f" "$1" && python3 -c "from PIL import Image;import sys;print(sys.argv[1],Image.open(sys.argv[1]).size)" "$1"
