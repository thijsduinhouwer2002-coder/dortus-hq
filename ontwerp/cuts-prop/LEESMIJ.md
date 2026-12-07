# Click Cuts: hoofdbeeld cosplayprop (Beeldmaker, ma 7 dec 2026, issue #1013)

**Beelden:** `beelden/zwaard-1920x1080.jpg` (Gumroad, eerste beeld) en `beelden/zwaard-vierkant-1200x1200.jpg` (vierkant).
Kop "Too big for your printer? Split it to fit." en één regel: "Cuts big props into parts that fit your printer bed, with pins and part numbers."

**Model:** een zwaard van 1030 mm, zelf gemaakt in `bron/zwaard.py` (kling met ruitdoorsnede 12 mm dik, gebogen pareerstang 237 mm, gegroefd gevest, knop). Geen gedownload model, geen AI. (Damaged Helmet van Khronos bekeken en afgewezen: een eerdere versie is CC-BY-NC, dus niet voor een winkelbeeld.)

**Snijden:** door de echte knop Split to fit van Click Cuts (zip van main, `producten/blender-splitser/e2e/maak_zip.sh`), printer Bambu Lab A1, bed 256 mm, Blender 5.3.0 (bpy). Uitslag: 5 stukken, alle groen, 5 pennen (2 in het gevest, 1 per snede in de kling), grootste stuk 41,6 x 206 x 237,1 mm, alle passen (GEZIEN, `beelden/zwaard.json`). De nummers 1 tot 5 onder de stukken zijn de stuknummers van de add-on (sj_stuk). Kaart: snijvlak 1-2 van dichtbij, met de 2 pengaten en het gegraveerde nummer 1-2 die de add-on maakte (pen 5 mm, speling 0,2 mm, gravure 0,6 mm; GEZIEN, `beelden/zwaard-snijvlak-1-2.json`). Alleen voor het beeld: gouden pennen op de plek van de gaten. Renders, geen foto van een print.

**Maken** (lokaal, `pip install bpy`; bpy moet vóór bmesh geladen zijn, dus via een starter die eerst `import bpy` doet en dan het script draait):
```
bash producten/blender-splitser/e2e/maak_zip.sh
export HB_UIT=0.95 ZW_AFSTAND=150 ZW_KANTEL=0.12 ZW_DRAAI=0.12
ZW_Y0=0.17 ZW_Y1=0.59 python3 start.py bron/zwaard.py -- ../cuts-hoofdbeeld/bron/hoofdbeeld.py /tmp/click_cuts.zip breed.png breed.json 40 100
ZW_VIERKANT=1 ZW_Y0=0.12 ZW_Y1=0.54 python3 start.py bron/zwaard.py -- ../cuts-hoofdbeeld/bron/hoofdbeeld.py /tmp/click_cuts.zip vierkant.png vierkant.json 40 100
ZW_BRON=$PWD/bron SV_STUK=1 SV_BUUR=2 SV_LEEG=0 SV_N_GAT=2 SV_RAND=16 SV_BUUR_IN_BEELD=0 SV_HOOG=1.3 SV_DRAAI=0.3 SV_X0=0.2 SV_X1=0.8 SV_Y0=0.08 SV_F=16 SV_LENS=85 \
  python3 start.py ../cuts-galerij/bron/snijvlak.py -- bron/hb_zwaard.py /tmp/click_cuts.zip - sv.png sv.json 40 50
python3 bron/tekst.py breed.png breed.json beelden/zwaard-1920x1080.jpg breed <fontmap> ../../producten/blender-splitser/merk/icoon.svg sv.png
python3 bron/tekst.py vierkant.png vierkant.json beelden/zwaard-vierkant-1200x1200.jpg vierkant <fontmap> ../../producten/blender-splitser/merk/icoon.svg sv.png
```
`start.py` is twee regels: `import bpy, sys, runpy` en `runpy.run_path(sys.argv[1], run_name="__main__")`. Fontmap: Bricolage Grotesque Bold en Instrument Sans (beide OFL).

**Blinde test:** sets `organisatie/blindtest/sets/click-cuts-prop-zwaard.json` (tegen het huidige eerste Gumroad-beeld van Click Cuts, Cleave en Split 3D Print) en `click-cuts-prop-zwaard-vierkant.json` (tegen het huidige Gumroad-vierkant, CatPin en Cleave). Uitslag in `organisatie/blindtest/uitslag/`.
