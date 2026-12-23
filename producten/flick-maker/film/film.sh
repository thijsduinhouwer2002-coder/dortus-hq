#!/bin/bash
# Staande filmpjes van het uitschuifzwaard uit de echte STL's. Films staan in films.json: 1 naam, 2 acht grepen, 3 wortel, 4 roos, 5 roos voor Valentijn.
#   bash film.sh kijk 1           geen Blender: rekent alles door en tekent een grove schets, 1 tot 3 min per film
#   bash film.sh proef 1          10 beelden op halve maat in Blender, met keuring en overzichtsblad
#   bash film.sh vol 1            alle beelden, keuring en mp4. Afgebroken? Zelfde regel nog eens: beelden die er zijn slaat hij over
#   bash film.sh nacht            alle films achter elkaar; TOT=07:00 bash film.sh nacht stopt netjes om die tijd
#   bash film.sh montage 1        alleen tekst en mp4 opnieuw, bijvoorbeeld na een andere zin in films.json
# In plaats van 1 mag ook "1 3" of alles. Uitvoer: dortus-uitgaven/flick-film (buiten de repo). Plaatst niets en verwijdert niets.
# Omgeving: EXPO=0.3 (lichter)  SAMPLES=32  VAAG=0 (sneller, zonder bewegingsvaagheid)  MUZIEK=<rechtenvrij bestand>  FLICK_WERK=<andere map>
set -u
HIER="$(cd "$(dirname "$0")" && pwd -W)"; B=C:/Users/thijs/tools/blender/blender-5.3.0-windows-x64/blender.exe
W=${FLICK_WERK:-C:/Users/thijs/Projects/dortus-uitgaven/flick-film}; SLOT=C:/Users/thijs/dortus-lokaal/blender-slot; HEB=0; WAKKER=; export PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1
OPDRACHT=${1:-}; shift || true; FILMS="${*:-alles}"; [ "$FILMS" = alles ] && FILMS="4 5 1 2 3"
case $OPDRACHT in kijk|proef|vol|nacht|montage) ;; *) sed -n '2,10p' "$0"; exit 2;; esac
for f in $FILMS; do case $f in 1|2|3|4|5) ;; *) echo "onbekende film: $f"; exit 2;; esac; done
mkdir -p "$W/log" || exit 2
zeg() { echo "$(date +%H:%M) $*" | tee -a "$W/log/film.log"; }
geef_slot() { [ "$HEB" = 1 ] && rmdir "$SLOT" 2>/dev/null; HEB=0; return 0; }
trap 'geef_slot; [ -n "$WAKKER" ] && kill "$WAKKER" 2>/dev/null' EXIT; trap 'exit 130' INT TERM
export EIND=0
if [ -n "${TOT:-}" ]; then EIND=$(date -d "$TOT" +%s) || exit 2; [ "$EIND" -gt "$(date +%s)" ] || EIND=$((EIND + 86400)); fi
neem_slot() { # hetzelfde slot als de andere Blender-scripts; nooit het slot of de Blender van een ander aanraken
  local n=0
  until ! tasklist //fi "imagename eq blender.exe" | grep -qi blender.exe && mkdir "$SLOT" 2>/dev/null; do
    if [ "$OPDRACHT" != nacht ] && [ $n -ge 20 ]; then zeg "er draait al 10 minuten een andere Blender (of $SLOT ligt er nog), ik stop"; return 1; fi
    [ $((n % 20)) = 0 ] && zeg "wacht op een andere Blender"; n=$((n + 1)); [ "$EIND" = 0 ] || [ "$(date +%s)" -lt "$EIND" ] || return 9; sleep 30
  done; HEB=1; }
blender() { # $1 film, $2 uitvoermap, $3 proef of vol
  local log="$W/log/film$1-$3-$(date +%d%m-%H%M%S).log" rc; neem_slot || return $?
  timeout -k 20 4h "$B" -b --factory-startup --python-exit-code 1 --python "$HIER/flick_film.py" -- "$W" "$1" "$2" "$3" > "$log" 2>&1; rc=$?; geef_slot
  grep -aE "^\[film\]|Error|Traceback" "$log" | tail -4; [ $rc = 9 ] && return 9
  [ $rc = 0 ] && grep -qa "^\[film\] KLAAR" "$log" || { zeg "film $1 $3 MISLUKT (code $rc), zie $log"; return 1; }; }
een() { # $1 film
  local f=$1 map cel=0.5 rc; [ "$OPDRACHT" = kijk ] && cel=1
  local WERKMAP=$W; [ "$OPDRACHT" = kijk ] && WERKMAP=$W/kijk
  mkdir -p "$WERKMAP"
  if [ "$OPDRACHT" != montage ]; then node "$HIER/delen.mjs" "$WERKMAP" "$f" $cel || { zeg "film $f: de delen lukten niet"; return 1; }; fi
  if [ "$OPDRACHT" = kijk ]; then python "$HIER/controle.py" "$WERKMAP" "$f" schets; return; fi
  python "$HIER/controle.py" "$W" "$f" vooraf || { zeg "film $f: controle vooraf niet goed, niets gerenderd"; return 1; }
  map="$W/film$f-$(python "$HIER/controle.py" "$W" "$f" stempel | tr -d '\r')"
  if [ "$OPDRACHT" = proef ]; then
    map="$map-proef"; blender "$f" "$map" proef || return $?
    python "$HIER/controle.py" "$W" "$f" beelden "$map"; rc=$?; python "$HIER/montage.py" blad "$W" "$f" "$map"; return $rc
  fi
  if [ "$OPDRACHT" != montage ]; then blender "$f" "$map" vol || return $?; fi
  python "$HIER/controle.py" "$W" "$f" beelden "$map" || { zeg "film $f: keuring van de beelden niet goed, geen mp4 gemaakt; beelden staan in $map"; return 1; }
  python "$HIER/montage.py" "$W" "$f" "$map" "$W/film$f-$(date +%d%m-%H%M%S).mp4" || return 1; }
[ "$OPDRACHT" = nacht ] && { python "$HIER/../../../ontwerp/winkelset/fabriek_regie.py" wakker "$(cat /proc/$$/winpid 2>/dev/null || echo 0)" >/dev/null 2>&1 & WAKKER=$!; }
FOUT=0
for f in $FILMS; do
  T0=$(date +%s); een "$f"; rc=$?
  [ $rc = 9 ] && { zeg "de tijd is op bij film $f; zelfde regel gaat verder"; exit 9; }
  if [ $rc = 0 ]; then zeg "film $f $OPDRACHT GOED in $(( ($(date +%s) - T0) / 60 )) min"; else FOUT=1; zeg "film $f $OPDRACHT NIET GOED"; fi
done
exit $FOUT
