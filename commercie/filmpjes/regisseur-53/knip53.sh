#!/usr/bin/env bash
# r2 na Daan #782 (moet 1): knip in de gekeurde film zelf, geen nieuwe opname (de ruwe opname stond in /tmp van de vorige sessie).
# Houdt beeld 0 t/m 230 (0 tot 7,7 s, t/m de klik op 135° en het begin van de sleep), de sleep 231 t/m 278 op dubbele vaart
# (elk tweede echte beeld, 0,8 s), de pose 279 t/m 305 (0,9 s), dan vanaf beeld 398 ("Pick 3MF next to STL") tot het eind.
# "Turn it: check the pose" (11,1 tot 13,27 s) valt weg. Muziek loopt door vanaf 0, met 0,8 s uitfaden.
# Gebruik: bash knip53.sh <oud.mp4> <nieuw.mp4>
set -e
OUD=$1; NIEUW=$2; T=$(mktemp -d)
SEL="lt(n\,231)+(between(n\,231\,278)*not(mod(n-231\,2)))+between(n\,279\,305)+gte(n\,398)"
ffmpeg -v error -y -i "$OUD" -vf "select='$SEL',setpts=N/30/TB" -fps_mode cfr -r 30 -an -c:v libx264 -preset medium -crf 17 -pix_fmt yuv420p $T/b.mp4
N=$(ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames -of csv=p=0 $T/b.mp4)
D=$(python3 -c "print($N/30)"); ST=$(python3 -c "print($D-0.8)")
ffmpeg -v error -y -i $T/b.mp4 -i "$OUD" -map 0:v -map 1:a -t $D -c:v copy -af "afade=t=out:st=$ST:d=0.8" -c:a aac -b:a 192k -ar 48000 -movflags +faststart "$NIEUW"
rm -rf $T
