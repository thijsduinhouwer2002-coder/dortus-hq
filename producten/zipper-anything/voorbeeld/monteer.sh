#!/bin/bash
# Maakt van de losse scenes een demofilm met korte tekst. Gebruik: monteer.sh <map met scenes> <uit.mp4>
set -e
IN="$1"; UIT="$2"; T="$(mktemp -d)"
V=/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf
NAMEN=(beer eend tas jas dans kubus)
TEKST=("What is inside your model?" "Put anything in there" "Or make a normal zipper" "Open at the top, for jackets" "It moves with your rig" "One click. One slider.")
filter=""; inputs=(); vorige=""; tijd=0
for i in "${!NAMEN[@]}"; do
  f="$IN/${NAMEN[$i]}.mp4"; inputs+=(-i "$f")
  printf '%s' "${TEKST[$i]}" > "$T/$i.txt"
  duur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f")
  filter+="[$i:v]fps=24,format=yuv420p,settb=AVTB,drawtext=fontfile=$V:textfile=$T/$i.txt:fontsize=68:fontcolor=white:shadowcolor=black@0.35:shadowx=0:shadowy=3:x=(w-tw)/2:y=h-150:alpha='min(1,max(0,(t-0.35)*4))'[v$i];"
  if [ -z "$vorige" ]; then vorige="v0"; tijd=$duur; else
    begin=$(awk "BEGIN{print $tijd-0.3}")
    filter+="[$vorige][v$i]xfade=transition=fade:duration=0.3:offset=$begin[x$i];"
    vorige="x$i"; tijd=$(awk "BEGIN{print $begin+$duur}")
  fi
done
n=${#NAMEN[@]}
printf 'Zipper Anything' > "$T/a.txt"; printf 'for Blender 4.2 and newer' > "$T/b.txt"; printf '3D renders, made with the add-on in Blender' > "$T/c.txt"
filter+="color=c=0x17191d:s=1920x1080:r=24:d=2.6,format=yuv420p,settb=AVTB,drawtext=fontfile=$V:textfile=$T/a.txt:fontsize=130:fontcolor=white:x=(w-tw)/2:y=400,drawtext=fontfile=$V:textfile=$T/b.txt:fontsize=52:fontcolor=0xffc23a:x=(w-tw)/2:y=580,drawtext=fontfile=$V:textfile=$T/c.txt:fontsize=30:fontcolor=white@0.6:x=(w-tw)/2:y=980[eind];"
begin=$(awk "BEGIN{print $tijd-0.3}")
filter+="[$vorige][eind]xfade=transition=fade:duration=0.3:offset=$begin[uit]"
ffmpeg -loglevel error -y "${inputs[@]}" -filter_complex "$filter" -map "[uit]" -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -movflags +faststart "$UIT"
ffprobe -v error -show_entries format=duration,size -of csv=p=0 "$UIT"
