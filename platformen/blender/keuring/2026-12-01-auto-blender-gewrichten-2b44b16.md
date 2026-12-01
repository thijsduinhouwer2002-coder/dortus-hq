# Keuring blender-gewrichten, 01-12-2026, automatische keurder
Wat ik keurde: commit 2b44b167b (a3dc220..2b44b16), alleen `producten/blender-gewrichten/CHANGELOG.md`, regel 11 onder 0.1.4 (not released yet)
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Alleen één regel onder "Added" in 0.1.4 is herschreven. De betekenis blijft gelijk: Shift + rechtsklik op de huid, Place joint, het gewricht gaat naar het midden van het lid en lijnt uit, ook schuin. | Feit (diff) | Hoog | n.v.t. |
| 2 | De nieuwe zin is korter en loopt in volgorde van wat de gebruiker doet. Hij mag het kan-punt 3 van Daan (#713) afdekken. | Vermoeden | Midden | Het bericht of de keuring #713 lezen, die zit niet in mijn tekst. |
| 3 | De regel over de beoordelingslink klopt met architectuur.md, issue 660: gratis, na het eerste Good fit, zonder export. | Feit (tekstvergelijking) | Hoog | n.v.t. |
| 4 | De limiet van 5 regels en 1024 tekens per versie wordt gehaald. 0.1.4 heeft 3 punten. | Feit | Hoog | n.v.t. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er zijn geen tests of code aangepast, alleen tekst. | Feit | Hoog | Tests niet aangepast om te slagen |
| 2 | Het bestand is klein, ruim onder 400 regels. | Feit | Hoog | Bestandsgrootte |
| 3 | Geen persoonsgegevens of sleutels in de wijziging. | Feit | Hoog | Geen persoonsgegevens |
| 4 | architectuur.md hoeft niet bij te werken, want gedrag en code veranderen niet. | Feit | Hoog | architectuur.md bijgewerkt |
| 5 | De claim "CHANGELOG zit niet in de zip, sha256 ongewijzigd" kan ik niet nagaan. Ik zie geen zip. | Vermoeden | Midden | Het script dat de zip maakt controleren, of de sha256 vergelijken met die van de vorige zip. |
| 6 | Het bestand is Engels en geschreven vanuit de gebruiker, zoals de kop van het bestand vraagt. | Feit | Hoog | Regel in de kop van CHANGELOG.md |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De nieuwe zin leest makkelijker dan de oude, die één lange zin met haakjes was. | Niets nodig. | klein |
| 2 | De twee Added-regels beginnen nu verschillend (een handeling, dan "After your first joint"). Dat is prima. | Niets nodig. | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | geen cijfer | Het is één regel tekst in een changelog, geen beeld of winkelpagina. Ik kan hem niet naast een concurrent leggen. Een cijfer zou verzonnen zijn. |
| Zou ik het zelf kopen of bekijken op basis van dit? | geen cijfer | Een changelogregel beslist dat niet. |
| Zou Thijs er trots op zijn? | geen cijfer | Er is geen visueel of speelbaar resultaat om te beoordelen. |

De blinde test hoort bij hoofdbeelden, omslagen en thumbnails. Die zijn hier niet gewijzigd.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
1. Controleer bij het bouwen van de gratis zip dat CHANGELOG.md er echt niet in zit en dat de sha256 gelijk blijft (deel B, punt 5).
2. 0.1.4 staat nog als "not released yet". Voor het uitbrengen is een apart akkoord van Daan nodig. In de getoonde stukken van `ontwerp.md` staat dat niet (de tekst is afgekapt, dus dit is een vermoeden).

---
Automatische keurder, model `claude-sonnet-5-5`, 18254 tokens in, 2802 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
