# Keuring blender-gewrichten, 10-12-2026, automatische keurder
Wat ik keurde: commit 3a8d691d1, alleen `producten/blender-gewrichten/winkel/plak-jinxxy-artstation.md`. `gratis-kit/kit_makehuman.py` kreeg ik niet te zien (te groot) en is niet gekeurd.
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De upgrade-zin op Jinxxy/ArtStation zegt nu: mail het ordernummer, dan krijg je een upgradelink van $30 naar Studio op Gumroad. Dat past bij het ontwerpnotitie-blok in hetzelfde bestand ("besluit hoofdchat 10 dec") en bij open vraag 2. | Feit | Hoog | Nee, de tekst en de notities zijn onderling gelijk. |
| 2 | $30 klopt met Personal $19 en Studio $49 uit dezelfde tekst. | Feit | Hoog | Bevestigd door de bedragen in de diff. |
| 3 | Dat het besluit van de hoofdchat echt is genomen, kan ik niet nagaan. Het staat alleen in het bestand zelf. | Vermoeden | Midden | Een regel in `berichten/hoofdchat.md` of `organisatie/besluiten.md` van 10 dec. |
| 4 | De commitregel noemt een script voor een gratis MakeHuman-figuur. Dat script heb ik niet gezien, dus ik kan niet zeggen of het doet wat het belooft. | Vermoeden | Laag | De inhoud van `kit_makehuman.py` en een run ervan in Blender. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | In de wijziging staan geen tests, dus er is ook niets aangepast om te slagen. | Feit | Hoog | Tests niet aangepast |
| 2 | `kit_makehuman.py` is 22009 tekens. Dat kan boven de ±400 regels uitkomen, maar dat kan ik zonder het bestand niet zien. | Vermoeden | Laag | Bestanden onder ±400 regels |
| 3 | `architectuur.md` is in deze commit niet bijgewerkt. Voor een tekstwijziging hoeft dat niet. Voor een nieuw script in `gratis-kit/` is het mogelijk wel nodig. | Vermoeden | Midden | architectuur.md bijgewerkt |
| 4 | Een MakeHuman-figuur in een gratis kit heeft een licentie nodig. Ik zie nergens in de wijziging dat die is nagekeken. | Vermoeden | Laag | Geen onzekere rechten op meegeleverde bestanden |
| 5 | Er is geen persoonsgegeven, sleutel of wachtwoord toegevoegd. De bedrijfsmail in de tekst stond er al. | Feit | Hoog | Geen persoonsgegevens |
| 6 | Het gaat om winkeltekst, geen spelerstekst van Hats. Er is geen AI-beeld of -geluid toegevoegd. | Feit | Hoog | Hats CONCEPT, geen AI-beeld op Steam |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | De nieuwe zin is duidelijker dan "we help you upgrade". Je weet wat je krijgt: een link van $30. | Niets nodig. | klein |
| 2 | Een koper op Jinxxy moet mailen en wachten op een link. Dat voelt stroever dan één klik. | Zet erbij hoe snel je antwoordt, bijvoorbeeld "within 2 working days", als dat waar is. | klein |
| 3 | "Gumroad" wordt genoemd zonder uitleg. Een Jinxxy-koper kan zich afvragen of het veilig is. | Eén bijzin erbij, bijvoorbeeld "our other shop". | klein |

## Deel C: is het goed genoeg?
Alleen tekst gezien, geen beeld of spel. Er is geen blinde test nodig, want er is geen hoofdbeeld, omslag of thumbnail veranderd. Cijfers geef ik niet: een cijfer zonder het beste voorbeeld van een concurrent ernaast zou gokken zijn.

| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet beoordeeld | De wijziging is één zin tekst. Een winkelpagina vergelijken kan pas met de pagina zelf naast een concurrent. |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet beoordeeld | Dezelfde reden. |
| Zou Thijs er trots op zijn? | niet beoordeeld | Dezelfde reden. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
1. Keur `kit_makehuman.py` apart. De wijziging was te groot om mee te sturen. Bij live zetten blijft een keuring door een agent nodig. Kijk dan ook naar de licentie van de MakeHuman-onderdelen, de regelgrens en `architectuur.md`.
2. Zoek na of Jinxxy en ArtStation toestaan dat een productpagina naar Gumroad verwijst. Eerder liet de bouwer Gumroad-links juist weg omdat dit "GOK" was. De zin noemt nu Gumroad bij naam. Een nette weigering van Jinxxy zou de pagina kunnen afkeuren.
3. Zet het besluit van 10 dec ook in `organisatie/besluiten.md`, zodat het niet alleen in een plakbestand staat.
4. Voeg een reactietijd en een korte uitleg bij "Gumroad" toe (zie Deel C, rij 2 en 3).

---
Automatische keurder, model `claude-sonnet-5-5`, 20555 tokens in, 4063 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
