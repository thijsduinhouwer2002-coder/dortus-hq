# Keuring kopersreis vanuit Short (#557), 29-11-2026 18:44 NL, automatische keurder
Wat ik keurde: commit 1e19b38a1, bestand `producten/blender-gewrichten/keuring-iris/2026-11-30-reis-short.md` (het beeldbestand `...-beelden.jpg` is niet meegestuurd en dus niet bekeken)
Akkoord: ja

## Deel A: doet het wat beloofd is?
De opdracht is de commit-titel: een kopersreis vanuit een Short met drie drempels (geen gerelateerde video, film zonder sale, landing zonder korting).

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Alle drie de genoemde drempels staan er, elk met een eigen "Wie" en een verwijzing naar een issue of de opmerking dat er geen issue is. De reis is per Short en per apparaat in tikken uitgeschreven. | Feit | Hoog | Het document zelf, onder "De 3 zwaarste drempels". |
| 2 | Er is een cijfer voor de reis (2 van 10) en een lijst van wat een 8 vraagt. Het cijfer is zelf als GOK gemarkeerd. | Feit | Hoog | Het document, onder "Wat ontbreekt voor een 8". |
| 3 | De bewering dat er geen gerelateerde video onder de Short hangt en dat de links niet aanklikbaar zijn, komt uit paginadata via curl. Er is geen schermafdruk van de live speler. | Vermoeden | Midden | Een schermafdruk van de speler, of dezelfde curl-uitvoer. |
| 4 | De bewering "nergens in de film korting, prijs of winkel" rust op het beeldbestand, dat ik niet kon openen. | Vermoeden | Midden | Het jpg met de beelden per 2 seconden. |
| 5 | Het document vindt zelf een tegenspraak: de hoofdchat zet de Click Cuts-video bij de Pro-Short, terwijl 4-3l3MZZWPc (Pro) erbij hoort. Dit is een bruikbare vondst. | Feit (volgens het document) | Midden | `berichten/hoofdchat.md`, punt 3 van de lijst. |

## Deel B: houdt het zich aan onze regels?

| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Het bestand is 59 regels, ruim onder de 400. Er is geen code gewijzigd, dus geen tests en geen `architectuur.md` om bij te werken. | Feit | Hoog | Bestanden onder ±400 regels, tests, architectuur.md |
| 2 | Cijfers dragen meestal GEZIEN of GOK, bijvoorbeeld "GEZIEN, paginadata 18:45" en "GOK, mijn oordeel". Een paar cijfers (13 tekens typen, 61 tekens Gumroad-link) hebben geen eigen label, maar staan onder een kop die ze dekt. | Feit | Midden | Cijfers met GEZIEN/DERDEN/GOK |
| 3 | Het document noemt een Gumroad-verkoopadres (`duinhouwer8.gumroad.com/...`) en het kanaal @Dortusapps. Dat zijn openbare winkel- en kanaaladressen, geen sleutel of wachtwoord. Ik zie geen persoonsgegevens. | Feit | Midden | Geen persoonsgegevens |
| 4 | Het document claimt geen AI-beeld of -geluid op Steam. Het raakt Hats niet. | Feit | Hoog | Steam- en Hats-regels niet van toepassing |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Niet van toepassing. Dit is een intern keuringsdocument, geen beeld, spel of winkeltekst voor een klant. De kopersreis die het beschrijft kan ik niet spelen of zien.

## Deel C: is het goed genoeg?
Niet van toepassing, want er is geen klantbeeld en geen blinde test nodig. De cijfers 1 tot 10 voor "top uit" en "trots" geef ik niet. Het eigen cijfer van Iris voor de reis (2 van 10) gaat over de reis, niet over dit document.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Voeg een schermafdruk van de live speler toe, of de curl-uitvoer als bijlage. Dan is "geen gerelateerde video" een feit in plaats van een vermoeden.
- Zorg dat het meegestuurde beeldbestand te openen is voor een volgende keuring.
- Zet GEZIEN of GOK ook bij de tikken- en tekencijfers (13 en 61 tekens).
- De bestandsnaam zegt 30 november terwijl het document zondag 29 november is geschreven. Maak dat gelijk.
- Zet de tegenspraak over de gerelateerde video in `berichten/hoofdchat.md` ook als eigen punt of issue. Nu staat die alleen verstopt in dit document.

---
Automatische keurder, model `claude-sonnet-5-5`, 21085 tokens in, 3489 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
