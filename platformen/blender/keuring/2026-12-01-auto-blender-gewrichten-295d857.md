# Keuring plakkaart na sale (blender-gewrichten), 01-12-2026, automatische keurder
Wat ik keurde: commit 295d85702 (a789f44..295d857), bestand `producten/blender-gewrichten/winkel/plak-na-sale-2dec.md`
Akkoord: ja

## Deel A: doet het wat beloofd is?
Ik heb alleen de diff gezien, niet het hele bestand. De opdracht is hier een plakkaart voor na de sale, geen productwijziging.

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De lijst met 8 filmpjes klopt in aantal: 7 ID's in de zin plus 65JiRlDupNc apart genoemd. Ervoor stonden er ook 8. | Feit | Hoog | n.v.t. (geteld in de diff) |
| 2 | Er staat nu dat 65JiRlDupNc geen punt na CYBER25 heeft maar " at dortus.com/yt.", met de tip om op "with code CYBER25" te zoeken en de hele regel te verwijderen. Dat is een bruikbare aanwijzing. | Vermoeden | Midden | De beschrijving van dat filmpje bekijken. De diff noemt RSS van 04:12 als bron, maar die regel zelf staat niet in de diff. |
| 3 | Nieuwe regel: de oude wachtrijbestanden van 27 en 28 nov (`*-sale-*`, `tiktok-pro-cyber25`) zijn al geplaatst en gaan niet opnieuw. Dat voorkomt dubbel plaatsen met een verlopen code. | Vermoeden | Midden | `ls marketing/wachtrij/` en de postgeschiedenis. Dat "al geplaatst" waar is, zie ik niet in de tekst. |
| 4 | Het commitbericht zegt dat Daans punten erin staan en dat de kaart klaar is om te plakken. Welke punten Daan noemde zie ik niet, dus ik kan niet nagaan of ze allemaal verwerkt zijn. | Vermoeden | Laag | Daans bericht naast het bestand leggen. |

## Deel B: houdt het zich aan onze regels?

| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Alleen een markdownbestand gewijzigd. Geen tests, geen code, ver onder 400 regels. | Feit | Hoog | Tests niet aangepast, bestandsgrootte |
| 2 | `architectuur.md` hoeft niet bij te werken: er is geen code of structuur veranderd. | Feit | Hoog | architectuur.md bijgewerkt |
| 3 | Geen persoonsgegevens, sleutels of wachtwoorden in de wijziging. De kortingscode CYBER25 is een publieke winkelcode. | Feit | Hoog | Geen persoonsgegevens |
| 4 | Het rekenwerk klopt: 25% korting op $19 is $14,25. De bron staat erbij ("GEZIEN, RSS 04:12"). | Feit | Hoog | Cijfers met GEZIEN/DERDEN/GOK |
| 5 | Geen spelerstekst van Hats, geen AI-beeld of -geluid. | Feit | Hoog | Hats en Steam-regels |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Niet van toepassing: dit is een intern plakkaartje en geen product dat een klant ziet of speelt.

| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Geen. | n.v.t. | n.v.t. |

## Deel C: is het goed genoeg?
Niet van toepassing: geen beeld, video, winkeltekst, spel of site voor klanten, dus geen cijfers en geen blinde test nodig. Wat in de YouTube-beschrijvingen terechtkomt, zit nog niet in deze wijziging.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Kijk voor het plakken nog even in de echte beschrijving van 65JiRlDupNc. De opmerking over "at dortus.com/yt." komt uit RSS van 04:12 en kan sindsdien veranderd zijn.
- Leg Daans punten naast het bestand om te zien dat er niets ontbreekt (A4). Ik kon dat niet nagaan.
- Zet bij "al geplaatst" in de nieuwe regel kort hoe dat vastgesteld is (GEZIEN of GOK), dan weet de volgende dat het geen aanname is.

---
Automatische keurder, model `claude-sonnet-5-5`, 18672 tokens in, 2942 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
