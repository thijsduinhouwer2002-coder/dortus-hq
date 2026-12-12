# Keuring antwoord "Too thin in Blender 4.2" aan de Pro-koper, 12 dec 2026, keurder (losse Claude)
Wat ik keurde: `commercie/antwoorden/2026-12-12-everret-42.md` (mailtekst en Bronnen per zin), tegen de logs in scratchpad `ev42/` (p25_300, p26_300, p26_groot, p26_cm, p26_150), `run1222/klantM.log`, de ongecommitte diff van `schaal.py`, `betaald/rig.py`, `e2e/toetsen_schaal.py`, `e2e/toetsen_rig.py`, en de drie eerdere mails aan hem.
Akkoord: nee (drie moet-punten, allemaal kleine tekstwijzigingen of één extra proef)

Zelf nagekeken (GEZIEN 12 dec): zijn BasicMale.fbx geïmporteerd in Blender 4.2.23 (alleen lezen): Game_engine schaal 0,1; basicmaleMesh dims z 17,481; **high-polyMesh hangt aan dezelfde rig (parent Game_engine en een Armature-modifier naar Game_engine) en is zichtbaar.** E2e-runs via de GitHub-API: 49019953522 (1.2.26) groen op 4.2.23, 5.2.3 en 5.3.0; 48989476154 (1.2.25) groen; 49022302349 loopt nog. `check.py` op het concept: OK.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | "I did exactly this tonight": niet waar. Het proefscript (`ev42/pro_klant_e.py`) haalt eerst high-polyMesh weg (`[p] los object weg: high-polyMesh`) en drukt Check mesh (`controleer`). De drie stappen in de mail noemen geen van beide. high-polyMesh hangt aan dezelfde rig en is zichtbaar, dus `gesloten.figuur_delen` neemt hem mee: Figure from rig voegt dan beide meshes samen tot een voxel-kopie (rig.py r. 1052 tot 1069). Dat is een ander pad dan getest (zie ook taken R11: het samenvoegpad geeft bij de nek een andere uitslag). Uitkomst met de stappen zoals geschreven is onbekend. | Feit (script en import), uitkomst vermoeden | hoog | Stap "click high-polyMesh, X, delete (as in my first mail)" toevoegen, of de drie stappen precies zo naspelen met high-polyMesh erin |
| A2 | "if you can use 5.2 or newer, you get more of them done for you": niet getest. De 8 in 5.2 kwamen van Pro 1.2.22 (`run1222/klantM.log`, "8 joints on a watertight copy"), de 6 in 4.2 van 1.2.25. Tussen die versies veranderden schouder-, nek- en kogelregels (1.2.23, 1.2.24, 1.2.25). Of het verschil van Blender komt of van de Pro-versie weet niemand. Een koper die er Blender 5.2 voor installeert en weer 6 krijgt, is boos. Bronnen zeggen zelf "Niet opnieuw met 1.2.25 in 5.2". | Feit | hoog | Pro 1.2.25 met dezelfde stappen in 5.2.5 draaien (Blender staat in scratchpad `blender52/`), of de zin schrappen / afzwakken tot wat gezien is |
| A3 | "you can try those by hand as in my first mail" slaat ook op de schouders. De eerste mail heeft alleen voor de nek een handroute (stap 7, met cursorgetallen); op BasicMale zette Figure from rig de schouders toen zelf. Op de Mixamo-versie lukten schouders met de hand juist niet ("too close to another joint"). Voor schouders heeft hij geen stappen en geen cursorgetallen. | Feit | hoog | Alleen de nek naar de eerste mail verwijzen; voor de schouders eerlijk zeggen dat dat op zijn model niet geprobeerd is (de melding zelf noemt "give the elbow a smaller range") |
| A4 | "every update tested in 4.2.23, 5.2 and 5.3": klopt met de workflow-matrix en de groene runs van 1.2.25 en 1.2.26. Het zijn e2e-toetsen op onze testmodellen, niet op zijn model; de zin claimt ook niet meer. | Feit | hoog | |
| A5 | "about 17.5 m tall", "Convert to mm makes it 17.5 mm", "every joint is too thin": klopt met `p26_groot/log.txt` ("Unit scale 0.001: the mesh now measures 17.5 mm"; "No joints placed", ellebogen en knieën "Too thin here for a hinge", de rest "no clean spot"). "matches what you see" is eerlijk geformuleerd. Oorzaak blijft een GOK; de mail zegt "I think" en vraagt om gegevens als het iets anders is. Goed. | Feit | hoog | |
| A6 | "That is a bug on my side. I have a fix ready": de diff klopt (`met_rig` laat een mesh aan een rig de grootste maat kiezen, 174,8 mm; `met_maat` noemt de maat bij nul gewrichten), toetsen dekken het. Geen datum beloofd. De toets hangt de mesh aan een rig met schaal 1; zijn rig heeft schaal 0,1, maar `beste_keuze` kijkt naar `ob.dimensions` van de mesh (17,481, nagemeten), dus de toets dekt zijn geval. | Feit | hoog | |
| A7 | Stap 2: S 0.01716 op de rig geeft 300 mm en Convert to mm verdwijnt: klopt (`p25_300`: x0,0172 naar 0,001716, "hoogte na 0.3000 m", "Convert to mm beschikbaar: False"). | Feit | hoog | |
| A8 | "6 joints, both elbows, both knees and both hips; skipped shoulders and neck" met 1.2.25 in 4.2.23: klopt (`p25_300`, 151 s; 1.2.26 gelijk in `p26_300`). | Feit | hoog | |
| A9 | Stap 1 (Unit Scale terug op 1.0 na Convert to mm) is niet nagespeeld: alle proeven begonnen vers geïmporteerd. Convert zet ook Length op Millimeters; dat blijft staan. Waarschijnlijk onschuldig (maat_mm rekent met scale_length), maar valt nu onder "exactly this". | Vermoeden | midden | Eén proef: import, Convert to mm, Unit Scale 1.0, S 0.01716, Figure from rig |
| A10 | Beantwoordt het zijn vraag? Ja: hij vroeg of het in 4.2 getest is, krijgt "ja", een waarschijnlijke oorzaak, een uitweg en vragen als het iets anders is. | Feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | A1 en A2 beloven meer dan getest ("exactly this", "you get more in 5.2"). | Feit | hoog | Regel 5: beloof niet meer dan getest is |
| B2 | Niet beweerd: geprint, klikt, datum van de update, 4.2 als oorzaak. Goed. | Feit | hoog | Regel 5 |
| B3 | Geen naam, adres of mailadres van de koper in het bestand ("staan bij Thijs"); `check.py` OK. De bestandsnaam "everret" volgt de bestaande reeks; als dat zijn echte naam is, is dat een grensgeval, maar geen nieuw lek. | Feit | hoog | Regel 2 |
| B4 | Cijfers in de bronnen zijn GEZIEN met logpad; de oorzaak staat als GOK. Goed. | Feit | hoog | Regel 5 |
| B5 | Toon persoonlijk en vriendelijk, geeft de fout toe ("a bug on my side"), geen gedachtestreepjes in de Engelse tekst. Lengte redelijk (±280 woorden). | Feit | hoog | Regel 4, 8 |
| B6 | Gaat onder de naam van Thijs naar buiten: na deze keuring beslist de hoofdchat. | Feit | hoog | Regel 4 |

