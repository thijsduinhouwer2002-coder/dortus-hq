#!/bin/bash
# Filmfabriek: 's nachts zonder toezicht een Short van 28 s per figuur. Figuren staan in fabriek_figuren.json, de volgorde daar is de draaivolgorde.
#   bash ontwerp/winkelset/fabriek.sh lijst              controleert de lijst (bestanden, licenties, vragen); een paar tellen
#   DROOG=1 bash ontwerp/winkelset/fabriek.sh nacht      laat zien wat er zou gebeuren, start niets
#   bash ontwerp/winkelset/fabriek.sh een ridder         een figuur helemaal, ook overdag; zijn alle opnames er al, dan alleen de montage
#   TOT=07:00 bash ontwerp/winkelset/fabriek.sh nacht    alle figuren achter elkaar tot die tijd; begint geen stap die niet meer past
#   bash ontwerp/winkelset/fabriek.sh proefronde         alleen figuren die Pro nog nooit haalde: bouwen en een keer snijden, zonder scherm
#   bash ontwerp/winkelset/fabriek.sh stand              waar staat elk figuur
#   bash ontwerp/winkelset/fabriek.sh vrijgeven ridder   nog een kans na twee storingen of na afvallen
# Hervatten: dezelfde regel nog eens. Elke stap die af is heeft een bestandje .klaar-<stap> en wordt overgeslagen; losse plankbeelden ook.
# Netjes stoppen: maak het bestand winkelset-2212/fabriek/STOP; hij maakt de lopende stap af.
# Het scherm mag niet vergrendeld zijn voor begin, knop en buigen (aan laten staan regelt dit script). Is het dat wel, dan doet hij alleen de stappen zonder scherm.
# Uitvoer: winkelset-2212/fabriek-klaar/<nr>-<id>/ (nr = plaatsvolgorde uit fabriek_teksten.json) met film, titel, beschrijving, reactie, plaatsblad en keuring.json. Afgekeurd: fabriek-nakijken/. Plaatst niets.
# Omgeving: BEELDEN=30 (opname per seconde)  TOT=07:00  GELUID=<map met muziek die we mogen gebruiken>  DROOG=1  SLOTNEGEREN=1 (vergrendelcheck uit)
# Ruimt alleen eigen losse schermafdrukken op (ruw/b*.png, nadat de mp4 er is). De plankbeelden blijven staan, zodat de montage altijd opnieuw kan.
set -u
HIER="$(cd "$(dirname "$0")" && pwd -W)"
B=C:/Users/thijs/tools/blender/blender-5.3.0-windows-x64/blender.exe
U=C:/Users/thijs/Projects/dortus-uitgaven; W=$U/winkelset-2212; Z=$U/click-joints-pro-1.2.30/click_joints_pro-1.2.30.zip
export FAB_WERK=${FAB_WERK:-$W/fabriek} PYTHONUTF8=1 BLENDER_USER_RESOURCES=$W/bl_user BEELDEN=${BEELDEN:-30}
KLAAR=${FAB_KLAAR:-$FAB_WERK-klaar}; NAKIJK=${FAB_NAKIJK:-$FAB_WERK-nakijken}; SLOT=C:/Users/thijs/dortus-lokaal/blender-slot; DROOG=${DROOG:-0}
R() { python "$HIER/fabriek_regie.py" "$@"; }
zeg() { local t; t="$(date +%H:%M) $*"; echo "$t"; [ "$DROOG" = 1 ] || echo "$t" >> "$FAB_WERK/fabriek.log"; }
OPDRACHT=${1:-}; WIE=${2:-}
case $OPDRACHT in
  lijst|stand) R "$OPDRACHT"; exit $?;;
  een|vrijgeven) R ids | tr -d '\r' | grep -q "^${WIE:-leeg} " || { echo "onbekend figuur: ${WIE:-geen naam gegeven}"; exit 2; };;
  nacht|proefronde) ;;
  *) sed -n '2,18p' "$0"; exit 2;;
