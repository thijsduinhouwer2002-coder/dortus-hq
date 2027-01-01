# Keuring blender-gewrichten Pro 1.2.39 (testversie), 01-01-2027 23:43 NL, automatische keurder
Wat ik keurde: commits 9b19bdf..89a8ed9 (89a8ed9c7), alleen `click_joints/betaald/afstand.py`
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De controle "te klein" (`_te_klein`) staat nu na de afstandscontrole in `te_dicht_kogel`. Geeft kern of scharnier een afstand, dan wordt die teruggegeven en de kleinheidscheck overgeslagen. | Feit (diff) | Hoog | n.v.t. |
| 2 | Het doel is dat Bitmoji niet meer beide schouders verliest omdat de ronde met krappe ellebogen ("too close") wegvalt. Of dat lukt, kan ik niet uit de tekst halen. | Vermoeden | Midden | Een e2e-run op het Bitmoji-figuur met beide schouders als gewricht, en de uitslag van `cj_weigering` per gewricht. |
| 3 | Zonder afstandsprobleem valt het terug op "te klein" (weigering + return 1), dus die weigering blijft bestaan. | Feit (diff) | Hoog | n.v.t. |
| 4 | `_oud_te_dicht` en `nodig_mm` draaien nu ook op heel kleine bronnen, waar ze eerder werden overgeslagen. Op zulke bronnen kunnen ze een fout geven of traag zijn. | Vermoeden | Laag | Een run met een bron onder de kleinheidsgrens, zonder fout en binnen de tijd. |
| 5 | Het ontwerp noemt alleen akkoord tot Pro 1.2.8. Voor 1.2.39 staat hier geen akkoord van Daan. | Feit | Hoog | Een akkoord in `ontwerp.md` of in een keuring voor uitbrengen. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is geen toets meegestuurd voor de nieuwe volgorde, bijvoorbeeld een geval waarin "te klein" en "too close" samen voorkomen. | Feit (alleen dit bestand in de wijziging) | Hoog | Gedrag toetsbaar houden |
| 2 | Er is geen toets aangepast om te slagen. | Feit | Hoog | Tests niet aanpassen |
| 3 | Versie, changelog en `architectuur.md` staan niet in deze wijziging. Het commitbericht noemt 1.2.39, dus het manifest kan in een andere commit zitten. | Vermoeden | Midden | architectuur.md bijgewerkt |
| 4 | De opmerking in de code noemt "GEZIEN, 1 jan". Dat bewijs zie ik hier niet. | Vermoeden | Laag | Cijfers met GEZIEN/DERDEN/GOK |
| 5 | Het bestand is kort en er staan geen persoonsgegevens in. | Feit | Hoog | Bestandsgrootte, persoonsgegevens |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Het is een logicawijziging zonder beeld. De gebruiker merkt alleen dat Bitmoji-schouders niet meer onterecht wegvallen, als dat klopt. | Een schermafbeelding of e2e-uitslag van Bitmoji met beide schouders erbij. | Klein |
| 2 | Bij een afstandsprobleem op een klein figuur krijgt de gebruiker nu "too close" in plaats van "te klein". Of die melding dan de juiste aanwijzing geeft, is niet te zien. | De meldingstekst naast elkaar leggen voor beide gevallen. | Klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom |
|---|---|---|
| Top, op het niveau van de beste in de winkel? | Niet te geven | Er is niets te zien of te spelen, alleen één codewijziging. Geen klantbeeld, dus geen blinde test nodig. |
| Zou ik het kopen of bekijken? | Niet te geven | Zie boven. |
| Zou Thijs er trots op zijn? | Niet te geven | Zie boven. |

Dit is een testversie, dus er is geen klantbeeld om te beoordelen. Voor uitbrengen is wel een nieuwe keuring met beeld nodig.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Een toets voor de volgorde "afstand eerst, dan te klein" toevoegen, met Bitmoji of een gelijkwaardig figuur.
- De e2e-run op Bitmoji aan deze keuring koppelen, zodat "beide schouders blijven" is bewezen en niet alleen vermoed.
- Nagaan dat `_oud_te_dicht` en `nodig_mm` niet falen op heel kleine bronnen.
- Versie, changelog en `architectuur.md` controleren als ze nog niet bij 1.2.39 horen.
- Voor uitbrengen: een keuring met akkoord van Daan voor Pro 1.2.39.

---
Automatische keurder, model `claude-sonnet-5-5`, 19554 tokens in, 2778 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
