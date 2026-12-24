# Bone Heat-check (D48, 23 en 24 dec 2026)

Status: LIVE sinds 24 dec op https://dortus.com/click-bind/bone-heat-check/. Tweede versie (kop, voorbeeldknop, deelbeeld; keuring `keuring-e23-2412.md`) staat klaar als `d48-bone-check-2-2412.patch` in `organisatie/codex/team/rollen-2112`. `index.html` hier is gelijk aan de site, dus zonder `noindex`.

Pagina waar je een .glb, .vrm, .obj of .stl in sleept. Alles gebeurt in de browser. Je krijgt: hoeveel losse delen geen bot kunnen zien, waar ze zitten (oranje), en de gratis stappen in Blender in de volgorde die bij dit bestand past.

## Voorspelt hij beter dan gokken? Ja, met botten in het bestand
Vergeleken met Blender 5.3.0 op 17 modellen (GEZIEN: `dortus-uitgaven/bindmeting-2312/*.json` van 23 dec, `organisatie/codex/click-bind/breedtetest.md` van 16 dec, Fox uit `../LEESMIJ.md`). Draaien: `node test.js C:/Users/thijs/Projects/dortus-uitgaven`, `node test-klein.js` (zelfgemaakte vormen) en `node test-keuring.js` (een toets per keurpunt, met een nagespeelde pagina).

| Voorspelling | Echt mis, voorspeld | Echt goed, voorspeld | Samen |
|---|---|---|---|
| Met botten: minstens 1 punt zonder gewicht | 13 van 13 | 4 van 4 | 17 van 17 |
| Met botten: de foutmelding zelf | 10 van 10 | 4 van 7 | 14 van 17 |
| Zonder botten (schatting): de foutmelding | 10 van 10 | 5 van 7 | 15 van 17 |
| Zonder botten: minstens 1 punt zonder gewicht | 12 van 13 | 4 van 4 | 16 van 17 |
| Gokregel: altijd "mis" (alle 17 hebben losse delen) | 10 van 10 | 0 van 7 | 10 van 17 |
| Na By Loose Parts nog een fout (12 gemeten) | 1 van 1 (VRoid F) | 11 van 11 | 12 van 12 |

- Echt de fout: VRoid D, E, F, KayKit Knight, Mage, Rogue, Skeleton Mage, Soldier, Seed-san, TPS-soldaat.
- **Missers (vals alarm voor de melding):** KayKit Barbarian, KayKit Skeleton Warrior, Michelle. Blender zweeg daar, maar liet 22, 117 en 3.130 punten leeg. De check telt precies diezelfde aantallen.
- Goed zonder melding en zonder lege punten: Xbot, CesiumMan, RiggedFigure, Fox.
- Extra, niet in de telling: bij RobotExpressive liet Ctrl+P 8 punten leeg (`../LEESMIJ.md`); de check telt er ook 8.

## Waarom het klopt
`kern.js` doet de zichttest van Blender na (`meshlaplacian.cc`, op GitHub gelezen): een los deel waarvan geen enkel punt zijn dichtstbijzijnde bot ziet, krijgt geen warmte en maakt het stelsel onoplosbaar. Of Blender dan stopt of zwijgt, hangt af van afronding; dat voorspellen we niet. De regel is vooraf uit de broncode gehaald, niet op de uitslagen afgesteld.

