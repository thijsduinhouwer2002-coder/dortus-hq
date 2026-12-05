# Keuring Click Joints Pro op VRoid, dijen los en kleinere schouderkogel (#953), 05-12-2026 21:05 NL, Daan
Wat ik keurde: commits 31f5cd4 en 8facd57 op main, de vier exploded.jpg in `producten/blender-gewrichten/proeven/953-kit/` en `.../stap2/`, de uitslag.json ernaast, de diff in `click_joints/betaald/rig.py`, en de automatische keuring `2026-12-05-auto-blender-gewrichten-8facd57.md`.
Akkoord: ja (uitbrengen pas na groene e2e in 4.2.23, 5.2.3 en 5.3.0)

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | D (stap 1): 10 delen in het beeld, hoofd, romp, 4 armdelen, 4 beendelen, elk lid los, niets weg. Json 9 van 9. | Feit (Read op het beeld) | hoog | |
| 2 | Shino (stap2): beide dijen een eigen deel, elk met eigen scharnier aan de heup. Hoofd vast aan de romp (nek weg), linkerarm van de avatar vast aan de romp tot de elleboog (linkerschouder weg). 8 delen in json klopt met het beeld. De fout van #932 (twee dijen in één deel) is weg. | Feit | hoog | |
| 3 | F (stap2): beide schouders een kogel op de romp, bovenarmen met pofmouw los, ellebogen scharnier, hoofd vast aan de romp. 9 delen. Volgens de leverregel (#942) valt F nu in de groep "leveren" (alleen de nek weg). | Feit | hoog | |
| 4 | E (stap2): rechterschouder weg (bovenarm vast aan de romp), klopt met json. Linkerarm van de avatar: in het beeld is bovenarm en onderarm één bruine vorm zonder zichtbare naad; json zegt wel "Left elbow Hinge" en 9 delen, en 9 telt alleen met die elleboog. Waarschijnlijk alleen het beeld (zelfde kleur, niet uit elkaar geschoven). Bestond al in stap 1. | Vermoeden | midden | Namen van de 9 STL's in parts/ van E, of exploded.jpg met meer afstand bij de elleboog. |
| 5 | Pofmouw met kogel van 9 mm (vraag 2): het breekpunt van een kogel is de steel op de romp, niet de mouw. De mouw om de kom is ruim breder dan de kogel, dus de wand is dik genoeg. De steel is in het beeld ongeveer de helft van de kogel, net als bij D waar de kogels al gekeurd zijn. Geen extra breukgevaar dat ik zie. | Feit (beeld) en vermoeden (sterkte) | midden | Een geprinte proef, of de stelmaat in de log. |
| 6 | Code (vraag 3): de lus doet alleen iets bij SHOULDER, geen scharnier, en alleen na "too close". Stapt een kleinere maat stuk op iets anders, dan stopt hij en geeft de eerste reden. Maten worden in `finally` teruggezet, Auto ook. Wachters (kogel_vast, kogel_te_klein, verlies, beweegproef) staan binnen de lus. In orde. | Feit (diff) | hoog | |
| 7 | De e2e op GitHub is nog niet gedraaid voor 31f5cd4 en 8facd57 (laatste runs zijn alleen Actions-log, GEZIEN 21:00). | Feit | hoog | Groene run in alle drie versies. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen toets aangepast; stap 1 kreeg een toets, stap 2 niet. | Feit | hoog | tests (kan) |
| 2 | `rig.py` 1389 regels en groeit; inspringing 2, 6 en 8 spaties door elkaar in het nieuwe blok. | Feit | hoog | bestanden ±400 regels (bestond al) |
| 3 | KAART en architectuur bijgewerkt, cijfers met GEZIEN, geen persoonsgegevens. | Feit | hoog | |

## Deel C: zou een koper het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Shino en F leveren nu, waar ze eerst niet of slecht leverden: meer avatars van klanten kunnen een kit krijgen. Dat helpt de zet direct. | | |
| 2 | Hoofd vast aan de romp bij F en Shino: een koper van een avatar-figuur wil vaak juist het hoofd draaien. | README.txt zegt het in gewone woorden (nu al zo volgens #932); later de nek als volgende stap. | midden |
| 3 | Rafelige rokranden en haar (F, E, D) komen uit de bron-mesh, niet uit deze wijziging. | Later bij een hoofdbeeld rekening mee houden. | |

## Deel C: is het goed genoeg?
Geen hoofdbeeld, dus geen blinde test nodig. Naast de lat (NB Figure Joints en JointLab, `organisatie/lat/click-joints-pro.md`): geen van beide leest een rig of maakt van een avatar in één klik een kit met eindstops; dit stuk maakt dat voordeel betrouwbaarder.
| Vraag | Cijfer | Waarom |
|---|---|---|
| Op het niveau van de beste in de winkel? | 8 | Elk lid los in alle vier kits, gewrichten netjes op de plek; minpunt is de nek die op F en Shino ontbreekt. |
| Zou ik het kopen op basis hiervan? | 8 | Ja, voor een VRoid-avatar is 8 of 7 van 9 met losse leden bruikbaar. |
| Zou Thijs er trots op zijn? | 8 | Twee avatars gaan van "niet leveren" naar "leveren". |

## Moet / Kan
**Moet (voor uitbrengen, niet voor dit akkoord):** e2e van Pro groen in 4.2.23, 5.2.3 en 5.3.0 op 8facd57 of later.
**Kan:** toets voor de route "too close, dan kleinere kogel"; E-elleboog links in exploded.jpg zichtbaar uit elkaar; inspringing gelijktrekken en de lus uit de operator halen.
