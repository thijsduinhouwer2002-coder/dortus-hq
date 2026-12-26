# Keuring blender-gewrichten keuring Click Joints Pro 1.2.32, 26-12-2026, automatische keurder
Wat ik keurde: commit 9130c3e8d, bestand `producten/blender-gewrichten/keuring/1.2.32/keuring.md` (alleen dit bestand, geen code)
Akkoord: nee

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De opdracht (`ontwerp.md`) vraagt om een controle die klopt: een goed gewricht mag niet worden geweigerd. De keuring meldt zelf dat 1.2.32 bij de schouder van de robot 12 van 75 plaatsingen weigert die 1.2.31 goed snijdt, en dat 8 daarvan onterecht zijn. | feit (volgens de keuring, ik kan het niet nameten) | midden | De logs `t8_*.txt`, `t9.log` en `an9.log` en een herhaling op de robot. |
| 2 | De keuring beweert dat het tweede gewricht op deel B nu op de cursor komt, in 40 gevallen op 5.3.0, tegen 10 keer ernaast en 30 keer niets in 1.2.31. Dat is een sterke verbetering als het klopt. | vermoeden (alleen tekst) | midden | `t1w_32.log` en `t1w_31.log` in de repo. |
| 3 | De uitleg zou volledig leesbaar zijn en de stappen zouden blijven staan. Ik zie geen beeld, alleen bestandsnamen. | vermoeden | laag | De beelden `v32_53_na_knie.png` en `k32_53d_na_klik.png`, met Read bekeken. |
| 4 | Een deel van het bewijs staat in `/tmp/v/` en in logbestanden die niet in deze commit zitten. Ik kan niets nalezen. | feit | hoog | De logs en beelden meecommitten, of een link naar de run. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Bestanden boven de 400 regels: rig.py 1659, gewricht.py 632, scharnier.py 580, gesloten.py 578, een_lid.py 539. De keuring noemt ze maar beoordeelt ze niet. | feit | hoog | Bestanden onder ±400 regels. Alleen een kan, want het lijkt van vóór deze wijziging. |
| 2 | Dit is een test aanpassen. De keuring zegt dat `knie_eind` strenger is en dat `benen_vast` de nieuwe tekst volgt, maar ik zie geen diff om dat te checken. De vingerafdrukken in `toets_zips` zijn vernieuwd. | vermoeden | midden | Tests niet aangepast om te slagen. |
| 3 | Of `architectuur.md` is bijgewerkt voor de nieuwe punten in `een_lid.py`, staat nergens. | vermoeden | laag | architectuur.md bijgewerkt. |
| 4 | Persoonsgegevens, sleutels of wachtwoorden: niets gezien in dit bestand. Geen cijfers zonder bron nodig. | feit | hoog | Geen persoonsgegevens. |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | De knop Knee staat onderaan het paneel, maar de stappen verschijnen bovenaan. De keuring noemt dit zelf (kan 2). Na de klik moet je omhoog scrollen. | De stappen of een verwijzing naar de plek bij de knop zetten. | klein |
| 2 | "Turn each thigh 10-15° outward" vraagt kennis van Pose Mode. Een beginner haakt hier af. | Een korte stap-voor-stap of een knop die dat zelf doet. | midden |
| 3 | Een goed gewricht bij de schouder wordt geweigerd. Een koper ziet dat als stroef en onbetrouwbaar. | Zie moet 2. | midden |

## Deel C: is het goed genoeg?
De keuring heeft deze tabel niet. Het cijfer "8 van 10 voor beter dan 1.2.31" is een andere vraag dan de drie vragen van het formulier. De bouwer heeft ook niets naast het beste voorbeeld van een concurrent gelegd. Ik zie geen beeld en kan zelf geen cijfer geven.
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet te geven | Alleen tekst. Er is geen vergelijking met Cleave of Cut Flex. |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet te geven | Zelfde reden. |
| Zou Thijs er trots op zijn? | niet te geven | Zelfde reden. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
1. Het formulier is niet af. Deel C ("is het goed genoeg") met de drie cijfers en een vergelijking met een concurrent ontbreekt, terwijl de uitleg en de meldingen klantzichtbaar zijn. Vul het aan, of schrijf per vraag waarom het niet van toepassing is.
2. De keuring zegt "Akkoord: ja" terwijl ze een echte achteruitgang vindt. 12 van 75 plaatsingen bij de schouder worden geweigerd die 1.2.31 goed plaatst, en 8 daarvan onterecht. Dat is 16% van de gevallen op een betaald onderdeel, en de keurder raadt zelf aan het voor de uitgave te bekijken. Dat past niet bij een ja. Laat de bouwer het oplossen (het vermoeden is het grotere omhulsel in `_huid_punten` en `_kom_punten`), of laat Thijs of Daan het uitdrukkelijk accepteren en leg dat vast.

**Kan**
1. Zet de bewijsbestanden (logs en beelden) in de repo of link naar de run, zodat ze nagelopen kunnen worden.
2. Bestanden boven 400 regels: een plan om `rig.py` (1659) te splitsen.
3. Noem in de keuring of `architectuur.md` is bijgewerkt.
4. Het is nog niet getoetst op een echt figuur met een tweede gewricht, op 5.2.3, op Windows of op macOS. Dat staat al eerlijk onder "Niet gecontroleerd". Zet het op de lijst voor Daan of Iris.
5. Het formaat van de kop wijkt af van het formulier ("Cijfer" staat tussen de kop en de delen). Dat is smaak.

---
Automatische keurder, model `claude-sonnet-5-5`, 22292 tokens in, 4282 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
