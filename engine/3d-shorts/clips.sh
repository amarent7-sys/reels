#!/bin/bash
# clips.sh <scripts.json> <folder in the repo that holds {id}/{line}.wav>   e.g. clips.sh scripts/ai-basics.json legal3d-samples/ai-basics
R=${REPO:-$(git rev-parse --show-toplevel)}; git -C "$R" pull -q --rebase 2>/dev/null
python3 - "$1" <<'P' | while read id i; do mkdir -p "a/$id"; git -C "$R" show "HEAD:$2/$id/$i.wav" > "a/$id/$i.wav" || echo "missing $id $i"; done
import json,sys
for v in json.load(open(sys.argv[1])):
    for i in range(len(v['lines'])): print(v['id'],i)
P