## Eerlijke grenzen
- 17 modellen, maar uit weinig bronnen (6 KayKit, 3 VRoid). Geen enkel OBJ- of STL-bestand is tegen Blender getest, alleen tegen zelfgemaakte vormen.
- Een .glb bewaart geen eindpunt van een bot; we rekenen dat uit zoals Blenders import met Bone Dir "Temperance", ook zo gemeten. Met de standaardinstelling kan de uitslag anders zijn.
- Zonder botten mist hij kleine dichte delen (knoop op een jas). Een tweede manier die de knoop wel vond, scoorde slechter op echte figuren (12 van 17), dus de eerste is gebleven. Die keuze is wel op deze 17 gemaakt.
- "Merging should bring the hidden parts to 0" is berekend; in Blender nagedaan bij een figuur, Knight.
- Een .glb uit Blender heeft altijd open naden, ook als de mesh in Blender heel is (GEZIEN, exportproef). De pagina toont daarom altijd twee tellingen, nu en na samenvoegen. Het vinkje "I exported this .glb from Blender myself" staat vooraf aan als Blender het bestand schreef; dan beslist de telling na samenvoegen over de kop. Bij een ander bestand beslist de ruwe telling. Heeft een bestand punten zonder gewicht, dan is de binding echt mislukt en staat er "Merge the doubled points first".
- Een gedownload model dat ooit met Blender is gemaakt krijgt ook het vinkje. Bij 6 van de 13 figuren die echt mislukten stond daardoor "this mesh looks fine" (fout, D71). De kop noemt nu alleen de twee tellingen ("19 hidden parts in this file, 0 after merging doubled points") en de uitleg zegt wat te doen voor wie downloadde en voor wie al samenvoegde. `test.js` keurt "looks fine" en "no hidden" af bij elk figuur dat lege punten had.
- Meshes zonder huid tellen mee zodra er een skelet in het bestand zit (Blender laat de huid weg als geen punt gewicht kreeg, en na Ctrl+Z). Alleen meshes die star aan een bot hangen niet; die worden met naam gemeld.
- Grenzen aan de grootte: 500.000 driehoeken, 150 MB (.obj 60 MB). Gemeten in node: 126.000 driehoeken 4,6 s rekentijd en piek 168 MB. Bij 500.000 dus ongeveer 20 s en 0,5 GB (GOK, niet gedraaid). Lukt de werker op de achtergrond niet, dan stopt de pagina al bij 100.000.
- Samengeperste .glb (Draco, meshopt; onder andere Tripo Ranger) leest hij niet; hij zegt dan wat te doen.
- Open randen, vlakken die niet kloppen, binnenstebuiten en schaal meldt hij, maar die geven de fout zelden; dat staat er ook zo bij.

## Bestaat dit al?
Niet gevonden als Bone Heat-check. Twee zoekvragen en een vraag aan GitHub (daarna rem, dus niet volledig). Wel algemene mesh-controles zonder uitleg over de fout, zoals RenderHub Model Inspector (DERDEN, uit zoekresultaat; de site weigerde curl, dus niet gebruikt).

## Click Bind op deze pagina
Nergens "beter": op 98 figuren ongeveer gelijk aan de gratis wegen (`git show origin/ct-7f0jvz:producten/bind-to-rig/proef/laatste-ronde-2412/UITSLAG.md`). De laatste stap noemt altijd de voxelkopie en Surface Heat Diffuse Skinning.

## Exportproef: gedraaid op 24 dec in Blender 5.3.0, alle acht bestanden kloppen (GEZIEN)
```bash
D=C:/Users/thijs/Projects/dortus-hq/producten/bind-to-rig/bone-heat-check; U=C:/Users/thijs/Projects/dortus-uitgaven
C:/Users/thijs/tools/blender/blender-5.3.0-windows-x64/blender.exe -b --factory-startup --python-exit-code 1 -P $D/exportproef.py -- $U/click-bind-modellen $U/bone-heat-exportproef && node $D/exportproef-check.js $U/bone-heat-exportproef
```

| Figuur, stand | Ctrl+P in Blender: fout / punten zonder gewicht | Check: nu / na samenvoegen |
|---|---|---|
| Knight, ruw | 1 / 1.147 | 20 / 0 |
| Knight, na By Distance | 0 / 0 | 13 / 0 |
| CesiumMan, ruw en na By Distance | 0 / 0 | 0 / 0 |

Gekoppeld of na Ctrl+Z geeft dezelfde tellingen, dus de bezoeker mag allebei insturen. Samenvoegen haalt de fout bij Knight echt weg. De metingen staan in `exportproef-samenvatting.json` (de .glb's niet in de repo); `test-keuring.js` toetst ermee. Opnieuw opslaan: `exportproef-check.js <map> --schrijf`.

## Voorbeeldknop en meten
- "Try it with a sample knight" haalt `sample-knight.glb` op (KayKit, CC0, gelijk aan `Knight-ruw-ctrlz.glb` uit de exportproef). Het eigen bestand van de bezoeker wint altijd, ook als het voorbeeld nog laadt.
- Meting: `bone-heat-check-klaar` voor eigen bestanden, `bone-heat-check-proef` voor het voorbeeld, met soort, botten, verborgen en nasamenvoegen (ja of nee). Nooit de bestandsnaam.

Bestanden: `index.html`, `pagina.css`, `pagina.js`, `werker.js` (rekent op de achtergrond), `kern.js` (lezers en meting), `advies.js` (uitleg), `test.js`, `test-klein.js`, `test-keuring.js`, `waarheid.json`, `exportproef.py`, `exportproef-check.js`, `exportproef-samenvatting.json`, `sample-knight.glb`, `og-bone-check.jpg`.