esac
if [ "$OPDRACHT" = vrijgeven ]; then                                       # oude meldingen blijven bewaard onder een andere naam
  for f in "$FAB_WERK/$WIE/.afgevallen" "$FAB_WERK/$WIE"/.mislukt-*; do [ -f "$f" ] && mv "$f" "$(dirname "$f")/oud$(basename "$f")-$(date +%d%m-%H%M%S)"; done
  echo "$WIE mag weer"; exit 0
fi

R lijst || exit 2
for f in "$B" "$Z"; do [ -f "$f" ] || { echo "ontbreekt: $f"; exit 2; }; done
EIND=0; if [ "$OPDRACHT" != een ] || [ -n "${TOT:-}" ]; then EIND=$(date -d "${TOT:-07:00}" +%s) || exit 2; [ "$EIND" -gt "$(date +%s)" ] || EIND=$((EIND + 86400)); fi
SCHERMSTUK=0; HEB=0; BEZET=(); VANONS=$FAB_WERK/slot-is-van-ons; PIDF=$FAB_WERK/draait.pid
if [ "$DROOG" != 1 ]; then
  mkdir -p "$FAB_WERK" "$KLAAR" "$NAKIJK"
  if [ -f "$PIDF" ] && kill -0 "$(cat "$PIDF")" 2>/dev/null; then echo "De fabriek draait al (proces $(cat "$PIDF"))"; exit 3; fi
  # na stroomuitval ligt ons eigen slot er nog; een slot van een ander raken we nooit aan
  if [ -f "$VANONS" ] && [ -d "$SLOT" ] && ! tasklist //fi "imagename eq blender.exe" | grep -qi blender.exe; then rmdir "$SLOT" 2>/dev/null && zeg "oud slot van een afgebroken nacht opgeruimd"; fi
  [ -e "$FAB_WERK/STOP" ] && mv "$FAB_WERK/STOP" "$FAB_WERK/STOP-oud"
  echo $$ > "$PIDF"; R wakker "$(cat /proc/$$/winpid 2>/dev/null || echo 0)" >/dev/null 2>&1 & WAKKER=$!
fi
geef_slot() { [ "$HEB" = 1 ] && { rmdir "$SLOT" 2>/dev/null; rm -f "${VANONS:?}"; HEB=0; }; return 0; }
opruimen() { geef_slot; [ "$DROOG" = 1 ] || { rm -f "${PIDF:?}"; [ -n "${WAKKER:-}" ] && kill "$WAKKER" 2>/dev/null; }; return 0; }
trap opruimen EXIT; trap 'exit 130' INT TERM

past() { # $1 = seconden die de stap ongeveer kost
  [ "$DROOG" = 1 ] && return 0; [ -e "$FAB_WERK/STOP" ] && { zeg "STOP gevonden"; return 1; }
  [ "$EIND" = 0 ] || [ $(($(date +%s) + $1)) -le "$EIND" ]; }
neem_slot() { # wacht tot er geen andere Blender is; andere rollen gebruiken hetzelfde slot
  local n=0
  while :; do
    if ! tasklist //fi "imagename eq blender.exe" | grep -qi blender.exe && mkdir "$SLOT" 2>/dev/null; then HEB=1; echo $$ > "$VANONS"; return 0; fi
    [ $((n % 20)) = 0 ] && zeg "wacht op een andere Blender"; n=$((n + 1)); past "$1" || return 1; sleep 30
  done; }
