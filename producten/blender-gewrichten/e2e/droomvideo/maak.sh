#!/bin/bash
# Zet beelden + tekstlagen + muziek samen tot de mp4 en een poster.
set -e
cd "$(dirname "$0")"
L=lagen
ffmpeg -v error -y -framerate 30 -i beelden/f%04d.png \
  -loop 1 -framerate 30 -i $L/t1.png -loop 1 -framerate 30 -i $L/t2.png -loop 1 -framerate 30 -i $L/t3.png \
  -loop 1 -framerate 30 -i $L/t4.png -loop 1 -framerate 30 -i $L/t5.png -loop 1 -framerate 30 -i $L/t6.png \
  -loop 1 -framerate 30 -i $L/t7.png -loop 1 -framerate 30 -i $L/eind.png -loop 1 -framerate 30 -i $L/render.png \
  -i muziek.wav \
  -filter_complex "\
[8]format=rgba,fade=in:st=12.4:d=0.45:alpha=1[e];\
[0][1]overlay=enable='between(t,0,1.6)'[a1];\
[a1][2]overlay=enable='between(t,1.6,2.9)'[a2];\
[a2][3]overlay=enable='between(t,2.9,5.5)'[a3];\
[a3][4]overlay=enable='between(t,5.5,6.4)'[a4];\
[a4][5]overlay=enable='between(t,6.4,8.3)'[a5];\
[a5][6]overlay=enable='between(t,8.3,10.2)'[a6];\
[a6][7]overlay=enable='between(t,10.2,12.4)'[a7];\
[a7][e]overlay=enable='gte(t,12.4)'[a8];\
[a8][9]overlay,format=yuv420p[v]" \
  -map "[v]" -map 10:a -t 16 -c:v libx264 -preset slow -crf 19 -profile:v high -r 30 -c:a aac -b:a 160k -movflags +faststart uit.mp4
ffmpeg -v error -y -ss 7.6 -i uit.mp4 -frames:v 1 -q:v 2 poster.jpg
ffprobe -v error -show_entries format=duration:stream=width,height,codec_name -of csv=p=0 uit.mp4
