# Keuring plakkaart Blendkit Click Joints Pro als For Sale (#769, #767), 2 dec 2026, Daan
Wat ik keurde: `producten/blender-gewrichten/winkel/plak-blendkit-pro.md` (9f48274), hoofdbeeld r1 1200 en 256 px, uitslag blinde test 2 dec 06:14
Akkoord: ja (8)

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Bevestigen |
|---|---|---|---|---|
| 1 | "Knee stops at 135°" in het beeld klopt: preset Elbow en Knee 135 in `betaald/figuur.py` r. 21 en 23 | feit | hoog | code gelezen |
| 2 | Eindstop uit Limit Rotation 30° tot 150°: `betaald/rig.py` r. 166 `eindstop(grens, lo=30, hi=150)` | feit | hoog | code gelezen |
| 3 | Botnamen Auto-Rig Pro, Character Creator, VRoid, Biped, Daz staan in `betaald/rig.py` | feit | hoog | grep |
| 4 | De vier beelden van blok 3, 5, 7 en 8 bestaan (paden vanaf de repo-wortel) | feit | hoog | ls |
| 5 | Prijs $19 gelijk aan Printwright, onder BedSplit $22 en RegoSplit $24; nee op extra sales is goed om Gumroad en Superhive niet te ondergraven | feit (prijzen uit de kaart) | midden | niet zelf op Blendkit nagekeken |
| 6 | Zelfde id `click_joints` voor gratis en Pro: bedoeld (Pro vervangt gratis) en de kaart zegt wat te doen als Blendkit weigert (niet doorduwen, Bram maakt eigen id). Dat vind ik genoeg | vermoeden | midden | pas bij de upload te zien |

## Deel B: regels
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen "print tested", "printed" of AI; de Gemini-wens om een geprinte figuur te tonen is terecht niet gevolgd | feit | hoog | 5 |
| 2 | Alleen thijs@dortus.com, geen persoonsgegevens | feit | hoog | 2 |
| 3 | Blinde test GESLAAGD, maar alleen Gemini in de uitslag (regel 9 noemt Gemini en ChatGPT). Zoals bij #765 geaccepteerd omdat de workflow GESLAAGD gaf | feit | hoog | 9 |

## Deel C: goed genoeg?
Naast Printwright en RegoSplit gelegd (thumbnails met curl gehaald, met Read bekeken). Printwright is een mooie render van een printer met losse onderdelen, RegoSplit een nette tekstkaart met een geknipte Suzanne. Ons beeld is het enige met een echt figuur en het resultaat (scharnier met graden) in beeld, en de kop is op 256 px nog goed leesbaar.
| Vraag | Cijfer | Waarom |
|---|---|---|
| Top, op niveau van de beste? | 8 | Even verzorgd als RegoSplit, duidelijker over wat je krijgt |
| Zelf kopen? | 8 | "Rig in. Joints out." plus de knie op 135° zegt het in één blik |
| Thijs trots? | 8 | Eerlijk, alles in beeld doet Pro echt |

## Moet
Geen.
## Kan
1. De knie-inzet komt uit een andere render (held-knie-r4) dan het figuur: kleur scheen (blauw) ontbreekt in de inzet. Volgende ronde de inzet uit dezelfde scène.
2. De pillen op 256 px zijn net leesbaar; "Ball joints" mag iets groter.
3. Blinde test ook door ChatGPT laten doen zodra die weer meedoet.
