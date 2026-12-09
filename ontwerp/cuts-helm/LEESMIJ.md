# Click Cuts 1.1.21: winkelbeeld en clip "echte helm, dunne wand"

Doel: beeld en korte clip voor de zoekterm "cosplay helmet split": een echte helm met een dunne wand (3 mm), door Split to fit gesneden voor een Bambu Lab A1 mini, met de pennen in blokjes (bosses) aan de binnenkant. Alles komt uit de echte add-on (1.1.21), de tekst op het beeld uit `uitslag.json`. Een render, geen foto van een print.

## Model en licentie
Sci-Fi Helmet uit KhronosGroup glTF-Sample-Assets, CC0 1.0 (Michael Pavlovic 2017; omzetting naar glTF Norbert Nopper). Metadata: https://raw.githubusercontent.com/KhronosGroup/glTF-Sample-Assets/main/Models/SciFiHelmet/metadata.json. Bestanden: https://api.github.com/repos/KhronosGroup/glTF-Sample-Assets/contents/Models/SciFiHelmet/glTF. Het model staat niet in de repo; ophalen:

```bash
M=/c/Users/thijs/AppData/Local/Temp/claude/s/124162530576/scratchpad/helm/model
mkdir -p $M && cd $M
for f in SciFiHelmet.gltf SciFiHelmet.bin SciFiHelmet_BaseColor.png SciFiHelmet_Normal.png SciFiHelmet_MetallicRoughness.png SciFiHelmet_AmbientOcclusion.png; do
  curl -sfLO https://raw.githubusercontent.com/KhronosGroup/glTF-Sample-Assets/main/Models/SciFiHelmet/glTF/$f; done
```
(Staat er al, 9 dec: 6 bestanden, GEZIEN.)

## De zip uit main (zonder `zip`, LF-regeleinden, zoals commercie/plaatsrij/2026-12-09-clickcuts.md sectie 2)
```bash
cd /c/Users/thijs/Projects/dortus-hq
S=/c/Users/thijs/AppData/Local/Temp/claude/s/124162530576/scratchpad/helm
rm -rf $S/zipbron && mkdir -p $S/zipbron
git -c core.autocrlf=false archive origin/main producten/blender-splitser/split_joints | tar -x -C $S/zipbron
python3 -c "import zipfile,os,sys;b=sys.argv[1];z=zipfile.ZipFile(sys.argv[2],'w',zipfile.ZIP_DEFLATED);[z.write(os.path.join(r,f),os.path.relpath(os.path.join(r,f),b).replace(os.sep,'/')) for r,ds,fs in os.walk(b) if '__pycache__' not in r for f in fs if f!='winkel.txt'];z.close()" $S/zipbron/producten/blender-splitser/split_joints $S/click_cuts.zip
bash producten/blender-splitser/winkel/cuts-zip-vast.sh inhoud $S/click_cuts.zip
```
Moet `525e8afb217455a1024c0dffabdbb5a21c3f61d398433990c2ceb0747b225b50 36` geven (de hash van de geplaatste 1.1.21). GEZIEN 9 dec: zo gebouwd, 36 bestanden, 123.339 bytes, geen CRLF, hash gelijk. De zip staat al op `$S/click_cuts.zip`.

## De drie commando's (Git Bash, één Blender tegelijk)
```bash
B=/c/Users/thijs/AppData/Local/Temp/claude/s/124162530576/scratchpad/blender/blender-4.2.23-windows-x64/blender.exe
S=/c/Users/thijs/AppData/Local/Temp/claude/s/124162530576/scratchpad/helm
H=/c/Users/thijs/Projects/dortus-hq/ontwerp/cuts-helm/bron

# 1. hol maken en splitsen (schrijft $S/uit/uitslag.json en $S/uit/helm.blend)
"$B" -b --factory-startup --python $H/helm.py -- $S/click_cuts.zip $S/model $S/uit 2>&1 | grep -E "^\[helm\]|Error|Traceback"

# 2. beelden: a_exploded.png, b_closeup.png, draai/draai_0001..0024.png, render.json
"$B" -b $S/uit/helm.blend --python $H/render.py -- $S/uit 2>&1 | grep -E "^\[helm-render\]|Error|Traceback"

# 3. tekst op beeld a (zonder Blender)
python3 $H/tekst.py $S/uit/a_exploded.png $S/uit/uitslag.json $S/uit/helm-winkel.jpg $S/uit/b_closeup.png
```
Clip (1920x1080 mp4, 24 beelden op 8 per seconde = 3 s, drie keer rond = 9 s):
```bash
ffmpeg -y -stream_loop 2 -framerate 8 -i $S/uit/draai/draai_%04d.png -vf "scale=1920:1080:flags=lanczos,format=yuv420p" -c:v libx264 -crf 18 -movflags +faststart $S/uit/helm-draai.mp4
```
Vloeiender: `HELM_FRAMES=72` bij stap 2 en `-framerate 24` zonder `-stream_loop`.

