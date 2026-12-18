#!/bin/bash
# PRO-SCHOUDER vervolg A en C: elke run apart via het gedeelde Blender-slot (anderen kunnen ertussen).
HQ=C:/Users/thijs/Projects/dortus-hq
B=C:/Users/thijs/tools/blender/blender-5.3.0-windows-x64/blender.exe
SLOT="bash $HQ/commercie/filmpjes/week-1218/c-bron/slot.sh"
L=C:/Users/thijs/dortus-lokaal/pro-schouder
Z=$L/zips
EG=C:/Users/thijs/dortus-lokaal/kits-eg-2026-12-17
HIER=$HQ/organisatie/codex/team/pro-schouder
leeg() { D=$(mktemp -d); export BLENDER_USER_RESOURCES=$D BLENDER_USER_CONFIG=$D/config BLENDER_USER_EXTENSIONS=$D/extensions; }
for stap in "$@"; do
  leeg
  case $stap in
    cat) CJ_NAAM=CatPilot $SLOT 1500 $B -b --factory-startup --python $HQ/commercie/filmpjes/studio/proef_figuur.py -- $Z/pro-schouder.zip C:/Users/thijs/dortus-lokaal/held/dl/CatPilot.blend 240 "" $L/cat > $L/cat.log 2>&1
         $SLOT 600 $B -b $L/cat/CatPilot-240.blend --python $HIER/export_delen.py -- $L/cat/stl > $L/cat-export.log 2>&1 ;;
    mixamo) $SLOT 1500 $B -b --factory-startup --python $HIER/mens_namen.py -- $Z/pro-eg-patch.zip $L/mixamo $L/a/mens/base.obj > $L/mixamo.log 2>&1 ;;
    mmd) CJ_RIG_NAMEN=mmd $SLOT 1500 $B -b --factory-startup --python $HIER/mens_namen.py -- $Z/pro-eg-patch.zip $L/mmd $L/a/mens/base.obj > $L/mmd.log 2>&1 ;;
    E|G) V=$(find $EG/a -name "AvatarSample_$stap.vrm" | head -1)
         $SLOT 2800 $B -b --factory-startup --python $EG/src/ontwerp/voorbeeldfiguur/bron/bouw.py -- $Z/pro-eg-diag.zip "$V" 30 $L/na-$stap > $L/na-$stap.log 2>&1 ;;
    mixamo300) CJ_HOOGTE=300 $SLOT 1500 $B -b --factory-startup --python $HIER/mens_namen.py -- $Z/pro-eg-patch.zip $L/mixamo300 $L/a/mens/base.obj > $L/mixamo300.log 2>&1 ;;
    mmd300) CJ_HOOGTE=300 CJ_RIG_NAMEN=mmd $SLOT 1500 $B -b --factory-startup --python $HIER/mens_namen.py -- $Z/pro-eg-patch.zip $L/mmd300 $L/a/mens/base.obj > $L/mmd300.log 2>&1 ;;
    ridder) CJ_NAAM=Knight0 $SLOT 1500 $B -b --factory-startup --python $HQ/commercie/filmpjes/studio/proef_figuur.py -- $Z/pro-schouder-diag.zip C:/Users/thijs/dortus-lokaal/held/dl/Knight_0.blend 240 "Sword,Shield" $L/ridder > $L/ridder.log 2>&1 ;;
    E2|G2) X=${stap%2}; V=$(find $EG/a -name "AvatarSample_$X.vrm" | head -1)
         $SLOT 2800 $B -b --factory-startup --python $EG/src/ontwerp/voorbeeldfiguur/bron/bouw.py -- $Z/pro-eg-diag.zip "$V" 30 $L/na-$stap > $L/na-$stap.log 2>&1 ;;
    Gc|Ec) X=${stap%c}; V=$(find $EG/a -name "AvatarSample_$X.vrm" | head -1)
         $SLOT 2800 $B -b --factory-startup --python $EG/src/ontwerp/voorbeeldfiguur/bron/bouw.py -- $Z/pro-eg-c-diag.zip "$V" 30 $L/c-$X > $L/c-$X.log 2>&1 ;;
    ridderB) CJ_NAAM=Knight0 $SLOT 1500 $B -b --factory-startup --python $HQ/commercie/filmpjes/studio/proef_figuur.py -- $Z/pro-schouder-b.zip C:/Users/thijs/dortus-lokaal/held/dl/Knight_0.blend 240 "Sword,Shield" $L/ridderB > $L/ridderB.log 2>&1 ;;
    Dvoor) $SLOT 2800 $B -b --factory-startup --python $EG/src/ontwerp/voorbeeldfiguur/bron/bouw.py -- $EG/pro.zip $L/a/d/AvatarSample_D.vrm 30 $L/voor-D > $L/voor-D.log 2>&1 ;;
    Dna) $SLOT 2800 $B -b --factory-startup --python $EG/src/ontwerp/voorbeeldfiguur/bron/bouw.py -- $Z/pro-eg-diag.zip $L/a/d/AvatarSample_D.vrm 30 $L/na-D > $L/na-D.log 2>&1 ;;
  esac
  echo "$stap klaar $(date -u +%H:%M)"
done
