#!/bin/bash
# ./render.sh 002_hole_through_earth  ->  build/002_hole_through_earth.mp4   (001 uses its own older files)
set -e
E=$1; D=build/$E; mkdir -p $D; [ -s $D/t.json ] || python3 voice.py $E
python3 episodes/$E/sound.py; N=$(python3 episodes/$E/scenes.py n 2>/dev/null); M=$((N/2))
python3 episodes/$E/scenes.py r 0 $M $D/a.mp4 2>/dev/null & A=$!; python3 episodes/$E/scenes.py r $M $N $D/b.mp4 2>/dev/null & B=$!; wait $A; wait $B
printf "file 'a.mp4'\nfile 'b.mp4'\n" > $D/l.txt
ffmpeg -y -loglevel error -f concat -i $D/l.txt -i $D/mix.wav -map 0:v -map 1:a -c:v copy -af "loudnorm=I=-14:TP=-1.2:LRA=7" -ar 48000 -c:a aac -b:a 192k -movflags +faststart -shortest build/$E.mp4
