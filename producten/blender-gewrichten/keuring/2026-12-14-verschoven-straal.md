# Keuring verschoven straal (0.1.12, passing.straal), 14 dec 2026, keurder (losse Claude, niet de bouwer)
Wat ik keurde: werkboom (niet gecommit) `click_joints/passing.py`, `click_joints/cursor_lid.py`, `e2e/test_achtergrond.py`, `e2e/toetsen_verschoven.py` (nieuw), `architectuur.md`, plus uitgavekaart `commercie/plaatsrij/2026-12-14-click-joints-0112-verschoven.md`. Logs `logs2/4.2.23-achtergrond-gratis.log` en `logs2/5.3.0-achtergrond-gratis.log` in de scratchpad van de bouwer. Zelf geen Blender gedraaid (te weinig geheugen); oordeel op code en logs.
Akkoord: ja voor de code en de toets. Uitbrengen: nee tot M1 en M2 af zijn.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | De fix doet wat hij zegt: `straal()` roept eerst gewoon `ray_cast`; alleen bij een misser 8 extra stralen (0,1 en 1 mrad, vier kanten), eerste treffer telt. Een treffer op de eerste straal is bit voor bit de oude uitkomst, dus de wanden op de oorsprong blijven gelijk. | feit (code) | hoog | n.v.t. |
| A2 | Kan een echte misser groen worden? In `beoordeel` starten alle stralen in punten op de as; die liggen binnen het figuur (`binnen()` keurt kom-midden en snijpunt eerst). Vanuit een punt binnen een gesloten mesh raakt elke straal; een misser is daar dus altijd een randglip, nooit "steekt uit". Steekt het gewricht echt uit, dan raakt de straal dichtbij en wordt het rood op wanddikte, niet op -1. Geen verandering in uitkomst behalve de glip zelf. | feit (code) | hoog | n.v.t. |
| A3 | In `trechter_wand` kan het startpunt p (op de trechter) wel buiten het figuur liggen. Een gedraaide straal maakt daar alleen een treffer als er binnen 1 mrad van de normaal huid ligt (op 50 mm: binnen 0,05 mm van de straal). Dat kan in theorie een uitstekend trechterpunt van -1 naar een grote "wand" zetten, maar alleen bij een straal die een ander lichaamsdeel precies raakt. De oude code had hetzelfde gat al breder: een straal vanuit een punt buiten die recht een ander been raakt telde ook als wand (er is geen controle of de straal het figuur verlaat). De fix voegt hier verwaarloosbaar risico toe. | vermoeden (redenering) | midden | Een toets met een trechter die net uit een dun lid steekt naast een tweede lid op 1 mm. Zie K1. |
| A4 | `cursor_lid`: daar mogen stralen missen (cursor buiten het figuur, silhouetrand). Na de fix telt alleen een straal die binnen 1 mrad langs de huid scheert nu als treffer. Bij de silhouetrand kan dat een breedte geven waar eerst "geen" stond, maar dat is dan een echte (rakende) treffer met de juiste afstand. `lid_uit_vorm` en `_gemiddelde_breedte` nemen het kleinste of het gemiddelde over 36 richtingen; één extra rakende straal verandert de as niet merkbaar. | vermoeden (redenering) | midden | De huid-toetsen (`toetsen_huid.py`) helemaal groen op 4.2 en 5.3: in 5.3.0 zijn ze maar deels gelopen (zie M1). |
| A5 | Snelheid: extra stralen alleen bij missers. In passing is een misser het einde (return), dus hooguit 8 extra casts per beoordeling. In cursor_lid kost elke echte misser 9 casts in plaats van 1; bij een cursor buiten het figuur zijn dat er hooguit 36 x 2 x 9 per stand in `kantel`. BVH-casts kosten microseconden; geen merkbare vertraging. Geen tijdmeting gezien. | vermoeden | midden | TIJD-regels van de huid-toets voor en na. |
| A6 | De toets `toetsen_verschoven.py` toetst de belofte: vijf plekken (oorsprong, 30 mm Y, 30 mm Z, schuin, verschoven meshdata), eist twee delen en Good fit zonder rood. In beide logs na de fix 10 van 10 OK, `passing=['groen']`. | feit (GEZIEN log, regels 668 tot 686 in 4.2.23 en 693 tot 711 in 5.3.0) | hoog | n.v.t. |
| A7 | Faalt de toets zonder fix? De bouwer meldt 6 FOUT op 0.1.11. Dat getal klopt met de toets (Y, schuin en meshdata, elk 2 stappen; oorsprong en Z goed). Het log van die run heb ik niet gezien. | vermoeden | midden | Log van de toets tegen `oud.zip`. |
| A8 | De standaardcilinder (Add > Mesh > Cylinder, 32 punten, Auto aan) is de klacht in de changelog, maar zit niet in de toets; alleen in `cil.py` zonder bewaard log. | feit (geen log) | hoog | Zie K2. |
| A9 | Volledige suite niet rond: 4.2.23 stopte na 520 OK bij "SPELING exact zelf uit", 5.3.0 na 727 OK midden in de huid-toets (robot l-knee; de "Too thin" daar is het bedoelde oude gedrag). 0 FOUT in beide tot daar. `test_direct.py` (eigen zip) en `test_betaald.py` (Pro): geen log gezien. | feit (GEZIEN logs) | hoog | Zie M1. |
| A10 | Pro heeft meer eigen `ray_cast`-aanroepen die niet door `straal()` gaan (`betaald/rig.py` 216, 330, 353, 389; `scharnier_vorm.py`, `scharnier_neus.py`, `scharnier_boog.py`). Daar kan dezelfde glip zitten (Figure from rig, scharnier). De kaart zegt dat het scharnier de fout niet gaf; geen fout voor deze reparatie, wel een restrisico. | feit (grep) | hoog | Zie K3. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen bestaande toets aangepast; `test_achtergrond.py` krijgt alleen een import en een aanroep. De nieuwe toets eist hetzelfde als op de oorsprong. Eerlijk. | feit | hoog | tests niet aanpassen om te slagen |
| B2 | Bestanden: passing.py 225, cursor_lid.py 183, test_achtergrond.py 171, toetsen_verschoven.py 55 regels. | feit | hoog | onder ±400 regels |
| B3 | `architectuur.md` bijgewerkt (straal(), toets, cursor_lid). | feit | hoog | architectuur bijgewerkt |
| B4 | Geen persoonsgegevens in de wijziging of de kaart. | feit | hoog | regel 2 |
| B5 | Kaart: de fout en de oorzaak zijn eerlijk en met GEZIEN, ook wat niet geraakt wordt (AvatarSample_D, scharnier). De GOK over de downloads is netjes GOK. Maar de cijfers 1003 en 6 staan zonder bron; ze kloppen met `meters/stand.md` (1003 GEZIEN extensions, Pro 4 Gumroad plus 2 Superhive GEZIEN). | feit | hoog | regel 5, cijfers met GEZIEN (K4) |
| B6 | Kaart zegt "Zie de keuring voor de uitslag per suite" met vier suites op twee versies. Die uitslag bestaat niet: twee suites zijn halverwege afgebroken, twee niet gedraaid. Zo leest de kaart alsof er meer getest is dan waar. | feit | hoog | regel 5, beloof niet meer dan getest (M2) |
| B7 | Changelogregel is vanuit de gebruiker, Engels, geen techniek, belooft niet meer dan de toets laat zien ("plain cylinder or rod", "same fit as at the centre"). Goed. | feit | hoog | update-tekst |
| B8 | De code-uitleg in passing.py zegt GEZIEN met datum en versies; klopt met de logs voor de staaf. | feit | hoog | regel 5 |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Grote winst voor de eerste klik: wie het eerst op een cilinder ergens in de scene probeert, kreeg rood "Too thin" en dacht dat de add-on stuk was. Nu Good fit. | Mooi om in de eerstvolgende gratis versie mee te nemen; past bij stap 2 van het masterplan. | klein |