## Deel C: zou de koper hier blij mee zijn?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Fijn: direct "ja, getest", dan de oorzaak in gewone woorden, toegeven dat het onze fout is, en meteen wat hij nu kan doen. Dat is wat een koper wil. | | |
| C2 | Hij is geen Blender-kenner: "Scene properties > Units" vindt hij misschien niet. | "(in the Properties panel on the right, the Scene tab, the icon with the cone and ball)" | klein |
| C3 | Hij schreef "still too thin": misschien deed hij de schaalstap al. De vragen onderaan vangen dat op, maar de Click Joints-versie ontbreekt (onder 1.2.22 gaat het anders). | Vraag erbij: "which Click Joints Pro version (Edit > Preferences > Add-ons)" | klein |
| C4 | "Pro 1.2.25 (the current version)": 1.2.26 is gecommit. Staat 1.2.26 live in de winkels als de mail weggaat, dan klopt "current" niet meer. | Bij versturen nakijken; desnoods "1.2.25 (and 1.2.26 gave the same)", wat `p26_300` laat zien | klein |
| C5 | Na de fix voor A2: wat overblijft (6 gewrichten in 4.2, nek met de hand) is minder dan wat hij gisteren las (8 of 9). Eerlijk zeggen helpt, maar geef hem dan wel de korte route naar meer, als die er is (getest). | Zie A2 | midden |

## Moet (blokkeert akkoord)
1. **A1**: zet de stap "delete high-polyMesh (as in my first mail, step 2)" weer in de lijst, vóór het schalen (en desgewenst Check mesh), zodat "I did exactly this" klopt. Of speel de drie stappen precies zo na met high-polyMesh erin en schrijf die uitslag.
2. **A2**: de 5.2-zin alleen houden als Pro 1.2.25 met dezelfde stappen in 5.2 echt meer gewrichten geeft (proef draaien). Anders schrappen of eerlijk: "yesterday, in 5.2 with an older version, it gave 8; I have not compared it with the current version yet".
3. **A3**: "try those by hand as in my first mail" alleen voor de nek; voor de schouders niet naar de eerste mail verwijzen (daar staat geen schouderroute) en zeggen dat dat op zijn model niet geprobeerd is.

