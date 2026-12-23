# M12 · Gameregel voor Click Bind en aanvraag bij magictools · wo 23 dec 2026
**Uitslag: de alinea en de aanvraag liggen klaar als concept, nog niet gekeurd.** Eerst de patch live, dan pas de aanvraag: hun regel vraagt een gametool, en onze pagina noemt games nu niet. Een Japanse /click-bind/ bestaat niet (GEZIEN in de sitemap), dus er is één patch.
## 1. Wat is er echt getest (GEZIEN, `producten/bind-to-rig/LEESMIJ.md` en `proef/breedte/v023/`)
Blender 5.3.0, eigen gewichten weg, opnieuw binden, arm omhoog en knie gebogen. Eén pose, met v0.2.3.
- **KayKit, 9 figuren (8 GLB, 1 FBX): alle 9 goed.** Grootste afwijking 1,3 tot 4,4% van de hoogte (v0.1: 25 tot 33%, fout). Automatic Weights gaf de Bone Heat-fout bij 4 van de 6 KayKit-figuren waarop Codex dat naliep, dus niet bij allemaal.
- **Vijf figuren met een Mixamo-skelet:** Xbot en Michelle goed, Soldier (riemtasjes) en de Tripo-figuur matig, de Meshy-figuur matig (jasflap rekt). Dit staat al eerlijk in de vragen op de pagina. Een echte Mixamo-FBX is niet getest.
- **Niet getest:** de stap naar Unity, Godot of Unreal. Dat staat daarom ook in de alinea.
## 2. De alinea (patch: `m12-gameregel-2312.patch`, nieuw blok vóór de bundel)
> **Game characters move with their rig, too.** Making a game? Get your character moving in Blender before you export it. We removed the original weights from nine low-poly KayKit game characters and bound them again with Click Bind. In our test pose, the raised arm and bent knee followed the rig.
> Click Bind saves the weights as normal Blender vertex groups, with up to four deform bones per vertex. Four is also the default in Blender's glTF exporter, in Unity's model import settings and for GPU skinning in Unreal Engine. Godot stores four or eight. Click Bind doesn't add or rename bones. We tested the binding in Blender, not the import into each engine, so export one character as FBX or glTF and check a pose there first.

`git apply --check` is goed op site-winkelset-g, en die pagina was gelijk aan live. Niet in een browser bekeken (geen Chrome).
## 3. Bewijs per bewering
| Bewering | Bron |
|---|---|
| hooguit 4 botten, gewone vertex groups, geen botten erbij | code: `kern.py` regel 40 (`MAX_BOTTEN = 4`), 131 (`beperk`), 158 (`_schrijf`) |
| glTF-export: standaard 4 | [broncode exporter](https://github.com/KhronosGroup/glTF-Blender-IO/blob/main/addons/io_scene_gltf2/__init__.py): `export_influence_nb`, `default=4` |
| FBX-export neemt vertex groups per bot mee | [broncode exporter](https://github.com/blender/blender/blob/main/scripts/addons_core/io_scene_fbx/export_fbx_bin.py), regel 1870 e.v.; de handleiding zegt hier niets over |
| Unity: standaard 4 | [Rig-tab](https://docs.unity3d.com/6000.3/Documentation/Manual/FBXImporter-Rig.html): "Standard (4 Bones) ... This is the default" |
| Unreal: standaard 4 | [projectinstellingen](https://dev.epicgames.com/documentation/en-us/unreal-engine/rendering-settings-in-the-unreal-engine-project-settings): "instead of the default of 4 for GPU skinning" |
| Godot: 4 of 8 | [Mesh](https://docs.godotengine.org/en/stable/classes/class_mesh.html): "Contains either 4 or 8 numbers per vertex" |
## 4. Aanvraag bij magictools (README.md, Graphics > Animation, tussen Cascadeur en Fusion Character Animator)
Titel: `Add Click Bind to Graphics > Animation`. Eén regel toevoegen, verder niets aanraken:
```
- :moneybag: [Click Bind](https://dortus.com/click-bind/?utm_source=magictools&utm_medium=listing&utm_campaign=bindgids-2312) - Blender add-on that binds a game character to its existing rig when Automatic Weights fails, with up to four deform bones per vertex. Tested in Blender on KayKit characters; some weight painting may remain.
```
Beschrijving, met hun twee vragen letterlijk:
> **Why do you think the link is worth adding on this list?** Game characters built from layered or separate parts can fail in Blender with "Bone Heat Weighting: failed to find solution". Click Bind binds them to the rig they already have, so they can be posed and animated before export to a game engine. We tested it in Blender on nine KayKit game characters. We have not tested the import into each engine, and results vary by model. I'm the maker. The line is in alphabetical order between Cascadeur and Fusion Character Animator.
> **Does this project has any License?** GPL-3.0-or-later. It is sold for $14.99, so it is tagged `:moneybag:`.

Regels nagelopen ([README](https://github.com/ellisonleao/magictools#submission-rules), [AGENTS.md](https://github.com/ellisonleao/magictools/blob/master/AGENTS.md)): https, link geeft 200, alfabet klopt, één label, nog niet in de lijst of in de 79 open aanvragen. Zwakste punt blijft "not a general tool".
## 5. Betaald en opgenomen, alle met `:moneybag:` (GEZIEN, GitHub-API)
- [Chunkyard, #572](https://github.com/ellisonleao/magictools/pull/572): $29, opgenomen 3 dec, dezelfde dag. [Animate4Me, #521](https://github.com/ellisonleao/magictools/pull/521): 13 nov, maker meldt zich, zelfde rubriek. [Riggy, #426](https://github.com/ellisonleao/magictools/pull/426): 28 okt, na 27 dagen, zelfde rubriek.
- Het dichtst bij ons: [AnimKit, #384](https://github.com/ellisonleao/magictools/pull/384), betaald pakket voor Maya, 13 juli. Sinds 11 dec is niets meer opgenomen: reken op wachten.
## Voor de hoofdchat
Laten keuren, patch live, daarna de aanvraag. Volgende vraag: komt een gebonden KayKit-figuur goed aan in Godot? Lukt die proef, dan kan de zin "not the import" voor Godot weg.
