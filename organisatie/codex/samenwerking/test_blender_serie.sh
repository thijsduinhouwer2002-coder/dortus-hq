#!/usr/bin/env bash
# Lokale integratieproef met een nep-Blender. Geen toegang tot bestaande HP-taken.
set -eu
runner="$(cd "$(dirname "$0")" && pwd)/blender_serie.sh"
python -B "$(dirname "$runner")/groei/test_schouderlog.py"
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
  */vin-fb24b2fb0-E-herstel) [[ $9 == */AvatarSample_E.vrm ]] ;;
  */vin-fb24b2fb0-[EDG])
    [[ $6 == */maak_kit.py && $8 == */pro-vin-fb24b2fb0.zip && $9 == */AvatarSample_${11: -1}.vrm && ${10} == 30 ]] ;;
  */c-G) [[ $8 == */pro-eg-c-diag.zip && $9 == */AvatarSample_G.vrm && ${10} == 30 ]] ;;
  */ridderB2a) [[ $6 == */groei/schouderlog.py && $CJ_NAAM == Knight0 && $8 == */pro-schouder-b2a.zip && ${10} == 240 && ${11} == Sword,Shield ]] ;;
  */ridderB) [[ $CJ_NAAM == Knight0 && $8 == */pro-schouder-b.zip && ${11} == Sword,Shield ]] ;;
  *) exit 88 ;;
