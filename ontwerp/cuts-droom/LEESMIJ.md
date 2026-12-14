# Click Cuts: droombeelden voor de winkels (14 dec 2026)

Opdracht Thijs 14 dec 16:53: nieuwe winkelbeelden voor Click Cuts met de formule van Click Joints (droom eerst, echte renders), meerdere rondes tot het top is, voor Gumroad, Superhive, BOOTH en itch. Kaart: `commercie/plaatsrij/2026-12-15-clickcuts-beelden.md`.

## Model en licentie
## Model sinds ronde 2 (render 4)

Kite Shield van Poly Haven (Ulan Cabanilla), licentie **CC0**, https://polyhaven.com/a/kite_shield (licentie: https://polyhaven.com/license, GEZIEN met curl). Op ware grootte: 1394 mm hoog, 543 mm breed. De workflow haalt het via de API van Poly Haven op (1k glTF); het model staat niet in de repo. `DROOM_MODEL=schild` in `bron/instellingen.env` kiest het schild, anders de helm hieronder. Links in het hoofdbeeld staat het schild met zijn eigen textuur; voor de snede wordt een kopie eerst één dichte vorm (voxel remesh 1,2 mm), omdat bord en beslag losse overlappende schillen zijn. Printer: Bambu Lab A1 (256 mm). Uitkomst render 4: 18 delen, 77 pennen, alles groen, 6 bedden.

Delen rechts in het hoofdbeeld (sinds render 10, `knip_echt` in `bron/hb_helm.py`): Split to fit snijdt de dichte remesh-vorm; elk deel is een cel tussen de rechte snijvlakken van de add-on. Voor de weergave krijgt elk deel de vorm van het echte schild, geknipt langs precies die vlakken (de grenzen van het deel), met de echte textuur half overgekleurd in de kleur van het deel en de normalen van het origineel. Aantal delen, pennen, maten en plek komen van de echte delen; alleen het oppervlak in het beeld is dat van het origineel in plaats van de voxel-remesh (die zag er gekreukt uit, keuring ronde 2). De galerijbeelden (paneel, bed, close-up) tonen de echte delen van de add-on.

Waarom gewisseld: keuring ronde 1 (5/5/5) zag de helm als schedel of ei met een gesmolten oppervlak.

## Model ronde 1 (helm)

Sci-Fi Helmet uit KhronosGroup glTF-Sample-Assets, licentie **CC0 1.0** (Michael Pavlovic 2017; glTF Norbert Nopper). Bron en licentie: https://github.com/KhronosGroup/glTF-Sample-Assets/tree/main/Models/SciFiHelmet (metadata.json, GEZIEN met curl in de workflow). Het model staat niet in de repo; de workflow haalt het op. Geen AI-beeld, geen AI-persoon, geen foto.

## Wat er echt gebeurt (alles in `bron/`, draait in `.github/workflows/cuts-droom.yml`)
1. `helmmodel.py`: de glTF-helm is een open huid van losse dunne platen. Punten samenvoegen, de nekplaat eraf (onder 12 procent van de hoogte), Solidify 3 mm naar binnen, voxel remesh 0,75 mm, gladmaken, decimate. Uitkomst: één dichte holle schaal, open aan de onderkant zoals een helm die je opzet. De wand wordt gemeten met stralen (`wand_gemeten` in de json).
2. De echte knop **Split to fit** van Click Cuts (zip van main), printer Bambu Lab A1 mini (180 mm), Thin walls aan (standaard). Kleuren per stuk, pengaten, binnenblokjes en nummers maakt de add-on.
3. Beelden:
   - `hb_helm.py` (hoofdbeeld): links de hele helm in één kleur met het gouden bouwvolume van 180 mm, rechts dezelfde helm in delen, met een gouden pen op elk gatenpaar halverwege de twee stukken (alleen voor het beeld). Ook vierkant en itch-kader (`HB_EXTRA`). Gebruikt de functies van `../cuts-hoofdbeeld/bron/hoofdbeeld.py`.
   - `bed_helm.py` (kopie van `../cuts-galerij/bron/bed.py` met de bedmaat van de printer): echte Export met 3MF, "One file, laid out on beds" en "Lay parts flat"; het 3MF wordt teruggelezen en elk deel staat zoals in het bestand.
   - `splits_helm.py` plus `../cuts-helm/bron/render.py` (close-up): een binnenblokje met pen op een snijvlak van de holle helm, en de delen in Exploded view van de add-on.
   - `paneel_helm.py`: echte Blender met interface (Xvfb), tabblad Click Cuts, echte schermafbeelding (draait `../cuts-galerij/bron/paneel.py` met de helm in plaats van het paard).
4. Knoppen per ronde: `bron/instellingen.env`; welke beelden opnieuw: `bron/soorten.json`; ronde: `bron/ronde.txt`. Uitkomst in release `cuts-droom-r<ronde>`.

## Tekst op de beelden (zonder Blender)
```
python3 ontwerp/cuts-droom/opmaak/opmaak.py <map met de release-bestanden> ontwerp/cuts-droom/beelden <fontmap> producten/blender-splitser/merk/icoon-512.png
```
Fontmap: Bricolage.ttf (Bricolage Grotesque), Instrument.ttf (Instrument Sans), NotoSansJP.ttf, alle drie OFL, van https://github.com/google/fonts (ofl/bricolagegrotesque, ofl/instrumentsans, ofl/notosansjp). Elk getal op een beeld komt uit de json van de add-on. Elk renderbeeld draagt "Render in Blender, not a photo of a print." (BOOTH Japans); het paneelbeeld "Screenshot of Blender with Click Cuts."
