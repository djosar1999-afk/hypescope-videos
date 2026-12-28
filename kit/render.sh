#!/bin/bash
# usage, from the folder with NAME.json and NAME.py: bash KIT/render.sh NAME OUTPUT.mp4
export KIT="$(cd "$(dirname "$0")" && pwd)"; v=$1; O=$2
[ -f $v/mix.wav ] || { python3 $KIT/voice.py $v && python3 $KIT/audio.py $v; }
(python3 $v.py $v r 0 & python3 $v.py $v r 1 & wait)
ffmpeg -v error -y -f concat -i $v/l.txt -i $v/mix.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=9 -ar 48000 -c:a aac -b:a 192k -movflags +faststart $O
ffprobe -v error -show_entries stream=codec_name,duration -of csv $O
