# Keuring blender-gewrichten Pro 1.2.15 (heupen op 300 mm), 05-12-2026, automatische keurder
Wat ik keurde: commit d8a670269 (471c22e..d8a6702), alleen de tekst van de wijziging
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Het doel is beide heupen op AvatarSample_D op 300 mm. De code meet de reik nu per stopvlak (`snede_reik_kant`, `t_reik_a`, `t_reik_b`) en zet per deel alleen de eigen reik in `cj_scharnieren`. Dat past bij de beschreven oorzaak: knie 40 mm tegen 33,2 mm in de dij, en 58 mm dij onder het kruis. | Feit (uit de code), vermoeden dat het daarmee 9 van 9 wordt | midden | Een groene e2e-run met `toetsen_vroid_heup.py` op Blender 5.3. De "9 van 9, 10 delen" staat nu alleen als GEZIEN lokaal door Bram. |
| 2 | De rechterheup buigt op 300 mm maar 0 tot 28 graden, de linker 0 tot 60. Dit staat eerlijk in de changelogregel. | Feit | hoog | Het beeld `vroid-d-300mm-heupen-gebogen.jpg`: staat de rechterbeen-pose er geloofwaardig op? Dat beeld is niet meegestuurd. |
| 3 | De `noem_lid`-aanpassing (glTF, elk bot omhoog) moet de romp na het heupscharnier weer "torso" noemen in plaats van "left thigh". De logica volgt de beschrijving. | Vermoeden | midden | `toetsen_rig_omhoog.py` groen in de e2e van deze push. Lokaal staat het op 0 FOUT. |
| 4 | De regel "Joints can now sit closer together when one side of a hinge cuts less deep" geldt voor elk scharnier op elke figuur, niet alleen voor VRoid. | Feit | hoog | `toetsen_rigify` en `toetsen_mpfb` groen in de e2e. Voor deze wijziging zijn alleen rig, rig_armen en rig_omhoog lokaal genoemd. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen bestaande test is aangepast om te slagen. De nieuwe test `toetsen_vroid_heup.py` is nieuw en eist ook de 7 andere gewrichten en gesloten delen. | Feit | hoog | Tests niet aangepast om te slagen |
| 2 | Op Blender onder 5.3 logt de nieuwe test alleen (`zacht`) en faalt hij niet. De add-on belooft 4.2 tot 5.2, dus daar is deze reparatie niet beschermd. Het is wel zo in de test uitgelegd. | Feit | hoog | Tests, eerlijkheid van de bewering |
| 3 | Het is niet te zien of de workflow `toetsen_vroid_heup.py` draait en de AvatarSample_D.vrm levert. Het workflowbestand staat niet in de wijziging. Zo niet, dan beschermt de test niets in CI. | Vermoeden | midden | Tests |
| 4 | `architectuur.md` en `KAART.md` zijn bijgewerkt, met GEZIEN en de oorzaak met meetwaarden. De oude zin "op 300 mm alleen de linkerheup" staat nog in dezelfde regel, met daarachter "Opgelost". Dat is leesbaar maar rommelig. | Feit | hoog | architectuur.md bijgewerkt |
| 5 | `rig.py` heeft meer dan 950 regels en groeit met 8. Dat was al ver boven de ±400. | Feit | hoog | Bestanden onder ±400 regels |
| 6 | In de wijziging staan geen persoonsgegevens of sleutels. De avatar is CC0. De winkelregel "from about 36 cm" blijft staan tot de keuring. | Feit | hoog | Geen persoonsgegevens, winkeltekst alleen met bewijs |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Een figuur met één heup op 60 en één op 28 graden loopt scheef. Staan en stappen lukt, maar de eerste indruk van "poseerbaar" kan verschillen per been. | Op korte dijen de stap aan de rechterkant ook proberen, of in het paneel melden dat een heup beperkter is dan de andere. | midden |
| 2 | `maten` roept `vlak_reik` nu drie keer aan. Het kost mogelijk wat rekentijd per scharnier op grote figuren. | De tijd per Figure from rig meten en melden. | klein |

## Deel C: is het goed genoeg?
Niet beoordeeld: het keurbeeld is niet meegestuurd en ik kan het niet zien. Dit is ook geen winkelbeeld. Daan keurt het resultaat en het keurbeeld nog. Ik geef geen cijfers.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Eerst de groene e2e van deze push afwachten (`toetsen_vroid_heup.py`, rigify, mpfb) voor 1.2.15 wordt uitgebracht. Akkoord geldt voor main, niet voor uitbrengen.
- Controleren dat de workflow `toetsen_vroid_heup.py` echt draait en het .vrm-bestand heeft.
- Bij 4.2 en 5.2 de heupen ook streng toetsen, of de winkelregel beperken tot 5.3 en nieuwer.
- Daan keurt `vroid-d-300mm-heupen-gebogen.jpg` en het verschil tussen links (60) en rechts (28) voor de winkelregel "from about 36 cm" aangepast wordt.
- De lange regel in `architectuur.md` opschonen.
- `rig.py` splitsen.

---
Automatische keurder, model `claude-sonnet-5-5`, 33054 tokens in, 4717 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
