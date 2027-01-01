# Keuring blender-gewrichten Pro 1.2.37 (testversie), 01-01-2027, automatische keurder
Wat ik keurde: commits 63ecc4a..df1e5d8 (df1e5d8c3), bestand `producten/blender-gewrichten/keuring/1.2.37/keuring.md`
Akkoord: ja

## Deel A: doet het wat beloofd is?
De wijziging is één regel tekst in een keuringsbestand. Er is geen code of add-on veranderd.

| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De commit beweegt geen add-on-gedrag. Alleen een notitie over run 53135586814 is toegevoegd. | Feit | Hoog | Het diff toont één bestand, één regel. |
| 2 | De notitie zegt dat de run groen is in Blender 4.2.23, 5.2.3 en 5.3.0. Die uitslag zie ik niet, alleen het beweerde nummer. | Vermoeden | Midden | De run zelf openen, of het log van run 53135586814. |
| 3 | De run staat op 63ecc4a7, het beginpunt van deze reeks, niet op df1e5d8. Omdat df1e5d8 alleen een .md-bestand wijzigt, geldt de run waarschijnlijk ook voor de add-on. | Vermoeden | Hoog | `git diff 63ecc4a..df1e5d8 --stat` met alleen dit bestand. |
| 4 | Of 1.2.37 zelf is goedgekeurd door Daan of Iris staat in het zichtbare deel van `ontwerp.md` niet. De laatste vermelde ja is 1.2.8. Het ontwerp is afgekapt, dus dit kan ik niet uitsluiten. | Vermoeden | Laag | Een nieuwere regel "Akkoord: ja" voor 1.2.37 in het volledige ontwerp. |

## Deel B: houdt het zich aan onze regels?

| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen testbestanden gewijzigd in deze reeks. | Feit | Hoog | Tests niet aanpassen om te slagen |
| 2 | Het bestand is maar één regel langer. De totale lengte ken ik niet. | Vermoeden | Laag | Bestanden onder ±400 regels |
| 3 | Geen architectuurwijziging nodig, want er is geen code veranderd. | Feit | Hoog | architectuur.md bijgewerkt |
| 4 | Geen persoonsgegevens of sleutels in de wijziging. | Feit | Hoog | Geen persoonsgegevens |
| 5 | De notitie zegt zelf dat de twee laatste herstellingen alleen door de bouwer zijn getoetst. Een onafhankelijke nakeuring van die herstellingen is niet te zien. | Feit | Hoog | Keurder is niet de maker |
| 6 | Het getal "2 uur 54" tegenover de grens van 3 uur is uit het log gehaald, maar er staat geen GEZIEN of DERDEN-label bij. | Feit | Midden | Cijfers met GEZIEN/DERDEN/GOK |

## Deel C: zou een gebruiker het leuk en fijn vinden?

| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Er is niets dat een gebruiker ziet of speelt veranderd, dus hier valt niets te beoordelen. | Niet van toepassing | Klein |

## Deel C: is het goed genoeg?
Niet van toepassing. Er is geen beeld, winkeltekst, spel of site veranderd, dus geen blinde test en geen cijfers. De cijferlat werkt bij deze wijziging niet als blokkade.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Zet het linkadres of de GEZIEN-aanduiding bij run 53135586814, zodat de groene uitslag te controleren is.
- Splits de 4.2-taak op voor een volgende versie. Met 2 uur 54 tegenover 3 uur is er nog ±6 minuten ruimte, en een time-out maakt de run rood.
- De twee herstellingen (`bot_midden` en `afstand.verdeel`) hebben nog een onafhankelijke nakeuring nodig voor 1.2.37 uitgebracht wordt.
- Noteer bij de run ook de commit van de add-on (63ecc4a7) en de sha256 van de zip, zoals bij eerdere uitgaven.

---
Automatische keurder, model `claude-sonnet-5-5`, 19385 tokens in, 2368 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
