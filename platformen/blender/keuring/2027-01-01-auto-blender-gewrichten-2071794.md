# Keuring blender-gewrichten keuringsnotitie 1.2.36 (laatste drie figuren), 01-01-2027, automatische keurder
Wat ik keurde: commit 207179402, bestand `producten/blender-gewrichten/keuring/1.2.36/keuring.md` (twee regels toegevoegd)
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De wijziging raakt alleen een keuringsnotitie, geen code, geen add-on en geen winkeltekst. Aan de belofte in `ontwerp.md` verandert dus niets. | Feit | Hoog | De bestandslijst bevat alleen `keuring.md`. |
| 2 | De bouwer zegt dat Xbot, Soldier en Big Vegas opnieuw zijn gesneden (7, 2 en 6 gewrichten, gelijk aan de vorige versie) en dat `toetsen_meer_figuren.py` 0 FOUT geeft. Ik zie het log niet. | Vermoeden | Midden | Het testlog van commit 1be74753 in Blender 5.3.0, met de aantallen per figuur. |
| 3 | "Xbot heeft nu twee heupscharnieren van 60 graden" staat naast "gelijk aan de vorige versie". Het aantal kan gelijk zijn terwijl de samenstelling veranderd is. | Vermoeden | Laag | De lijst gewrichten per figuur van de vorige en de nieuwe versie naast elkaar. |
| 4 | De bewering dat de drie rode keurder-runs oordeel "akkoord ja" hadden en alleen rood werden door de lengte van `berichten/bram.md`, is alleen de eigen verklaring van de bouwer. | Vermoeden | Midden | De logs van runs 53083385958, 53099589645 en 53103038952. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er zijn geen tests gewijzigd in deze commit. | Feit | Hoog | Tests niet aangepast om te slagen |
| 2 | Er staan geen persoonsgegevens, sleutels of wachtwoorden in de toegevoegde regels. | Feit | Hoog | Geen persoonsgegevens |
| 3 | De toevoeging is klein. Het bestand is minstens 160 regels, de exacte lengte zie ik niet. | Vermoeden | Midden | Bestanden onder ±400 regels |
| 4 | De claim over Blender 5.3.0 heeft het label GEZIEN. De run-nummers en het getal 0 FOUT staan er zonder bron bij. | Feit | Hoog | Cijfers met GEZIEN/DERDEN/GOK |
| 5 | `architectuur.md` hoefde niet bijgewerkt: er is geen code gewijzigd. | Feit | Hoog | architectuur.md bijgewerkt |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Niets te zien of te spelen in deze wijziging (alleen tekst in een keuringsbestand). | Niet van toepassing. | Klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | n.v.t. | Er is geen klantbeeld, geen winkeltekst en geen spel gewijzigd, dus ook geen blinde test nodig. |
| Zou ik het zelf kopen of bekijken op basis van dit? | n.v.t. | Idem. |
| Zou Thijs er trots op zijn? | n.v.t. | Idem. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** niets.

**Kan:**
- Zet bij het "0 FOUT"-resultaat een link naar het log van de run, of de regel uit het log, zodat het nagekeken kan worden.
- Leg uit wat het verschil is voor Xbot (twee heupscharnieren van 60 graden) ten opzichte van de vorige versie, als het aantal gelijk bleef.
- Zet bij de drie rode runs een link naar het oordeel, zodat "akkoord ja" te controleren is.

---
Automatische keurder, model `claude-sonnet-5-5`, 19333 tokens in, 2387 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
