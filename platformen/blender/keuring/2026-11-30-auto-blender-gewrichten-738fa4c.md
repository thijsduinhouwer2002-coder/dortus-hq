# Keuring teststrip-links Pro (#671), 30-11-2026, automatische keurder
Wat ik keurde: commit 738fa4c73 (`producten/blender-gewrichten/vindbaar/teststrip-links-671.md`; de twee PNG's kreeg ik niet te zien)
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Beide links wijzen naar `click-joints-pro` met `option=` (Personal) en `utm_medium=teststrip`. Printables heeft `utm_source=printables` en Thingiverse `utm_source=thingiverse`, dus de bron is te scheiden van de gratis add-on. | Feit (uit de tekst) | Hoog | n.v.t. |
| 2 | De zin over rig, speling in elk gewricht en scharnieren met eindstop komt overeen met de betaalde functies in het ontwerp. Er staat geen prijs in, dus hij blijft ook na 1 december waar. | Feit | Hoog | n.v.t. |
| 3 | De bouwer meldt: curl geeft 200, de knop zegt "I want this!" en Personal heeft prijsverschil 0. Ik kon dit niet nalopen: de beelden en de pagina zelf kreeg ik niet. | Vermoeden | Midden | De twee PNG's bekijken, of de links zelf met curl en in een telefoonbreedte-browser openen. |
| 4 | Extra gegevens bij Gumroad: "Blender 4.2 LTS, 5.2 LTS, 5.3" en "Output STL and 3MF, in millimetres". Het ontwerp noemt 4.2 tot 5.2 LTS, maar de akkoorden noemen e2e-runs in 5.3.0. Klopt dus, als die run nog draait. | Feit voor de bron, vermoeden voor regel 31 van de workflow | Midden | `blender-gewrichten-e2e.yml` openen en kijken of 5.3.0 daar nog staat. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen code en geen tests aangepast. Het bestand is 43 regels. | Feit | Hoog | Tests niet aangepast; bestanden onder ±400 regels |
| 2 | `architectuur.md` hoeft niet bij: er is geen code veranderd. | Feit | Hoog | architectuur.md bijgewerkt |
| 3 | Geen persoonsgegevens, sleutels of wachtwoorden. De `option=`-waarde is een openbaar optie-id van de productpagina. | Feit | Hoog | Geen persoonsgegevens |
| 4 | Bronnen staan erbij met GEZIEN en tijd. De bewering over 5.3 steunt op een regel in de workflow. | Feit | Midden | Cijfers met GEZIEN/DERDEN/GOK |
| 5 | De PNG's zijn waarschijnlijk schermafbeeldingen van Gumroad. Ik zag ze niet. Er is geen aanwijzing voor AI-beeld, en het is geen Steam. | Vermoeden | Midden | Geen AI-beeld of -geluid op Steam |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Met Personal voorgekozen is het één klik minder en de koopknop staat er meteen. Dat is een duidelijke winst voor de koper. | n.v.t. | klein |
| 2 | De gratis en de betaalde link krijgen dezelfde zin op twee sites. Dat leest voorspelbaar, maar dat is hier juist goed. | Later per site een iets andere openingszin proberen, en meten in de Meter. | klein |

## Deel C: is het goed genoeg?
Dit is een plakbestand met één zin en twee links, geen nieuw beeld voor een klant. Een blinde test is dus niet nodig. Ik zie de live pagina's en de PNG's niet, dus ik kan geen cijfers geven en ook niets naast de beste concurrent leggen. Daan of Iris kijkt de pagina's na.

| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | geen cijfer | Alleen tekst gezien, geen beeld. |
| Zou ik het zelf kopen of bekijken op basis van dit? | geen cijfer | Zelfde reden. |
| Zou Thijs er trots op zijn? | geen cijfer | Zelfde reden. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- De twee PNG's (`teststrip-671-met-optie.png` en `teststrip-671-nu.png`) laten bekijken, om het verschil "I want this!" tegen "Choose an option" echt te zien.
- Controleren dat `blender-gewrichten-e2e.yml` nog 5.3.0 noemt voor je "5.3" op Gumroad zet.
- Na het plakken op Printables en Thingiverse de live pagina's nakijken, en na een week in de Meter kijken of `utm_medium=teststrip` klikken geeft.
- Printables en Thingiverse kunnen regels hebben over links naar betaalde producten. Er staat al "(paid add-on)" bij, wat past. Een snelle blik op hun regels is verstandig.

---
Automatische keurder, model `claude-sonnet-5-5`, 19149 tokens in, 3537 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
