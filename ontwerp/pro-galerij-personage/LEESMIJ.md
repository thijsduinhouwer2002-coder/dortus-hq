# Pro-galerijbeeld met een gedetailleerd personage (#699, Beeldmaker)

Waarom: in elke blinde test missen Gemini en ChatGPT bij ons "een gedetailleerd personage in plaats van de tekenpop" (lat Pro gat 5 en gat 3; Cleave toont orks en ridders). Doel: één galerijbeeld 1920x1080 (en 2400x1200) waar de echte knoppen van Click Joints Pro gewrichten in een personage met kleren en leren harnas zetten.

## Model (stap 1, klaar 30 nov ±22:00 NL)
- **Modular Character Outfits - Fantasy [Standard]** van Quaternius, **CC0 1.0** (`License_Standard.txt` in de zip, GEZIEN; pagina https://quaternius.com/packs/modularcharacteroutfitsfantasy.html). De Standard-versie is gratis ($0 op itch.io, geen account); de betaalde Source-versie (met de ridder in plaatharnas) gebruiken we niet.
- Halen: `bash bron/haal_model.sh /tmp/mcof` (curl, ±294 MB zip, GEZIEN 294.347.394 bytes; script 1 dec aangepast: itch.io zet de upload nu achter de knop Download). Bestand: `Exports/glTF (Godot-Unreal)/Outfits/Male_Ranger.gltf`.
- Wat erin zit (GEZIEN, `bron/kijk_model.py`): 9 meshes (kap, lijf, 2 riemen, armen, armbeschermers, schouderstuk, benen, laarzen), 27.062 vlakken, één skelet met bottennamen zoals Unreal (`upperarm_l`, `lowerarm_l`, `thigh_l`, `calf_l`, ...). Gespen, riemen, gewatteerd leer en laarzen met beslag: veel meer detail dan de kale MakeHuman of de Knight.
- Kijkrender (Blender 5.3.0 Cycles 32 samples, T-houding, nog zonder gewrichten): `beelden/ranger-kijk-r0.jpg`.

## Hoofd (1 dec)
- **Universal Base Characters [Standard]** van Quaternius, **CC0 1.0** (`License_Standard.txt`: "CC0 1.0 Universal (CC0 1.0) Public Domain Dedication", GEZIEN; https://quaternius.itch.io/universal-base-characters, $0, geen account). Halen: `bash bron/haal_model.sh /tmp/ubc universal-base-characters` (±129 MB, GEZIEN 128.968.391 bytes). Bestand: `Base Characters/Godot - UE/Superhero_Male_FullBody.gltf`, zelfde skelet als de Ranger (GEZIEN: verschil Head-bot 0,0).

## Pijplijn (1 dec, Blender 5.3.0 lokaal)
1. `bron/maak_figuur.py`: Ranger plus Superhero_Male op één skelet, als .blend. Het hoofd blijft zoals het is; de rest van het lijf krimpt 8 mm (modelmaat, ±1 mm op 220 mm) naar binnen zodat het onder de kleding zit. Waarom het hele lijf: proef 1 met alleen het hoofd gaf een holle kleding-schil, en de knop zei bij knieën, heupen en nek "joint outside the mesh" (GEZIEN).
2. `bron/render_personage.py`: leest `ontwerp/pro-hoofdbeeld-robot/bron/hoofdbeeld.py` zonder zijn main(): armen 45 graden omlaag, Make watertight van de add-on (voxel 0,5 mm), UV's van het origineel terug op de gesloten mesh (eigen numpy-overdracht; Data Transfer hing na 10 minuten op 190.000 vlakken), alleen de grootste schil (holtes vol), dan Figure from rig, goud op de gewrichten, pose, render.
3. Proef 3 (GEZIEN, log): één gesloten mesh (254.288 punten, 1 stuk), Figure from rig 75 s: **4 gewrichten** (beide ellebogen scharnier 0 tot 135°, beide heupen kogel; links maar ±3°). Overgeslagen: knieën ("joined to another part of the mesh on both sides": de laarzen raken elkaar of het lijf), nek ("sits inside the head", de kap), schouders ("too close to another joint").
4. Proef 3 en 4 renderen het figuur zwart (`beelden/ranger-proef3.jpg`, proef 4, 960x540, 16 samples): Metallic loskoppelen van de ORM-textuur hielp niet. UV's en materialen kloppen wel (GEZIEN: UV 0 tot 1, MI_Ranger.001 op 36.000 vlakken van een been). Volgende verdachte: de normal map op de nieuwe UV's van de voxel-mesh; eerst zonder normal map en met HB_SHIFT 0 (figuur in het licht) proberen.

## Wat nog moet (volgende run)
- Knieën vrij: benen iets uit elkaar in de rusthouding (heup 6 tot 8 graden naar buiten, zoals `armen_omlaag`) zodat de laarzen elkaar niet raken; nek: hoofd en kap los via More bones of Place joint met de cursor; heup links ±3° nakijken.
- Daarna beeld r1 (stap 4 hieronder), blinde test, Daan.

## Oud plan (30 nov)
1. **Hoofd:** de kap is leeg. Het hoofd komt uit "Universal Base Characters" van Quaternius (ook CC0, gratis op itch.io); alleen het hoofd, zoals de Readme van de outfits zegt ("only the head of the model is required"). Er zit ook een losse Icosphere in de glTF: weghalen.
2. **Eén gesloten mesh:** Pro neemt alleen de actieve mesh (#675). De 9 delen plus hoofd samenvoegen (zelfde skelet blijft), dan Make watertight van de add-on.
3. **Gewrichten:** Figure from rig van Pro (zip via `producten/blender-gewrichten/e2e/maak_zip.sh betaald`) op het skelet; lukt de herkenning van de Unreal-namen niet, dan Knee en Elbow met de cursor. Getallen uit de add-on in een json.
4. **Beeld:** houding met gebogen knie en elleboog, uitvergroting van één scharnier met Exploded view, titel plus één regel. Stijl van de robotstudio of de paarse studio van `ontwerp/pro-galerij/houdingen-r3`.
5. Blinde test tegen galerijbeelden van Cleave, CatPin en Split 3D Print, dan keuring bij Daan.

Eerlijk: render, geen foto van een print; geen AI-beeld; model CC0 met bron hierboven.

## Proef 5 tot 11 (1 dec ±03:40 tot 05:10 NL, Blender 5.3.0 lokaal)
- **Zwart figuur opgelost** (GEZIEN, `insp.py`-uitdraai): de glTF-import zet Base Color op Mix(textuur x Color Attribute). Na Make watertight is die kleurlaag weg, dus de vermenigvuldiging gaf zwart. `render_personage.py` koppelt de textuur nu direct aan Base Color.
- **Lijf door de kleding:** het Superhero-lijf is breder dan de Ranger en stak door (buikspieren, donker pak; proef 5). Meer krimp (3 cm) maakte de benen hol, dan vielen ook de heupen weg (proef 6). Nu krijgt het lijf in `maak_figuur.py` een eigen materiaal PG_LIJF en neemt de overdracht kleur en UV alleen van kleding en hoofd (proef 7).
- **Benen 10 graden uit elkaar** (PG_BENEN): heupen nu kogel ±25° allebei (eerst links ±3°). Knieën nog steeds overgeslagen: "joined to another part of the mesh on both sides of the cut" (vermoedelijk de wijde laarsranden bij de knie).
- Licht HB_LICHT 2.2: de broek is donkergroen (textuur 0,03 0,11 0,05 lineair, GEZIEN), niet zwart.
- `buitenkant_terug`: vlakken op de buitenkant die na de sneden het materiaal van een gewricht kregen, krijgen hun kleding terug (4.445 vlakken, onder andere een grijze band op de heup).
- Stand `beelden/ranger-proef11.jpg` (r1 op 2400x1350, 48 samples, verkleind): personage ziet er goed uit, maar **nog niet klaar voor de blinde test**: (1) beide bovenarmen renderen wit en dat is nog niet verklaard (de textuur geeft daar groen, GEZIEN insp5); (2) je ziet geen enkel gewricht, dus het beeld vertelt niet wat Pro doet; (3) uitvergroting: HB_KNIE_CAM werkt hier niet (AS_PLEK zoekt een schouder, die is overgeslagen).
- `bron/opmaak.py` staat klaar: titel "Your character, ready to pose", één regel, uitvergroting van de linkerelleboog met het label uit de json.

## Volgende run
1. Witte bovenarm: met HB_BEWAAR=1 de bovenarm-vlakken van de romp nalopen (materiaal, UV, normaal); verdenking: de laklaag of de normal map op die vlakken, of een tweede UV-laag van Male_Ranger_Arms.
2. Gewrichten zichtbaar: HB_UIT 6 tot 10 mm (licht uit elkaar) zodat goud bij ellebogen en heupen te zien is.
3. Uitvergroting: tweede render met HB_RAND rond de elleboog op 250 procent, dan `opmaak.py`, blinde test, Daan.

## Beeld r1 (1 dec ±07:00 NL, Blender 5.3.0 lokaal, op last van de hoofdmanager: testen wat er staat)
- `beelden/personage-r1-2400x1200.jpg` en `-1920x1080.jpg`, kale render `personage-r1-render.jpg`, wat de add-on meldde `personage-r1-meting.json` (4 gewrichten: ellebogen scharnier 0 tot 135°, heupen kogel ±25°, GEZIEN).
- Instellingen: `PG_BENEN=10 HB_LICHT=2.2 HB_UIT=10 HB_NAAM=r2`, 48 samples, schaal 100. Delen 10 mm uit elkaar, zodat de heupkogels (goud en donker) te zien zijn. Uitvergroting: uitsnede rond de heupen uit dezelfde render (1500,610 tot 1860,830), helderder gemaakt (x1,7), label uit de json. Opmaak: `OPM_LABEL="Left hip" OPM_REGEL1=... OPM_REGEL2=... python3 bron/opmaak.py <render> <json> <uitsnede> /usr/share/fonts/opentype/inter <uitmap> personage-r1`.
- Kleurlaag (COLOR_0) gaat nu mee in `render_personage.py`. Witte bovenarmen nog niet opgelost: de kleurlaag is daar wit (1,1,1) en de textuur groen (GEZIEN insp4 op ranger.blend), dus het wit komt uit de UV-overdracht (vermoedelijk dichtstbijzijnd driehoekje verkeerd na de armen omlaag; de UV wordt dan tot 1,25 buiten het driehoekje doorgetrokken). Ellebogen niet te zien (handen voor het lijf).
- **Blinde test r1: NIET GESLAAGD**, Gemini plek 4 en 4 (`organisatie/blindtest/uitslag/click-joints-pro-galerij-personage-2026-12-01-0654.md`): "hip joint leaves huge, unappealing gaps", "show seamless joint integration".

## Beeld r2 (1 dec ±07:25 NL)
- Zelfde figuur met `HB_UIT=0` (delen dicht, geen naden in beeld), uitvergroting blijft de uitsnede uit r1 (10 mm uit elkaar) zodat je de kogel ziet. `beelden/personage-r2-*.jpg`, meting `personage-r2-meting.json`.
- UV-klem binnen het driehoekje (0 tot 1) hielp niet tegen de witte mouwen; oorzaak dus nog open.
