# Eerste beeld Short Click Joints Pro "STL zonder rig" (issue #477 voor regisseur-34, Beeldmaker, 29 nov 2026)

Voor de Short zonder stem van de Regisseur (`commercie/filmpjes/regisseur-34`): een STL zonder rig krijgt knie en elleboog.

**Beelden r1:** `beelden/short-stl-r1a-1080x1920.jpg` (kop "NO RIG? / ADD JOINTS") en `beelden/short-stl-r1b-1080x1920.jpg` ("ANY STL / GETS JOINTS"), elk ook `-168.jpg` (zo groot als in de lijst met Shorts; zelf bekeken, kop leesbaar).
- Figuur: echte Cycles-render (Blender 5.3.0, 128 samples, lokaal in de sessie), `beelden/knight-render-1080x1300.png` met `beelden/knight-render.json`.
  - Model: Knight van Quaternius (Ultimate Monsters, CC0 1.0, [quaternius.com/packs/ultimatemonsters.html](https://quaternius.com/packs/ultimatemonsters.html)), dezelfde STL als de Short (`producten/blender-gewrichten/e2e/gids_stl_bron.py`, 250 mm hoog).
  - Knie en elleboog met de echte knoppen Knee en Elbow van Click Joints Pro (`bpy.ops.click_joints.plaats_preset`, zip van main), op dezelfde punten als in de Short. De add-on meet: Knee 0 tot 135°, Elbow 0 tot 135° (GEZIEN, json). In deze render buigt de knie naar achter (as andersom dan in de Short, die 122° meet), daarom staan er geen graden in het beeld.
  - Knie 80° en elleboog 95° gebogen met de pose van de add-on (alleen de weergave, binnen het gemeten bereik). Nieuwe delen turquoise, de rest oranje zoals in de Short.
- Knoppen onderaan: pixel voor pixel uit de proeffilm regisseur-34 op 24 s (`beelden/proef-scherm-24s.png`, release `regisseur-34-proef`, echte Blender).
- Stip bij KNEE op het zichtbare onderbeen, op het oog (GOK ±20 px): de knie zelf zit achter het andere been.
- Letters Poppins ExtraBold (OFL 1.1). Geen AI-beeld, geen foto van een print, niets over printen of klikken.

```
bash producten/blender-gewrichten/e2e/maak_zip.sh betaald
blender -b --python producten/blender-gewrichten/e2e/gids_stl_bron.py -- /tmp/stl
RK_HK=-1 RK_HE=-1 RK_KLEUR_B=2EC4B6 RK_DRAAI=-105 RK_KANTEL=15 RK_KNIE=80 RK_ELLEBOOG=95 RK_AFST=1000 RK_BX=1080 RK_BY=1300 \
  blender -b --factory-startup --python bron/render_knight.py -- /tmp/click_joints_betaald.zip /tmp/stl/figure.stl /tmp/stl/gewrichten.json beelden/knight-render-1080x1300.png beelden/knight-render.json 128
KNIE_STIP=378,1230 python3 bron/eerste_beeld.py beelden/knight-render-1080x1300.png beelden/knight-render.json beelden/proef-scherm-24s.png beelden/short-stl-r1a-1080x1920.jpg a   # b voor r1b
```

**Blinde test:** set `organisatie/blindtest/sets/click-joints-pro-short-stl.json`, tegen 3 echte Shorts uit de top op YouTube (zoeken met curl, 29 nov ±04:30 NL, GEZIEN): "3D Printed T13 Action Figure" (1.5M views), "4 SPOOKY Articulating Skeleton 3D Prints" (1.1M) en "3d printed Joint - No assembly needed!?" (56K). Eerste beelden staand 1080x1920 (oar2).
