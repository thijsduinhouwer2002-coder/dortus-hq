# Keuring kopersreis telefoon blender-gewrichten, 30-11-2026, automatische keurder
Wat ik keurde: commit bf4a42d84 (`producten/blender-gewrichten/kopersreis-telefoon.md` plus zeven beelden, die ik niet kon zien)
Akkoord: ja

## Deel A: doet het wat beloofd is?
(Getoetst aan de opdracht in de commitregel: de kopersreis op de telefoon van sale-Short tot kassa, met issues #615 en #616.)

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De reis loopt van Short via /yt en Gumroad naar de kassa, met per stap wat de kijker ziet, het aantal tikken en de drempel. Er is niets betaald. | Feit (uit de tekst) | Hoog | Het document zelf. |
| 2 | De tikken kloppen intern: 5 tikken vanaf de Short (4 vanaf /yt), 13 tekens voor "dortus.com/yt", en 2 tikken vanaf /yt met de voorkeuzelink. | Feit (nagerekend) | Hoog | Niets nodig. |
| 3 | Alle uitspraken over wat op de schermen staat (prijs $14.25 in de kassa, knop op 566 tot 609 px, oude oranje omslag in de kassa) steunen op zeven beelden die ik niet kan bekijken. | Vermoeden | Midden | Zelf de beelden 1 tot 7 bekijken, vooral `5-kassa.jpg` en `7-option-kassa.jpg`. |
| 4 | De prijskloof is helder benoemd: /yt zegt $19, de Short belooft 25% off, en Gumroad komt pas op $14.25. Het verwijst naar het open issue #572. | Feit (volgens het document) | Midden | Een curl op dortus.com/yt na het samenvoegen van #572. |
| 5 | De nieuwe issues #615 en #616 worden genoemd, maar hun inhoud zit niet in deze wijziging. | Vermoeden | Midden | De twee issues openen en kijken of ze de stappen 3, 4, 5 en 8 dekken. |

## Deel B: houdt het zich aan onze regels?

| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is geen code en geen test aangepast, dus `architectuur.md` hoeft niet bij. Het bestand is kort (35 regels). | Feit | Hoog | Bestandsgrootte en architectuur |
| 2 | De cijfers dragen bijna overal GEZIEN of GOK. De doorklikkans (5 procent, 1 op 7) staat als GOK. Alleen "1.051 weergaven" en "7 bezoeken" hebben een bron. | Feit | Hoog | Cijfers met GEZIEN, DERDEN of GOK |
| 3 | Er staan geen persoonsgegevens, sleutels of wachtwoorden in. De kortingscode CYBER25 is publiek en staat in de winkelpagina. | Feit | Hoog | Geen persoonsgegevens |
| 4 | Geen AI-beeld of spelerstekst. De beelden zijn schermafbeeldingen van een echte reis. | Vermoeden (beelden niet gezien) | Midden | Geen AI-beeld op Steam, Hats-regel |

## Deel C: zou een gebruiker het leuk en fijn vinden?
(Het gaat hier om de reis die het document beschrijft, niet om het document.)

| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De kijker moet de beschrijving openen, van app wisselen en 13 tekens typen. Dat is de grootste drempel. | Een aanklikbare Related video onder de Short, of de link vooraan in de beschrijving. | Klein |
| 2 | De Short belooft 25% off, maar op /yt staat $19. | #572 samenvoegen voor de sale stopt, dinsdag 23:59. | Klein |
| 3 | De knop op /yt kiest geen optie. De proef met `?option=` bespaart 2 tikken. | Die link gebruiken, plus een utm erbij. Dat is #615. | Klein |
| 4 | "Choose an option" koopt niets, maar schuift alleen 572 px. Het Subscribe-blok neemt een derde van het eerste scherm. | Eerst een kaart voorkiezen en het Subscribe-blok lager zetten. Dat is #616. | Klein |
| 5 | De kassa toont een andere (oranje) omslag dan de winkelpagina (paars). | Dezelfde omslag overal, zodat de koper niet twijfelt. | Klein |

## Deel C: is het goed genoeg?
Niet van toepassing: dit is een intern onderzoeksbestand en geen beeld, winkeltekst of spel dat een klant ziet. Er zijn dus geen cijfers en geen blinde test nodig.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Iemand bekijkt de beelden 1 tot 7 met de Read-tool om bevinding A3 en B4 te bevestigen.
- Neem een tekstregel van wat de YouTube-speler laat zien. Stap 1 heeft nu geen beeld.
- Controleer of #615 en #616 de stappen 3, 4, 5 en 8 echt dekken.
- Noem bij "1.051 weergaven" en "7 bezoeken" in de tabel ook de bron (paginadata, stand.md), zodat het document op zichzelf leesbaar is.

---
Automatische keurder, model `claude-sonnet-5-5`, 20880 tokens in, 3428 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
