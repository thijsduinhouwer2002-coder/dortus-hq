# Keuring D18 lange VRoid-film zonder stem, wo 23 dec 2026, losse keurder
Wat ik keurde: `commercie/filmpjes/yt-lang/zonderstem/d18/vroid-zonderstem.mp4` (304,6 s), .srt en hoofdstukken. GEZIEN: 155 stilstaande beelden, alle 57 ondertitels minstens een keer.
**Akkoord: nee. Cijfer 6.** Productfeiten kloppen bijna allemaal, maar een beginner loopt op vijf plekken vast en de opening is zwak. Tekst, knippen en stilhouden is genoeg, geen nieuwe opname.

## Moet eerst (vervangteksten passen op twee regels, hooguit 17 tekens per seconde, gemeten met de letter van de film)
| # | Tijd | Fout | Vervangtekst of ingreep |
|---|---|---|---|
| 1 | 0:37 | Film start met een lege scene. Bij de kijker staat de startkubus van 2 m om het voorbeeld van 117 mm (GEZIEN in `free-begin-2212.md`). Op 0:40 is het voorbeeld een stipje en zoomt de film zonder uitleg | `Click the start cube, press H. Click Load sample character, then View, Frame Selected to zoom in.` |
| 2 | 1:31 | Het voorbeeld uit deel 1 is ineens weg. Wie doorwerkt houdt het in beeld, en Export STL slaat alle zichtbare gewrichtsdelen op (`exporteer.py`), dus ook dat voorbeeld | `Open a new file, hide the cube (H). Then File, Import, glTF 2.0.` |
| 3 | 1:56 tot 2:04 | Beeld en tekst lopen uit elkaar: het menu van Ctrl+A staat er rond 1:57, onder de tekst "Press S, type 0.2". De tekst over Ctrl+A komt na 2:00, als het al gedaan is. Ook hier zoom zonder uitleg | Op 1:57 het menu 3 s stilhouden met `Then press Control A and pick All Transforms.` Bij de zoom (1:58): `Zoom in: View, Frame Selected.` |
| 4 | 2:31 en 4:18 | Opslaan ontbreekt. Zonder opgeslagen .blend of map gaan de STL's naar een tijdelijke map (`exporteer.py`). Bij de strook staat ook niet hoe je hem uit Blender krijgt | 2:31: `Save your file, click Export STL and print the strip.` 4:18: `Save your file, then click Export STL.` |
| 5 | 3:08 | "You can change that under Thin clothing" kan daar niet meer: na Make watertight is de keuze weg (`dun.py`), en hij staat ook niet in beeld | `Set Thin clothing before Make watertight.` |
| 6 | 3:50 | "It stops at the end of its range": de schuif loopt juist door, de volgende zin en het rode been (+11 graden) spreken het tegen | `Drag Bend, and the lower leg moves. This knee is made to stop at 135 degrees.` |
| 7 | 0:16, 1:14, 4:31 | Nergens staat dat Pro betaald is. Na "First the free add-on" voelt "Install Pro first" als een val | 0:16: `First the free add-on, joint by joint. Then Click Joints Pro, the paid one-click version.` 1:14: `Pro is paid: it adds the joints from your rig in one click. Results vary by model.` 4:31: `Click Joints Pro is paid: Personal for your own figures, Studio if you want to sell them.` |
| 8 | 0:00 tot 0:25 | Kijkt iemand door na 15 s? Ik denk van niet (vermoeden). 25 s grijsgroene T-pose in een vol Blender-venster; het mooiste beeld komt pas op 1:14 | Render met losse delen (1:14 tot 1:19, met "3D render") naar 0:00. Dan de buigende knie, uitgesneden zonder panelen. 0:22 tot 0:26 (CC0) eruit, staat al in de beschrijving. Deel 1 begint dan rond 0:15 |

## Leestijd: 14 van 57 duidelijk boven 17 tekens per seconde (hoogste 19,2 op 1:14; 2:52 zit er net op). Kortere tekst, zelfde duur
1:20 `Don't unzip Pro. Edit, Preferences, Get Extensions, last arrow at the top right, Install from Disk.` · 1:26 `Rename .vrm to .glb. The import window only shows .glb and .gltf files.` · 1:42 `That way the bones point toward the next bone.` ("every" is ook te stellig) · 2:08 `Thin anime arms need room for a hinge, so make your figure about 30 cm tall.` · 2:35 `The one that moves smoothly and still holds its pose: set that number under Clearance.` · 2:59 `You get one closed copy. Your original is kept, hidden.` · 3:03 `A VRoid skirt has no thickness. Pro adds a little, so it stays in your parts.` · 3:14 `Waiting time cut: this can take 10 minutes or more. Blender can look frozen. Let it work.` · 3:25 `The neck was skipped here. Check every joint, even if you see no warning.` · 4:08 `Exploded view is on from the start. It pulls the parts apart, so you see every joint.` · 4:47 `Check every joint before you print. Links are in the description.` De andere drie (0:16, 1:14, 2:31) staan hierboven.
Bedekken: niets blokkerends. 3:41 en 2:25 staan goed bovenaan.