Blender staat ook als zip in `C:\Users\thijs\tools\blender-4.2.23.zip` (uitpakken als de scratchpad weg is).

## Verwachte duur (GOK, niet gedraaid)
- Stap 1: import en twee voxel remeshes ±1 minuut; Split to fit met Exact (4.2) op een schaal van ±120.000 driehoeken: 2 tot 6 minuten. Te traag: `HELM_VLAKKEN=60000`.
- Stap 2: twee Cycles-beelden van 48 samples: op de GPU ±1 minuut, op de CPU 3 tot 6 minuten. 24 EEVEE-beelden: ±1 minuut. Snel proberen: `HELM_SAMPLES=16 HELM_SCHAAL=50 HELM_FRAMES=4`. Alleen één deel: `HELM_ALLEEN=a` (of `b`, `draai`).
- Stap 3: een paar seconden.

## Hoe de helm eerlijk hol wordt (helm.py)
Het glTF-model is een huid met naden en een nekplaat, niet dicht en niet hol. Zo wordt het een schaal met 3 mm wand:
1. Voxel remesh 1,5 mm: één dichte vorm (details kleiner dan 1,5 mm gaan weg).
2. Alles onder 12 procent van de hoogte eraf (de nekplaat): open aan de onderkant, zoals een helm die je opzet. Losse stukjes weg.
3. Solidify 3 mm naar binnen (offset -1, even thickness): zoals `e2e/toetsen_naven.py` met de halve bol. De buitenkant blijft.
4. Voxel remesh 0,75 mm en Decimate naar 120.000 driehoeken: Solidify snijdt zichzelf in holle bochten; dit maakt er een schone dichte schaal van.
De wand wordt daarna gemeten (stralen van de buitenkant naar binnen) en staat in `uitslag.json` onder `wand_gemeten` (mediaan, 5e en 95e percentiel). Kijk daarnaar voor je "3 mm" zegt. Instellingen: `HELM_HOOGTE` (240), `HELM_WAND` (3), `HELM_VOXEL1`, `HELM_VOXEL2`, `HELM_OPEN` (0.12), `HELM_VLAKKEN`, `HELM_PRINTER` (A1MINI).
Daarna: printer A1 mini, speling 0,2 mm, Thin walls aan, en `bpy.ops.split_joints.split_to_fit()`. `uitslag.json` bevat: stukken, pennen, pennen_in_blokjes, de uitslagregel letterlijk (`uitslagregel` als twee regels en `uitslagregel_tekst`), alles_waterdicht (gemeten met bmesh), alles_groen, meldingen, maat per stuk, duur.

## Als het misgaat
- `HELM FOUT ...` met exit 1: de regel zegt wat. Split to fit weigert: kijk naar `paneel_uitslag` in de log.
- `pennen_in_blokjes` is 0: dan zijn de snijvlakken dik genoeg voor gewone pennen; tekst.py weigert dan (titel klopt niet). Probeer `HELM_WAND=2.5`.
- Beeld a te donker of te licht: `HELM_LICHT=1.5` of `0.7`. Andere kant van de helm: `HELM_RICHTING="-0.8,-1.6,0.55"`. Close-up: `HELM_CLOSE_AFST` (mm), `HELM_CLOSE_LICHT`.
- Voor buiten: keuren (skill `keuren`; hoofdbeeld van een winkelpagina via Daan of Lotte). Geen bewering dat het geprint is.

## Stand (9 dec ±01:30, werker van kapitein Click Cuts)
Klaar:
- `bron/helm.py`, `bron/render.py`, `bron/tekst.py`: `python3 -m py_compile` op alle drie OK.
- `tekst.py` getest op een nep-png met een nep-uitslag.json (met en zonder close-up): beeld klopt, titel past, uitslagregel in een pil, voetregel rechtsonder. Lettertype op deze pc: Segoe UI (Poppins Bold/Medium staan er niet).
- Model gedownload in `scratchpad/helm/model` (6 bestanden, CC0 bevestigd in metadata.json). Zip uit origin/main gebouwd en hash gelijk aan de geplaatste 1.1.21.

Ongetest (geen Blender gestart, Click Joints gebruikte hem):
- helm.py en render.py zijn nooit in Blender gedraaid. Grootste risico's: (1) de holle schaal na Solidify plus remesh is niet waterdicht of Split to fit is erg traag op 120.000 driehoeken; (2) de helm draait anders dan gedacht (voorkant aangenomen op -Y na de glTF-import), dan `HELM_RICHTING` aanpassen; (3) lichtsterkte en camera van de close-up (van binnen) moeten op het oog bijgesteld worden; (4) EEVEE in `-b` op Windows: valt het uit, zet `HELM_DRAAI_ENGINE=CYCLES`.
- De verwachte duur hierboven is een GOK.
