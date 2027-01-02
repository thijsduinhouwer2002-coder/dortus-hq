# Keuring blender-gewrichten Pro 1.2.41 (heup en korte benen), 02-01-2027, automatische keurder
Wat ik keurde: commits c1e847e..2640d70 (2640d7093 en caf0f6c93), bestanden `betaald/heup_schuin.py` en `betaald/rig.py`
Akkoord: ja

Dit ja geldt alleen voor de tekstwijziging als testversie. Er staat geen testuitslag bij en de opdracht in `ontwerp.md` dekt alleen Pro 1.2.8. Uitbrengen van 1.2.41 kan dus nog niet zonder run en een ja van Daan.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Heupplekken worden niet meer overgeslagen. De vaste grens `BEIDE_GENOEG` en de sprong naar het kruis zijn weg, en `beide` telt nu per ronde. | Feit | Hoog | Het diff zelf. |
| 2 | De schuine heup wordt alleen geprobeerd als `kort_been` waar is (dijbot onder 0,19 van de figuurhoogte). | Feit | Hoog | Het diff zelf. |
| 3 | Het commiebericht zegt "korte, dikke benen", maar de code toetst alleen de lengte van het dijbot. Dikte wordt niet gecontroleerd. | Feit | Hoog | Een figuur met kort maar dun been: komt die ten onrechte in de schuine heup? |
| 4 | Op een figuur met vastzittende dijen kan de heuplus weer alle plekken doorlopen. De oude opmerking noemt 45 plekken van elk een halve minuut (Wendigo en Kringle). Het schuine vlak komt pas na die lus. | Vermoeden | Midden | Een e2e-run op Wendigo en Kringle met de tijd erbij. Blijft die onder de vorige tijd, dan is het weerlegd. |
| 5 | De grens 0,19 ligt dicht bij de gemeten waarden (Wendigo 0,17, Rocketbox 0,22) en is op een handvol figuren afgestemd. Hoorns of haar tellen mee in `dimensions.z` en kunnen een figuur ten onrechte "kort" maken. | Vermoeden | Midden | Een run op meer figuren, met de verhouding per figuur in het log. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Het gedrag van de heupkeuze verandert, maar er is geen test gewijzigd of toegevoegd en geen run genoemd. De opmerkingen zeggen "GEZIEN" (Rocketbox), maar bewijs staat niet in deze wijziging. | Feit | Hoog | Cijfers en beweringen met GEZIEN/DERDEN/GOK. |
| 2 | `rig.py` is ruim 2200 regels en de grens is ±400. De wijziging maakt het bestand iets korter, maar lost het niet op. | Feit | Hoog | Bestanden onder ±400 regels (bestaand probleem). |
| 3 | `architectuur.md` is niet aangepast. Als daar de grens "vier plekken achter elkaar met both legs" staat, klopt die niet meer. | Vermoeden | Laag | architectuur.md bijgewerkt. Een grep op `BEIDE_GENOEG` en "both legs" in de doc bevestigt het. |
| 4 | `BEIDE_GENOEG` is uit `rig.py` verwijderd. Zit hij nog in een test of andere module, dan volgt een AttributeError of ImportError. | Vermoeden | Laag | Een grep over de hele repo weerlegt het. |
| 5 | Geen persoonsgegevens of sleutels gezien in het diff. | Feit | Hoog | Geen persoonsgegevens. |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Uit alleen tekst is niets van het spelen of zien te beoordelen. Een gebruiker merkt vooral de wachttijd van het figuur (zie A4). | Laat het log de totale tijd en het aantal geprobeerde plekken tonen, en zeg in het paneel dat het lang kan duren. | Klein |

## Deel C: is het goed genoeg?
Dit is geen beeld of winkeltekst, dus er is geen blinde test. Ik kan geen cijfers geven: dat kan alleen met de echte Blender en een concurrent ernaast. Daan keurt dit bij uitbrengen.

| Vraag | Cijfer | Waarom |
|---|---|---|
| Top, op het niveau van de beste? | niet te geven | Alleen code gezien. |
| Zou ik het kopen op basis hiervan? | niet te geven | Idem. |
| Zou Thijs er trots op zijn? | niet te geven | Idem. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Draai de e2e op Wendigo, Kringle, Rocketbox en de Ready Player Me-avatar, en zet de tijd per heup in het log (A4, A5, B1).
- Pas de regel in het commiebericht aan of voeg een dikte-toets toe (A3).
- Doe een grep op `BEIDE_GENOEG` in de hele repo en op de uitleg in `architectuur.md` (B3, B4).
- Het splitsen van `rig.py` blijft openstaan (B2).
- Voor uitbrengen is een ja van Daan nodig, want het huidige ja geldt voor 1.2.8.

---
Automatische keurder, model `claude-sonnet-5-5`, 22675 tokens in, 5150 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
