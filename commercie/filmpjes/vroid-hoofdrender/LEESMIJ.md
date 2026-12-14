# Hoofdrender voor dortus.com/click-joints/vroid/ (ma 14 dec 2026)

Beeld: `dortus-site/click-joints/media/results/vroid-pose.jpg` (800x1000, label Render).
Bron: AvatarSample_D (VRoid, CC0) op 30 cm, Make watertight en Figure from rig in Click Joints Pro 1.2.25
(`dortus-uitgaven/recept-video/vervang/figuur-1225-def.blend`, 9 gewrichten, 10 delen, toets_kleding: KLEDING OK).
Pose: delen gedraaid om hun eigen gewrichtspunt, binnen de gemeten grenzen (handen op de heupen, hoofd 22 graden gedraaid,
rechterknie 32 graden). Tafereel en materiaal: `commercie/filmpjes/recept/proef_a.py` (bureau, snijmat), zonder kopje.

Opnieuw maken:
```
ASSETS=C:/Users/thijs/Projects/dortus-uitgaven/recept-video/assets GEEN_MOK=1 POSE=HEUP AZ=48 LENS=65 AFSTAND=0.70 \
DOEL_Z=0.49 HOOGTE_CAM=0.78 R_EL=92 R_HEUP=14 R_KNIE=32 FSTOP=5.6 RX=1600 RY=2000 SAMPLES=128 BEELDEN=0 \
blender -b figuur-1225-def.blend --python vroid_hero.py -- <uitmap>
python opmaak.py <uitmap>/p0000.png vroid-pose.jpg
```
