# Keuring blender-gewrichten Click Joints 0.1.15 concepttekst, 24-12-2026, automatische keurder
Wat ik keurde: commit f12bd68f4 (06a98fa..f12bd68), bestanden `producten/blender-gewrichten/concept-0115-c/CHANGELOG-0.1.15.md` en `release-notes-0.1.15.txt`
Akkoord: ja

Dit akkoord geldt alleen voor deze twee tekstbestanden. De wijziging bevat geen code, dus of de beloofde fix en de nieuwe stappenlijst echt werken, kan ik niet keuren.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De twee bestanden bevatten dezelfde tekst. Elke regel is vanuit de gebruiker geschreven. | Feit | hoog | n.v.t. |
| 2 | De vier regels zijn ruim binnen de limiet van 5 regels per versie. De release-notes schat ik op ±800 tekens, onder de 1024 van extensions.blender.org. | Vermoeden (geschat, niet geteld) | midden | `wc -m release-notes-0.1.15.txt` |
| 3 | De fix wordt beloofd: een tweede gewricht wordt niet meer geweigerd met "Too close" of "Too thin" terwijl Exploded view of Bend aan staat. De code zit niet in deze wijziging. | Vermoeden | laag | De fix-commit en een toets in `toetsen_paneel.py` of de e2e met een tweede gewricht bij Exploded view aan en bij Bend. |
| 4 | De claim "nine steps ... three STL files" en een paneel dat dicht begint. | Vermoeden | laag | Schermafbeelding van het paneel op tak `schermen` en een e2e-run die de negen stappen doorloopt. |
| 5 | "Shape, fit and export are the same as in 0.1.14." In deze diff valt niets te vergelijken. | Vermoeden | laag | `git diff` van de add-on tussen 0.1.14 en 0.1.15 en een groene e2e-run. |
| 6 | De commitboodschap noemt "Click Bind 0.2.5" en "Teksten 29 dec gekeurd", maar de bestanden gaan over Click Joints 0.1.15. "29 dec" ligt ook na de datum van de commit. | Feit (de mismatch) | hoog | Uitleg van de bouwer, of Click Bind 0.2.5 staat in een andere commit. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen Pro-link of verwijzing naar de betaalde versie in de tekst voor extensions.blender.org. | Feit | hoog | Voorwaarden 6.1 en 6.3 |
| 2 | Geen persoonsgegevens, sleutels of cijfers zonder bron. | Feit | hoog | Regels voor cijfers en persoonsgegevens |
| 3 | De wijziging noemt een nieuw paneelonderdeel ("First steps: two knees"), maar `architectuur.md` is niet bijgewerkt in deze commit. | Vermoeden | midden | `architectuur.md` bijwerken (kan in de code-commit zitten) |
| 4 | Het concept staat apart in `concept-0115-c/` en `CHANGELOG.md` is niet aangeraakt. De kop zegt "unreleased", zonder datum. Dat past bij een concept. | Feit | hoog | Bij uitbrengen het concept samenvoegen en een datum zetten |

## Deel C: zou een gebruiker het leuk en fijn vinden? (alles wat je kunt zien of spelen)
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | De eerste fix-regel is lang (drie zinnen, ±320 tekens) en leest in de winkel als een lap. | Kort: "Your second joint is no longer refused with 'Too close' or 'Too thin' while Exploded view or Bend is on." De werkwijze staat al in de handleiding of tips. | klein |
| 2 | "First steps: two knees" met negen stappen en tips is een goed idee voor nieuwe kopers. Of het in het paneel prettig voelt, kan ik niet zien. | Daan of Iris bekijken het paneel (dicht en open) op een schermafbeelding. | klein |
| 3 | De regel "Changed" zegt alleen dat er niets veranderd is. Voor de lezer is dat nuttig, maar het is geen echte wijziging. | Laat de regel staan als de limiet het toelaat. | klein |

## Deel C: is het goed genoeg?
Dit zijn alleen tekstbestanden. Ik zie geen beeld, geen paneel en geen concurrentievoorbeeld. Een eerlijk cijfer 1 tot 10 kan ik daarom niet geven. Er zijn ook geen beelden die een klant als eerste ziet, dus de blinde test is niet van toepassing.
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet te beoordelen | Alleen tekst. Het paneel en de winkelpagina moeten Daan en Iris op beeld keuren. |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet te beoordelen | De tekst is duidelijk en eerlijk. Of het verkoopt, zie ik hier niet. |
| Zou Thijs er trots op zijn? | niet te beoordelen | Zie hierboven. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Leg uit waarom de commitboodschap "Click Bind 0.2.5" noemt en "29 dec", of corrigeer hem (A6).
- Kort de eerste fix-regel in (C1).
- Zet de code-commit met de fix en de toets erbij, en werk `architectuur.md` bij (A3, A5, B3).
- Tel de tekens van de release-notes (A2).
- Laat bij het uitbrengen een agent het paneel op beeld keuren (C2).

---
Automatische keurder, model `claude-sonnet-5-5`, 19814 tokens in, 4373 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
