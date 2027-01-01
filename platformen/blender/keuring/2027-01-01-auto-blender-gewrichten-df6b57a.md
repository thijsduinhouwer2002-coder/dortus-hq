# Keuring blender-gewrichten (keuringsnotitie 1.2.36), 01-01-2027 10:09 NL, automatische keurder
Wat ik keurde: commit df6b57af2, bestand `producten/blender-gewrichten/keuring/1.2.36/keuring.md` (één regel erbij)
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De wijziging voegt alleen één regel toe aan het keuringsbestand. Er is geen code, add-on of winkeltekst veranderd. | Feit | hoog | De diff toont één bestand, alleen een toegevoegde regel. |
| 2 | De regel zegt dat de grote toets (run 53099587983, code 1be74753) groen is in 4.2.23, 5.2.3 en 5.3.0. | Vermoeden | midden | Het log van die run met de drie groene Blender-versies. Ik zie alleen de tekst, niet de run. |
| 3 | De regel zegt dat de code daarna niet meer is veranderd. Deze commit raakt inderdaad geen code. Of er tussen 1be74753 en de uitgebrachte zip nog iets veranderde, zie ik niet. | Vermoeden | midden | Een `git diff 1be74753..HEAD` over de add-on-map die leeg is. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is geen test aangepast. Alleen een keuringsnotitie is uitgebreid. | Feit | hoog | Tests niet aangepast om te slagen |
| 2 | Het bestand is één notitie met toegevoegde regels. De notitie heeft meer dan 160 regels, maar de ±400-regelseis gaat over code. | Feit | midden | Bestanden onder ±400 regels |
| 3 | `architectuur.md` hoeft niet bij, want er is geen code gewijzigd. | Feit | hoog | architectuur.md bijgewerkt |
| 4 | Er staan geen persoonsgegevens, sleutels of wachtwoorden in de toegevoegde regel. | Feit | hoog | Geen persoonsgegevens |
| 5 | Het run-nummer en de commit zijn verwijzingen naar bewijs, geen cijfers zonder label. De regel zegt zelf niet GEZIEN. | Feit | midden | Cijfers met GEZIEN/DERDEN/GOK |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Niets te zien of te spelen in deze wijziging. Ik geef geen oordeel over speelplezier of beeld. | Niet van toepassing. | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | n.v.t. | Geen beeld of klantzichtbaar werk in deze wijziging. |
| Zou ik het zelf kopen of bekijken op basis van dit? | n.v.t. | Idem. |
| Zou Thijs er trots op zijn? | n.v.t. | Idem. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** niets.

**Kan:**
- Zet bij de nieuwe regel GEZIEN of DERDEN, en een link naar de run. Dan kan een lezer de groene uitslag zelf nagaan.
- Noem in de regel de sha256 of de naam van de zip die bij deze run hoort. Dan blijft duidelijk dat de gekeurde code de uitgebrachte code is.

---
Automatische keurder, model `claude-sonnet-5-5`, 19373 tokens in, 1832 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
