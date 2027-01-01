# Keuring Click Joints Pro 1.2.37 (aparte test), 01-01-2027, automatische keurder
Wat ik keurde: commits df6b57a..872eebb (872eebbdc), product `blender-gewrichten`
Akkoord: ja

Dit akkoord geldt alleen voor deze aparte test. Uitbrengen kan pas na de bewijzen uit de kan-lijst, want ik zie geen uitslag van een run.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Poging 2 in `rig.py` start alleen als poging 1 op "too close" strandde. In poging 2 telt per scharnier alleen de knokkel plus 2 mm. De vlaggen worden ook na een fout teruggezet (`finally`). | Feit (uit de diff) | hoog | Niet nodig. |
| 2 | De commit zegt "bewezen met een draaiproef". In de wijziging staat alleen een zelfgemaakte hefboom in `toetsen_meer_figuren.py` en geen uitslag van een run. | Vermoeden | midden | Een groene e2e-run in 4.2, 5.2 en 5.3 met de drie regels "scharnier naast een nieuwe kogel". |
| 3 | In de test staat de eindstop op 95°, maar het zoekvenster loopt maar tot bereik plus 15° (60 plus 15 is 75°). Of de hefboom de stop binnen 75° raakt, hangt af van de maten in `blok()`, die ik niet zie. Raakt hij pas later, dan zijn voor en na allebei "geen contact" en zou "eindstop weg" onterecht slagen. | Vermoeden | laag | De run van de drie gevallen, plus een print van `grens()` voor en na. |
| 4 | De draairichting (`cj_as` kruis `cj_buigkant`) is in de test en in de code dezelfde formule. Een verkeerd teken merkt de test dus niet. Vindt geen van beide een contact (None is gelijk aan None), dan gaat de snede door. | Vermoeden | midden | Een proef op een echt figuur waarbij de hoek voor de snede wel gevonden wordt (niet None). |
| 5 | `heel()` kijkt alleen naar scharnieren die al als deel B op de scène staan. Bestaat het scharnier nog niet, dan is het antwoord True zonder controle. | Vermoeden | laag | In het log van een echt figuur de regel dat de controle een scharnier vond, of de volgorde van kogels en scharnieren in de code. |
| 6 | Het doel "op 4 van de 10 figuren past nu wel een kogel" is niet aangetoond. De wijziging bevat geen telling van gewrichten voor en na. | Vermoeden | midden | Een run op dezelfde tien figuren met per figuur het aantal gewrichten voor en na. |
| 7 | `heel()` bouwt per stap van 5° een nieuwe BVH-boom, tot ongeveer 26 stappen plus bisectie, per scharnier en per kandidaat. Er is geen tijd gemeten. | Vermoeden | laag | Tijd van "Figure from rig" op een zwaar figuur, voor en na. |
| 8 | De nieuwe botnaam-regex (Meebit, "LeftUpperArmBone") heeft een test, en die laat "Backbone" en "L_bone" ongemoeid. | Feit (diff), uitslag niet gezien | midden | `pytest kern/tests/test_botnamen.py` groen. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is geen bestaande test aangepast. Er zijn alleen tests toegevoegd (`test_staart_zonder_streepje`, onderdeel 15). | Feit | hoog | Tests niet aangepast om te slagen: in orde. |
| 2 | `rig.py` is ruim boven de 400 regels (de diff laat regel 1837 zien) en wordt door deze wijziging langer. `scharnier_heel.py` (92 regels) is wel klein gehouden. | Feit | hoog | Bestanden onder ±400 regels: al overschreden, nu iets erger. |
| 3 | `architectuur.md` beschrijft `dicht_op` en `scharnier_heel`. De uitbreiding van `_STAART` in `botten.py` (zonder streepje) staat er in deze diff niet in. | Vermoeden (ik zie het hele bestand niet) | midden | architectuur.md bijgewerkt. |
| 4 | `DICHT_WAND_MM` heeft het label GOK. `VERSCHIL` (2°), `MEER` (3), `VOORBIJ` (15°) en `STAP` hebben geen label. De Meebit- en Knight-claims staan wel als GEZIEN. | Feit | hoog | Cijfers met GEZIEN/DERDEN/GOK. |
| 5 | Er staan geen persoonsgegevens, sleutels of wachtwoorden in de wijziging. | Feit | hoog | Geen persoonsgegevens. |
| 6 | Er is geen spelerstekst van Hats en er zijn geen AI-beelden of -geluiden. | Feit | hoog | Niet van toepassing. |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Er is niets te zien of te spelen in deze wijziging. Een koper merkt alleen dat korte armen en benen vaker een kogel krijgen. Als poging 2 terugdraait, blijft de melding "too close to another joint" staan. Dat verklaart niet waarom het niet ging. | Een melding die zegt dat dichter bij de knie de buiging of eindstop zou kosten. | klein |
| 2 | Een kogel dichter bij de knie kan het lid tegen een korte dij rustig doen voelen of juist stroever maken. Uit tekst is dat niet te zeggen. | Een geprint of gerenderd voorbeeld van een kort been, voor en na. | midden |

## Deel C: is het goed genoeg?
Er is geen beeld, video, winkeltekst of site die een klant ziet, en er is geen blinde test. Ik geef daarom geen cijfers en kan er ook geen vergelijking met een concurrent bij zetten. Dit is een aparte testversie en geen klantbeeld. Uitbrengen vraagt een nieuwe keuring met schermen van Daan.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Voor uitbrengen: de uitslag van de e2e-run (punt A2 en A3) en een telling op de tien figuren (A6).
- Toets dat `grens()` op het echte scharnier wel een contact vindt (niet None). Anders past "gelijk" zonder bewijs (A4). Zet ook de draairichting op een figuur met een bekende stop vast.
- Laat `heel()` loggen als er geen enkel scharnier gecontroleerd is, zodat je dat ziet (A5).
- Meet de tijd van poging 2 op een zwaar figuur (A7).
- Zet GOK of GEZIEN bij `VERSCHIL`, `MEER` en `VOORBIJ`, en noem de `_STAART`-wijziging in `architectuur.md`.
- Haal `rig.py` op den duur uit elkaar (het is ver boven de 400 regels).

---
Automatische keurder, model `claude-sonnet-5-5`, 27884 tokens in, 9704 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
