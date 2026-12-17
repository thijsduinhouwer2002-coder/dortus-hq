#!/bin/bash
# Zelf kijken (sjabloon, 17 dec 2026): bash controle.sh <short.mp4> <uitmap> <cleave.jpg>
# Maakt: storyboard op 4 bps (blad-*.jpg, 8 per rij), eerste beeld op 400 px naast Cleave (naast-cleave.jpg),
# freezedetect (stilstand van 0,5 s of meer) en het pixelverschil per 0,25 s (verschil.txt, laagste waarden eerst).
set -e
V=$1; U=$2; C=$3
mkdir -p $U
ffprobe -v error -show_entries format=duration:stream=width,height,r_frame_rate -of compact $V | tee $U/maat.txt
ffmpeg -v error -y -i $V -vf "fps=4,scale=180:-2,tile=8x8" $U/blad-%02d.jpg
ffmpeg -v error -y -i $V -frames:v 1 -vf scale=-2:400 $U/eerste-400.png
ffmpeg -v error -y -i $U/eerste-400.png -i $C -filter_complex "[1]scale=-2:400[c];[0][c]hstack" $U/naast-cleave.jpg
ffmpeg -v info -i $V -vf "freezedetect=n=0.003:d=0.5" -map 0:v -f null - 2>&1 | grep -o "freeze_[a-z]*: [0-9.]*" > $U/freeze.txt || true
echo "freeze: $(wc -l < $U/freeze.txt) regels"; cat $U/freeze.txt
# pixelverschil tussen beelden 0,25 s uit elkaar (gemiddeld absoluut verschil, 0-255)
ffmpeg -v error -i $V -vf "fps=4,scale=270:480,format=gray" -f rawvideo - | python -c "
import sys, numpy as np
b = np.frombuffer(sys.stdin.buffer.read(), np.uint8).reshape(-1, 480, 270).astype(np.float32)
d = [float(np.abs(b[i + 1] - b[i]).mean()) for i in range(len(b) - 1)]
r = sorted(enumerate(d), key=lambda x: x[1])
open('$U/verschil.txt', 'w').write('\n'.join(f'{(i + 1) * 0.25:5.2f} s  {v:6.2f}' for i, v in enumerate(d)) + '\n')
print('pixelverschil per 0,25 s: laagste', [(round((i + 1) * 0.25, 2), round(v, 2)) for i, v in r[:5]], 'gemiddeld', round(float(np.mean(d)), 2))
"
