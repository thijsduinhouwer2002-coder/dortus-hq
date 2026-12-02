# Keuring itch.io-plakkaart en kaartstatus Click Joints, 02-12-2026, automatische keurder
Wat ik keurde: commit 431f935a1 (`producten/blender-gewrichten/KAART.md` en `winkel/plak-itchio.md`, alleen tekst)
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De status in `plak-itchio.md` verandert van "WACHT op de blinde test en op Daan" naar "omslagen GESLAAGD, WACHT op Daan (#772)". Er staat nog steeds dat er pas geplakt mag worden na "klaar om te plakken". Dat past bij de opdracht en bij de regel dat Daan eerst keurt. | Feit | Hoog | Staat in de diff. |
| 2 | De uitslagen (gemiddelde plek 1,0, twee keer plek 1, Gemini) staan alleen als bewering in de tekst. De twee uitslagbestanden onder `organisatie/blindtest/uitslag/` zitten niet in deze diff. | Vermoeden | Midden | Beide bestanden openen en zien dat er GESLAAGD en plek 1,0 staat. |
| 3 | `KAART.md` en `plak-itchio.md` zeggen hetzelfde: twee pagina's, Pro $19, #771 en #772, wacht op Daan. | Feit | Hoog | Staat in de diff. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er staan geen sleutels of persoonsgegevens in de wijziging. | Feit | Hoog | Geen persoonsgegevens |
| 2 | Er is geen code of test aangepast, dus er is geen test aangepast om te slagen. | Feit | Hoog | Tests niet aanpassen om te slagen |
| 3 | Het plakbestand noemt de blinde test met paden en uitslag. Dat is de regel voor beelden die een klant als eerste ziet. De uitslag zelf is niet gecontroleerd (zie A2). | Vermoeden | Midden | Blindtest eerst |
| 4 | De omslagen zijn volgens de tekst met Gemini gemaakt (AI). De AI-regel geldt alleen voor Steam, niet voor itch.io. De tekst noemt zelf de AI-verklaring van itch.io als beslissing voor Thijs. | Feit | Hoog | Geen AI-beeld op Steam (niet van toepassing) |
| 5 | Het plakbestand noemt gratis versie 0.1.4. Het begin van `CHANGELOG.md` toont 0.1.2 als nieuwste uitgave, met daarboven alleen "Next". Dat kan kloppen, want het bestand is afgekapt en deze regel is niet in deze wijziging veranderd. | Vermoeden | Laag | Versienummers kloppen met de uitgave |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De omslagen zelf zitten niet in de wijziging en ik kan geen beelden zien. Over de aantrekkingskracht kan ik dus niets zeggen. | Daan bekijkt de twee omslagen (#772) naast de genoemde concurrenten. | klein |
| 2 | De tekst zet de gratis pagina op "$0 or donate" met een link naar Pro, zoals BedSplit Lite. Dat is een duidelijke route voor een koper. | Geen aanpassing nodig. | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | Niet te beoordelen | Er is geen beeld in de wijziging. De blinde test staat als GESLAAGD genoemd, maar is niet gecontroleerd. |
| Zou ik het zelf kopen of bekijken op basis van dit? | Niet te beoordelen | Zelfde reden. |
| Zou Thijs er trots op zijn? | Niet te beoordelen | Zelfde reden. Daan keurt dit nog, de tekst zegt dat zelf. |

Deze wijziging brengt niets uit en zet niets live. Het akkoord geldt alleen voor de tekstwijziging. Voor het plakken blijft een cijfer van Daan van minstens 8 nodig op beide omslagen.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Controleer vóór het plakken dat de twee uitslagbestanden echt GESLAAGD en plek 1,0 tonen. Nu staat het alleen als bewering in de tekst.
- Controleer dat de versie 0.1.4 in het plakbestand klopt met de gebouwde zip en de changelog. Het begin van `CHANGELOG.md` toont 0.1.2 als nieuwste.
- Zet "klaar om te plakken" pas in het plakbestand nadat Daan in #772 cijfers van minstens 8 heeft gegeven.

---
Automatische keurder, model `claude-sonnet-5-5`, 19707 tokens in, 2897 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
