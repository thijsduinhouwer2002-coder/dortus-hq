#!/bin/bash
# Haalt de computerstem uit de vier geplande Shorts en zet waar nodig een korte zin in beeld. PAS DRAAIEN NA EEN JA VAN THIJS.
#   bash ontwerp/winkelset/short_zonder_stem.sh proef          tekstlaag als plaatje, zonder ffmpeg
#   bash ontwerp/winkelset/short_zonder_stem.sh knie           ook: schaal, arm, schaal-ja, alles
# Zonder tekstregel wordt het beeld bit voor bit gekopieerd (paar seconden). Alleen arm krijgt een zin en wordt opnieuw gecodeerd.
#   TEKST=0 bash ... arm      ook arm zonder extra zin, beeld gekopieerd
# Uitvoer staat naast de bron: <naam>-zonderstem.mp4. Bestaat die al, dan stopt het script; er wordt nooit iets overschreven.
# Tijden en keuzes: organisatie/codex/team/rollen-2112/m43-zonderstem-2312.md
set -u
HIER="$(cd "$(dirname "$0")" && pwd -W)"; HQ="$(cd "$HIER/../.." && pwd -W)"
S=$HQ/organisatie/codex/shorts; TEKST=${TEKST:-1}; export PYTHONUTF8=1
LETTERS=${LETTERS:-$HQ/../dortus-site/assets/fonts/inter-latin-wght-normal.woff2}   # zelfde letter als de onderste regels in de films

bron() { case $1 in
  knie) echo "$S/schaal-2112/knie-r3.mp4";; schaal) echo "$S/schaal-2112/schaal-r3.mp4";;
  arm) echo "$S/schaal-2112/arm-r5.mp4";; schaal-ja) echo "$S/schaal-ja-2212/schaal-ja-r1.mp4";; *) return 1;; esac; }

# begin|eind|onderkant letters in px|kleur|zin. Leeg = de film legt zichzelf al uit in beeld.
regel() { [ "$TEKST" = 1 ] || return 0; case $1 in
  arm) echo "5.067|7.533|1225|92,240,208|The ball does both.";; esac; }

laag() { # $1 zin, $2 onderkant, $3 kleur, $4 uit.png
  python - "$LETTERS" "$@" <<'PY'
import sys
from PIL import Image, ImageDraw, ImageFont
font, zin, y, kleur, uit = sys.argv[1:]
f = ImageFont.truetype(font, 67); f.set_variation_by_axes([700] if len(f.get_variation_axes()) == 1 else [f.get_variation_axes()[0]["default"], 700])
b = f.getlength(zin)
if b > 820: sys.exit(f"zin is {b:.0f} px breed, hooguit 820")
im = Image.new("RGBA", (1080, 1920)); d = ImageDraw.Draw(im); k = tuple(map(int, kleur.split(",")))
d.text((515, int(y)), zin, font=f, fill=k, anchor="ms", stroke_width=5, stroke_fill=(24, 14, 34, 170))
d.text((515, int(y)), zin, font=f, fill=k, anchor="ms")
im.save(uit); print(f"[tekst] '{zin}' {b:.0f} px breed, x {515-b/2:.0f} tot {515+b/2:.0f}, onderkant {y}")
PY
}

duur() { ffprobe -v error -select_streams v:0 -count_packets -show_entries stream=nb_read_packets,width,height -of csv=p=0 "$1" | tr -d '\r'; }

maak() {
  local n=$1 in uit r tmp; in=$(bron "$n") || { echo "onbekend: $n"; return 2; }
  uit="${in%.mp4}-zonderstem.mp4"; tmp="${in%.mp4}-zonderstem.bezig.mp4"
  [ -f "$in" ] || { echo "bron ontbreekt: $in"; return 2; }
  for f in "$uit" "$tmp"; do [ -e "$f" ] && { echo "bestaat al, niets gedaan: $f"; return 3; }; done
  r=$(regel "$n")
  if [ -z "$r" ]; then
    ffmpeg -v error -nostdin -n -threads 2 -i "$in" -map 0:v:0 -c copy -an -movflags +faststart "$tmp" || return 4
  else
    local a e y k z png; IFS='|' read -r a e y k z <<<"$r"; png="$(mktemp -d)/laag.png"; png=$(cygpath -m "$png")
    python -c "import sys; sys.exit(float(sys.argv[2])-float(sys.argv[1]) < 1.5)" "$a" "$e" || { echo "zin staat korter dan 1,5 s"; return 5; }
    laag "$z" "$y" "$k" "$png" || return 5
    ffmpeg -v error -nostdin -n -threads 2 -i "$in" -i "$png" -filter_complex_threads 2 \
      -filter_complex "[0:v][1:v]overlay=format=auto:enable='between(t,$a-0.01,$e-0.02)',format=yuv420p[v]" -map "[v]" -an \
      -c:v libx264 -preset medium -crf 16 -threads 2 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart "$tmp" || return 4
  fi
  [ "$(duur "$in")" = "$(duur "$tmp")" ] || { echo "FOUT: aantal beelden of maat verschilt, bekijk $tmp"; return 6; }
  [ -z "$(ffprobe -v error -select_streams a -show_entries stream=index -of csv=p=0 "$tmp")" ] || { echo "FOUT: er zit nog geluid in $tmp"; return 6; }
  mv -n "$tmp" "$uit"; echo "KLAAR $n: $uit"; (cd "$(dirname "$uit")" && sha256sum "$(basename "$uit")")
}

case ${1:-} in
  proef) D=${2:-$(mktemp -d)}; mkdir -p "$D"; for n in knie schaal arm schaal-ja; do r=$(regel $n); [ -z "$r" ] && { echo "$n: geen extra tekst"; continue; }
           IFS='|' read -r a e y k z <<<"$r"; echo "$n: $a tot $e s"; laag "$z" "$y" "$k" "$(cygpath -m "$D")/$n-laag.png" || exit 5; done; echo "plaatjes in $D";;
  alles) fout=0; for n in knie schaal arm schaal-ja; do maak $n || fout=1; done; exit $fout;;
  knie|schaal|arm|schaal-ja) maak "$1";;
  *) sed -n '2,8p' "$0"; exit 2;;
esac
