#!/bin/bash
# ./render.sh 001_last_person  ->  build/001_last_person.mp4
set -e
E=episodes/$1; mkdir -p build
python3 $E/voice.py; python3 $E/sound.py > build/sound.log
N=$(python3 -c "import json;print(int((json.load(open('build/t.json'))['END'][0]+2.0)*30))"); M=$((N/2))
python3 $E/scenes.py r 0 $M build/a.mp4 & A=$!; python3 $E/scenes.py r $M $N build/b.mp4 & B=$!; wait $A; wait $B
printf "file 'a.mp4'\nfile 'b.mp4'\n" > build/l.txt
ffmpeg -y -loglevel error -f concat -i build/l.txt -i build/mix.wav -map 0:v -map 1:a -c:v copy -af "loudnorm=I=-14:TP=-1.2:LRA=7" -ar 48000 -c:a aac -b:a 192k -movflags +faststart -shortest build/$1.mp4
