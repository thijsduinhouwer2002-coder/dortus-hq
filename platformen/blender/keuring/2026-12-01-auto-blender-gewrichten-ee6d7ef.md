# Keuring blender-gewrichten (Click Joints 0.1.4 in README), 01-12-2026 08:08 NL, automatische keurder
Wat ik keurde: commit ee6d7ef1a, bestand `producten/blender-gewrichten/repo-click-joints/README.md`
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De wijziging vervangt in de README alleen de installatielink: v0.1.3 met hash aabffabf... wordt v0.1.4 met hash 5b62ea57.... De rest van de README blijft gelijk. | Feit | Hoog | Het diff. |
| 2 | Of de nieuwe link echt de v0.1.4-zip van extensions.blender.org geeft en of de hash klopt, kan ik uit tekst niet zien. | Vermoeden | Laag | `curl -sIL` op de link moet 200 geven, en `sha256sum` van de download moet 5b62ea57...440d zijn. |
| 3 | De commit zegt dat 0.1.4 live staat op Extensions, dortus.com en Gumroad. Alleen de README is meegestuurd, dus dat blijft een bewering. | Vermoeden | Midden | De pagina's van de drie winkels met curl, en `blender_manifest.toml` met versie 0.1.4. |
| 4 | De commit zegt dat de ja's van Thijs zijn vastgelegd, maar geen enkel bestand in deze wijziging doet dat. Het bovenste akkoord in `ontwerp.md` gaat over Pro 1.2.8. Een ja voor gratis 0.1.4 zie ik niet, maar het ontwerp is afgekapt. | Vermoeden | Midden | Een regel "Akkoord: ja ... gratis 0.1.4" bovenaan `ontwerp.md` of in `berichten/`. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen tests aangepast, geen codebestand geraakt, geen persoonsgegevens of sleutels in het diff. Het bestand is klein. | Feit | Hoog | Algemene regels |
| 2 | De README noemt Pro voor $19, terwijl `ontwerp.md` $12 (lanceerprijs $9) noemt. Dat ontwerp is waarschijnlijk ouder. Dit staat niet in de wijziging, dus het kan al eerder zo zijn gegaan. | Vermoeden | Laag | Cijfers met GEZIEN/DERDEN/GOK |
| 3 | In `CHANGELOG.md` staat bovenaan 0.1.2, terwijl de README nu 0.1.4 noemt. Het bestand is afgekapt, dus 0.1.3 en 0.1.4 kunnen er buiten beeld al in staan. | Vermoeden | Laag | Changelog voedt de release notes |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Een sleeplink met een lange hash werkt prettig, want het is één stap en Blender meldt daarna updates. Zie ik tekst, geen beeld. | Een link zonder versie in de naam (de repository-URL van Extensions). Dan hoeft de README niet bij elke uitgave aangepast te worden. | Klein |

## Deel C: is het goed genoeg?
Dit is een linkwissel in een tekstbestand, zonder beeld, video of spel. Ik geef daarom geen cijfers en vergelijk niet met concurrenten. De blinde test is niet van toepassing.

| Vraag | Cijfer 1 tot 10 | Waarom |
|---|---|---|
| Op het niveau van de beste in de winkel? | niet beoordeeld | Alleen tekst, niets te zien. |
| Zou ik het zelf kopen of bekijken? | niet beoordeeld | Idem. |
| Zou Thijs er trots op zijn? | niet beoordeeld | Idem. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
1. Draai `curl` op de nieuwe downloadlink en vergelijk de sha256 met 5b62ea57...440d voordat de README publiek blijft staan. Een kapotte installatielink raakt elke nieuwe gebruiker.
2. Leg de ja van Thijs voor gratis 0.1.4 vast in `ontwerp.md`, zodat de commitboodschap te controleren is.
3. Controleer of `CHANGELOG.md` de secties 0.1.3 en 0.1.4 heeft.
4. Controleer de prijs van Pro ($19 in de README) tegen het actuele ontwerp.
5. Gebruik een versieloze installatielink, zodat de README niet bij elke uitgave aangepast hoeft te worden.

---
Automatische keurder, model `claude-sonnet-5-5`, 18301 tokens in, 2769 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