## Klopt (code 0.1.14 en 1.2.30, dortus.com en Gumroad met curl)
Knopnamen; groen, geel, rood; strook 0.10 tot 0.30 met vijf scharnieren; 8 gewrichten, nek overgeslagen; knie 135, schouder 20 graden; 9 STL's in mm; Blender 4.2 en advies 4.5; Personal en Studio; gratis demo. "No Blender experience needed" mag van de site, maar de film maakt het pas waar na punt 1 tot 4.
Printindruk: de film zegt of suggereert nergens dat wij printten. Elke render heeft "3D render" in beeld: laten staan, ook op 0:00.

## Taal en gegevens in beeld
- "Body_gesloten": klein in de Outliner vanaf 0:00, maar **groot linksboven op 2:58 tot 3:03**. Stoort licht en blokkeert niet: de naam komt uit het product (`gesloten.py`), kopers zien hem ook. Wel de uitsnede op 2:58 iets lager leggen. Later in het product `_closed`.
- Pad `/home/maker/Documents/VRoid/` (1:33 tot 1:48, 4:18): neutraal, geen echte naam. Verder geen Nederlands of persoonsgegevens gezien.

## Kan later
2:25 cijfers op de strook onleesbaar, witte bogen rommelig · 0:49 de 3D-cursor zelf is niet te zien · 2:17 alleen scharniertest; de schouders zijn kogels en vragen Fit test: ball · 1:10 "wherever you click" liever "wherever it fits" · 4:53 tot 5:04 stil draaiend venster, alleen nuttig met eindscherm.
## Niet gecontroleerd
De film in beweging (tempo, haperingen, overgangen), de stappen zelf in Blender, kijkgedrag, Engels door een moedertaalspreker, lengte van de avatar voor en na schalen (1,5 m en 30 cm). Vergeleken met drie YouTube-miniaturen over VRoid en VRChat printen: die tonen model en resultaat meteen; de films zelf niet bekeken. Blinde test van de miniatuur: uitslag niet gezien.

# D21 nakeuring van `d22/vroid-zonderstem.mp4` (298,3 s), wo 23 dec 2026, zelfde keurder
**Akkoord: ja. Cijfer 8.** GEZIEN: 169 stilstaande beelden, alle 62 ondertitels minstens twee keer. Niets blokkeert meer.
1. Startkubus en zoomen: weg. 0:27 kubus en H, 0:31 voorbeeld geladen, 0:33 kader op View, 0:35 tot 0:37 zoom.
2. Verdwenen voorbeeld: weg. 1:24 File, New, General en H; 1:28 Import.
3. Ctrl+A: weg. 1:51 S en 0.2, 1:56 tot 1:59 menu met kader om All Transforms, 2:00 kader op View, 2:03 groot in beeld.
4. Opslaan: weg. 2:33 en 4:18; kader om Export STL op 4:20. De map `click_joints` naast het bestand klopt met `exporteer.py`.
5. Thin clothing: weg. 2:15 kader om de keuze, Add thickness staat echt aan; de foute zin op 3:08 is eruit.
6. Knie: weg. 3:54 grijs op 125 graden, 3:55 rood op 146 bij "Go past the stop".
7. Betaald: weg. 0:11, 1:08 en 4:32. Geen prijs of korting in beeld.
8. Opening: weg. 0:00 render met "3D render", 0:04 buigende knie zonder panelen, deel 1 begint op 0:15.
Leestijd nagerekend: hoogste 16,8 tekens per seconde. "Body_gesloten" staat niet meer groot in beeld (3:01), alleen nog klein in Blender. Geen nieuwe fouten, geen printindruk.
Kan later: 1:07 herhaalt de plaat van 0:00; op 2:33 is Export STL zelf niet te zien (de tekst zegt wel "lower in the panel"); strook en figuur komen in dezelfde map.
Niet gecontroleerd: de film in beweging, de stappen in Blender, de blinde test van de miniatuur.
