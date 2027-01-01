# Keuring blender-gewrichten Pro 1.2.37 (herstel na keuring), 01-01-2027, automatische keurder
Wat ik keurde: commit 8ab72575a (60956b9..8ab7257): `heup_lijm.py`, `rig.py`, `scharnier_heel.py`, twee toetsbestanden en `keuring/1.2.37/keuring.md`
Akkoord: nee

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Moet 3 van de vorige keuring is in de code opgelost. `heel()` geeft nu False als een scharnier dat gemeten moest worden niet gevonden wordt of de kogel geen `cj_centrum` heeft. Er zijn toetsgevallen voor "scharnier niet te vinden" en "wand te dun". | Feit (uit de diff) | Hoog | Een groene run van `toetsen_meer_figuren.py` |
| A2 | De achterstop wordt nu ook gemeten (`-as_` met `cj_achter_graden`), en de bolselectie werkt op het kader in plaats van op hoekpunten. Dat lost A6 en A7 uit de vorige keuring op. | Feit (code) | Hoog | Dezelfde run |
| A3 | Moet 1: de bouwer zegt dat de heup wegviel door 4 open randen met dubbele punten na de boolean. `las()` voegt die samen en `heup_lijm` weigert nog steeds als er iets open blijft. De eerdere keurder zag echter dat het blok alleen in de hele toets faalde (8,0 mm tegen 7,0 mm los). Dat verschil verklaart dit niet. | Vermoeden | Midden | De hele toets opnieuw, met "ook een heup" groen |
| A4 | `las()` bestrijdt het symptoom: dubbele punten na de boolean blijven ontstaan. Alleen punten aan open randen worden samengevoegd, binnen 0,001 mm. Dat is voorzichtig, maar de oorzaak is niet weggenomen. | Oordeel | Midden | Een run op meerdere figuren waarbij de heup blijft staan |
| A5 | In `rig.py` onthoudt `dicht_gezien` nu dat een plek op afstand strandde. Dat moet de Michelle-regressie (9 naar 8) herstellen. De bouwer meldt 9, maar geeft geen log of run. | Bewering van de bouwer | Laag | Het log van Michelle met 9 gewrichten |
| A6 | `heel()` meet de achterstop met `b.get("cj_achter_graden", 0.0)`. Of echte scharnieren dat veld altijd krijgen, is uit deze diff niet te zien. Ontbreekt het, dan is de achterproef met grens 0 zwakker of geeft hij een vals False. | Vermoeden | Laag | Zoeken waar `cj_achter_graden` gezet wordt, en een echte figuur met knie |
| A7 | `WAND_MM = 1.5` is een GOK en staat zo in de code. Dat is eerlijk aangegeven, maar zonder bewijs dat 1,5 mm genoeg is. | GOK | Midden | Een print of sterkte-inschatting |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Blok 6 is aangescherpt van 90 naar 135 graden, niet versoepeld. De ronde met 90 graden wordt apart getoetst met `DICHT_WAND_MM` op 1e6. Zo komen de geslaagde krappe rondes weer echt in de toets (B2 uit de vorige keuring). | Feit | Hoog | Tests niet aanpassen om te slagen |
| B2 | "Korte figuur: alle delen gesloten" staat nu vóór de heupcontroles, niet erna. De eis is zelfde, alleen verplaatst. Het nieuwe vangnetblok gebruikt `af.DICHT_WAND_MM`, maar `af` wordt in deze diff niet ingelezen. Het staat wellicht al hoger in het bestand. Anders stopt de toets met een fout. | Vermoeden | Laag | Een run van `toetsen_rig_armen.py` |
| B3 | Er is geen run of log van deze commit bijgevoegd. Moet 4 van de vorige keuring (toetsen helemaal groen) is dus niet aangetoond. De bouwer schrijft alleen wat er is opgelost. | Feit | Hoog | Tests zonder bewijs gelden niet als geslaagd |
| B4 | `architectuur.md` en `CHANGELOG.md` zijn in deze commit niet aangepast. Nieuw zijn `las()`, de nieuwe handtekening van `heel(..., u)` en `WAND_MM`. Vermoedelijk is dat nog nodig. | Vermoeden | Midden | architectuur.md bijgewerkt |
| B5 | `rig.py` is ver boven 400 regels (al zo, niet nieuw). Persoonsgegevens, sleutels, AI-beeld of cijfers zonder label: niet gezien. | Feit | Hoog | Bestandslengte |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| C1 | Niet beoordeeld: er zijn geen beelden of speelbare uitkomsten, alleen code. Ik geef geen cijfers voor "top op het niveau van de beste". Zichtbaar is wel dat figuren met korte armen en benen vaker alle gewrichten krijgen en knieën en ellebogen op 135 graden houden. Dat is een gebruikersvoordeel, als de runs dit bevestigen. | Eerst Daan en Iris laten kijken naar Big Vegas en Michelle | Klein |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
1. Bewijs van een groene run van `toetsen_meer_figuren.py` en `toetsen_rig_armen.py` op deze commit (log of GitHub-run), inclusief "ook een heup" in de hele toets (vorige moet 1 en 4). Nu staat dat nergens in de wijziging. De bouwer beweert het, de keuring eiste het.
2. Aantonen dat `af` in `toetsen_rig_armen.py` ingelezen is en dat `eenheid_per_mm` in `rig.py` beschikbaar is. Een groene run bevestigt beide.

**Kan**
1. Achter elk scharnier `cj_achter_graden` zetten, of de achterproef alleen doen als het veld er is (A6).
2. Uitleg waarom het heupverlies alleen in de hele toets optrad, en niet alleen "dubbele punten samenvoegen" (A3, A4).
3. `architectuur.md` en `CHANGELOG.md` bijwerken voor `las()`, de nieuwe `heel(..., u)` en `WAND_MM` (B4).
4. `WAND_MM` (1,5 mm) met een echte print of sterkte-inschatting onderbouwen (A7).
5. `rig.py` opdelen (B5).

---
Automatische keurder, model `claude-sonnet-5-5`, 31400 tokens in, 5037 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
