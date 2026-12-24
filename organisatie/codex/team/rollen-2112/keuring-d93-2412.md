# Keuring D93: gratis Click Joints 0.1.16, 24 dec 2026
**Akkoord: NEE, cijfer 7.** Goede opzet, Pro blijft buiten schot. Eerst drie kleine codefouten en de teksten herstellen, daarna Blender draaien.
Gekeurd: `concept-0116-gratis`, zip 6e6b1df8...2940d43. Zelf gedaan: code van beide zips gelezen, de 69 toetsen gedraaid (goed), 15 fouten ingebouwd, 7 eigen gevallen op de nagemaakte Blender. **Blender niet gedraaid.** GEZIEN = in code of nabootsing.

## A. Moet
| # | Geval | Zekerheid | Herstel |
|---|---|---|---|
| 1 | **Eigen romp aangezien voor de startkubus.** Blokrobot: romp is een geschaalde "Cube" (8 punten), armen "Cube.001". Klik op de romp: "The start cube is in front of your model. Click the cube, press H". Hij moet dus zijn eigen romp verbergen en komt niet verder. 0.1.15-c sneed hem gewoon | hoog, GEZIEN | Alleen weigeren als de kubus nog 2 x 2 x 2 is, schaal 1 heeft, op de oorsprong staat en geen modifiers heeft |
| 2 | **Startkubus gaat mee in Join.** Nieuw bestand, figuur erbij, A (alles kiezen): "Join 3 parts into one" telt de kubus van 2 m mee. De voxel wordt dan 2000 / 600 = 3,3 mm | knop: hoog, GEZIEN; figuur weg in de kubus: midden | Dezelfde kubustoets in de telling en bij het samenvoegen, alleen in de gratis versie |
| 3 | **"Not watertight" blijft plakken.** Place joint weigert, gebruiker dicht het net zelf: paneel zegt nog steeds "Mesh is not watertight" en Check mesh is weg. Alleen Make watertight blijft over, en dat kost onnodig detail. Kon al na Check mesh, nu na elke weigering | hoog, GEZIEN | Place joint zet het merk op goed als het net dicht is. De toets "een merk dat Check mesh zette, wist Place joint niet" legt het foute gedrag vast en moet om |
| 4 | **Blender nog niet gedraaid** op deze zip. Er ligt alleen route a van E30's eigen patch in 5.3: 3 van 3 gewrichten, weigeringen van 4 naar 2 (GEZIEN) | hoog | De vijf opdrachten uit E44, plus een klik op Join en op Open export folder |

## B. Kan
- **Na Make watertight** kan de oude cursor naast de nieuwe huid liggen: bij 1,7 m is de voxel 2,8 mm, de grens 0,5 mm. Dan volgt "not on ..." zonder dat hij iets fout deed (vermoeden). De tekst hieronder vangt het op.
- **Cursor midden in de arm, romp gekozen:** "not on Body", terwijl hij in de arm ligt (GEZIEN).
- **Map openen:** `wm.path_open` heeft in 4.2 en 5.3 een tak voor Windows, Mac en Linux (GEZIEN). Is de map weg of komt het .blend van een andere computer, dan staat de knop er toch en zegt Blender alleen "File ... not found". Mislukt het op Linux, dan ziet de gebruiker niets.
- **Geen schrijfrechten:** nog steeds een kale Python-fout, zoals in 0.1.15-c (PR 1276 lost dat op). De knop opent dan de map van de vorige export.
- **Bewaard bestand:** een oude weigering kan na heropenen terugkomen, want hij staat in het .blend. Na Convert to mm blijft hij ook staan.
- **Twee vensters:** geen fout gevonden. **Ongedaan maken:** Join en Place joint zijn elk een stap; een weigering is geen stap, dus Ctrl + Z haalt dan de stap ervoor weg.
- **Paneel traag? Nee:** geen nieuwe berekening per tekening (code gelezen, niet gemeten). Wel meet elke klik op Place joint nu alle zichtbare meshes, bij een volle scene merkbaar (GOK). Sla objecten over waarvan het kader ver van de cursor ligt.

