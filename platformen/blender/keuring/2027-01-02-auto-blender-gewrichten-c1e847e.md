# Keuring blender-gewrichten (Click Joints Pro 1.2.41, testversie), 02-01-2027, automatische keurder
Wat ik keurde: commits 953a7ec..c1e847e (c1e847e9e), bestanden `click_joints/betaald/nek_taille.py` en `click_joints/betaald/rig.py`, alleen als tekst gelezen.
Akkoord: ja

Het akkoord geldt alleen voor deze testversie. De laatste "Akkoord: ja" in `ontwerp.md` is voor Pro 1.2.8, dus voor uitbrengen van 1.2.41 is een nieuwe keuring nodig, met een groene e2e-run erbij.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De nek zoekt nu op vijf hoogtes (0, -1, 1, 2, 3 stappen) in plaats van drie, dus hoger tot net onder de kin. De figuurhoogte komt van het hele figuur (`cj_figuur`) in plaats van van het deel. | Feit (diff) | hoog | Of dit ook echt een nek oplevert op de Bitmoji: een run met de logregels `[cj-rig] ... waist`. |
| 2 | Heup: bij dijen die aan elkaar zitten probeert hij nu altijd nog de eerste plek onder het kruis en de laagste plek. De opmerking zegt dat een Ready Player Me-avatar dan 20 graden draait in plaats van 7. | Vermoeden | midden | Een run op de Ready Player Me-avatar en op het Rocketbox-kind met korte broek: heup 20 graden, en geen 45 keer dezelfde plek. |
| 3 | Schouder: de melding "next to the elbow" blijft bewaard in `naast`, ook als het vangnet die vervangt door "te kleine kogel". Daardoor komt de ronde met krappe ellebogen (tot 90 graden) weer aan bod. | Vermoeden | midden | Bitmoji-run waarin beide schouders nu lukken. |
| 4 | Wie alleen de nek test, kan niet zien of de extra hoogtes de rekentijd te veel verlengen. Elke plek kostte eerder een halve minuut. | Vermoeden | laag | Tijd van de figuur-uit-rig-run voor en na de wijziging. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er staat geen test in de wijziging voor de nieuwe paden (nek hoger, heup-vangnet, schouder via `naast`). Er is ook geen run-id genoemd. "GEZIEN" staat alleen in codeopmerkingen. | Feit | hoog | Cijfers met GEZIEN/DERDEN/GOK, gedrag moet toetsbaar zijn |
| 2 | `rig.py` is ruim 2000 regels (de wijziging zit rond regel 1941 tot 2250). Het bestand groeit verder. | Feit (regelnummers in de diff) | hoog | Bestanden onder ±400 regels |
| 3 | `architectuur.md` is niet meegewijzigd. Of de zoekvolgorde daar staat, kan ik niet zien (de tekst is afgekapt). | Vermoeden | laag | architectuur.md bijgewerkt |
| 4 | Er zijn geen tests aangepast, geen persoonsgegevens, geen sleutels en geen spelerstekst of AI-beeld gezien. | Feit | hoog | Tests, persoonsgegevens, Steam |
| 5 | De code gebruikt `MIN_GRADEN` en `geen_ruimte(...)`. Of die in het bestand bestaan en dezelfde vorm hebben, kan ik uit de diff niet halen. | Vermoeden | laag | Tests niet aangepast, run moet groen |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Ik zie alleen code, geen scherm of figuur, dus ik kan hier weinig over zeggen.
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Vermoeden: met meer zoekhoogtes kan "Figure from rig" langer duren. Voor de gebruiker is de voortgang dan belangrijk. | Een voortgangsteller of melding per gewricht laten zien, zoals bij de zware modellen in 0.1.9. | klein |
| 2 | Vermoeden: een nek die hoog onder de kin zit, kan er op een figuur raar uitzien of te weinig bewegen. | Een schermafbeelding van Bitmoji en Ready Player Me na de run, voor Daan. | klein |

## Deel C: is het goed genoeg?
Dit is geen beeld dat een klant als eerste ziet, en ik heb geen beeld en geen concurrentvergelijking. Ik geef daarom geen cijfers. Daan of Iris keurt het resultaat op het scherm.
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet te beoordelen | Alleen code, geen beeld |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet te beoordelen | Interne zoeklogica |
| Zou Thijs er trots op zijn? | niet te beoordelen | Hangt af van het resultaat op de figuren |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen voor deze testversie. Voor uitbrengen van 1.2.41 gelden wel deze punten:
- Er moet een groene e2e-run zijn op de figuren waar de wijziging voor bedoeld is (Bitmoji, Ready Player Me, Rocketbox-kind), met een run-id in het ontwerp.
- Daan moet het resultaat op het scherm keuren.

**Kan:**
- Een test die vastlegt dat de nek op de Bitmoji hoger dan de taille mag zoeken, en dat de heup-vangnetplek gebruikt wordt.
- `rig.py` opsplitsen, want het is te groot.
- In `architectuur.md` de nieuwe zoekvolgorde noteren (nek vijf hoogtes, heup-vangnet).
- De rekentijd voor en na meten en noteren.

---
Automatische keurder, model `claude-sonnet-5-5`, 21562 tokens in, 4302 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
