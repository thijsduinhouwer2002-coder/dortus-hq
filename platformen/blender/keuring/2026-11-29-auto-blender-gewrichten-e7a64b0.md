# Keuring blender-gewrichten Pro 1.2.12 (scharnier haalt niets ver weg), 29-11-2026, automatische keurder
Wat ik keurde: commit e7a64b03f (83d74fa..e7a64b0), vijf bestanden, alleen de tekst van de diff
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | `verlies.kwijt` telt na de snede de bronpunten buiten de straal die op geen van beide delen meer liggen. `te_veel` slaat aan bij meer dan 1% en minstens 6 punten. Dat dekt het gemelde geval (hoofd Knight: 113 van 1446, 7,8%) ruim. | Feit (uit de code), de cijfers komen uit de commit zelf | hoog | Een groene run van `toetsen_elleboog_lijf` met het hoofd er nog aan. |
| 2 | Bij te veel verlies volgt eerst een nieuwe poging met `ALTIJD_H` (alleen Manifold) en daarna een weigering met reden. Dat is wat de commit belooft. De recursie kan niet oneindig doorgaan, want bij de tweede keer staat `ALTIJD_H` al aan. | Feit | hoog | Test (a) op 5.x: geplaatst en 250 mm hoog. |
| 3 | Op 4.2 (Exact) volgt direct een weigering, zonder nieuwe poging. Dat staat zo in architectuur.md. De koper met een elleboog met de as langs het lijf krijgt dus geen scharnier, wel een duidelijke melding. | Feit | hoog | Test (a) op 4.2: hoogte blijft gelijk, de knop mag weigeren. |
| 4 | Vóór de nieuwe poging worden `hulp` en `me_bron` opgeruimd. Ik kan niet zien of `ruim_op(hulp)` ook `deel_a` en `deel_b` weghaalt. Zo niet, dan staan er na de herpoging dubbele delen en klopt "mesh onveranderd" niet. | Vermoeden | midden | Test (a) eist precies 2 zichtbare delen en dat het origineel weg is. Een groene run bevestigt dit, een rode weerlegt het. |
| 5 | De code gebruikt `vorm.snede_reik`, `maat`, `u`, `punt` en `solver` in `scharnier.py`. Die definities staan niet in de diff. | Vermoeden | midden | Een groene e2e-run in 4.2.23, 5.2.3 en 5.3.0. |
| 6 | In de aangeleverde tekst staat geen e2e-run van deze commit. De bewijzen zijn "GEZIEN lokaal 5.3.0" en de nieuwe toets. | Feit | hoog | Een run op GitHub Actions voor e7a64b03f. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is een nieuwe toets bij gekomen (`toetsen_elleboog_lijf`, aangeroepen vanuit `test_betaald`). Geen bestaande toets is aangepast of afgezwakt. | Feit | hoog | Tests niet aangepast om te slagen |
| 2 | architectuur.md is bijgewerkt met een alinea over `verlies.py`, de drempels, de reden en de toets. | Feit | hoog | architectuur.md bijgewerkt |
| 3 | `verlies.py` is 51 regels en de toets 87. De totale lengte van `scharnier.py` zie ik niet. Het bestand is al groot en kreeg er 18 regels bij. | Vermoeden | laag | Bestanden onder ±400 regels |
| 4 | Er staan geen persoonsgegevens, sleutels of wachtwoorden in de wijziging. | Feit | hoog | Geen persoonsgegevens |
| 5 | De cijfers (113 van 1446, 3 van 1446, 250 mm) zijn gemarkeerd met GEZIEN en lokaal 5.3.0. Er is geen run als bewijs, zie A6. | Feit | midden | Cijfers met GEZIEN/DERDEN/GOK |
| 6 | De gratis build en de gratis `paneel.py` en `schaal.py` zijn niet aangeraakt. `verlies.py` staat onder `betaald/`. | Feit | hoog | Twee builds uit één bron (toets_zips) |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | De weigering zegt eerlijk wat er mis is en wat de koper kan doen: "Turn the 3D cursor so the hinge axis does not run along the body". Dat is beter dan stil een figuur zonder hoofd leveren. Ik kan de tekst alleen lezen, niet zien hoe hij in het paneel valt. | Een korte regel in het paneel, of de bone in `rig.py` doorzetten naar een volgende plek, zodat de koper niet zelf hoeft te draaien. | klein |
| 2 | Op 4.2 weigert de knop altijd bij dit geval. Een koper op de LTS-versie kan hier geen elleboog zetten. | Dit in de beschrijving op Superhive noemen, of op 4.2 een andere herstelpoging bedenken. | midden |
| 3 | Het opnieuw snijden en de BVH-bouw van beide delen kosten extra tijd op grote figuren (266K vlakken). Er is geen meting van. | Eén meting van de duur op de 261K-arm, binnen de eis van 5 s. | klein |

## Deel C: is het goed genoeg?
Dit is een interne betrouwbaarheidsfix zonder nieuw beeld, plaatje of winkeltekst. Ik kan uit tekst geen cijfers 1 tot 10 geven en verzin ze niet. Er is geen blinde test voor deze wijziging nodig. Een beeld voor de klant is hier niet veranderd.

| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet beoordeelbaar | Geen beeld in deze wijziging. |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet beoordeelbaar | Geen klantzichtbare verandering. |
| Zou Thijs er trots op zijn? | niet beoordeelbaar | Een snede die niet meer stil een hoofd weghaalt is inhoudelijk wel een verbetering. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Haal er een groene e2e-run (4.2.23, 5.2.3, 5.3.0) bij voor e7a64b03f voor het uitbrengen. Die bevestigt A4, A5 en A6.
- Kijk na of `ruim_op(hulp)` ook deel A en B opruimt voor de herpoging (A4).
- Meet de extra tijd van `kwijt` op een figuur van ±260K vlakken (C3).
- Kijk na of `scharnier.py` over de ±400 regels is en splits het dan.
- Overweeg een weergave van de weigering voor de koper op 4.2 (C2).

---
Automatische keurder, model `claude-sonnet-5-5`, 26301 tokens in, 5670 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
