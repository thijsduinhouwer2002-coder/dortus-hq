# Keuring blender-gewrichten, plakkaart Blendkit Pro, 02-12-2026, automatische keurder
Wat ik keurde: commit 9f48274 (23df6e0..9f48274), bestanden `KAART.md` en `winkel/plak-blendkit-pro.md`
Akkoord: ja

Dit akkoord geldt alleen voor de tekst van de plakkaart. Het hoofdbeeld en de andere beelden zijn niet meegestuurd. Daan moet ze nog keuren voordat er geplakt wordt, zoals de kaart zelf zegt.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De kaart beschrijft Pro 1.2.12 als For Sale voor $19 met tien blokken, een controlelijst en een duidelijke wachtstatus. KAART.md zegt hetzelfde. | Feit | hoog | Gelezen in de diff. |
| 2 | De kaart zegt dat elke zin uit de live Gumroad-tekst of uit `e2e/test_betaald.py` komt. Die bronnen zitten niet in de wijziging. | Vermoeden | midden | `curl` op de Gumroad-pagina en het log van run 46240987322. |
| 3 | Zes van de acht genoemde botnamen (Auto-Rig Pro, Unreal, Character Creator, VRoid, Biped, Daz) komen alleen uit de namenlijst in de code. Alleen Rigify en Mixamo zijn in de e2e getoetst. Blendkit eist dat de add-on alles kan wat de beschrijving claimt. | Feit (de kaart zegt het zelf) | hoog | Een proef met een echte rig per naam, of de zin beperken tot de getoetste. |
| 4 | De prijslogica spreekt zichzelf tegen. Extra korting wordt geweigerd omdat Blendkit dan goedkoper zou zijn dan Gumroad en Superhive. Maar de 15% van Blendkit zelf geeft kopers al $16,15 tegen $19 elders. | Feit (rekenwerk) | hoog | Of de maker die 15% kan uitzetten, of dat hij voor alle makers geldt. |
| 5 | De raming van ongeveer $13 per verkoop klopt rekenkundig ($14,25 min $0,76 min $0,50). Het is onzeker of de 15% korting van het deel van de maker afgaat. | Vermoeden | midden | Een eerste uitbetaling, of de uitbetalingstekst van Blendkit. |
| 6 | Er is rekening gehouden met een conflict op het extensie-id (gratis en Pro hebben dezelfde `click_joints`). Of Blendkit dat weigert is niet te zien. | Vermoeden | laag | De upload zelf. |
| 7 | De zip-gelijkheid (`GELIJK aan de geteste zip`) is door de maker gemeld. De zip zelf is niet te zien. | Vermoeden | midden | Het bouwscript opnieuw draaien met de genoemde hash. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is geen code of test gewijzigd. Dat voorkomt dat tests worden aangepast om te slagen. `architectuur.md` hoeft niet bij. | Feit | hoog | Tests niet aangepast, architectuur bijgewerkt |
| 2 | De plakkaart is 123 regels. | Feit | hoog | Bestanden onder ±400 regels |
| 3 | In blok 10 staat het zakelijke contactmailadres van Dortus, in `plak-blendkit-pro.md`. Het staat ook op de andere productpagina's. Het is geen sleutel of wachtwoord. | Feit | hoog | Geen persoonsgegevens |
| 4 | Bijna elk cijfer heeft een label (GEZIEN, DERDEN, GOK). De zin "geen enkele gewrichten-add-on voor figuren" rust op vier zoekopdrachten. | Feit | midden | Cijfers met GEZIEN/DERDEN/GOK |
| 5 | Het commitbericht en de kaart zeggen dat het hoofdbeeld GESLAAGD is, met een uitslagbestand onder `organisatie/blindtest/uitslag/`. Dat bestand en de jpg zitten niet in deze commit. | Vermoeden | midden | Blinde test voor klantbeelden |
| 6 | De kaart noemt het beeld "geen AI-beeld", opgebouwd uit een CC0-figuur en een knie-inzet. Het beeld is niet te zien. | Vermoeden | midden | Geen AI-beeld of -geluid |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Alle beelden zijn renders en inzetten. Gemini wilde een foto van een echte geprinte, gelede figuur, en die ontbreekt nog. Een koper in deze winkelcategorie wil juist het tastbare resultaat zien. | Een echte print fotograferen en als eerste of tweede beeld plaatsen. De kaart wil dit terecht niet verzinnen. | groot |
| 2 | Blok 7 en blok 8 zijn twee beelden achter elkaar zonder eigen tekst. Wie scrolt ziet de uitleg van de teststrip (blok 6) en het bereikbeeld (blok 8) niet naast elkaar. | Een korte onderschrift of tekstregel bij het bereikbeeld. | klein |
| 3 | Het kopje "Honest when it can not." is gewoon taalfoutje. | "cannot" gebruiken. | klein |

## Deel C: is het goed genoeg?
Beeld, video en spel zijn niet meegestuurd en ik kan ze niet zien. Ik geef dus geen cijfers. Het blinde-testresultaat (GESLAAGD, plek 1,0 bij Gemini) staat alleen als bewering in de tekst.

| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet te beoordelen | Beeld niet meegestuurd. Het zou bevestigd worden door het jpg naast Printwright, BedSplit en RegoSplit te leggen. |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet te beoordelen | Alleen tekst gezien. De winkeltekst zelf is helder en concreet. |
| Zou Thijs er trots op zijn? | niet te beoordelen | Dat hangt af van het beeld en van Daans keuring. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
1. Controleer vóór het plakken dat het uitslagbestand van de blinde test en `blendkit-pro-vierkant-r1-1200x1200.jpg` echt in de repo staan. Ontbreekt de uitslag GESLAAGD, dan is het akkoord voor het beeld nee. Daans ja op het beeld blijft nodig.
2. Beperk de zin over botnamen tot wat getoetst is, of toets de rest op echte rigs (Deel A 3).
3. Los de prijsredenering op: kan de 15% van Blendkit uit, of schrap het argument dat extra korting Blendkit goedkoper zou maken (Deel A 4).
4. Controleer of de paden in blok 3, 5, 7 en 8 (`ontwerp/pro-galerij/...`) vanaf de repo-root bestaan. Ze staan zonder `producten/blender-gewrichten/` ervoor.
5. Verwijder de losse regel over `curl` en WebFetch onderaan de plakkaart. Die hoort daar niet.
6. Overweeg een echte printfoto en een onderschrift bij het bereikbeeld (Deel C 1 en 2).

---
Automatische keurder, model `claude-sonnet-5-5`, 24069 tokens in, 9043 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
