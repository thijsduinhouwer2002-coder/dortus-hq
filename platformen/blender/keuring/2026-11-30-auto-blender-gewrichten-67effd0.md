# Keuring kopersreis Click Joints 0.1.3 naar de kassa van Pro (#677), 30-11-2026, automatische keurder
Wat ik keurde: commit 67effd034 (kopersreis-2026-12-01.md, reis2.py, xdo.py; de 15 schermfoto's heb ik niet gezien)
Akkoord: ja

Dit is onderzoekswerk en geen productcode. Mijn akkoord gaat over het verslag en de scripts. Ik heb de beelden niet gezien, dus de beweringen die erop rusten blijven bij mij vermoeden.

## Deel A: doet het wat beloofd is?
Opdracht: #677, de reis van een nieuwe gebruiker van de gratis zip naar de kassa van Pro, op telefoon en laptop.

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Het verslag dekt de opdracht: drie wegen naar de kassa met geteld aantal handelingen, prijs per plek, drempels met issuenummers en een vergelijking met de concurrent. De telling van weg B en C klopt met de opsomming in de tabel. | Feit (uit de tekst) | Hoog | n.v.t. |
| 2 | De bewering dat de kassa US$19 toont via Extensions en US$14.25 via dortus.com rust op schermfoto's. | Vermoeden | Midden | Foto's 4, 6 en 4-gumroad-kassa met Read bekijken: staat daar 19 en 14.25? |
| 3 | De bewering "Pro in Blender: 0 keer" (grep op de zip en schermfoto's) is aannemelijk. De grep zelf staat niet in de wijziging. | Vermoeden | Midden | Zip uitpakken en grep op "Pro", "Gumroad", "Superhive", "Upgrade" |
| 4 | Het verslag meldt zelf twee echte gebreken: Gumroad staat nog op 1.2.8 met een verouderde stap, en de Superhive-prijs van Lite klopt niet. Beide staan als nieuwe issues (#679, #680). | Feit (uit de tekst) | Hoog | n.v.t. |

## Deel B: houdt het zich aan onze regels?

| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | De cijfers dragen bijna overal een label (GEZIEN, GOK, DERDEN). Het label "KAART" bij "ma 08:50 nog 473" bestaat niet in het stelsel. | Feit | Hoog | Cijfers met GEZIEN/DERDEN/GOK (kan) |
| 2 | Er is geen productcode gewijzigd. `architectuur.md` en de tests hoeven dus niet mee te veranderen. Alle bestanden zijn kort, ruim onder 400 regels. | Feit | Hoog | Bestandsgrootte, architectuur.md |
| 3 | `reis2.py` roept `xdo.py` aan via een vast pad in een tijdelijke scratchpadmap van de bouwer, niet via de meegecommitte kopie. Het script is zo niet herhaalbaar. | Feit | Hoog | Herhaalbaarheid (kan) |
| 4 | Er staan geen sleutels, wachtwoorden of persoonsgegevens in de tekstbestanden. Het scratchpadpad met een sessie-id is geen persoonsgegeven. | Feit | Hoog | Geen persoonsgegevens |
| 5 | Schermfoto's van de Gumroad-kassa kunnen een ingelogd e-mailadres of betaalgegevens tonen. | Vermoeden | Laag | De 15 beelden bekijken op zulke velden |
| 6 | Er staat geen speler- of winkeltekst van Hats of AI-beeld op Steam in de wijziging. | Feit | Hoog | Regels Hats en Steam |

## Deel C: zou een gebruiker het leuk en fijn vinden?

| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Na de tik op Pro op dortus.com ziet de koper nog geen prijs of koopknop. De knop staat 2,6 tot 3 schermen lager (#679). Dat is voor de koper de grootste drempel in het verslag. | Prijs en koopknop in het eerste scherm van het Pro-blok | Klein |
| 2 | Wie via Extensions komt, betaalt US$19 in plaats van US$14.25, omdat de kale Gumroad-link de code niet toepast. | De link met de code of de korting erin gebruiken (hoort bij #584) | Klein |
| 3 | De Website-link in Blender heeft geen utm, dus de weg van Blender tot kassa is niet meetbaar (#639). | Een utm per plek toevoegen | Klein |

## Deel C: is het goed genoeg?
Niet van toepassing. Er is geen beeld, video, winkeltekst, spel of site veranderd die een klant ziet, en de schermfoto's zijn intern werkmateriaal. Daarom geen cijfers en geen blinde test.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Controleer de 15 schermfoto's op een zichtbaar e-mailadres of betaalgegevens in de Gumroad-kassa (deel B, rij 5).
- Laat `reis2.py` het meegecommitte `xdo.py` aanroepen en haal de dode `n == 3.5`-tak en de lege lussen weg (deel B, rij 3).
- Vervang het label "KAART" door GEZIEN of GOK.
- Zet de grep op de zip als regel in het verslag, zodat "Pro: 0 keer" herhaalbaar is.
- Geef het bestand dezelfde datum als de titel: het heet 2026-12-01 maar de reis is van 30 november.

---
Automatische keurder, model `claude-sonnet-5-5`, 25560 tokens in, 4553 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
