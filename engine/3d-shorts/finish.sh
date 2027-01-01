#!/bin/bash
# finish.sh <scripts.json> "<digits>"  -> out/<id>.mp4 (full quality) and drive/<id>.mp4 (under 6.6 MB, for the Drive connector's 7 MB limit)
mkdir -p out drive
python3 -c "import json,sys;[print(v['id'],len(v['lines'])) for v in json.load(open('$1')) if v['id'][0] in '$2'.split()]" | while read id c; do n=${id:0:1}
for k in $(seq 0 $((c-1))); do echo "file '$PWD/o/$n$k.mp4'"; done > l$n.txt
ffmpeg -nostdin -y -loglevel error -f concat -safe 0 -i l$n.txt -i "o/$id.wav" -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.5 -ar 48000 -c:a aac -b:a 192k -movflags +faststart "out/$id.mp4" || exit 1
d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "out/$id.mp4"); r=$(python3 -c "print(int(6.35e6*8/$d/1000-100))")
for p in 1 2; do [ $p = 1 ] && t="-an -f null -" || t="-pix_fmt yuv420p -c:a aac -b:a 96k -movflags +faststart drive/$id.mp4"; ffmpeg -nostdin -y -loglevel error -i "out/$id.mp4" -c:v libx264 -preset medium -b:v ${r}k -pass $p -passlogfile "/tmp/p$n" $t; done
echo "$id ${d}s"; sha256sum "$PWD/drive/$id.mp4"; done
