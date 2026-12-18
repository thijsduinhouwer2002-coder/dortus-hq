#!/usr/bin/env bash
# Alleen de hoofdchat start één serie, na controle van bestaande processen en logs.
# Git Bash op de HP, vanuit de bijgewerkte repository:
# bash organisatie/codex/samenwerking/blender_serie.sh Gc ridderB
# Reeds uitgevoerd? Laat die stap weg. Start nooit een tweede serie als wachtlus.
set -eu
case "$*" in
  Gc|ridderB|"Gc ridderB") ;;
  *) echo "Gebruik Gc, ridderB of Gc ridderB" >&2; exit 64 ;;
esac
for taak in "$@"; do
  [[ $taak == Gc || $taak == ridderB ]] || exit 64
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
    ridderB)
      naam=ridderB
      script=commercie/filmpjes/studio/proef_figuur.py
      zip="$map/zips/pro-schouder-b.zip"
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
  config=$(mktemp -d)
  export BLENDER_USER_RESOURCES="$config" BLENDER_USER_CONFIG="$config/config" BLENDER_USER_EXTENSIONS="$config/extensions"
  if [[ $taak == ridderB ]]; then export CJ_NAAM=Knight0; fi
  melding "$taak startpoging"
  actief=1
  code=0
  ( set -C; exec timeout "$max" "$blender" -b --factory-startup --python-exit-code 1 --python "$script" -- "$zip" "${args[@]}" "$map/$naam" > "$log" 2>&1 ) || code=$?
  if (( code != 124 && code < 128 )); then actief=0; fi
  melding "$taak exit=$code"
  if (( code )); then exit "$code"; fi
done