## C. Werk kwijt?
Geen stap gevonden die een origineel wist: Join en Make watertight maken een kopie en verbergen de delen, Place joint ook. Drie risico's: niemand zegt waar de delen zijn (Alt + H), de kopie mist kleuren en fijn detail, en bij een vastloper is een niet bewaard bestand weg. Een regel onder de knop lost dat op.

## D. Pro
Ja, de hulp blijft uit: met de schakelaar uit is de code gelijk, en alle 22 Pro-zips 1.2.20 t/m 1.2.30 heten "Click Joints Pro" (GEZIEN). Een zwakke plek: is het manifest onleesbaar, dan geeft `manifest()` "Click Joints" terug en gaat de hulp juist aan. Kleine kans. Sterker: Pro zet hem zelf ook uit, of eis ook dat de versie niet "unknown" is.
Pro, prijzen en winkels: niets in tekst die de gebruiker ziet (GEZIEN). Wel staat in uitleg bij de code van `meld.py` "Click Cuts Lite", downloadcijfers en "masterplan". Dat stond al in 0.1.15-c; opruimen mag later.

## E. Vervangtekst
- Kubus: "The start cube is in the way. Click the cube and press H to hide it. Then Shift + right-click the spot on your model and click Place joint."
- Cursor ernaast: "Nothing was cut: the 3D cursor is not on your model. Shift + right-click the spot where you want the joint, then click Place joint."
- Niet dicht: "{naam} has open or bad edges ({n}), so it cannot be cut yet. Click Make watertight under 1 Place. Then Shift + right-click the spot again and click Place joint."
- Te dun: "Nothing was cut: too thin here for a ball joint. Shift + right-click a thicker spot, then click Place joint. The red wire ball only marks this spot." Te dicht: "Too close to another joint. Shift + right-click a spot farther away (keep {n} mm between joints), then click Place joint."
- Snede mislukt: "The cut did not work here. Your model is unchanged. Set the 3D cursor a little farther along the limb and click Place joint again."
- Paneel zegt nu "+ 5 parts selected, joined into one" boven een knop die dat nog moet doen. Maak ervan "+ 5 parts selected", en onder de knop: "Makes one copy, can take minutes." / "Save first. Your parts stay, hidden."
- Goed zo: "Shift + right-click the spot on your model first, ...", "Open export folder", "Print at 100%. ...". Lelijk: namen als "Body_gesloten" (Nederlands) komen nu ook in meldingen.
- CHANGELOG, New: "Load sample character now zooms in on the sample character." / "After an export, "Open export folder" appears under the Export button." / "Several parts selected? One button joins them into one watertight copy. Your own parts stay in the file, hidden."
- CHANGELOG, Fixed: "Place joint now cuts the part under the 3D cursor, even if another part, the skeleton or the face is selected." / "If the 3D cursor is not on your model, Place joint now tells you so. Before, it said "Too thin here"." / "If your mesh is not watertight, Place joint now shows the Make watertight button in the panel, under 1 Place." / "If Place joint refuses a spot, the reason now stays in the panel. Before, it was gone after a few seconds." Changed blijft. Samen 801 tekens. De zin over zoomen pas na `proef_beeld.py`.

## F. Bewijzen de toetsen het?
Sterk: het bewijs dat de code met de schakelaar uit gelijk is. Van mijn 15 fouten glipten er 5 door: grens drie keer zo ruim, "dichtste deel wint" omgedraaid, kubustoets zonder 8 punten, paneel niet hertekend, controle voor Frame Selected weg.
**Zwakste toets:** "cursor midden in het lid mag gewoon": de toets geeft het antwoord zelf op (`erin=True`). Vier keer "laden lukt" telt mee maar bewijst bijna niets.
**proef_e30.py:** roept de knop aan zonder echte klik, dus Frame Selected draait niet, en Open export folder wordt alleen geteld. Na Make watertight legt hij de cursor zelf opnieuw op de huid, zodat het eerste punt van B onzichtbaar blijft. In de route met dichte delen klikt hij Join alleen als de eerste snede mislukt: juist de nieuwe knop kan ongetest blijven.
