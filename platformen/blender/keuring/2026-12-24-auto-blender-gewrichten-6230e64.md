# Keuring Click Joints: nooit "Good fit" bij een weggevallen stuk, 24-12-2026, automatische keurder
Wat ik keurde: commit 6230e64dc (be95c2d..6230e64): `gewricht.py`, `los_stuk.py`, `e2e/toetsen_fouten.py`
Akkoord: nee

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | `snij_heel` snijdt opnieuw (Exact, daarna Exact met Self Intersection) als `kwijt()` meer dan 15 mm² vindt. Blijft er te veel weg, dan komt er een waarschuwing en een CANCELLED, dus geen Good fit meer bij een half figuur. | Feit (uit de code) | hoog | De groene e2e-run met de nieuwe stappen "stuk weg bij de eerste snede" en "stuk steeds weg". |
| 2 | De nieuwe toets vervangt `g.snij` door een versie die deel B platdrukt. `snij_heel` roept `snij` via de modulenaam aan, dus de vervanging werkt. De toets eist ook `keer[0] > 1`, dus echt opnieuw snijden. | Feit | midden | De run in 4.2, 4.4 en 5.x. |
| 3 | Een goed gewricht kan ten onrechte geweigerd worden. De uitzondering voor de spleet en de kom hangt aan objectnamen (`cj_boven`, `cj_naad_a`, `cj_snij_b` enzovoort) en de drempel is een vaste 15 mm². Een andere naam of de nieuwe halsspleet (0.1.14, standaard aan) kan dan meetellen als "weg". | Vermoeden | laag | Groene e2e op alle bestaande figuren met halsspleet aan en uit, gratis en Pro. |
| 4 | De eis "één gewricht onder 5 s op 200K driehoeken" (ontwerp, punt 4) is niet bijgemeten. `kwijt()` bouwt BVH's van beide delen en de snijvormen, en dat kan één tot drie keer per gewricht. | Vermoeden | laag | De tijdregel in het e2e-log voor het grote figuur. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | `architectuur.md` is niet bijgewerkt. Het nieuwe gedrag (hersnijden, `kwijt()`, de nieuwe melding, `KWIJT_MM2` en `KWIJT_MM`) staat er niet in. | Feit | hoog | architectuur.md bijgewerkt |
| 2 | Tests zijn niet verzwakt, er komt een nieuwe toets bij. Op Blender 4.2 mag de uitkomst `[]` of `[50.0]` zijn, met de reden in een commentaar. | Feit | midden | Tests niet aangepast om te slagen |
| 3 | De hunk-kop (regel 512) laat zien dat `gewricht.py` al meer dan 500 regels had, en de wijziging voegt er ±35 toe. `snij_heel` had in `los_stuk.py` kunnen staan. | Feit | hoog | Bestanden onder ±400 regels |
| 4 | Er staan nieuwe cijfers zonder label in de docstrings: "8 tot 16 keer trager" en "vis: 81 procent". Het ontwerp noemt 26 tot 27 keer trager. | Feit | midden | Cijfers met GEZIEN/DERDEN/GOK |
| 5 | Persoonsgegevens, sleutels en wachtwoorden: geen gezien. | Feit | hoog | Geen persoonsgegevens |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De melding zegt wat er gebeurt en wat je kunt doen ("try a spot a little further along the limb, or click Make watertight"). Dat is helder. | Niets nodig. | klein |
| 2 | Het hersnijden met Self Intersection kan op grote figuren ±90 s duren (ontwerp: 87 s), zonder dat de gebruiker iets ziet. | De teller die er al is ook tijdens de extra pogingen laten lopen, of er een melding bij zetten. | midden |
| 3 | Een figuur kan bij sommige plekken nu "niets gesneden" geven waar eerst een half resultaat kwam. Dat is eerlijker, maar kan vaker voorkomen. | Overweeg de plek te laten oplichten waar het stuk wegviel. | groot |

## Deel C: is het goed genoeg?
Dit is een logicafix zonder beeld, dus de blinde test en een concurrentievergelijking zijn niet van toepassing. Ik geef geen cijfers: uit tekst valt niet te beoordelen hoe de nieuwe weigering voelt of hoe vaak ze optreedt (vermoeden). Bevestigen kan een speelronde door Iris op een paar echte figuren.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
1. Werk `architectuur.md` bij met het hersnijden, `kwijt()`, de nieuwe melding en de twee drempels.

**Kan**
1. Verplaats `snij_heel` naar `los_stuk.py` of een nieuwe module, want `gewricht.py` is ruim boven de 400 regels.
2. Laat het e2e-log de snijtijd van het grote figuur tonen en controleer dat die onder de 5 s blijft (deel A, 4).
3. Controleer in de e2e dat een goed gewricht met halsspleet nooit door `kwijt()` wordt geweigerd (deel A, 3), en zet in het log hoeveel mm² "weg" is gemeten.
4. Zet GEZIEN of GOK bij de snelheidscijfers in de docstrings en maak ze gelijk aan het ontwerp.
5. Voeg een regel toe aan `CHANGELOG.md` (kant van de gebruiker, max 5 regels).
6. Een niet-beste poging aan het eind van `snij_heel` kan als los object of mesh achterblijven. Controleer dat `ruim_op(hulp)` dat opruimt (vermoeden, laag).

---
Automatische keurder, model `claude-sonnet-5-5`, 22993 tokens in, 6860 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
