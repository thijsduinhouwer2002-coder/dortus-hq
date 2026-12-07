# Keuring kern zonder Blender (#1018 stap 1, issue #1036), 7 dec 2026, Daan
Wat ik keurde: commit 3a3b51c (kern/botten.py, kogel.py, scharnier.py, tests; rig.py; e2e/maak_zip.sh; workflow blender-gewrichten-e2e)
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | `python3 -m pytest -q kern/tests` zonder bpy: 10 groen, 1 overgeslagen | feit (GEZIEN) | hoog | |
| 2 | Met bpy 5.3.0 (pip) en AvatarSample_D.vrm (CC0, opengameart): 14 groen, gelijk aan Bram | feit (GEZIEN) | hoog | |
| 3 | De tien naar de kern verplaatste functies (herken, kant_en_kern, knie_kanten, eindstop, spiegel_stops, schuif_uit_romp, kogel_reden, reden_eerste, snipper_tekst, ander_kant) plus _alle_kernen zijn per AST gelijk aan rig.py van 3a3b51c^; eindstop op 3000 willekeurige grenzen gelijk | feit (GEZIEN) | hoog | |
| 4 | Vraag 4 van de bouwer: geen naam kwijt. Weg uit rig.py zijn alleen _MIXAMO_, _OPENPOSE_NAAM, _alle_kernen, _naad_vrij, en die gebruikt niemand buiten rig.py. Elke `rig.X` en `from .rig import` in click_joints en e2e bestaat nog. pyflakes: alleen meldingen die in de oude rig.py ook al stonden (ok, melding, eerste_ronde, r. 983 en 1069) | feit (GEZIEN) | hoog | |
| 5 | Pro-zip zelf gebouwd: kern/ zit erin zonder tests; in bpy 5.3 geïnstalleerd als extensie: rig laadt `bl_ext.user_default.click_joints.kern.botten`, herken("J_Bip_L_LowerLeg") = Left knee, operator Figure from rig geregistreerd | feit (GEZIEN) | hoog | |
| 6 | toets_zips 0 FOUT, toets_namen 111 namen 0 FOUT | feit (GEZIEN) | hoog | |
| 7 | Workflow-run 47819415116 op 3a3b51c: groen in 4.2.23, 5.2.3 en 5.3.0 | feit (GEZIEN) | hoog | |
| 8 | numpy in de kern gebruikt alleen functies die ook in numpy 1.x van Blender 4.2 bestaan (asarray, dot, cross, linalg.norm/inv, eye, stack) | feit (GEZIEN, grep en 4.2.23 groen) | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Bestaande toetsen niet verzwakt: toets_namen toetst nu de kern en eist dat rig.py hem echt importeert | feit | hoog | tests niet aangepast om te slagen |
| 2 | Kernbestanden onder 400 regels (378, 98, 242); rig.py 1144 regels, was groter | feit | hoog | bestandsgrootte |
| 3 | architectuur.md bijgewerkt met tabel Blender tegen losse vervanger | feit | hoog | architectuur |
| 4 | Geen persoonsgegevens | feit | hoog | openbare repo |

## Deel C
Geen verschil voor de koper (zelfde uitkomst, zelfde knoppen); geen beeld of tekst om te keuren.

## Moet (blokkeert akkoord)
Niets.

## Kan (mag later)
- test_pro_gelijk vergelijkt eindstop en spiegel_stops nu kern met kern (rig. haalt ze uit de kern). Voor stap 2 een vaste tabel met verwachte uitkomsten van de oude Pro-code toevoegen, dan blijft de vergelijking echt.
- De drie pyflakes-meldingen in rig.py (ok, melding, eerste_ronde) zijn oud; even nakijken of dat pad ooit draait.
