#!/bin/bash
# junta.sh <roteiro> <trabalho> <saida.mp4>: emenda os capítulos sem recodificar, mixa e põe o som em -14 LUFS
set -e; D=$(cd "$(dirname "$0")" && pwd); W=$(realpath "$2")
node "$D/render.mjs" "$W" eventos | tail -1; python3 "$D/som.py" "$1" "$W"
python3 - "$W" <<'P'
import json,sys; W=sys.argv[1]; open(W+"/lista.txt","w").write("".join(f"file 'seg/{c['id']}.mp4'\n" for c in json.load(open(W+"/tempos.json"))["caps"]))
P
I=$(ffmpeg -hide_banner -nostats -i "$W/mix.wav" -af ebur128 -f null - 2>&1 | grep "I:" | tail -1 | awk '{print $2}'); G=$(python3 -c "print(round(-14-($I),2))"); echo "ganho $G dB"
ffmpeg -v error -y -f concat -safe 0 -i "$W/lista.txt" -i "$W/mix.wav" -map 0:v -map 1:a -c:v copy -af "volume=${G}dB,alimiter=limit=0.84:attack=4:release=80:level=false" -ar 48000 -c:a aac -b:a 256k -movflags +faststart -shortest "$3"
ffmpeg -hide_banner -nostats -i "$3" -map 0:a -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|LRA:|Peak:" | tail -3; ffprobe -v error -show_entries format=duration,size -show_entries stream=codec_name,width,height,nb_frames -of compact "$3"