## Deel C: is het goed genoeg?
Niet van toepassing: geen beeld, video of winkeltekst behalve één changelogregel (B7).

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet (voor uitbrengen van 0.1.12, eigen zip of Pro):**
- M1. Draai de volledige suites tot het eind, zonder FOUT: `test_achtergrond.py` (gratis) op 4.2 en 5.3 (nu afgebroken op 520 en 727 OK), `test_direct.py` (eigen zip) en `test_betaald.py` (Pro). Lukt dat lokaal niet door geheugen, dan via de e2e-workflow in GitHub Actions; zet de run-nummers in de kaart.
- M2. Vervang in de uitgavekaart "Zie de keuring voor de uitslag per suite" door wat echt gezien is (per suite: tot waar, aantal OK, aantal FOUT, run-nummer). Nu belooft de kaart een uitslag die er niet is.

**Kan:**
- K1. In `straal()` of de aanroepers nakijken of de treffer het figuur verlaat (normaal van de treffer in dezelfde richting als de straal). Dat vangt een startpunt buiten het figuur ook als er toevallig een ander deel geraakt wordt (bestond al voor deze fix).
- K2. Een standaard `primitive_cylinder_add` (32 punten, Auto aan, 30 mm opzij) toevoegen aan `toetsen_verschoven.py`, want dat is wat de changelog belooft.
- K3. Pro: de `ray_cast`-aanroepen in `betaald/rig.py` en `betaald/scharnier_*.py` ook via `passing.straal()` laten lopen waar een misser tot "mislukt" leidt, met een toets op een verschoven figuur.
- K4. In de kaart bij 1003 en 6 de bron zetten (GEZIEN, `meters/stand.md` 14 dec).
- K5. Het log van de toets tegen 0.1.11 (6 FOUT) bewaren of in de kaart citeren, zodat "faalt zonder fix" nakijkbaar is.
