# Nakeuring Click Joints Pro 1.2.33, 28 dec 2026, aparte keurder
Gekeurd: 9d03dc3f..81ca769e, zip z35, naast z32 (live). Blender 5.3.0, tenzij anders vermeld.
**Akkoord: nee, cijfer 7.** M1 en M2 zijn opgelost. Er staat nog één fout open die CI rood maakt (N1, kleine reparatie in de toets) en één zwakke plek in de nieuwe schoudercode (N2).

## Zelf gemeten
| # | Wat | Uitslag |
|---|---|---|
| 1 | M1, grens alleen links op de knie (0 tot 120) | Beide knieen buigkant (0,-1,0), bereik 120, zoals oud. Nieuw 8 gewrichten, oud 6 (heupen erbij) |
| 1 | Grens -120 tot 0 op de linkerknie | Beide (0,1,0), gelijk aan oud (volgt de grens van de koper) |
| 1 | Grens alleen op de linkerelleboog (0 tot 130) | Beide (0,-1,0), bereik 130, gelijk aan oud. Dat is naar achteren, zo wijst de X-as in deze testrig; geen achteruitgang |
| 1 | Geen grens | Ellebogen naar voren (0,1,0), knieen naar achteren (0,-1,0) |
| 2 | M2, nek+len0.2, 0.33, 0.5 | 9 van 9, beide schouders plus of min 25, alle delen gesloten. Oud 8 van 9, 9 en 9. Linkerheup bij 0.33 en 0.5: 8 graden, oud 9 |
| 3 | T-pose, goed gerichte lange botten, bovenarm 31, 38 en 38,5 mm | Zelfde kogel, plek, bereik en delen als oud |
| 3 | T-pose, bovenarm 22 tot 29, 34 en 37,5 mm, ook taps 34 en 38 mm | Schouders vallen weg, in oud ook |
| 4 | Ronde LANG, met gerepareerde naamkeuze in mijn kopie, z35 | 9 gewrichten, beide schouders, 0 FOUT |
Maten van de eigen rigs: arm r 6 (taps 9 naar 5), schouderkop 4 of 12 mm in de romp.

Uit logs van de bouwer, niet zelf gedraaid: AvatarSample_D geeft met z35 9 gewrichten bij BLENDER, TEMPERANCE en VRM Add-on; oud via de VRM Add-on 7 (beide schouders weg) in 1477 s, nieuw 293 s. toetsen_rig_omhoog 0 FOUT in 4.2.23, 5.2.3 en 5.3.0; die logs van 11:30 draaiden z34, dus zonder de laatste schouderwijziging.

## Moet
### N1 (hoog voor uitbrengen, feit): ronde LANG crasht altijd, met elke zip
toetsen_reis_vroid.py, armen_lang(): StopIteration. AvatarSample_D heeft ook `J_Sec_L_UpperArm` en `J_Sec_R_UpperArm`, zonder kinderen; `next(...)` vindt daar geen `_LowerArm`.
Herhalen: `blender -b --factory-startup --python e2e/toetsen_reis_vroid.py -- <zip> AvatarSample_D.vrm`. Zelf gezien met z32 en z35 (alleen ronde LANG); de logs lang-32 en lang-35 van de bouwer tonen dezelfde fout.
Gevolg: "KLAAR 0 FOUT" komt nooit, en de CI-stap eist die regel. De toets is dus rood om de verkeerde reden en bewijst nu niets.
Reparatie: alleen botten met een `_LowerArm`-kind nemen. Daarna in CI-vorm draaien: groen op z35, rood op z34.

## Zou moeten
### N2 (midden): extra schouderplekken kunnen in het midden van de romp liggen en verstoren de ronde met kleinere kogels
- Feit: vindt de zoektocht over het halve bot niets, dan geeft kogel_schuif 0 mm; midden_doorsnede zet die plek in het midden van de romp (rig 0:37.5:6:12:1: x 8, z 120, terwijl de arm op z 145 ligt).
- Feit: de kern plaatst daar soms echt een kogel ("ball, 20 graden"). In alle gevallen die ik zag draaide verloren_stuk dat terug. Geen kogel in de romp in een einduitslag gezien.
- Feit: kleinere_maten begint bij de Auto-maat van de laatste plek, en dat is nu de rompplek. Reeks bij 37,8 mm bovenarm en romp 32 mm diep: oud 6,5 tot 4,0 mm, nieuw 7,5 tot 5,0 mm. De kleinste maten worden dus niet meer geprobeerd.
- Feit: bij 24 mm bovenarm krijgt de rechterschouder een andere, minder bruikbare reden ("arm touches the body or is short" in plaats van "give the elbow a smaller range").
- Vermoeden: een figuur die in 1.2.32 op een kleinere kogel lukte (#953, AvatarSample_F) kan zo een schouder verliezen. NIET aangetoond: in mijn rigs waren 4,0 en 4,5 mm ook in oud te klein voor de arm.
Herhalen: `/tmp/keur34/s.sh 5.3.0 35 x /tmp/keur34/gd.py 0:37.8:6:12:1` (en 32), kijk naar "smaller ball".
Voorstel: extra plekken van 0 mm overslaan als de gewone zoektocht wel iets vond, en de startmaat en "too close" van de laatste gewone plek nemen. Draai daarna AvatarSample_F.

## Kan
- K1: de extra plekken staan voor de precies-plekken. precies_vanaf klopt wel (telt na de toevoeging). Een rig die eerst op precies lukte kan nu een eerdere plek krijgen; gelezen, niet gemeten.
- K2: e2e/_kort.py staat los in de werkmap; niet meecommitten.

## Zijn de toetsen streng genoeg?
- grens_een_kant: goed. Rood op z33 (log van de bouwer: rechterknie (1,0,0); past bij mijn eigen M1), groen erna. Kijkt niet naar het bereik (was 52 in plaats van 120). In 4.2 slaagt hij ook als er geen knie staat.
- STANDAARD: eist nek, niets overgeslagen en minstens 9. Oud gaf 4, dus rood zonder reparatie (afgeleid, ronde niet zelf gedraaid). Kijkt niet naar buigrichting.
- LANG: nu onbruikbaar (N1). Na reparatie toetst hij alleen of beide schouders er zijn, niet bereik of plek.

## Niet gecontroleerd
- Armen omlaag: wel geprobeerd (45, 70, 75, 80, 85 en 90 graden), maar geen vergelijking oud naast nieuw afgekregen. Alleen 45 graden, taps, liep in nieuw af, zonder de ronde met kleinere kogels: beide schouders weg.
- LANG met gerepareerde naamkeuze op z32 of z34 (rood zonder reparatie).
- 4.2.23 en 5.2.3 met z35, AvatarSample_F, Rigify, Mixamo, Meshy, beeld en een echte print.
- Tijd: ongeveer 27 minuten in plaats van 25.
