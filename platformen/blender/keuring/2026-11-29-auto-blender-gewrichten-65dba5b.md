# Keuring plakkaart Pro 1.2.10, 29-11-2026, automatische keurder
Wat ik keurde: commit 65dba5b8c, bestand `producten/blender-gewrichten/winkel/plak-1.2.10.md` (alleen tekst, geen code)
Akkoord: ja

## Deel A: doet het wat beloofd is?
De opdracht is hier: de kan-punten van Daan (#450) en de kan van de keurder verwerken in de plakkaart. De add-on zelf is niet gewijzigd.

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Bovenaan staat nu de deadline "uiterlijk di 1 dec 20:00 NL plakken", met de reden: de zip verloopt di 1 dec 22:40 NL en dan moet eerst een verse e2e. | Feit (in de diff) | Hoog | n.v.t. |
| 2 | Bij de release-regel staat nu: plak je op ma 30 nov, zet dan "30 Nov 2026" zoals in 2a. De datum is dus bij Gumroad en Superhive gelijk. | Feit | Hoog | n.v.t. |
| 3 | In 3b is de zin over de Overview in gewone woorden herschreven (eerst wat de add-on doet, release-notes onderaan). | Feit | Hoog | n.v.t. |
| 4 | De verloopdatum van de zip (di 1 dec 22:40) klopt met 3 dagen na de e2e-run van 28 nov ±22:40. Ik kan de bewaartermijn van de run niet zien. | Vermoeden | Midden | Retentie van run 46190992288 in de workflow of in GitHub Actions |
| 5 | De regel "Daan ja 8 op de tekst (#450)" is een bewering van de maker. In het meegestuurde ontwerp.md staat nog geen akkoord voor 1.2.10, alleen voor 1.2.8. | Vermoeden | Midden | Een regel "Akkoord: ja ... Pro 1.2.10" in ontwerp.md of het bericht van Daan |

## Deel B: houdt het zich aan onze regels?

| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen testwijziging, geen code. Het bestand is klein (±100 regels). | Feit | Hoog | Tests en 400 regels |
| 2 | `architectuur.md` hoeft niet bij, want er is geen codewijziging. | Feit | Hoog | Architectuur bijgewerkt |
| 3 | In de diff staan geen persoonsgegevens, sleutels of wachtwoorden. | Feit | Hoog | Geen persoonsgegevens |
| 4 | Cijfers en claims zijn gemarkeerd (GOK bij het effect op verkoop, GEZIEN bij de kopersreis). De tekst zegt nergens "print tested" of AI. | Feit | Hoog | GEZIEN/DERDEN/GOK, geen AI-claims |
| 5 | Het stand-regeltje zegt "29 nov ±00:20 NL", terwijl deze keuring om 00:10 NL is. Het is waarschijnlijk een afgeronde tijd. | Vermoeden | Laag | Eerlijke tijdsaanduiding |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Er is niets te zien of te spelen. De kaart is voor de hoofdchat, niet voor een koper.

| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De kaart is nu duidelijk voor wie hem plakt: deadline bovenaan, een vaste datumregel en gewone zinnen. | n.v.t. | klein |
| 2 | De release-regel noemt "Shoulder, Hip and Neck work right after Shift + right click" en "Wrong unit sizes now read in plain numbers". Dat is begrijpelijk voor een koper. Of het in de echte add-on zo werkt, kan ik uit tekst niet zien. | Een scherm of e2e-regel van de schouder na Shift + rechtsklik erbij zetten als bewijs | klein |

## Deel C: is het goed genoeg?
Dit is een interne plakkaart. Ik kan geen cijfers geven en heb geen concurrentvoorbeeld ernaast gelegd. Het beeld en de blinde test zijn hier niet aan de orde. De winkeltekst zelf kreeg volgens de maker een 8 van Daan (zie A5, nog niet bevestigd).

| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit? | niet te geven | Alleen tekst in een werkbestand, geen klantbeeld |
| Zou ik het kopen op basis hiervan? | niet te geven | Niet vergeleken met een concurrent |
| Zou Thijs er trots op zijn? | niet te geven | Interne kaart |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Zet vóór het plakken een "Akkoord: ja" van Daan voor Pro 1.2.10 in ontwerp.md, zodat A5 een feit wordt.
- Controleer de bewaartermijn van de e2e-zip, zodat de deadline van di 1 dec 22:40 een feit is.
- Zet bij het stand-regeltje een echte tijd in plaats van een afgeronde.

---
Automatische keurder, model `claude-sonnet-5-5`, 19191 tokens in, 3403 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
