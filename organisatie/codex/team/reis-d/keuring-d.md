# REIS-D-2112-D: verandert vooraf samenvoegen de selectie of de rigkoppeling? (keurder, alleen lezen, 21 dec)

Niets gestart, niets gewijzigd. Geen Blender, geen CI. Gedrag van `bpy.ops.object.join` hieronder is bekend Blender-gedrag,
in deze keuring niet opnieuw gedraaid (GOK op versie 5.x, wel vast gedrag sinds 2.8).

## Wat ik vergelijk
- Reis nu: `producten/blender-gewrichten/e2e/toetsen_reis_vroid.py:85-88` zet alleen Body actief en geselecteerd, daarna
  `bpy.ops.click_joints.maak_gesloten()` (r94).
- Variant met samenvoegen zoals A11: `producten/blender-gewrichten/levering/maak_kit.py:59-61`
  `kies(meshes, body)` / `bpy.ops.object.join()` / `body = bpy.context.view_layer.objects.active`, met Body actief.

## Per punt
| Punt | Verandert het? | Bewijs |
|---|---|---|
| 1. Actief en geselecteerd object vóór Make watertight | NEE | Join houdt het actieve object (Body) en verwijdert de andere; daarna is alleen Body geselecteerd en actief, gelijk aan reis r85-88. |
| 2. Selectie als invoer van Make watertight | NEE | `gesloten.py:59-60` `if rig is not None: hoort = rig_van(o) is rig and o.visible_get()`; selectie telt alleen zonder rig (r62 `hoort = o.select_get() ...`). Body heeft een rig, dus selectie speelt in beide routes geen rol. |
| 3. Body bestaat nog onder die naam | NEE (blijft Body) | Join behoudt naam en matrix van het actieve object. `gesloten.py:351` noemt de kopie `bron.name + "_gesloten"`, in beide routes `Body_gesloten`; `gesloten.py:364` `kopie["cj_bron"] = bron.name` = "Body". |
| 4. Armature-modifier en ouder | NEE | Join behoudt modifiers en ouder van het actieve object (Body); modifiers van de andere delen vallen weg, maar hun vertex groups gaan op naam mee en Body's eigen Armature-modifier vervormt ze. `gesloten.py:30-34` `rig_van` vindt via modifier of ouder dezelfde armature. |
| 5. Vertex groups | NEE voor het resultaat | De kopie krijgt `kopie.modifiers.new("Armature", "ARMATURE").object = rig` (`gesloten.py:360`, commentaar r358 "zonder vertex groups"); de remesh (r239) gooit groups toch weg. Het figuur hangt dus niet aan groups. |
| 6. Hoe Figure from rig het rig vindt | NEE | `betaald/rig.py:1067-1068` `mesh = context.active_object` / `arm = zoek_armature(mesh)`; `zoek_armature` (r203-209) leest de Armature-modifier van `Body_gesloten`, gezet in `gesloten.py:360`. Gelijk in beide routes. |
| 7. Hoe Figure from rig de delen vindt | NEE | `rig.py:1081` `mee, buiten = figuur_delen(context, mesh)`; de originelen zijn verborgen (`gesloten.py:365-366` `o.hide_set(True)`) en `visible_get()` sluit ze uit, dus `len(mee) == 1` in beide routes. `rig.py:1083` `self._al_dicht = len(mee) > 1 or bool(mesh.get("cj_voxel"))`: waar in beide via `cj_voxel` (`gesloten.py:265`). |
| 8. Tak in Make watertight | JA, en dat is de bedoelde factor | Join: één deel, `gesloten.py:216` `if len(delen) == 1:` (open_delen = hele samengevoegde mesh, r219). Zonder join: `gesloten.py:221-232` `samen_mesh` plus schil per open deel (log: "from Body + 2 parts", uitslag-c.md). |
| 9. Bijwerking: `cj_delen` | JA, zonder gevolg | `gesloten.py:361-362` zet `cj_delen` alleen bij meer delen; grep in `click_joints/` vindt alleen schrijven (`gesloten.py:362`, `rig.py:1097`, `beeldje.py:310`), nergens lezen. |
| 10. Bijwerking: welke meshes meegaan | JA, risico | A11 voegt alle MESH-objecten van de scène samen (`maak_kit.py:50` `meshes = [o for o in bpy.context.scene.objects if o.type == "MESH"]`), maar verwijdert eerst de hulpbol (`maak_kit.py:43-45` `if o.name.startswith("Icosphere")`). De reis verwijdert die niet. Zonder join valt een mesh zonder rig of onzichtbaar vanzelf weg (`gesloten.py:57-62`); met een letterlijke "join alle meshes" zou hij wel meegaan. Of de hulpbol in de reisimport staat: GOK (het log zegt "Body + 2 parts", dus hij hangt in elk geval niet aan de rig). |
| 11. Grens MAX_VLAKKEN_EXACT | NEE in 4.5+ | `gesloten.py:243` geldt alleen bij `len(delen) > 1 and solver_naam() == "EXACT"`; de reisjobs die tellen (streng vanaf 4.5, `toetsen_reis_vroid.py:117`) gebruiken Manifold. In 4.2 wel een verschil, maar daar is de eis alleen log (r118). |

## Eindoordeel: ZUIVER
Vooraf samenvoegen verandert in de VRoid-reis de selectie en de rigkoppeling niet (punten 1 tot 7). Het enige wezenlijke
verschil is de tak in Make watertight (punt 8), precies de factor die je wilt toetsen. Codex' keuze A 128f62314 tegen
B 25fe59494 met de standaardreis gelijk en zonder samenvoegen is daarmee ook zuiver: er schuilt geen verborgen selectie- of
rigverschil in het weglaten van de join.

Voorwaarde voor een eventuele latere join-variant (punt 10), één zin: voeg in A en B identiek alleen de meshes samen
waarvoor `rig_van(o) is arm and o.visible_get()` geldt, met Body actief, zodat de join precies dezelfde delen pakt als
`figuur_delen` en alleen de tak `len(delen) == 1` tegen `samen_mesh` verschilt.
