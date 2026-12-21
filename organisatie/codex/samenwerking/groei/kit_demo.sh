#!/usr/bin/env bash
# Interne keuring, geen plaatsing. Start vanuit de repomap met bash kit_demo.sh NIEUWE_MAP.
# Bron voor de tekst: https://dortus.com/click-joints/docs/#results
# Filters: https://ffmpeg.org/ffmpeg-filters.html#drawtext
set -euo pipefail
uit=${1:?Geef een nieuwe uitvoermap buiten de repo}
bron=commercie/plaatsrij/beelden/2026-12-10-gratis-vs-pro/gratis-vs-pro.mp4
mkdir -- "$uit"
git show "9e4f7a5d7ae1981724bf5ca2cd09ee91caa68fa6:$bron" > "$uit/bron.mp4"
cd "$uit"
echo '78386c5cbf9fc359f03628c7eb4d793fc42a302519636f42da7b668fc2bc5c97  bron.mp4' | sha256sum -c -
fonts=/usr/share/fonts/truetype/dejavu
test -r "$fonts/DejaVuSans-Bold.ttf" && test -r "$fonts/DejaVuSans.ttf" || exit 1
filter="drawbox=x=964:y=0:w=956:h=192:color=0x12151c:t=fill,
drawtext=fontfile=$fonts/DejaVuSans-Bold.ttf:text='Pro\: up to 9 joints':fontsize=60:fontcolor=0xa0e6c5:x=1440-text_w/2:y=61-text_h/2,
drawtext=fontfile=$fonts/DejaVuSans.ttf:text='Some may need manual placement.':fontsize=40:fontcolor=0xc8cad2:x=1440-text_w/2:y=143-text_h/2"
ffmpeg -v error -nostdin -n -i bron.mp4 -vf "$filter" -c:v libx264 -threads 4 -crf 17 -pix_fmt yuv420p -movflags +faststart gratis-vs-pro.mp4
test "$(ffprobe -v error -select_streams v:0 -count_frames -show_entries stream=width,height,avg_frame_rate,nb_read_frames -of csv=p=0 gratis-vs-pro.mp4)" = "1920,1080,30/1,362"
# Het stilstaande voorbeeld komt uit dezelfde video, met beide figuren zichtbaar.
ffmpeg -v error -nostdin -n -ss 4.5 -i gratis-vs-pro.mp4 -frames:v 1 -q:v 2 gratis-vs-pro.jpg
