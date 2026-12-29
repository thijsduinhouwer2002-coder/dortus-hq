# Keuring blender-gewrichten (gratis Click Joints 0.1.15), 29-12-2026 09:31 NL, automatische keurder
Wat ik keurde: commit 372553a95 (198e61e..372553a), alleen de tekst van `CHANGELOG.md`; de zip `uitgave/click_joints-0.1.15.zip` zag ik niet
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De changelog beschrijft 0.1.15 met één fix (tweede gewricht werd geweigerd bij Exploded view of Bend) en twee nieuwe dingen (paneel "First steps: two knees" en korte tips). Dit past bij de naam van de commit. | Feit | Hoog | Niets nodig. |
| 2 | Of de zip die fix en het nieuwe paneel echt bevat, kon ik niet nagaan. De zip en de code staan niet in deze wijziging. | Vermoeden | Laag | Een groene e2e-run op deze zip waarin een tweede gewricht met Exploded view aan wordt geplaatst, en een blik in `blender_manifest.toml` voor de versie 0.1.15. |
| 3 | "Nine steps ... to three STL files" klopt rekenkundig met twee sneden op één figuur (drie delen). Dat het paneel precies dat doet, kon ik niet controleren. | Vermoeden | Midden | Een schermafbeelding van het paneel of de test van het uitklapbare paneel. |
| 4 | Op `ontwerp.md` zag ik geen akkoord van Daan voor gratis 0.1.15. De akkoorden bovenaan gaan over Pro 1.2.8 en eerdere versies. Het bestand is afgekapt, dus misschien staat het verderop. | Vermoeden | Laag | Een regel "Akkoord: ja ... 0.1.15" in `ontwerp.md`. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | De changelog heeft 4 punten voor 0.1.15, binnen het maximum van 5. De tekst is geschreven vanuit de gebruiker. Mijn schatting is circa 800 tekens voor het hele stuk, dus onder de 1024 voor de release notes. | Feit (tekens geschat) | Midden | CHANGELOG-kop: max 5 regels en 1024 tekens |
| 2 | In het stuk 0.1.15 staan geen persoonsgegevens, sleutels of wachtwoorden. In de zip kon ik dat niet nagaan. | Feit voor de tekst | Hoog | Geen persoonsgegevens |
| 3 | De betaalde modules mogen niet in de gratis zip zitten. De zip zag ik niet. | Vermoeden | Laag | Twee builds uit één bron; `e2e/toets_zips.py` groen op deze zip |
| 4 | `architectuur.md` en de tests zijn in deze commit niet gewijzigd, maar het is ook alleen een uitgave van de zip. De "First steps"-paneelwijziging staat dus vermoedelijk in eerdere commits. Of die `architectuur.md` al hebben bijgewerkt, kon ik niet zien. | Vermoeden | Laag | `architectuur.md` noemt het paneel "First steps" en de fix voor Exploded view en Bend |
| 5 | In de changelog staat 0.1.16 "not released yet" boven 0.1.15. Dat is in orde. Gaat de zip toch uit een tak met 0.1.16-code, dan klopt de changelog niet. | Vermoeden | Laag | Een diff van de zip tegen de 0.1.14-zip, alleen met de beschreven wijzigingen |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Een eerste-stappenlijst die standaard dichtgeklapt is, houdt het paneel kort. Of hij prettig leest, kon ik niet zien. | Iris of Daan bekijkt het paneel dicht en open. | Klein |
| 2 | De fix voor het tweede gewricht haalt een bekende frustratie weg, want je hoeft niets meer te resetten. | Controleer dat de melding ook bij andere oorzaken nog duidelijk blijft. | Klein |
| 3 | In de eerste-stappenlijst hoort een sprong naar een eigen figuur, want de lijst gaat nu over het voorbeeldfiguur. | Voeg één regel toe: "Now try your own figure". | Klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | Niet te geven | Alleen tekst, geen beeld of paneel gezien. Een vergelijking met Cleave of Cut Flex is niet gemaakt. |
| Zou ik het zelf kopen of bekijken op basis van dit? | Niet te geven | Een changelog verkoopt niet, en de zip is niet bekeken. |
| Zou Thijs er trots op zijn? | Niet te geven | Het paneel en de zip moeten Daan en Iris eerst zien. |

Er is geen hoofdbeeld, omslag of thumbnail bij deze wijziging, dus de blinde test geldt hier niet.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Controleer de zip voor het live zetten: versie 0.1.15 in het manifest, geen betaalde modules (`toets_zips` groen) en een groene e2e-run op deze zip.
- Zet het akkoord van Daan voor 0.1.15 in `ontwerp.md`, als het er nog niet staat. Dit is een vermoeden uit het zichtbare deel.
- Laat Daan en Iris het paneel "First steps: two knees" op een schermafbeelding keuren. Deze keuring ziet alleen tekst.
- Zorg dat `architectuur.md` het nieuwe paneel en de fix voor Exploded view en Bend noemt.
- Voeg in de eerste-stappenlijst één regel toe over het gebruik van een eigen figuur.

---
Automatische keurder, model `claude-sonnet-5-5`, 19373 tokens in, 4828 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
