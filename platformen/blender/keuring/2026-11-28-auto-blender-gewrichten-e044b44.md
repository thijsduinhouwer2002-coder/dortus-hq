# Keuring blender-gewrichten, Neck-toets op staand figuur, 28-11-2026, automatische keurder
Wat ik keurde: commit e044b4450 (bestand `producten/blender-gewrichten/e2e/toetsen_kogel_huid.py`)
Akkoord: ja

## Deel A: doet het wat beloofd is?
Toetsing tegen de commitregel "toets Neck op een staand figuur (Daan M1 in #425)". Het ontwerp zegt niets over Neck, en #425 zie ik niet.

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Er is een nieuwe toets (d): een staand figuur met lijf, nek en hoofd als één gesloten draaivorm, cursor op de voorkant van de nek, preset NECK. De toets controleert Good fit, as omhoog (< 3° van +Z), snijpunt in het midden van de nek (< 0,5 mm) en dat deel B het hoofd is. | Feit | Hoog | Dit staat letterlijk in de diff. |
| 2 | De profielpunten kloppen met de docstring (nek straal 12 van z 30 tot 50, hoofdbol straal 22 rond z 68). Ik zie bovenaan en onderaan een deksel, dus de vorm is gesloten. | Feit (uit de code gelezen) | Midden | Een groene run van de toets. |
| 3 | Of de add-on de nek echt goed afhandelt, volgt niet uit deze wijziging. Alleen het testbestand is veranderd, en de eventuele aanpassing voor Daan M1 zit buiten dit bereik. | Vermoeden | Laag | Een e2e-run met de stappen "kogel NECK ..." in het log, in 4.2 en 5.2. |
| 4 | Als de raycast niets raakt, valt de toets stil terug op een vast punt (0,37, -12, 40). Een geraakt oppervlak wordt dan niet meer bewezen, maar de toets blijft doorlopen. | Feit | Midden | Een uitgeschreven fout bij geen raak, of het raakpunt in het log. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Het is een nieuwe toets. Er is geen bestaande toets versoepeld of weggehaald. | Feit | Hoog | Tests niet aangepast om te slagen |
| 2 | Het bestand wordt ongeveer 155 regels (tweede deel van de diff zichtbaar, de rest niet). | Vermoeden | Midden | Bestanden onder ±400 regels |
| 3 | `architectuur.md` is niet bijgewerkt. Voor een puur testbestand hoeft dat niet. | Feit | Midden | architectuur.md bijgewerkt |
| 4 | In de diff staan geen persoonsgegevens, sleutels of cijfers zonder bron. Er is ook geen spelerstekst en geen AI-beeld of -geluid. | Feit | Hoog | Geen persoonsgegevens, GEZIEN/DERDEN/GOK |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Dit is alleen een test en heeft geen eigen beeld of paneel. Ik kan er als gebruiker niets over zeggen. | Een schermafbeelding van de nek-snede op tak `schermen`, zodat Daan het kan zien. | klein |

## Deel C: is het goed genoeg?
Niet van toepassing: er is niets nieuws dat een klant ziet, dus geen blinde test en geen cijfers.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Laat de e2e-run voor deze commit groen zien in 4.2 en 5.2 voordat Daan M1 in #425 wordt afgesloten. Ik kan niets draaien, dus de toets zelf is onbevestigd.
- Laat de toets falen als de raycast niets raakt, in plaats van op een vast punt terug te vallen.
- Voeg bij de nek-toets een schermafbeelding toe van de snede, zodat Daan hem kan beoordelen.

---
Automatische keurder, model `claude-sonnet-5-5`, 20061 tokens in, 3359 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
