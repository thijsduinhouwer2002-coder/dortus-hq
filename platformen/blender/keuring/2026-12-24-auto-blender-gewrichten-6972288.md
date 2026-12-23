# Keuring schermproef wegwijs (Click Joints), 24-12-2026, automatische keurder
Wat ik keurde: commit 69722885c, bestand `producten/blender-gewrichten/e2e/scherm_wegwijs.py` (nieuw, 170 regels)
Akkoord: ja

## Deel A: doet het wat beloofd is?
De opdracht is het commitbericht: vier vastloopsituaties in een echt venster, met de oude en de nieuwe zip. Het ontwerp zelf verandert niet.

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Het script dekt de vier genoemde situaties: skelet gekozen na import, klik op het lijf met Convert to mm, model van losse stukken met Check mesh, en een tweede snede die geweigerd moet worden. | Feit | Hoog | Alleen de tekst gelezen. |
| 2 | Er staan geen controles in, alleen logregels en plaatjes. Of de tweede snede echt geweigerd wordt, blijkt alleen als iemand het plaatje bekijkt. | Feit | Hoog | Een `assert` op het resultaat van `plaats()` bij snede 2. Nu is het een "kan". |
| 3 | De klikplek voor de knie (11, -7, 28 mm op het voorbeeldfiguur) en het midden van de bounding box van het lijf zijn aannames. Ze kunnen naast het lijf of op een ander object vallen. | Vermoeden | Midden | De logregels "MUIS cursor" en "MUIS lijf gekozen" in de run, plus de plaatjes. |
| 4 | Dit script wordt hier niet gestart: er is geen workflow en er zijn geen "voor"- en "na"-plaatjes meegestuurd. Het hangt ook af van `scherm_basis` (met `args[1]` en `zip_pad`), dat niet in deze wijziging zit. | Vermoeden | Midden | Een groene run met plaatjes op tak `schermen`, en een blik op `scherm_basis.py`. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is geen bestaande test aangepast om te slagen. Het is een nieuw bestand. | Feit | Hoog | Tests niet aanpassen om te slagen |
| 2 | Het bestand is 170 regels. | Feit | Hoog | Onder ±400 regels |
| 3 | Er staan geen persoonsgegevens, sleutels of wachtwoorden in. | Feit | Hoog | Geen persoonsgegevens |
| 4 | `architectuur.md` is niet bijgewerkt. Voor een los proefscript is dat niet nodig, tenzij de e2e-map daar wordt beschreven. | Vermoeden | Laag | architectuur.md bijgewerkt |
| 5 | Geen cijfers voor de winkel, geen spelerstekst van Hats en geen AI-beeld of -geluid. | Feit | Hoog | Cijfers, Hats, Steam |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Een klant ziet dit script niet. De plaatjes zijn bedoeld voor ons eigen oordeel over de vastloopsituaties. Ik kan ze niet zien.

| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Het bestand zegt niets over hoe de plaatjes eruitzien. Daan of Iris moeten de paren voor en na naast elkaar bekijken voor een oordeel over helderheid van de melding en de tip. | Plaatjes voor en na meesturen of linken in het volgende bericht. | Klein |
| 2 | Stap 3 gebruikt de operator in plaats van een echte klik. Dat is zwakker dan de titel "echte muisklikken" doet vermoeden. | De titel of de docstring iets eerlijker maken. | Klein |

## Deel C: is het goed genoeg?
Niet van toepassing. Dit is een intern testscript en geen beeld, winkeltekst of product dat een klant als eerste ziet. De blinde test en de cijfers 1 tot 10 gelden hier dus niet. Ze gelden wel voor de plaatjes die hieruit komen, als die ooit in de winkel gaan.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Voeg `assert`s of een duidelijke FOUT-regel toe, zodat de run rood wordt als de tweede snede toch lukt of de klik het lijf mist (nu alleen logregels).
- Maak de map `UIT` aan als die niet bestaat, tenzij `scherm_basis` dat al doet.
- Corrigeer het commentaar bij stap 3 ("met de muis") en de docstring: Check mesh gaat via de operator.
- Stuur de plaatjes voor en na mee, zodat Daan of Iris ze kunnen keuren op duidelijkheid.

---
Automatische keurder, model `claude-sonnet-5-5`, 21999 tokens in, 3221 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
