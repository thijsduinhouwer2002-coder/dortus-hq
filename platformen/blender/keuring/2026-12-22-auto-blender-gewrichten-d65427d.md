# Keuring README Click Joints (link 0.1.14 en tekst Pro), 22-12-2026, automatische keurder
Wat ik keurde: commit d65427de4, bestand `producten/blender-gewrichten/repo-click-joints/README.md`
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De installatielink wijst nu naar v0.1.14 (sha256 00280f68...6f6c) in plaats van v0.1.4. Dat past bij de CHANGELOG, waar 0.1.14 op 15 dec staat. | Feit dat de link veranderd is. Vermoeden dat hij werkt. | midden | `curl -I` op de link geeft 200, en de sha256 van de gedownloade zip komt overeen. Ik kon dit niet ophalen. |
| 2 | De commit zegt "plan gratis 0.1.15", maar de README noemt alleen 0.1.14. Dat is consistent: de README wijst naar wat live is. | Vermoeden | midden | De pagina op extensions.blender.org toont 0.1.14 als nieuwste goedgekeurde versie. |
| 3 | Nieuwe zin: "enabling Pro turns the free one off for you". In de aangeleverde tekst van de architectuur (die is afgekapt) staat niets dat dit gedrag bevestigt. | Vermoeden | laag | Een test in `toetsen_paneel.py` of een run met Pro aanzetten terwijl de gratis versie aan staat. |
| 4 | "A joint that does not fit is skipped, and the list says why" is vervangen door "some joints may be skipped, check every joint, even if you see no warning". Dat is voorzichtiger en eerlijker over de beperkingen. | Feit (uit de diff) | hoog | n.v.t. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Alleen een README is gewijzigd. Er zijn geen tests aangepast en het bestand is ver onder 400 regels. | Feit | hoog | Tests en bestandsgrootte |
| 2 | Geen persoonsgegevens, sleutels of wachtwoorden in de diff. De Gumroad-link is een publieke winkellink. | Feit | hoog | Geen persoonsgegevens |
| 3 | Het blijft Engels en zonder AI-beeld of geluid. De README bevat geen cijfers zonder bron, behalve de al bestaande prijs ($19). | Feit | midden | Cijfers GEZIEN/DERDEN/GOK |
| 4 | `architectuur.md` hoeft niet bij te werken voor een README-tekst. | Feit | midden | architectuur.md |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | "check every joint before you print" staat twee keer vlak achter elkaar, in de haakjes en in de volgende zin. Dat leest herhalend. | De haakjes inkorten tot "(some joints may need to be placed by hand)". | klein |
| 2 | De uitleg dat de lijst zegt waarom een gewricht is overgeslagen is weg. Dat was voor de gebruiker juist nuttig. | Terugzetten, als de lijst dat nog doet. | klein |
| 3 | De "drag this link" is handig voor installeren in één stap. Het blijft belangrijk dat hij werkt. | Controleer de link zelf, zie Deel A punt 1. | klein |

## Deel C: is het goed genoeg?
Dit is een tekstwijziging in een README, geen beeld, spel of winkelplaatje dat een klant als eerste ziet. Ik kan hem niet naast een concurrent leggen of zien hoe hij rendert. Daarom geef ik hier geen cijfers.
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | n.v.t. | Alleen tekst, geen beeld en geen vergelijking mogelijk. |
| Zou ik het zelf kopen of bekijken op basis van dit? | n.v.t. | Idem. |
| Zou Thijs er trots op zijn? | n.v.t. | Idem. De tekst is duidelijk en eerlijk over de beperkingen. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Controleer met `curl` dat de 0.1.14-link werkt en dat de sha256 klopt (Deel A 1).
- Bevestig dat Pro de gratis versie echt uitzet voordat die zin blijft staan, of haal hem weg (Deel A 3, vermoeden).
- Haal de dubbele waarschuwing "check every joint" weg (Deel C 1).
- Zet terug dat de lijst zegt waarom een gewricht is overgeslagen, als dat nog klopt (Deel C 2).

---
Automatische keurder, model `claude-sonnet-5-5`, 20237 tokens in, 2813 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
