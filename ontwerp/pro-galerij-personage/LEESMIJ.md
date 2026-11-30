# Pro-galerijbeeld met een gedetailleerd personage (#699, Beeldmaker)

Waarom: in elke blinde test missen Gemini en ChatGPT bij ons "een gedetailleerd personage in plaats van de tekenpop" (lat Pro gat 5 en gat 3; Cleave toont orks en ridders). Doel: één galerijbeeld 1920x1080 (en 2400x1200) waar de echte knoppen van Click Joints Pro gewrichten in een personage met kleren en leren harnas zetten.

## Model (stap 1, klaar 30 nov ±22:00 NL)
- **Modular Character Outfits - Fantasy [Standard]** van Quaternius, **CC0 1.0** (`License_Standard.txt` in de zip, GEZIEN; pagina https://quaternius.com/packs/modularcharacteroutfitsfantasy.html). De Standard-versie is gratis ($0 op itch.io, geen account); de betaalde Source-versie (met de ridder in plaatharnas) gebruiken we niet.
- Halen: `bash bron/haal_model.sh /tmp/mcof` (curl, ±294 MB zip, GEZIEN 294.347.394 bytes). Bestand: `Exports/glTF (Godot-Unreal)/Outfits/Male_Ranger.gltf`.
- Wat erin zit (GEZIEN, `bron/kijk_model.py`): 9 meshes (kap, lijf, 2 riemen, armen, armbeschermers, schouderstuk, benen, laarzen), 27.062 vlakken, één skelet met bottennamen zoals Unreal (`upperarm_l`, `lowerarm_l`, `thigh_l`, `calf_l`, ...). Gespen, riemen, gewatteerd leer en laarzen met beslag: veel meer detail dan de kale MakeHuman of de Knight.
- Kijkrender (Blender 5.3.0 Cycles 32 samples, T-houding, nog zonder gewrichten): `beelden/ranger-kijk-r0.jpg`.

## Wat nog moet (volgende run)
1. **Hoofd:** de kap is leeg. Het hoofd komt uit "Universal Base Characters" van Quaternius (ook CC0, gratis op itch.io); alleen het hoofd, zoals de Readme van de outfits zegt ("only the head of the model is required"). Er zit ook een losse Icosphere in de glTF: weghalen.
2. **Eén gesloten mesh:** Pro neemt alleen de actieve mesh (#675). De 9 delen plus hoofd samenvoegen (zelfde skelet blijft), dan Make watertight van de add-on.
3. **Gewrichten:** Figure from rig van Pro (zip via `producten/blender-gewrichten/e2e/maak_zip.sh betaald`) op het skelet; lukt de herkenning van de Unreal-namen niet, dan Knee en Elbow met de cursor. Getallen uit de add-on in een json.
4. **Beeld:** houding met gebogen knie en elleboog, uitvergroting van één scharnier met Exploded view, titel plus één regel. Stijl van de robotstudio of de paarse studio van `ontwerp/pro-galerij/houdingen-r3`.
5. Blinde test tegen galerijbeelden van Cleave, CatPin en Split 3D Print, dan keuring bij Daan.

Eerlijk: render, geen foto van een print; geen AI-beeld; model CC0 met bron hierboven.
