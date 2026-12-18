#!/usr/bin/env bash
# Lokale integratieproef met een nep-Blender. Geen toegang tot bestaande HP-taken.
set -eu
runner="$(cd "$(dirname "$0")" && pwd)/blender_serie.sh"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cd "$tmp"
export DORTUS_HP="$tmp/test hp"
l="$DORTUS_HP/dortus-lokaal"
m="$l/pro-schouder"
eg="$l/kits-eg-2026-12-17"
tools="$DORTUS_HP/tools/blender/blender-5.3.0-windows-x64"
mkdir -p "$tools" "$m/zips" "$eg/a" "$eg/src/ontwerp/voorbeeldfiguur/bron" "$l/held/dl" commercie/filmpjes/studio
touch "$eg/a/AvatarSample_G.vrm" "$eg/src/ontwerp/voorbeeldfiguur/bron/bouw.py" "$l/held/dl/Knight_0.blend" commercie/filmpjes/studio/proef_figuur.py
touch "$m/zips/pro-eg-c-diag.zip" "$m/zips/pro-schouder-b.zip"
cat > "$tools/blender.exe" <<'FAKE'
#!/usr/bin/env bash
set -eu
[[ -d "$DORTUS_HP/dortus-lokaal/blender-slot" ]]
echo "${!#}" >> starts
case "${!#}" in
  */c-G) [[ $8 == */pro-eg-c-diag.zip && $9 == */AvatarSample_G.vrm && ${10} == 30 ]] ;;
  */ridderB) [[ $CJ_NAAM == Knight0 && $8 == */pro-schouder-b.zip && ${11} == Sword,Shield ]] ;;
  *) exit 88 ;;
esac
while [[ -e wacht ]]; do sleep .05; done
if [[ ${FOUT:-0} != 0 ]]; then exit "$FOUT"; fi
uit=${!#}
if [[ ${PROEF:-} == ontbreekt ]]; then exit 0; fi
mkdir "$uit"
if [[ $uit == */c-G ]]; then
  echo '{"gewrichten":[],"overgeslagen":null,"delen":1,"stl":1}' > "$uit/uitslag.json"
  mkdir "$uit/parts"
  if [[ ${PROEF:-} != tekort ]]; then echo test > "$uit/parts/deel.stl"; fi
else
  echo '{"model":"Knight0","hoogte_mm":240,"delen":1,"stukken":[1],"regels":[],"gewrichten":0,"overgeslagen":""}' > "$uit/Knight0-240.json"
fi
FAKE
chmod +x "$tools/blender.exe"
verwacht() {
  local code=$1 rc=0
  shift
  bash "$runner" "$@" || rc=$?
  [[ $rc == "$code" ]] || { echo "verwacht $code kreeg $rc"; exit 1; }
}
export TMPDIR="$tmp"
# Git Bash en Linux gebruiken hier uitsluitend een nagebootste proceslijst.
mkdir bin
export PATH="$tmp/bin:$PATH"
cat > bin/powershell.exe <<'PS'
#!/usr/bin/env bash
case ${STATUS:-vrij} in
  bezet) echo 1 ;;
  mislukt) exit 1 ;;
  onbekend) echo "?" ;;
  tweede) if [[ -s starts ]]; then echo 1; else echo 0; fi ;;
  vrij) printf '0\r\n' ;;
esac
PS
chmod +x bin/powershell.exe
STATUS=bezet verwacht 75 Gc
STATUS=mislukt verwacht 69 Gc
STATUS=onbekend verwacht 69 Gc
[[ ! -e starts && ! -d "$l/blender-slot" && ! -e "$m/c-G.log" ]]
touch wacht
bash "$runner" Gc ridderB &
eerste=$!
for i in {1..100}; do [[ -s starts ]] && break; sleep .05; done
[[ -s starts ]]
verwacht 75 Gc
[[ -e "$l/blender-slot/serie" ]]
rm wacht
wait "$eerste"
[[ ! -d "$l/blender-slot" ]]
verwacht 73 Gc
verwacht 64 ridderB Gc
[[ $(cat starts) == "$(printf '%s\n' "$m/c-G" "$m/ridderB")" ]]
rm "$m/c-G.log" "$m/ridderB.log"
mv "$m/c-G" "$m/eerste-G"
mv "$m/ridderB" "$m/eerste-ridder"
mv starts eerste-starts
STATUS=tweede verwacht 75 Gc ridderB
[[ $(cat starts) == "$m/c-G" && ! -e "$m/ridderB.log" && ! -d "$l/blender-slot" ]]
mv "$m/c-G" "$m/tweede-G"
rm "$m/c-G.log"
PROEF=ontbreekt verwacht 65 Gc ridderB
[[ ! -e "$m/ridderB.log" && ! -d "$l/blender-slot" ]]
rm "$m/c-G.log"
PROEF=tekort verwacht 65 Gc ridderB
[[ ! -e "$m/ridderB.log" && ! -d "$l/blender-slot" ]]
mv "$m/c-G" "$m/onvolledig"
rm "$m/c-G.log"
FOUT=7 verwacht 7 Gc ridderB
[[ ! -d "$l/blender-slot" && ! -e "$m/ridderB.log" ]]
rm "$m/c-G.log"
FOUT=124 verwacht 124 Gc ridderB
[[ -e "$l/blender-slot/serie" && ! -e "$m/ridderB.log" ]]
verwacht 75 ridderB
echo "OK: proces buiten slot, onbekende status, controle tussen stappen, uitsluiting, volgorde, herhaling, ontbrekend rapport, STL-tekort, foutcode en blokkade bij onzekere stop"
