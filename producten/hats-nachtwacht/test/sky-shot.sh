#!/bin/bash
# sky-shot.sh <hoofdstuk> [t] : de bovenwereld door de echte lichtlaag, op 2560 breed, twee stroken onder elkaar
declare -A N=([crypt]=1 [fungal]=7 [frost]=13 [forge]=19 [moon]=25)
mkdir -p /tmp/sky; cd "$(dirname "$0")/.."
NODE_PATH=$(npm root -g) node tools/shot.js /tmp/sky/$1-vol.png "H.S={phase:'prep',night:${N[$1]},traps:[],heroes:[],gloop:null};H.t=${2:-20};H.ui=null;const db=H.dungeon.drawBack;H.dungeon.drawBack=(c,e)=>{db(c,e);H.sky.drawFront(c)};
const g=H.mk(640,360),e=H.mk(640,360);let a=performance.now();H.sky.setBiome('$1');const bake=performance.now()-a;a=performance.now();for(let i=0;i<300;i++){H.t+=.016;e.clearRect(0,0,640,360);H.lights.length=0;H.sky.draw(g,e)}g.getImageData(0,0,1,1);return {bake,ms:(performance.now()-a)/300}" 2560
python3 - "$1" <<'PY'
import sys
from PIL import Image
i=Image.open(f'/tmp/sky/{sys.argv[1]}-vol.png').convert('RGB'); o=Image.new('RGB',(1280,840))
o.paste(i.crop((0,0,1280,420)),(0,0)); o.paste(i.crop((1280,0,2560,420)),(0,420)); o.save(f'/tmp/sky/{sys.argv[1]}.png')
PY
