# Keuring bedankmail Click Cuts aan [naam bij Thijs], 14 dec 2026, keurder (agent)
Wat ik keurde: commercie/plaatsrij/2026-12-14-bedank-click-cuts.md (onderwerp en tekst, plus de notities erboven)
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Kort en reply-first: bedanken, dan de vraag wat hij wil splitsen en of het lekker loopt, dan aanbod om te helpen als het niet past. Precies de drie delen uit de opdracht. | Feit | hoog | Tekst zelf gelezen |
| A2 | Eén open vraag: formeel zijn het drie vraagtekens ("What are you planning to split? A helmet, a prop, something else? And is it going smoothly so far?"), maar het is de ene vraag uit de opdracht (wat splitsen, en loopt het) met twee voorbeelden. Dat leest licht en niet als vragenlijst. | Feit | hoog | Tekst |
| A3 | Geen vraag om een review, geen Click Joints, geen links, geen upsell. | Feit | hoog | Tekst gelezen |
| A4 | Engels, 58 woorden van aanhef tot ondertekening (zelf nageteld met wc -w), onder de 70. Ondertekend "Thijs / Dortus (dortus.com)". | Feit | hoog | wc -w gaf 58 |
| A5 | Eerlijk: geen bewering dat wij printten of dat iets klikt. Het enige wat de mail over het product zegt is "split", en dat doet Click Cuts. Helm en prop als voorbeeld passen bij 1.1.21 (dunne wanden van helmen krijgen pinnen) en 1.1.20 (Rods voor lange props) in producten/blender-splitser/CHANGELOG.md; Gumroad heeft 1.1.21 (commercie/geplaatst.md, 9 dec 00:42, GEZIEN). | Feit | hoog | CHANGELOG en geplaatst.md gelezen |
| A6 | Verzendtijd ma 14 dec 16:00 NL, land onbekend, met uitleg (middag Europa, 10:00 VS-oost). Klopt met de opdracht. | Feit | hoog | Notitie in bestand |
| A7 | Adres: "staat bij Thijs, Gumroad /customers" met de rij ('13 dec, 2:42 p.m.', Click Cuts, $11,40) om hem terug te vinden. Alleen de voornaam staat in de repo. | Feit | hoog | Bestand gelezen |
| A8 | Datum van de verkoop: het bestand zegt 13 dec, geplaatst.md regel 693 zegt "14 dec 23:54" maar de correctieregel van commit 9e816822 zegt 13 dec 23:54. Het bestand volgt de correctie, goed. | Feit | hoog | git show 9e816822 |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen achternaam, geen mailadres, geen land als feit. `python3 organisatie/controle/check.py`: "Controle openbare repo: OK". | Feit | hoog | Regel 2 |
| B2 | Het gokje over Oekraïne en landkorting staat netjes als GOK gemarkeerd en zit niet in de mail. Het bedrag $11,40 staat in geplaatst.md als GEZIEN. | Feit | hoog | Regel 5 |
| B3 | "Gumroad vraagt zelf na 5 dagen" om een beoordeling staat zonder bron in de notities. Het is een interne notitie, niet in de mail, dus geen blokkade. | Vermoeden | midden | Regel 5 (GEZIEN/DERDEN/GOK) |
| B4 | Geen gedachtestreepjes (en- of em-streepje) in het bestand, met een script nagekeken. Nederlandse notities in gewone woorden. | Feit | hoog | Regel 8 |
| B5 | Niets verstuurd, versturen ligt bij de hoofdchat vanaf thijs@dortus.com. Click Cuts staat in de vriezer, maar een bedankje aan een bestaande koper is geen promotie. | Feit | hoog | Regel 4, vriezer |

## Deel C: zou een koper het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Klinkt als een mens: korte zinnen, concrete voorbeelden (helm, prop) die laten zien dat de afzender weet waarvoor mensen dit kopen. Geen sjabloonzinnen als "We hope this email finds you well" of "Don't hesitate to reach out". | Niets nodig | |
| C2 | "it made my day" is warm maar een veelgebruikte zin; voor een kleine maker na een verkoop wel geloofwaardig. | Mag blijven | klein |
| C3 | "just reply to this mail": moedertaalsprekers zeggen eerder "this email" of gewoon "just reply". Klein, niet fout. | "just reply and I'll help you sort it out" | klein |
| C4 | "is it going smoothly so far?" gaat ervan uit dat hij al begonnen is; als hij nog niets deed is de vraag ervoor ook beantwoordbaar, dus prima. | Niets nodig | |
| C5 | Onderwerp "Thanks for getting Click Cuts" is persoonlijk en duidelijk, niet als nieuwsbrief. | Niets nodig | |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste? | 8 | Vergeleken met de bekende reply-first bedankmails van kleine makers (één persoonlijke vraag, geen links, eigen naam): dit is dezelfde vorm, kort en zonder verkoop. |
| Zou ik als koper antwoorden op basis van dit? | 8 | De vraag is makkelijk in één zin te beantwoorden ("a helmet") en het hulpaanbod is concreet. |
| Zou Thijs er trots op zijn? | 9 | Persoonlijk, eerlijk, niets beloofd wat niet getest is, onder zijn naam goed te verdedigen. |

Geen cijfer onder 8: akkoord ja.

## Moet
- Geen.

## Kan
- C3: "just reply to this mail and I'll help" wordt "just reply and I'll help" (of "this email"); natuurlijker Engels.
- B3: bij de notitie "Gumroad vraagt zelf na 5 dagen" een bron zetten of GOK erbij schrijven.
