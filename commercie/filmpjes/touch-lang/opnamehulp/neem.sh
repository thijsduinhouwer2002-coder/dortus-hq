S=/home/user/dortus-hq/commercie/filmpjes/touch-lang; Z=/home/maker/Downloads/click_together-0.1.4.zip
export vblank_mode=0 KERNEN=2,3 REGELS=80; cd /tmp/opname/deel2
case $1 in
 installeren) FIGUREN=/home/maker/Downloads bash $S/neem_op.sh $S/stappen-addon-installeren.json inst;;
 import) FIGUREN=/home/maker/Documents/Duo bash $S/neem_op.sh $S/stappen-addon-import.json imp;;
 hoofd) FIGUREN=/home/maker/Documents/Duo bash $S/neem_op.sh $S/stappen-addon.json hoofd $Z;;
 variatie) FIGUREN=/home/maker/Documents/Duo2 bash $S/neem_op.sh $S/stappen-addon-variatie.json var $Z;;
 proef) FIGUREN=/home/maker/Documents/Duo bash $S/neem_op.sh proef.json proef $Z;;
 controleren|aanpassen) FIGUREN=/home/maker/Documents/Duo bash $S/neem_op.sh $S/stappen-addon-$1.json $1 $Z;;
esac