esac
while [[ -e wacht ]]; do sleep .05; done
if [[ ${FOUT:-0} != 0 ]]; then exit "$FOUT"; fi
uit=${!#}
if [[ ${PROEF:-} == ontbreekt ]]; then exit 0; fi
mkdir "$uit"
if [[ $uit == */vin-* ]]; then
  mkdir -p "$uit/parts"
  echo test > "$uit/parts/a.stl"
  echo test > "$uit/parts/b.stl"
  echo '{"gewrichten":["demo"],"overgeslagen":null,"delen":2,"stl":2,"fit_test":2,"blender":"5.3.0","open":[],"fouten":[],"vast":[],"verlies":[],"gelijmd":[],"dijen_samen":null}' > "$uit/uitslag.json"
  if [[ $uit == */vin-fb24b2fb0-E-herstel ]]; then
    python - "$uit" <<'RESULTAAT'
import json, sys
from pathlib import Path
mapnaam = Path(sys.argv[1])
pad = mapnaam / "uitslag.json"
r = json.loads(pad.read_text())
namen = ["Neck"] + [kant + " " + soort for kant in ("Left", "Right")
                    for soort in ("elbow", "knee", "shoulder", "hip")]
r.update(delen=10, stl=10, gewrichten=[naam + " · demo" for naam in namen])
pad.write_text(json.dumps(r))
# Alleen een structurele proef met één driehoeksrecord per bestand.
for naam in ["a", "b"] + list(range(8)):
    (mapnaam / "parts" / f"{naam}.stl").write_bytes(bytes(80) + (1).to_bytes(4, "little") + bytes(50))
RESULTAAT
  fi
  if [[ ${PROEF:-} == fout ]]; then sed -i 's/"open":\[\]/"open":["a"]/' "$uit/uitslag.json"; fi
elif [[ $uit == */c-G ]]; then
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
if [[ $* == *AvailableMBytes* ]]; then
  if [[ ${GEHEUGEN:-} == mislukt ]]; then
    printf '6144 8192\r\n'
    exit 1
  fi
  printf '%s\r\n' "${GEHEUGEN:-6144 8192}"
  exit 0
fi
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
mkdir -p "$m/vin-invoer" producten/blender-gewrichten/levering
touch producten/blender-gewrichten/levering/maak_kit.py "$m/vin-invoer"/AvatarSample_{E,D,G}.vrm
verwacht 64 vinE vinD
verwacht 66 vinE
# Test de echte versiecontrole als de bron van de tak lokaal beschikbaar is.
if git -C "$(dirname "$runner")" show fb24b2fb0bf1690df834e2779b30ff3a414c3430:producten/blender-gewrichten/click_joints/betaald/herstel.py > herstel.py 2>/dev/null; then
  python - "$m/zips/pro-vin-fb24b2fb0.zip" <<'ZIP'
import sys, zipfile
with zipfile.ZipFile(sys.argv[1], "w") as z:
    z.writestr("betaald/herstel.py", "oud")
ZIP
  verwacht 66 vinE
  python - "$m/zips/pro-vin-fb24b2fb0.zip" <<'ZIP'
import sys, zipfile
with zipfile.ZipFile(sys.argv[1], "w") as z:
    z.write("herstel.py", "betaald/herstel.py")
ZIP
  STATUS=bezet verwacht 75 vinE
  verwacht 0 vinE
  verwacht 73 vinE
  verwacht 73 vinE-herstel
  oud="$m/vin-fb24b2fb0-E"
  mv "$oud/uitslag.json" "$tmp/bewaard.json"
  cp "$oud.log" "$tmp/bewaard.log"
  echo ander > "$m/vin-invoer/AvatarSample_E.vrm"
  verwacht 66 vinE-herstel
  : > "$m/vin-invoer/AvatarSample_E.vrm"
  cp starts "$tmp/voor-herstel"
  GEHEUGEN="6143 8192" verwacht 75 vinE-herstel
  GEHEUGEN="4096 11000" verwacht 75 vinE-herstel
  GEHEUGEN="9000 8191" verwacht 75 vinE-herstel
  GEHEUGEN="onbekend" verwacht 69 vinE-herstel
  # Ook bij geldige getallen blijft de exitcode van de meting doorslaggevend.
  GEHEUGEN=mislukt verwacht 69 vinE-herstel
  GEHEUGEN="6144 8192" STATUS=bezet verwacht 75 vinE-herstel
  cmp starts "$tmp/voor-herstel"
  cmp "$oud.log" "$tmp/bewaard.log"
  [[ ! -e "$oud-herstel" && ! -e "$oud-herstel.log" && ! -d "$l/blender-slot" ]]
  verwacht 0 vinE-herstel
  verwacht 73 vinE-herstel
  cmp "$oud.log" "$tmp/bewaard.log"
  [[ -s "$oud/parts/a.stl" && -s "$oud-herstel/uitslag.json" ]]
  echo "OK E-herstel, invoer, RAM, commitruimte, onbekende meting, behoud oude uitvoer"
  PROEF=fout verwacht 65 vinD
  verwacht 0 vinG
  echo "OK vinE, vinD, vinG, bron, slot, herhaling en open deel"
else
  echo "Vinproeven onvolledig. Haal fix/raakranden op vóór kitstart." >&2
  exit 66
fi
verwacht 64 vinE-herstel ridderB2a
verwacht 66 ridderB2a
python - "$m/zips/pro-schouder-b2a.zip" <<'OUD'
import sys, zipfile
with zipfile.ZipFile(sys.argv[1], "w") as z:
    z.writestr("betaald/rig.py", "oud")
OUD
verwacht 66 ridderB2a
if [[ -n ${B2A_TESTZIP:-} ]]; then
  cp "$B2A_TESTZIP" "$m/zips/pro-schouder-b2a.zip"
  # Zelfde twee modules, andere verpakking. Alleen de tijdelijke kopie wijzigen.
  python - "$m/zips/pro-schouder-b2a.zip" <<'ANDERS'
import sys, zipfile
with zipfile.ZipFile(sys.argv[1], "a") as z:
    z.writestr("controle-extra.txt", "afwijkende verpakking")
ANDERS
  verwacht 66 ridderB2a
  [[ ! -e "$m/ridderB2a.log" && ! -d "$l/blender-slot" ]]
  cp "$B2A_TESTZIP" "$m/zips/pro-schouder-b2a.zip"
  cp starts "$tmp/voor-ridder"
  mv "$oud-herstel" "$tmp/zonder-herstel"
  verwacht 65 ridderB2a
  mv "$tmp/zonder-herstel" "$oud-herstel"
  rapport="$oud-herstel/uitslag.json"
  cp "$rapport" "$tmp/volledig.json"
  sed -i 's/Right shoulder/Left shoulder/g' "$rapport"
  verwacht 65 ridderB2a
  cp "$tmp/volledig.json" "$rapport"
  mv "$oud-herstel/parts/a.stl" "$tmp/deel.stl"
  verwacht 65 ridderB2a
  deel="$oud-herstel/parts/a.stl"
  for lengte in 83 133 135; do
    python - "$tmp/deel.stl" "$deel" "$lengte" <<'KORT'
from pathlib import Path
import sys
Path(sys.argv[2]).write_bytes((Path(sys.argv[1]).read_bytes() + bytes(1))[:int(sys.argv[3])])
KORT
    verwacht 65 ridderB2a
  done
  python -c 'import sys, pathlib; pathlib.Path(sys.argv[1]).write_bytes(bytes(84))' "$deel"
  verwacht 65 ridderB2a
  mv "$tmp/deel.stl" "$deel"
  mv "$m/serie.log" "$tmp/serie.bak"
  verwacht 65 ridderB2a
  mv "$tmp/serie.bak" "$m/serie.log"
  cmp starts "$tmp/voor-ridder"
  [[ ! -e "$m/ridderB2a.log" && ! -d "$l/blender-slot" ]]
  GEHEUGEN="2614 9000" verwacht 75 ridderB2a
  GEHEUGEN="6144 8191" verwacht 75 ridderB2a
  verwacht 0 ridderB2a
  verwacht 73 ridderB2a
  [[ -s "$m/ridderB2a/Knight0-240.json" ]]
fi
FOUT=124 verwacht 124 Gc ridderB
[[ -e "$l/blender-slot/serie" && ! -e "$m/ridderB.log" ]]
verwacht 75 ridderB
echo "OK: proces buiten slot, onbekende status, controle tussen stappen, uitsluiting, volgorde, herhaling, ontbrekend rapport, STL-tekort, foutcode en blokkade bij onzekere stop"
