# Split Pro: omslag en thumbnail voor Gumroad (8 dec 2026)

- `split-pro-omslag-1280x720.png`: Gumroad-omslag. Kop "Magnet holes instead of pins", geen prijs.
- `split-pro-thumb-600x600.png`: Gumroad-thumbnail, "Magnet holes".

## Hoe gemaakt (geen AI)
- Model: eigen vuurtoren van Dortus (`groei/tiktok/too-big-4/vuurtoren-300mm.stl`, met code gemaakt, CC0).
- Echte knipper van dortus.com/tools/split/ in headless Chrome (playwright-core), via localhost zodat de testcode `TEST-SPLIT-PRO` werkt: printer Bambu Lab A1 mini, Size 150%, magneten 10 x 3 mm, plat leggen aan.
- Uitslag van de tool (GEZIEN 8 dec): "6 numbered parts, all fit the bed | 11 magnet hole pairs (22 magnets of 10 x 3 mm), parts laid flat, 0.20 mm clearance, bed 180 x 180 x 180 mm. 3 of 7 joints have room for only one magnet."
- Weergave aangepast voor het beeld (`bron/render.mjs`): delen verder uit elkaar (0,5 in plaats van 0,12), vlakke belichting zodat de gaten zichtbaar zijn, eigen camerahoek. De vorm en de gaten zijn de echte uitkomst van de tool.
- Uitsnede: deel 5 alleen, bovenkant (snijvlak) met de twee magneetgaten. De punten van het model die dieper liggen dan het snijvlak (0,3 tot 6 mm, dus de gaten) zijn donker gekleurd, anders zie je een gat van 3 mm diep niet (`HOLEDARK=4`). Ook in het hele model is deel 5 zo gekleurd.
- De twee zilveren schijfjes boven de gaten zijn een getekende uitleg (CSS), geen render: daar gaat de magneet in.
- Versie 2 na keuring (nee): gaten donker, hele snijvlak in de cirkel, magneetjes erbij, tekst noemt nu ook "every part laid flat" en dat het extra's in de gratis splitter ontgrendelt; thumb zonder nummers.
- Opmaak: `bron/omslag.html` en `bron/thumb.html` (lettertypen van dortus.com/styles.css), schermafdruk met `bron/shot.mjs`.

Opnieuw: `FLAT=1 PRINTER=A1MINI SCALE=150 MAGD=10 MAGH=3 MODEL=vuurtoren-300mm.stl HOLEDARK=4 SHOTS='[["full2.png",0.9,-1.6,0.7,0.95,null,null]]' node render.mjs 0.5 1 1 1 x.png 900 1300` (Chrome-pad staat in het script).
