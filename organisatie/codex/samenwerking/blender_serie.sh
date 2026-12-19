#!/usr/bin/env bash
# Alleen de hoofdchat start één serie, na controle van bestaande processen en logs.
# Git Bash op de HP, vanuit de bijgewerkte repository:
# bash organisatie/codex/samenwerking/blender_serie.sh Gc ridderB
# Reeds uitgevoerd? Laat die stap weg. Start nooit een tweede serie als wachtlus.
set -eu
case "$*" in
  ridderB2a|vinE-herstel|vin[EDG]|Gc|ridderB|"Gc ridderB") ;;
  *) echo "Gebruik één vinE/vinE-herstel/vinD/vinG, of ridderB2a, Gc, ridderB of Gc ridderB" >&2; exit 64 ;;
esac
for taak in "$@"; do
  [[ $taak == vinE-herstel || $taak == vin[EDG] || $taak == Gc || $taak == ridderB || $taak == ridderB2a ]] || exit 64
done
basis=${DORTUS_HP:-${USERPROFILE:?Gebruik Git Bash op de HP}}
basis=${basis//\\//}
lokaal="$basis/dortus-lokaal"
slot="$lokaal/blender-slot"
map="$lokaal/pro-schouder"
eg="$lokaal/kits-eg-2026-12-17"
blender="$basis/tools/blender/blender-5.3.0-windows-x64/blender.exe"
controleer() {
  for bestand in "$@"; do
    [[ -f "$bestand" ]] || { echo "Ontbreekt: $(basename "$bestand")" >&2; exit 66; }
  done
}
controleer "$blender"
command -v python >/dev/null || exit 69
# Alleen volledigheid. Een complete uitvoer kan nog steeds inhoudelijk afgekeurd zijn.
rapport() {
  python - "$1" "$2" <<'CHECK'
import json
import sys
from pathlib import Path

taak, mapnaam = sys.argv[1:]
mapnaam = Path(mapnaam)
gc = taak == "Gc" or taak.startswith("vin")
pad = mapnaam / ("uitslag.json" if gc else "Knight0-240.json")
r = json.loads(pad.read_text(encoding="utf-8-sig"))
n = r["delen"]
if type(n) is not int or n < 1 or "overgeslagen" not in r:
    sys.exit("Onvolledig rapport")
if gc:
    if taak.startswith("vin"):
        if (r["blender"] != "5.3.0" or n < 2 or r["fit_test"] < 2 or
                any(r[k] for k in ("open", "fouten", "vast", "verlies", "gelijmd", "dijen_samen"))):
            sys.exit("Kit vraagt onderzoek")
    if taak == "vinE-herstel":
        verwacht = {"Neck"} | {kant + " " + soort for kant in ("Left", "Right")
                               for soort in ("elbow", "knee", "shoulder", "hip")}
        regels = r["gewrichten"]
        if (n != 10 or r["overgeslagen"] or not isinstance(regels, list) or
                len(regels) != 9 or {regel.split("·")[0].strip() for regel in regels} != verwacht):
            sys.exit("Herstel E mist een verwacht gewricht of deel")
    delen = list((mapnaam / "parts").glob("*.stl"))
    if not isinstance(r["gewrichten"], list) or r["stl"] != n or len(delen) != n:
        sys.exit("Aantal delen en STL-bestanden wijkt af")
    if any(not p.is_file() or not p.stat().st_size for p in delen):
        sys.exit("Leeg of ongeldig deelbestand")
    if taak == "vinE-herstel":
        # maak_kit.py schrijft binair. https://www.loc.gov/preservation/digital/formats/fdd/fdd000505.shtml
        for deel in delen:
            with deel.open("rb") as bestand:
                kop = bestand.read(84)
            aantal = int.from_bytes(kop[80:84], "little")
            if len(kop) != 84 or not aantal or deel.stat().st_size != 84 + 50 * aantal:
                sys.exit("Ongeldige binaire STL-lengte: " + deel.name)
elif r["model"] != "Knight0" or r["hoogte_mm"] != 240 or len(r["stukken"]) != n or r["gewrichten"] != len(r["regels"]):
    sys.exit("Onvolledig ridderrapport")
CHECK
}
# Hetzelfde atomaire mkdir als slot.sh, één keer voor de volledige serie.
if ! mkdir "$slot" 2>/dev/null; then
  echo "Slot bezet of ontoegankelijk. Controleer eigenaar. Geen start." >&2
  exit 75
fi
eigenaar="$slot/serie"
actief=0
opruimen() {
  if (( actief )); then
    echo "Processtatus onzeker. Laat slot staan tot handmatige procescontrole." >&2
  else
    rm -f "$eigenaar"
    rmdir "$slot"
  fi
}
trap opruimen EXIT
trap 'exit 130' INT TERM HUP
melding() {
  printf '%s UTC pid=%s %s\n' "$(date -u +%FT%T)" "$$" "$*" | tee "$eigenaar" >> "$map/serie.log"
}
for taak in "$@"; do
  case "$taak" in
    vinE-herstel|vin[EDG])
      # Eén proef per aanroep. Pas verder na inhoudelijke controle.
      letter=${taak#vin}
      naam="vin-fb24b2fb0-$letter"
      if [[ $taak == vinE-herstel ]]; then
        letter=E
        oud="$map/vin-fb24b2fb0-E"
        if [[ ! -d $oud || ! -f $oud.log || -e $oud/uitslag.json ]]; then
          melding "Herstel vereist de afgebroken E-proef zonder rapport"
          exit 73
        fi
      fi
      script="producten/blender-gewrichten/levering/maak_kit.py"
      zip="$map/zips/pro-vin-fb24b2fb0.zip"
      model="$map/vin-invoer/AvatarSample_$letter.vrm"
      args=("$model" 30)
      max=5400 ;;
    Gc)
      naam=c-G
      script="$eg/src/ontwerp/voorbeeldfiguur/bron/bouw.py"
      zip="$map/zips/pro-eg-c-diag.zip"
      modellen=()
      while IFS= read -r -d '' pad; do modellen+=("$pad"); done < <(find "$eg/a" -name AvatarSample_G.vrm -print0)
      [[ ${#modellen[@]} == 1 ]] || { echo "Verwacht precies één G" >&2; exit 66; }
      model=${modellen[0]}
      args=("$model" 30)
      max=2800 ;;
    ridderB|ridderB2a)
      naam=$taak
      script=commercie/filmpjes/studio/proef_figuur.py
      zip="$map/zips/pro-schouder-b.zip"
      if [[ $taak == ridderB2a ]]; then
        controleer "$script"
        script="$(dirname "$0")/groei/schouderlog.py"
        zip="$map/zips/pro-schouder-b2a.zip"
      fi
      model="$lokaal/held/dl/Knight_0.blend"
      args=("$model" 240 Sword,Shield)
      max=1500 ;;
  esac
  controleer "$script" "$zip" "$model"
  log="$map/$naam.log"
  if [[ -e "$map/$naam" || -e "$log" ]]; then
    melding "$taak geweigerd, uitvoer of log bestaat"
    exit 73
  fi
  if [[ $taak == vin* ]]; then
    hashes=$(python - "$zip" "$model" "$script" <<'BRON'
import hashlib, sys, zipfile
with zipfile.ZipFile(sys.argv[1]) as pakket:
    namen = [n for n in pakket.namelist() if n.endswith("betaald/herstel.py")]
    if len(namen) != 1:
        sys.exit("Verwacht één herstelmodule")
    bron = pakket.read(namen[0]).replace(b"\r\n", b"\n")
    if hashlib.sha256(bron).hexdigest() != "d8b0a37add2bc1b2d867f60c6ca74bdea6c8c544809712430c16158de731342b":
        sys.exit("Andere herstelmodule dan fb24b2fb0")
for pad in sys.argv[1:]:
    meting = hashlib.sha256()
    with open(pad, "rb") as bestand:
        for blok in iter(lambda: bestand.read(1048576), b""):
            meting.update(blok)
    print(meting.hexdigest())
BRON
    ) || exit 66
    if [[ $taak == vinE-herstel ]]; then
      vorig=$(grep -F ' vinE sha256 zip vrm script ' "$map/serie.log" | tail -1)
      if [[ ${vorig##* script } != "${hashes//$'\n'/ }" ]]; then
        melding "E-herstel geweigerd, andere of onbekende invoer"
        exit 66
      fi
    fi
    melding "$taak sha256 zip vrm script ${hashes//$'\n'/ }"
  fi
  if [[ $taak == ridderB2a ]]; then
    ziphash=$(python - "$zip" <<'PATCH'
import hashlib, sys, zipfile
with zipfile.ZipFile(sys.argv[1]) as pakket:
    for pad, gewenst in {
        "betaald/rig.py": "431e131a75f4961e1207d9912fe431a7f47574d83469a335cf60596a66e78b20",
        "kern/botten.py": "04fb225313601d82b3955dc04c3230d34069e8df363c3d1f1c0280d8bf08170a",
    }.items():
        if pakket.namelist().count(pad) != 1 or hashlib.sha256(
                pakket.read(pad).replace(b"\r\n", b"\n")).hexdigest() != gewenst:
            sys.exit("Verkeerde A+B2a bron: " + pad)
# De hoofdchat rapporteerde de eerste 16 hextekens van de gekeurde ZIP.
with open(sys.argv[1], "rb") as bestand:
    waarde = hashlib.sha256(bestand.read()).hexdigest()
if not waarde.startswith("48bbee53275fb3bb"):
    sys.exit("Andere ZIP dan gekeurde ridderB2a")
print(waarde)
PATCH
    ) || exit 66
    melding "$taak sha256 zip ${ziphash%$'\r'}"
    # Alleen technisch bewijs. De inhoudelijke keuring blijft bij de hoofdchat.
    herstel="$map/vin-fb24b2fb0-E-herstel"
    if ! grep -Fq ' vinE-herstel uitvoer aanwezig, inhoudelijke controle open' "$map/serie.log" ||
       [[ ! -s "$herstel/uitslag.json" ]] || ! rapport vinE-herstel "$herstel"; then
      melding "$taak geweigerd, vinE-herstel mist succesvolle afloop of volledige uitvoer"
      exit 65
    fi
  fi
  if [[ $taak == vin* || $taak == ridderB2a ]]; then
    # Voorlopige startmarges na de afgebroken E-proef, geen voorspelling van piekgebruik.
    if ! vrij=$(powershell.exe -NoProfile -NonInteractive -Command \
      '$ErrorActionPreference="Stop"; $m=Get-CimInstance Win32_PerfFormattedData_PerfOS_Memory; if ($null -eq $m.CommittedBytes -or $null -eq $m.CommitLimit) {exit 1}; "{0} {1}" -f $m.AvailableMBytes,[math]::Floor((([double]$m.CommitLimit)-([double]$m.CommittedBytes))/1MB)'); then
      melding "$taak geweigerd, geheugenmeting mislukt"
      exit 69
    fi
    vrij=${vrij%$'\r'}
    if [[ ! $vrij =~ ^([0-9]+)[[:space:]]([0-9]+)$ ]]; then
      melding "$taak geweigerd, geheugenmeting onbekend"
      exit 69
    fi
    ram=${BASH_REMATCH[1]}
    ruimte=${BASH_REMATCH[2]}
    melding "$taak MiB beschikbaar RAM=$ram commit=$ruimte"
    if (( 10#$ram < 6144 || 10#$ruimte < 8192 )); then
      melding "$taak uitgesteld wegens geheugen"
      exit 75
    fi
  fi
  # Een oude keten of handmatige run kan buiten het gedeelde slot draaien.
  # Controleer onder het slot vóór elke stap. Stop nooit andermans proces.
  if ! aantal=$(powershell.exe -NoProfile -NonInteractive -Command '$ErrorActionPreference = "Stop"; [System.Diagnostics.Process]::GetProcessesByName("blender").Length'); then
    melding "$taak geweigerd, procescontrole mislukt"
    exit 69
  fi
  aantal=${aantal%$'\r'}
  if [[ ! $aantal =~ ^[0-9]+$ ]]; then
    melding "$taak geweigerd, processtatus onbekend"
    exit 69
  fi
  if [[ $aantal != 0 ]]; then
    melding "$taak geweigerd, Blender actief buiten serie"
    exit 75
  fi
  config=$(mktemp -d)
  export BLENDER_USER_RESOURCES="$config" BLENDER_USER_CONFIG="$config/config" BLENDER_USER_EXTENSIONS="$config/extensions"
  if [[ $taak == ridderB || $taak == ridderB2a ]]; then export CJ_NAAM=Knight0; fi
  melding "$taak startpoging"
  actief=1
  code=0
  ( set -C; exec timeout "$max" "$blender" -b --factory-startup --python-exit-code 1 --python "$script" -- "$zip" "${args[@]}" "$map/$naam" > "$log" 2>&1 ) || code=$?
  if (( code != 124 && code < 128 )); then actief=0; fi
  melding "$taak exit=$code"
  if (( code )); then exit "$code"; fi
  if ! rapport "$taak" "$map/$naam" >> "$log" 2>&1; then
    melding "$taak rapport onvolledig, serie gestopt"
    exit 65
  fi
  melding "$taak uitvoer aanwezig, inhoudelijke controle open"
done
