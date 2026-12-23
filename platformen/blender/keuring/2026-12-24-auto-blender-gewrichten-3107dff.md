# Keuring blender-gewrichten (schermproef bewaart beeld van mislukte klik), 24-12-2026, automatische keurder
Wat ik keurde: commit 3107dff85, bestand `producten/blender-gewrichten/e2e/scherm_wegwijs.py` (2 regels erbij)
Akkoord: ja

## Deel A: doet het wat beloofd is?
Opdracht: de commitbeschrijving ("schermproef bewaart ook het beeld van een mislukte klik"). `ontwerp.md` stelt hier geen eis aan.
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Bij een mislukte `eis()` worden nu eerst de objectnamen gelogd en wordt `fout.png` gemaakt, daarna volgt de `RuntimeError` zoals eerst. | Feit (uit de diff) | hoog | n.v.t. |
| 2 | `schiet` en `bpy` bestaan waarschijnlijk al in het bestand, want de proef maakt er al schermbeelden mee. Het bestand zelf zag ik niet. | Vermoeden | midden | Een run waarin een eis met opzet faalt en `fout.png` op tak `schermen` of in de artefacten staat. |
| 3 | Faalt `schiet` zelf (bijvoorbeeld door een gesloten venster), dan verdwijnt de oorspronkelijke foutmelding achter de nieuwe fout. | Vermoeden | midden | Een run waarin de klik mislukt en het log nog steeds de tekst van `wat` toont. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | De eis zelf is niet versoepeld: bij `goed=False` volgt nog steeds `raise`. De proef wordt dus niet aangepast om te slagen. | Feit | hoog | Tests niet aangepast om te slagen |
| 2 | De wijziging is 2 regels, dus de bestandsgrens van ±400 regels komt waarschijnlijk niet in gevaar. De totale lengte van het bestand zag ik niet. | Vermoeden | midden | Bestanden onder ±400 regels |
| 3 | `architectuur.md` is niet bijgewerkt. Dat is hier niet nodig, want het gaat om gedrag van een testscript en niet om een onderdeel van de add-on. | Feit | midden | architectuur.md bijgewerkt |
| 4 | Er staan geen persoonsgegevens, sleutels of cijfers zonder label in de wijziging. De objectnamen in het log komen uit de testscène. | Feit | hoog | Geen persoonsgegevens, GEZIEN/DERDEN/GOK |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Geen eindgebruikerswerk: het is alleen een testscript. Er is niets te zien of te spelen.
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Het beeld en de objectlijst bij een mislukte stap maken fouten sneller te vinden voor de bouwer. | Zet `schiet("fout.png")` in een `try/except`, zodat de echte foutmelding altijd blijft staan. | klein |

## Deel C: is het goed genoeg?
Niet van toepassing: dit is geen beeld, winkeltekst, spel of site die een klant te zien krijgt, dus de blinde test en de cijfers 1 tot 10 gelden hier niet. Voor `fout.png` zelf geldt dat het een diagnosebeeld is en niet voor de winkel bedoeld is.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Zet `schiet("fout.png")` in een `try/except` en log een eventuele fout daarvan, zodat de oorspronkelijke `RuntimeError(wat)` altijd het laatste is wat de proef meldt (Deel A, punt 3).
- Controleer in de eerstvolgende run waarin een eis faalt dat `fout.png` echt op tak `schermen` of in de artefacten terechtkomt (Deel A, punt 2).

---
Automatische keurder, model `claude-sonnet-5-5`, 19172 tokens in, 1988 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
