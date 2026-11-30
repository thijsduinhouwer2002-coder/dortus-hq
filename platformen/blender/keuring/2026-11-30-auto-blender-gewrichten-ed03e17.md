# Keuring Click Joints beschrijving Extensions (#584), 30-11-2026, automatische keurder
Wat ik keurde: commit ed03e1774, bestanden `winkel/plak-beschrijving-584.md` en `winkel/controle-beschrijving-584.sh`
Akkoord: ja

## Deel A: doet het wat beloofd is?
Getoetst aan ontwerp.md (gratis versie toont alleen gratis functies, ToS 6.2) en aan de plakkaart zelf (Pro-blok eruit, alleen de steunzin met Gumroad-link erin).

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De nieuwe tekst noemt alleen gratis functies: bereik in graden, kogel en pen, Auto, speling, uit elkaar, Make watertight, STL en 3MF. Schouders, scharnieren en de Fit test strip staan er niet meer in. | Feit (uit de tekst) | Hoog | De live pagina na het plakken, via de controle in het script. |
| 2 | Het ontwerp zegt "geen verwijzing naar de betaalde versie (regels 3.3, 3.10, 6.1)". De steunzin noemt nu bij naam "Click Joints Pro" met een koop-link. | Vermoeden | Midden | De steunzin van `platformen/blender/verwijzing-pro.md` (22 nov) en een lezing van die regels. Dit is wel een grote stap naar regel 6.2, want de commerciële functies worden niet meer getoond. |
| 3 | Het script zoekt de beschrijving met `<p>Turn a sculpt` tot `ext-detail-changelog`. Verandert de opmaak van de pagina, dan geeft het "FOUT: beschrijving niet gevonden" en niet een vals "ALLES GOED". | Feit (uit de code) | Hoog | Eén echte run na het plakken. |
| 4 | De claim dat de Gumroad-link 200 geeft en dat er 470 downloads zijn, staat als GEZIEN in de plakkaart. Ik kan die niet nagaan. | Vermoeden | Laag | Zelf `curl -sI` op de link en de downloadteller op de pagina. |
| 5 | Het script is niet gedraaid: de beschrijving staat pas live na de stappen van Thijs. Dit werk is dus een plan en een toets, nog geen uitkomst. | Feit | Hoog | `ALLES GOED` als uitvoer na het plakken. |

## Deel B: houdt het zich aan onze regels?

| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is geen test aangepast en geen productcode gewijzigd. Alleen een plakkaart en een controlescript. | Feit | Hoog | Tests niet aangepast om te slagen |
| 2 | Beide bestanden zijn ruim onder de 400 regels (25 en 45). | Feit | Hoog | Bestanden onder ±400 regels |
| 3 | `architectuur.md` hoeft niet bij, want de add-on verandert niet. | Feit | Hoog | architectuur.md bijgewerkt |
| 4 | Er staat in `plak-beschrijving-584.md` een supportmailadres. Het is een zakelijk adres dat al live staat. Geen sleutels of wachtwoorden. | Feit | Hoog | Geen persoonsgegevens |
| 5 | De cijfers en bronnen zijn gelabeld: de ToS-tekst als DERDEN met datum, 470 downloads en de live HTML als GEZIEN, de kostenafweging als GOK. | Feit | Hoog | Cijfers met GEZIEN/DERDEN/GOK |
| 6 | Het script test de oude zin "stays free" en de koplijn "Click Joints Pro" niet. De zin "This free add-on stays free" zou dus ongemerkt kunnen blijven staan. De check op "superhivemarket.com" vangt wel de oude Superhive-link. | Vermoeden | Midden | Controle moet echt iets bewijzen |

## Deel C: is het goed genoeg?
Dit is winkeltekst, geen beeld, dus de blinde test geldt niet. Ik kan de live pagina en de concurrent niet naast elkaar leggen, dus ik geef geen cijfers. Een cijfer zou een gok zijn.

| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | Geen cijfer | Alleen tekst te lezen. De tekst is kort, begint met wat je krijgt en heeft een duidelijke lijst. Vergelijking met Cleave of SnapSplit moet Daan of Iris doen. |
| Zou ik het zelf kopen of bekijken op basis van dit? | Geen cijfer | Niet te beoordelen zonder de pagina te zien. |
| Zou Thijs er trots op zijn? | Geen cijfer | Idem. |

Voor de speler of koper:

| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De tekst is lang voor een eerste blik, met vier alinea's voor de lijst. | Eerst de lijst of één zin met het bereik in graden, daarna de uitleg. | Klein |
| 2 | De steunzin ("support development by buying") is zachter dan een gewone koop-oproep, maar lezers zien de Pro-naam wel. | De zin één keer testen op klikken, met de `utm_source` die er al in zit. | Klein |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Leg vast welke regel (3.3, 3.10, 6.1 of 6.2) de steunzin met de Pro-naam toestaat, en zet dat in `verwijzing-pro.md`. Het ontwerp zegt nu "geen verwijzing naar de betaalde versie".
- Laat het script ook controleren dat "Click Joints Pro" precies één keer voorkomt en dat "Superhive" nul keer voorkomt.
- Laat Daan of Iris de pagina na het plakken naast een concurrent leggen, voor de cijfers van deel C.
- Draai het script na het plakken en zet de uitvoer (`ALLES GOED`) in #584, voordat het punt dicht gaat.

---
Automatische keurder, model `claude-sonnet-5-5`, 20613 tokens in, 5441 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
