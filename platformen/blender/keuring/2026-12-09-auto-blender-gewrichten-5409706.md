# Keuring plak-1.2.20 (blender-gewrichten), 09-12-2026, automatische keurder
Wat ik keurde: commit 54097068e, bestand `producten/blender-gewrichten/winkel/plak-1.2.20.md` (alleen tekst, vier regels gewijzigd)
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De wijziging verwerkt de kan-punten van de vorige keuring: de bewijsregel voor 1.2.19 live, een soepelere Superhive-zin en in de BOOTH-zin 腕の軸 vervangen door 部位の軸. | Feit | Hoog | De diff zelf. |
| 2 | "Live: GEZIEN met curl op 9 dec, Gumroad 2 keer en BOOTH 8 keer 'Version 1.2.19'" kan ik uit de tekst niet narekenen. Het is een beschrijving van een meting, niet de meting. | Vermoeden | Midden | Het curl-log of het bericht van kapitein Click Joints met de tellingen. |
| 3 | 部位 (deel van het lichaam) past beter bij "limb" dan 腕 (arm). Dat klopt ook voor een been of een andere ledemaat. | Vermoeden | Midden | Een Japanstalige lezer. De kaart zegt zelf dat SCHARNIER dit nakijkt. |
| 4 | De Superhive-zin "you can now place a hinge on a limb that is already bent" is duidelijk en belooft niets extra's ten opzichte van het update-log (MakeHuman, 300 mm). | Feit | Hoog | De regel zelf. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is geen code of test gewijzigd, dus er is ook geen test aangepast om te slagen. | Feit | Hoog | Tests niet aanpassen om te slagen |
| 2 | Het bestand is klein. Er is geen architectuurwijziging, dus `architectuur.md` hoeft niet bij. | Feit | Hoog | Bestanden onder ±400 regels, architectuur bijgewerkt |
| 3 | De claim over "live" staat nu als GEZIEN met de methode (curl) en de datum. Dat is beter dan eerst. | Feit | Hoog | Cijfers met GEZIEN/DERDEN/GOK |
| 4 | De kaart zegt "e2e is groen (zie onderaan)". Dat stuk zit niet in de diff, dus ik kan het niet nalopen. | Vermoeden | Laag | Zou bevestigd worden door de e2e-run onderaan het bestand. |
| 5 | Er staan geen persoonsgegevens of sleutels in de wijziging. De Japanse tekst is een winkeltekst door een mens of agent, niet door AI gemaakt beeld of geluid. | Feit | Hoog | Geen persoonsgegevens, geen AI-beeld of -geluid op Steam |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Er is niets te zien of te spelen. Alleen winkeltekst op een interne plakkaart is gewijzigd. | Niets nodig. | klein |
| 2 | De Superhive-zin met "Place hinge:" voorop leest sneller dan de vorige zin. | Niets nodig. | klein |

## Deel C: is het goed genoeg?
Geen nieuw beeld voor een klant, dus de blinde test is hier niet aan de orde. Een cijfer 1 tot 10 en een vergelijking met de beste concurrent kan ik uit alleen tekst niet eerlijk geven. Ik vul ze daarom niet in. Dat blokkeert dit akkoord niet, omdat de wijziging alleen instructies voor het plakken aanpast. De kwaliteit van de uitgave zelf beoordeelt de keuring van 1.2.20.

| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet te geven | Alleen tekst, geen beeld, geen vergelijking mogelijk. |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet te geven | Zelfde reden. |
| Zou Thijs er trots op zijn? | niet te geven | Zelfde reden. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** niets.

**Kan:**
- Zet het curl-log of de tellingen (Gumroad 2, BOOTH 8) erbij, zodat de GEZIEN-claim nagelopen kan worden.
- Laat SCHARNIER de Japanse zin (部位の軸) nakijken, zoals de kaart al vraagt.
- Controleer vóór het plakken dat de e2e-run onderaan het bestand echt groen is. Die regel zat niet in de diff.

---
Automatische keurder, model `claude-sonnet-5-5`, 20466 tokens in, 2934 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