vergrendeld() { [ "${SLOTNEGEREN:-0}" = 1 ] && return 1; tasklist //fi "imagename eq LogonUI.exe" | grep -qi LogonUI.exe; }
ruimte() { [ "$(df -Pk /c | awk 'NR==2{print int($4/1048576)}')" -ge 15 ] || { zeg "minder dan 15 GB vrij, ik stop"; return 1; }; }
af() { [ -f "$M/.klaar-$1" ]; }
verplaats() { # $1 naar $2. Heeft iemand het bestand open, dan tien keer opnieuw met 5 s ertussen, daarna kopieren
  local n; for n in 1 2 3 4 5 6 7 8 9 10; do mv "$1" "$2" 2>/dev/null && return 0; [ "$n" = 1 ] && zeg "bezet, ik probeer het nog even: $1"; sleep "${WACHTS:-5}"; done
  cp "$1" "$2" 2>/dev/null && zeg "gekopieerd in plaats van hernoemd: $2"; }
kopieer() { local n; for n in 1 2 3 4 5 6 7 8 9 10; do cp "$@" 2>/dev/null && return 0; sleep "${WACHTS:-5}"; done; return 1; }
is_bezet() { BEZET+=("$ID"); zeg "$ID $1: een bestand bleef bezet, ik ga door met het volgende figuur en probeer dit aan het eind nog eens"; return 1; }      # telt niet als storing
klaar() { echo "$2" > "$M/.klaar-$1.deel" && verplaats "$M/.klaar-$1.deel" "$M/.klaar-$1"; zeg "$ID $1 klaar in $(( ($(date +%s) - BEGONNEN) / 60 )) min"; }
mislukt() { date '+%d-%m %H:%M' >> "$M/.mislukt-$1"; zeg "$ID $1 MISLUKT: $2"; return 1; }
kans() { [ "$OPDRACHT" = een ] || [ ! -f "$M/.mislukt-$1" ] || [ "$(wc -l < "$M/.mislukt-$1")" -lt 2 ] || { zeg "$ID: $1 mislukte al twee keer, overgeslagen (fabriek.sh vrijgeven $ID)"; return 1; }; }
reden() { # $1 = log, $2 = afsluitcode: een leesbare zin, ook als het script zelf geen fout meldde
  local r; r=$(grep -aE "^\[(fabriek|plank|opname6)\] (FOUT|STOP)" "$1" | tail -1 | tr -d '\r' | cut -c1-200)
  [ -n "$r" ] || r=$(grep -aE "^[A-Za-z_.]*(Error|Exception|Interrupt)\b" "$1" | tail -1 | tr -d '\r' | cut -c1-200)
  if [ "$2" = 124 ] || [ "$2" = 137 ]; then r="duurde te lang, na de harde stop afgebroken"
  elif [ -n "$r" ]; then :
  elif grep -qaE "^\[(fabriek|plank|opname6)\] KLAAR" "$1"; then r="Blender was klaar, het ging daarna mis (mp4 of kopie)"
  elif grep -qa "^Blender quit" "$1"; then r="Blender is netjes afgesloten voordat het script klaar was en zonder fout; meestal is het venster van buiten gesloten"
  else r="Blender stopte zonder afsluitregel (gecrasht of afgebroken); laatste regel: $(grep -av "Draw window" "$1" | grep -a '[^[:space:]]' | tail -1 | tr -d '\r' | cut -c1-160)"; fi
  echo "$r (code $2)"; }
valt_af() { echo "$1" > "$M/.afgevallen"; zeg "$ID VALT AF: $1"; return 1; }

# Afsluitcodes van een stap: 0 verder, 1 volgend figuur, 9 de tijd is op
zonder_scherm() { # $1 stap, $2 geschatte seconden, $3 harde stop, $4 wat de stap oplevert, rest = argumenten van Blender
  local s=$1 g=$2 h=$3 op=$4 log rc; shift 4; af "$s" && return 0; kans "$s" || return 1
  if [ "$DROOG" = 1 ]; then echo "  $s: blender -b $*" | cut -c1-230; return 0; fi
  past "$g" || return 9; ruimte || return 9; neem_slot "$g" || return 9; BEGONNEN=$(date +%s); log="$M/$s-$(date +%d%m-%H%M%S).log"
  timeout -k 20 "$h" "$B" -b "$@" > "$log" 2>&1; rc=$?; geef_slot; grep -aE "^\[(fabriek|plank)\] (LET OP|VALT|FOUT|KLAAR)" "$log" | tail -4 | cut -c1-240
  [ $rc = 7 ] && { valt_af "$(grep -a 'VALT AF' "$log" | tail -1 | tr -d '\r' | sed 's/.*VALT AF: //')"; return 1; }
  [ $rc = 0 ] && grep -qaE "^\[(fabriek|plank)\] KLAAR" "$log" || { mislukt "$s" "$(reden "$log" "$rc"), zie $log"; return 1; }
  klaar "$s" "$op"; }

met_scherm() { # $1 stap, $2 geschatte seconden, $3 harde stop, $4 blend
  local s=$1 uit rc waarom keer=${5:-1}; af "$s" && return 0; kans "$s" || return 1
  if [ "$DROOG" = 1 ]; then echo "  $s: blender op het scherm, fabriek_opname.py $s $4"; return 0; fi
  [ "$SCHERMSTUK" = 1 ] && return 1; past "$2" || return 9; ruimte || return 9
  if vergrendeld; then zeg "scherm is vergrendeld: vannacht alleen stappen zonder scherm"; SCHERMSTUK=1; return 1; fi
  neem_slot "$2" || return 9; BEGONNEN=$(date +%s); uit="$M/$s-$(date +%d%m-%H%M%S)"; mkdir -p "$uit"
  VENSTER=1080x1920 FAB_META="$M/meta.json" timeout -k 20 "$3" "$B" --factory-startup --window-geometry 400 0 1080 1000 --enable-event-simulate \
    --python "$HIER/fabriek_opname.py" -- "$s" "$Z" "$4" "$uit/ruw" > "$uit/blender.log" 2>&1; rc=$?; geef_slot
  grep -aE "\[opname6\] (LET OP|FOUT|MISLUKT|KLAAR|Figure)" "$uit/blender.log" | tail -4 | cut -c1-240
  grep -qa "HOOG MISLUKT" "$uit/blender.log" && { zeg "het hoge venster lukt niet (scherm uit of vergrendeld?): vannacht alleen stappen zonder scherm"; SCHERMSTUK=1; return 1; }
  grep -qa "FOUT VALT AF" "$uit/blender.log" && { valt_af "$(grep -a 'FOUT VALT AF' "$uit/blender.log" | tail -1 | tr -d '\r' | sed 's/.*VALT AF: //')"; return 1; }
  python "$HIER/opname_vloeiend.py" film "$uit/ruw" "$uit/$s.mp4" && [ -s "$uit/$s.mp4" ] && cp "$uit/ruw/opname.json" "$uit/$s.json" || {
    waarom="$(reden "$uit/blender.log" "$rc"), zie $uit/blender.log"
    # Een keer opnieuw, met dezelfde controles. Niet na de harde stop (kost uren) en niet als de opname zelf af was. Afvallen en HOOG MISLUKT zijn hierboven al weg.
    if [ "$keer" = 1 ] && [ $rc != 124 ] && [ $rc != 137 ] && ! grep -qa "^\[opname6\] KLAAR" "$uit/blender.log" && past "$2"; then
      zeg "$ID $s ging mis: $waarom. Ik probeer het een keer opnieuw"; sleep "${WACHTS:-5}"; met_scherm "$1" "$2" "$3" "$4" 2; return $?; fi
    [ "$keer" = 1 ] || waarom="ook de tweede keer: $waarom"
    mislukt "$s" "$waarom"; return 1; }
  rm -f "${uit:?}/ruw"/b[0-9]*.png; klaar "$s" "$uit"; }

film() { # knippen, montage, geluid, tekst, zelfcontrole, nette map
  local uit doel rc l goed merk d; kans film || return 1
  if [ "$DROOG" = 1 ]; then echo "  film: knippenlijst, short_a_montage.sh, tekst en keuring"; return 0; fi
  past 600 || return 9; BEGONNEN=$(date +%s)
  R knippen "$M" "$M/knippen.json" || { mislukt film "knippenlijst"; return 1; }
  # Lag er al een hele montage van precies deze knippen en opnames, dan die gebruiken: alleen de laatste stappen lopen dan opnieuw
  merk=$(cat "$M/knippen.json" "$M/.klaar-begin" "$M/.klaar-knop" "$M/.klaar-buigen" "$M/.klaar-plank" | sha256sum | cut -c1-16); uit=""
  for d in "$M"/film-*/; do [ -f "$d.montage-af" ] && [ "$(cat "$d.montage-af")" = "$merk" ] && uit=${d%/}; done
  if [ -n "$uit" ]; then zeg "$ID: montage was al af, ik ga verder met $uit"; else
    uit="$M/film-$(date +%d%m-%H%M%S)"
    BEGIN="$(cat "$M/.klaar-begin")/begin.mp4" KNOP="$(cat "$M/.klaar-knop")/knop.mp4" BUIGEN="$(cat "$M/.klaar-buigen")/buigen.mp4" PLANK="$(cat "$M/.klaar-plank")" \
      KNIPPEN="$M/knippen.json" UIT="$uit" bash "$HIER/short_a_montage.sh" || { mislukt film "montage"; return 1; }
    echo "$merk" > "$uit/.montage-af"; fi
  if [ -f "$uit/short-a.mp4" ] && [ ! -f "$uit/stil.mp4" ]; then verplaats "$uit/short-a.mp4" "$uit/stil.mp4" || { is_bezet film; return 1; }; fi
  kopieer "$uit/stil.mp4" "$uit/$ID.mp4" || { is_bezet film; return 1; }
  ffmpeg -v error -nostdin -y -i "$uit/$ID.mp4" -frames:v 1 -update 1 "$uit/eerste.png" || { mislukt film "eerste beeld"; return 1; }
  if [ -n "${GELUID:-}" ]; then                                            # elk figuur een ander nummer uit de map, het beeld blijft bit voor bit gelijk
    goed=(); for l in "$GELUID"/*.mp3 "$GELUID"/*.wav; do [ -f "$l" ] && goed+=("$l"); done
    if [ ${#goed[@]} -gt 0 ]; then l=${goed[$((NR % ${#goed[@]}))]}
      ffmpeg -v error -nostdin -y -stream_loop -1 -i "$l" -i "$uit/stil.mp4" -map 1:v:0 -map 0:a:0 -c:v copy -af "loudnorm=I=-16:TP=-1.5,afade=t=out:st=27:d=1" -c:a aac -b:a 192k -ar 48000 -t 28 -movflags +faststart "$uit/$ID.mp4" || { mislukt film "geluid"; return 1; }
      zeg "$ID muziek: $(basename "$l")"; else zeg "LET OP: geen mp3 of wav in $GELUID, film blijft stil"; fi; fi
  R tekst "$M" "$uit" || { mislukt film "tekst"; return 1; }
  R keur "$M" "$uit"; rc=$?; [ $rc = 0 ] || [ $rc = 6 ] || { mislukt film "zelfcontrole viel om ($rc)"; return 1; }
  if [ $rc = 0 ]; then doel="$KLAAR/$(R nummer "$ID" | tr -d '\r')-$ID"; [ -d "$doel" ] && doel="$doel-$(date +%d%m-%H%M)"; else doel="$NAKIJK/$ID-$(date +%d%m-%H%M)"; fi
  mkdir "$doel" && kopieer "$uit"/{"$ID.mp4",eerste.png,blad.jpg,titel.txt,beschrijving.txt,reactie.txt,plaatsen.md,keuring.json} "$doel/" || { is_bezet film; return 1; }
  klaar film "$doel"; zeg "$ID: $([ $rc = 0 ] && echo GOED || echo NAKIJKEN) $doel"; }

figuur() { # $1 id, $2 bewezen, $3 alles of proef
  local gesneden; ID=$1; M="$FAB_WERK/$ID"; [ "$DROOG" = 1 ] && echo "$ID" || mkdir -p "$M"; [ -f "$M/.afgevallen" ] && return 1; af film && [ "$OPDRACHT" != een ] && return 0      # `een` maakt de montage altijd opnieuw
  export ZAAD=$NR FAB_MIN=4; [ "$DROOG" = 1 ] || R figuur "$ID" "$M/figuur.json" || return 1
  zonder_scherm bouw 420 1800 "$M/figuur.blend" --factory-startup --python "$HIER/fabriek_bouw.py" -- bouw "$Z" "$M/figuur.json" "$M" || return $?
  if [ "$2" = 0 ]; then zonder_scherm proef 1500 5400 "$M/proef.json" --factory-startup --python "$HIER/fabriek_bouw.py" -- proef "$Z" "$M/figuur.json" "$M" || return $?; fi
  [ "$3" = proef ] && return 0
  met_scherm knop 3000 7200 "$M/figuur.blend" || return $?                 # eerst het duurste en onzekerste: valt het figuur hier af, dan kostte de rest niets
  met_scherm begin 900 2400 "$M/figuur.blend" || return $?
  gesneden=na-knop.blend; [ "$DROOG" = 1 ] || gesneden="$(cat "$M/.klaar-knop")/ruw/na-knop.blend"
  met_scherm buigen 1200 3600 "$gesneden" || return $?
  zonder_scherm plank 1800 5400 "$M/plank" "$gesneden" --factory-startup --python-exit-code 1 --python "$HIER/fabriek_plank.py" -- "$M/plank" vol || return $?
  film; }

NR=0; GEMAAKT=0; WAT=alles; [ "$OPDRACHT" = proefronde ] && WAT=proef
zeg "start $OPDRACHT $WIE, $([ "$EIND" = 0 ] && echo zonder eindtijd || echo "tot $(date -d @"$EIND" +%H:%M)"), opname $BEELDEN beelden per seconde"
while read -r id bewezen; do
  NR=$((NR + 1)); [ "$OPDRACHT" = een ] && [ "$id" != "$WIE" ] && continue; [ "$WAT" = proef ] && [ "$bewezen" = 1 ] && continue
  was=0; [ -f "$FAB_WERK/$id/.klaar-film" ] && was=1
  figuur "$id" "$bewezen" $WAT < /dev/null; rc=$?
  [ $was = 0 ] && [ -f "$FAB_WERK/$id/.klaar-film" ] && GEMAAKT=$((GEMAAKT + 1))
  [ $rc = 9 ] && { zeg "de tijd is op of er is om stoppen gevraagd; morgen verder met dezelfde regel"; break; }
done < <(R ids | tr -d '\r')
if [ ${#BEZET[@]} -gt 0 ]; then                                            # alles was af op een bezet bestand na: nog een kans
  WEER=("${BEZET[@]}"); BEZET=(); NR=0
  while read -r id bewezen; do NR=$((NR + 1)); [[ " ${WEER[*]} " = *" $id "* ]] || continue; figuur "$id" "$bewezen" $WAT < /dev/null; [ -f "$FAB_WERK/$id/.klaar-film" ] && GEMAAKT=$((GEMAAKT + 1)); done < <(R ids | tr -d '\r')
  [ ${#BEZET[@]} -gt 0 ] && zeg "LET OP, nog steeds bezet: ${BEZET[*]}. Sluit het bestand en draai: fabriek.sh een <figuur>"
fi
zeg "einde: $GEMAAKT films erbij"; [ "$DROOG" = 1 ] || R stand
