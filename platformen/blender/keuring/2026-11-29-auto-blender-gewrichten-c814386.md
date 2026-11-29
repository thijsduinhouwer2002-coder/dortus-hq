# Keuring blender-gewrichten KAART-notitie #505, 29-11-2026, automatische keurder
Wat ik keurde: commits 257d871..c814386, alleen `producten/blender-gewrichten/KAART.md` (één nieuwe alinea). De code zelf, op tak `claude/blender-419` (e866280), zag ik niet.
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De wijziging is alleen een notitie in KAART.md. Er is geen product of gedrag veranderd in deze commit. | Feit | hoog | De diff toont één toegevoegde alinea. |
| 2 | De alinea beschrijft de oorzaak (hoofd weg bij Elbow met as langs het lijf), de oplossing (`betaald/verlies.py`, opnieuw met omhulsel H) en de toets met cijfers (oud 202,4 mm, nieuw 250,0 mm). Dat is intern consistent met de melding (deel A 213 x 57 x 202 mm). | Feit | hoog | Vergelijking van de getallen binnen de tekst. |
| 3 | Dat de fix werkt, dat e2e 46238784958 groen is in 4.2.23, 5.2.3 en 5.3.0 en dat 351 toetsen OK zijn, kan ik niet nagaan. Het staat als GEZIEN in de tekst, maar ik zie alleen de tekst. | Vermoeden | midden | Het e2e-log van 46238784958 en `e2e/toetsen_elleboog_lijf.py` op e866280. |
| 4 | "#493 dicht (Daan ja #494)" klopt met de vorige alinea, waarin 83d74fa op keuring #494 wacht. | Feit | midden | Het bericht #494 van Daan. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Cijfers hebben een bron (GEZIEN) en de verwijzingen naar run en toets zijn te volgen. Geen persoonsgegevens, sleutels of wachtwoorden in de wijziging. | Feit | hoog | Cijfers met GEZIEN/DERDEN/GOK; geen persoonsgegevens |
| 2 | Het nieuwe bestand `betaald/verlies.py` hoort in `architectuur.md`. Die wijziging zit niet in deze commit. Of ze op de tak staat, kan ik niet zien. | Vermoeden | laag | architectuur.md bijgewerkt |
| 3 | De toets is nieuw (`toetsen_elleboog_lijf.py`) en wordt niet aangepast om te slagen. De tekst zegt dat oud faalt en nieuw slaagt. | Feit (uit de tekst) | midden | Tests niet aangepast om te slagen |
| 4 | De tekst zegt niet dat #505 nog geen akkoord heeft. Keuring #506 loopt, maar bij het samenvoegen staat alleen "83d74fa meenemen als Daan ja zei". e866280 ligt daar nu bovenop. | Feit | midden | Werk gaat pas uit na een keuring |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Er is niets te zien of te spelen in deze wijziging. Voor de gebruiker is het goed dat Elbow bij een as langs het lijf het hoofd niet meer weghaalt. Dat is nog niet te beoordelen. | Een schermafbeelding van de Knight met een heel hoofd na Elbow, voor Daan. | klein |

## Deel C: is het goed genoeg?
Niet van toepassing: er is geen beeld, video, winkeltekst, spel of site die een klant ziet, en dus geen blinde test of cijfers. Dat de fix goed uitpakt, keurt Daan bij keuring #506.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Zet in de alinea of in de plakkaart 1.2.11 dat e866280 pas mee mag na keuring #506. Nu staat dat alleen voor 83d74fa.
- Controleer bij keuring #506 of `architectuur.md` `betaald/verlies.py` noemt.
- Controleer het e2e-log van 46238784958 en `toetsen_elleboog_lijf.py`. Dat zou vermoeden 3 in deel A bevestigen.

---
Automatische keurder, model `claude-sonnet-5-5`, 18907 tokens in, 2626 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
