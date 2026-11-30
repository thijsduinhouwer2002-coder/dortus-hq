# Thumbnail lange zoekvideo 'blender hinge 3d print' (issue #658, Regisseur, 30 nov 2026)

Voor `marketing/wachtrij/2026-12-03-yt-lang-zoek-blender-hinge-3d-print.md` (titel "Blender hinge for 3D printing: a hinge with an end stop").

- **a:** `beelden/zoek-scharnier-a-1280x720.jpg` (BLENDER · 3D PRINT / HINGE / WITH END STOP), ook `-320.jpg`.
- **b:** `beelden/zoek-scharnier-b-1280x720.jpg` (BLENDER HINGE / END STOP / FOR 3D PRINTING), ook `-320.jpg`.
- Beeld: dezelfde echte Blender-render als de geslaagde scharnier-miniatuur (`ontwerp/pro-yt-scharnier/beelden/knie-115-render.jpg`, Blender 5.3.0, Cycles; knie op de stop van 115 graden uit de echte knop Figure from rig, GEZIEN in `knie-115.json`). Paneel: uitsnede van het echte paneel (`ontwerp/pro-galerij/beelden/paneel-rig-scherm-na.jpg`); de rij 90°, 115°, 135° staat ook in Pro 1.1 dat de video laat zien. Script `ontwerp/pro-yt-scharnier/bron/scharnier_tekst.py`, letters Poppins ExtraBold (OFL). Geen AI-beeld, geen gezicht, geen bewering over printen.
- Let op: de video zelf laat een knie zien die op 120 graden stopt; de thumbnail toont een echte stop op 115 graden (de knop 115° uit hetzelfde paneel). Beide zijn echt; de keurder beslist.

```
F=commercie/filmpjes/regisseur-31/fonts/Poppins-ExtraBold.ttf
C="ST_KNIE=0.422,0.55 ST_SCHEEN=-23 ST_KOP_Y=118 ST_KOP_Y2=160 ST_KNOP=2590,745,2702,771 ST_PANEEL=2468,740,2826,776 ST_VLAK=35 ST_PUNT=10 ST_INZET=618,808,220,1.95,2300,1105"
env $C ST_LABEL="BLENDER · 3D PRINT" ST_Y=250 ST_WOORD="HINGE" ST_PIL="WITH END STOP" ST_PILMAAT=118 python3 ontwerp/pro-yt-scharnier/bron/scharnier_tekst.py ontwerp/pro-yt-scharnier/beelden/knie-115-render.jpg ontwerp/pro-galerij/beelden/paneel-rig-scherm-na.jpg ontwerp/pro-yt-zoek-scharnier/beelden/zoek-scharnier-a-1280x720.jpg $F
env $C ST_LABEL="BLENDER HINGE" ST_Y=250 ST_WOORD="END STOP" ST_PIL="FOR 3D PRINTING" ST_PILMAAT=110 python3 ... zoek-scharnier-b-1280x720.jpg $F
```

**Blinde test:** set `organisatie/blindtest/sets/click-joints-pro-yt-zoek-scharnier.json`, tegen de echte top 3 op YouTube bij "blender hinge 3d print" (curl op de zoekpagina, 30 nov ±16:20 NL, GEZIEN): Benix (13.891 views), Dobieag "Hinged Box Blender" (2.812), Copperthumb "Print-in-Place Hinge in Blender" (1.792).
