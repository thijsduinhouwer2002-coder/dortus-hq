# Pro: geen gewricht meer dwars door twee benen (concept, 25 dec 2026)
**Niet uitbrengen zonder ja van Thijs.** Patch op `click_joints/` van main, gelijk aan Pro 1.2.30.

## Wat een klant merkt (GEZIEN, VRoid-figuren van 200 mm)
Zitten de broekspijpen aan elkaar vast, dan maakt Pro 1.2.30 een knie die door beide benen gaat, en noemt dat "Good fit". De onderbenen zijn dan een blok, zie `zo-ging-het-mis.jpg` (knop Knee op AvatarSample_A). Het gebeurt met Place joint, Place hinge, de knoppen Knee, Ankle en Hip, en Figure from rig. Op een gewone broek (HairSample_Male) maakte Figure from rig een heup met beide onderbenen eraan, of losse stukken been.

## Wat de patch doet
`betaald/benen_vast.py` kijkt bij elke snede naar de botten. Loopt de snede om beide benen, of zit het andere been nog vast aan het stuk dat eraf gaat, dan snijdt Pro niet. De melding zegt hoe je de benen opent. Zitten alleen de voeten vast, dan gaat de melding over een voetstuk of schoenen. De knop Hip zegt dat je lager op de dij moet beginnen. Figure from rig slaat de heupen over als de onderbenen vastzitten; eerst maakte hij daar losse stukken broek van.
Wel toegestaan: een snede door de taille, en bewust door allebei (een jurk) met de 3D-cursor midden tussen de benen en Place joint of Place hinge.

## Gemeten met de laatste versie (GEZIEN)
Aantal gewrichten van Figure from rig, oud en nieuw. "fout": er ontstaat een los blok met beide onderbenen. Graden: zoveel staat elk dijbeen naar buiten.
| Figuur | Graden | Oud 5.3.0 | Nieuw 5.3.0 | Oud 4.2.23 | Nieuw 4.2.23 |
|---|---|---|---|---|---|
| Wijde broek (AvatarSample_A) | 0 | 3, fout | 2 | 4, fout | 2 |
| | 10 | 2, fout | 2 | | |
| | 15 | 4 | 4 (*) | | |
| Gewone broek (HairSample_Male) | 0 | 3, fout | 2 | 2, fout | 3 |
| | 10 | 5 of 6 | 5 | 6 | 5 (*) |
| | 15 | 4 | 4 (*) | | |
| Lange jas (AvatarSample_B) | 0 | 1 | 1 | | |
| | 10 | 3 | 3 | | |

(*) gemeten met een eerdere versie van de patch, niet herhaald met de laatste. Leeg: niet gemeten.

- Losse knoppen op de wijde broek in 5.3.0: bij 0 graden gingen 6 van 6 sneden door beide benen, nu 0. Bij 15 graden plaatst de nieuwe versie alle 6, net als de oude.
- De nek komt op HairSample_Male de ene keer wel en de andere keer niet, in de oude en in de nieuwe versie. Make watertight geeft niet elke keer dezelfde mesh. Een verschil van een gewricht zegt daar dus niets.
- Bestaande toetsen in 5.3.0: rig, een_lid, figuur, vrije_stop en test_betaald, 0 fout. In 4.2.23 rig, een_lid en figuur, 0 fout met de voorlaatste versie. Echte muis: goed in beide.
- Keuring: eerst nee (7), nakeuring ja (8). Daarna zijn het gat in looppas, de melding bij de voeten en de heupen bij vaste schoenen nog aangepast. Dat is met de proeven van de keurder nagelopen, niet opnieuw gekeurd.

## Grenzen
- Er komen geen gewrichten bij. De klant krijgt uitleg in plaats van een fout gewricht.
- Alleen met een rig waarin twee benen herkend worden. Zonder skelet blijft het zoals het was.
- Place hinge op heuphoogte (boven het kruis) neemt nog steeds beide benen mee, zoals in 1.2.30.
- Bij een wijde broek was 10 graden niet genoeg en 15 wel. Bij een lange jas kan het zijn dat het niet helpt.
- Niets is geprint.

## Toetsen
`toets_benen_vast.py` maakt zelf figuren, geen downloads. Pro 1.2.30: 11 fout. Met de patch: 0 fout in 5.3.0 en 4.2.23.
```
cp -r .. /tmp/pro && patch -d /tmp/pro -p1 < benen-vast.patch && PRO_VERSIE=1.2.31 bash /tmp/pro/e2e/maak_zip.sh betaald
blender -b --factory-startup --python toets_benen_vast.py -- /tmp/click_joints_betaald.zip
```
`meet_vroid.py` maakt de tabel. Figuren: `AvatarSample_A.vrm`, `AvatarSample_B.vrm` (map `vroid/stable`) en `HairSample_Male.vrm` (`vroid/beta`) uit github.com/madjin/vrm-samples, hernoemd naar `.glb`.
