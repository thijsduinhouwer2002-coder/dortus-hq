# Keuring kopersreis (drie kleine reparaties), 2026-12-11, keurder (losse agent)
Wat ik keurde: niet gecommitte diffs in dortus-site click-joints/docs/index.html (stap 3), producten/blender-gewrichten/click_joints/exporteer.py en kern/botten.py `snipper_tekst`; bewijs reis3.log, reis_Body.log, reis_Face.log, reis.log en reis3.py in de scratchpad van de kapitein.
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | "a VRoid avatar has a body, a face and hair": de import toont precies drie meshes Face, Body, Hair001, alle drie met parent Armature (reis3.log regel 2 tot 8). | Feit | hoog | |
| 2 | "Make watertight joins the rest to it": `gesloten.figuur_delen` neemt alle zichtbare meshes op dezelfde rig mee; log: "Body_gesloten made (312966 faces) from Body + 2 parts". De 2 delen zijn dus Face en Hair001. Het paneel zegt het ook vooraf ("+ 2 parts on this rig, joined into one"). | Feit | hoog | |
| 3 | "click the body" is goed advies maar niet nodig: met Face of Hair001 gekozen komt er net zo goed een gesloten kopie met 2 delen en dezelfde 8 gewrichten (reis_Face.log, reis.log). De zin is dus niet onjuist, alleen strenger dan nodig. | Feit | hoog | |
| 4 | "(on a full figure this takes a few minutes)": gemeten 170, 173, 184 en 185 s op deze pc, figuur 297 mm, Voxel 0,5 mm. Drie minuten is "a few minutes"; eerlijk. Op een tragere pc of met kleinere Voxel kan het langer zijn (GOK). | Feit (meting), GOK (andere pc's) | hoog | meting op een trage laptop |
| 5 | Exportmelding: de toevoeging komt alleen als er geen .blend-pad en geen eigen map is (`bpy.data.filepath or exportmap`). Log 7a: "9 STL files in ...\AppData\Local\Temp\click_joints (a temporary folder: ...)"; na opslaan: "9 STL files in ...\uit3\click_joints/" zonder toevoeging. Klopt met wat de zin belooft ("next to it"). | Feit | hoog | |
| 6 | Snippermelding: het veld heet in het paneel echt "Voxel (mm)" (eigenschappen.py) en staat direct boven de knop Make watertight (paneel.py regel 119 tot 122). De zin klopt. | Feit | hoog | |
| 7 | Maar: na Make watertight verbergt de add-on het origineel (gesloten.py regel 319) en de gesloten kopie is waterdicht, dus het Voxel-veld en de knop zijn dan weg. Wie de melding opvolgt, ziet de knop niet terug zonder Alt+H of Ctrl+Z. Dat gold ook voor de oude tekst; de nieuwe is wel beter. | Feit | hoog | kopersreis: melding opvolgen na Figure from rig |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Test e2e/toetsen_vroid_haar.py regel 124 zoekt "loose bits thinner than the voxel left out"; dat deel staat nog in de nieuwe tekst, dus de test blijft slagen zonder aanpassing. Geen andere test (kern/tests, e2e) leunt op "thin skirt", "lower the voxel" of de exportmelding. | Feit (grep) | hoog | tests niet aanpassen |
| 2 | Geen persoonsgegevens in de diffs; het pad in het log is een pad op de pc van Thijs maar komt niet in de repo. | Feit | hoog | regel 2 |
| 3 | Geen gedachtestreepjes, geen beloftes boven wat getest is. | Feit | hoog | regel 5 en 8 |

## Deel C: zou een gebruiker het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Drie minuten lang staat Blender stil zonder voortgang; een beginner denkt dat het vastloopt. "a few minutes" helpt al. | In de gids: "Blender stops responding meanwhile; that is normal." | klein |
| 2 | Snippermelding verwijst naar een knop die op dat moment verborgen is (A7). | Toevoegen: "(press Ctrl+Z twice, or Alt+H to show the original)" of de knop opnieuw tonen op de gesloten kopie. | klein tot midden |
| 3 | De exportmelding is lang; in de statusbalk van Blender valt het einde soms weg. | Korter: "(temporary folder: save your .blend and export again)". | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit? | 8 | Heldere, kloppende zinnen in gewone woorden; vergeleken met de oude teksten duidelijk beter (oude noemde haar niet en sprak van "lower the voxel" zonder te zeggen waar). |
| Zou ik het kopen of bekijken op basis van dit? | 8 | Verwachting over tijd en VRoid-delen klopt met de meting; minder schrik bij de koper. |
| Zou Thijs er trots op zijn? | 8 | Kleine, eerlijke reparaties uit een echte kopersreis. |

## Moet (blokkeert akkoord)
Geen.

## Kan (mag later)
- K1: snippermelding vertellen hoe je de knop Make watertight terugkrijgt (origineel is verborgen na de eerste keer), zie A7 en C2.
- K2: gids: zeggen dat Blender tijdens Figure from rig een paar minuten niet reageert.
- K3: "click the body" kan ruimer ("click any part, for example the body"), want elk deel werkt (A3); niet nodig.
- K4: exportmelding iets korter voor de statusbalk.