## Kan (mag later)
- A9: stap 1 (Unit Scale terug op 1.0) één keer naspelen, of buiten "exactly this" houden.
- C2: waar Scene properties > Units staat.
- C3: vraag ook naar de Click Joints Pro-versie.
- C4: bij versturen nakijken of 1.2.25 nog de huidige versie is.

---

# Nakeuring 12 dec 2026, zelfde keurder (alleen moet 1 tot 3, plus A9, C2, C3)
Wat ik keurde: bijgewerkt concept `commercie/antwoorden/2026-12-12-everret-42.md`, logs `ev42/p25_terug42/log.txt` en `ev42/p25_52/log.txt`, script `ev2/scripts/pro_klant.py`.
Akkoord: ja

| # | Punt | Oordeel | Bewijs (GEZIEN) |
|---|---|---|---|
| M1 | Stappen gelijk aan wat getest is | Opgelost | Mail heeft nu: Unit Scale terug, high-polyMesh weg, S 0.01716, Check mesh en Figure from rig. Script `pro_klant.py` haalt high-polyMesh weg (r. 14) en drukt `controleer` (r. 27); de Make watertight-regel (r. 29) draait niet in het klantpad, want Check mesh gaf `cj_gesloten=True`. "I did exactly this" klopt nu. |
| M2 | 5.2-zin getest | Opgelost | `p25_52`: Blender 5.2.5 LTS, Pro 1.2.25, zelfde stappen: "8 joints. Skipped: Neck", schouders ±25°. Mail zegt "same steps and the same version in Blender 5.2.5 ... 8 joints" en "5.2", niet "or newer". Klopt. |
| M3 | Handroute alleen voor de nek | Opgelost | Nek verwijst naar de eerste mail ("did that in 5.2, not yet in 4.2"); schouders: "I have no by-hand steps for your model yet". Eerlijk. |
| A9 | Stap 1 nagespeeld | Opgelost | `p25_terug42`: Convert (0,001), terug naar 1.0 (Length blijft Millimeters), schalen naar 0,3000 m, 6 gewrichten, gelijk aan vers geïmporteerd. |
| C2 | Waar Units staat | Opgelost | "Properties panel on the right, Scene tab (the cone and ball icon), under Units". |
| C3 | Vraag naar Pro-versie | Opgelost | "the Click Joints Pro version (Edit > Preferences > Add-ons)". |

## Moet
Geen.

## Kan
- C4 blijft: bij versturen nakijken of 1.2.25 nog "the current version" is (1.2.26 gaf in 4.2 hetzelfde, `p26_300`, dus desnoods "1.2.25 and 1.2.26").
- De bronregel "fix ready" noemt nog `schaal.py` met_rig; volgens de bouwer staat de fix nu in `betaald/schaal_rig.py` (commit 914d4e25). Alleen een interne notitie; de mail zelf zegt alleen "a fix ready for the next update", dat blijft waar. Niet zelf nagekeken.
- In 4.2 buigen de ellebogen 0 tot 123 en 127°, in 5.2 0 tot 135°. De mail noemt geen graden, dus geen probleem; alleen weten als hij ernaar vraagt.

---

## Nakeuring 2 (opening) 12 dec 2026, zelfde keurder
Wat ik keurde: alleen de eerste alinea na "Hi," in `2026-12-12-everret-42.md`, tegen zijn tweede mail van 22:15 ("Looks like it works when you scale a model down to the size of the 'Sample Character'") en de bronregels in het bestand.
Akkoord: ja

- Klopt met de bronnen: oorzaak is schaal (17,48 m wordt 17,5 mm door Convert to mm, `p26_groot/log.txt`), "dezelfde code draait in elke Blender" staat in het bestand. Zijn eigen waarneming (kleiner maken werkt) bevestigt "you are right: it is about size".
- Eerlijk en vriendelijk: bedankt, geeft hem gelijk, houdt "I think I found why" als voorbehoud, geen nieuwe belofte. De zin "Every update ... tested in 4.2.23, 5.2 and 5.3" blijft waar (workflow-matrix).
- Engels is goed, geen gedachtestreepjes. Rest van de mail past: de stappen leggen uit waarom schalen werkt, de fix wordt zonder datum genoemd.

Moet: geen.
Kan:
1. "not about Blender 4.2" is stelliger dan bewezen: zonder schalen is het alleen in 4.2.23 nagespeeld (oorzaak staat in de bronnen als GOK). Veilig: "it is about size, and I think not about Blender 4.2 itself", of laten staan omdat de code gelijk is.
2. De kop in het bestand (regel 4) noemt alleen zijn mail van 21:53; zet erbij dat dit ook zijn mail van 22:15 beantwoordt, zodat de hoofdchat in de goede draad op de laatste mail antwoordt. De afsluitende vraag "If this is not it" mag korter nu hij zelf al schalen werkend vond, maar hoeft niet.
