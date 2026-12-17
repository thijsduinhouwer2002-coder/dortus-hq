#!/bin/bash
# Pro 1.2.30 "Figure from rig" op een figuur, headless, met lege Blender-instellingen (raakt geen andere installatie).
# bash pro_run.sh <model.blend|glb> <hoogte_mm> <naam> [weg,weg]
# Uit: dortus-lokaal/sjabloon/pro/<naam>-<hoogte>.blend en .json (studio/proef_figuur.py)
HQ=C:/Users/thijs/Projects/dortus-hq
B=C:/Users/thijs/tools/blender/blender-5.3.0-windows-x64/blender.exe
PRO=C:/Users/thijs/Projects/dortus-uitgaven/click-joints-pro-1.2.30/click_joints_pro-1.2.30.zip
UIT=C:/Users/thijs/dortus-lokaal/sjabloon/pro
mkdir -p $UIT
D=$(mktemp -d)
CJ_NAAM=$3 BLENDER_USER_RESOURCES=$D BLENDER_USER_CONFIG=$D/config BLENDER_USER_EXTENSIONS=$D/extensions \
 bash $HQ/commercie/filmpjes/week-1218/c-bron/slot.sh 1500 $B -b --factory-startup --python $HQ/commercie/filmpjes/studio/proef_figuur.py -- $PRO "$1" $2 "${4:-}" $UIT
rm -rf $D
