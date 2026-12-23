# M52 · Lange video's voor de YouTube-zoekbalk · wo 23 dec 2026 · CONCEPT, niets geplaatst
**Uitslag:** nummer 1 is de foutmelding "Bone Heat Weighting" (Click Bind); het script staat hieronder. **Maar eerst live: nummer 2, de VRoid-film. Die ligt al klaar** (5:59, met ondertitels in beeld) en wacht sinds 15 dec alleen op een stem. Zonder stem en met muziek kan hij door naar de keuring.
GEZIEN = zelf met curl gelezen, 23 dec 08:30 NL, 10 YouTube-verzoeken, geen controlepagina. Titels, lengte en weergaven gelezen; **de video's zelf niet bekeken**, dus over hun kwaliteit zeg ik alleen wat daaruit blijkt.

## 1. Vijf onderwerpen, op volgorde van kans
| # | Zoekvraag en titel | Wat er staat | Waarom deze plek |
|---|---|---|---|
| 1 | **bone heat weighting failed** · Click Bind · titel in deel 2 | [200.873, 4 jaar, Blender 3.1](https://www.youtube.com/watch?v=7VLqDctzvAk); [125.732, 3 jaar, 18:48](https://www.youtube.com/watch?v=FuiY0wtxdHQ); [28.967, 2 jaar](https://www.youtube.com/watch?v=SgrkBvMoa0M); [14.229, 1 jaar, 4.2](https://www.youtube.com/watch?v=LtH0mgfL_ZM); [7.895, 9 mnd, 2:02](https://www.youtube.com/watch?v=9tBREx2AUzA) | Meeste vraag: 11 van 13 aanvullingen op "bone heat" zijn deze fout. In de eerste 14 staat geen titel met Blender 5. Tegen: druk, en een [nieuwe van 3 mnd](https://www.youtube.com/watch?v=KXL10oiuIuw) staat op 586 |
| 2 | **vroid 3d print** · Click Joints · "VRoid to 3D Print: Make Your Avatar a Poseable Figure (Blender)" | [865, 1 jaar](https://www.youtube.com/watch?v=uGuBhhExV3U); [2.914, 2 jaar](https://www.youtube.com/watch?v=xSd8GvC6xX8); [4.364, 5 jaar](https://www.youtube.com/watch?v=4rDsPBil908) | Bijna leeg, geen titel over poseren. Weinig vraag: de bovenste kreeg er 28 bij sinds 8 dec, 2 per dag. Wel precies onze koper |
| 3 | **action figure blender** · Click Joints Pro · "Turn a Rigged Character into a 3D Printable Action Figure in Blender" | [12.949, 4 mnd, 14:10](https://www.youtube.com/watch?v=XtfSeCm7cbo); verder vooral Nomad en Tinkercad | Loopt nu: 11.353 op 28 nov, dus 64 per dag. Wij beginnen bij een rig, zij vanaf nul |
| 4 | **blender ball joint** · gratis Click Joints, dan Pro · "Ball Joints in Blender for 3D Printing (Free Add-on)" | [29.561 op 15 dec, 4 jaar, Blender 3.0](https://www.youtube.com/watch?v=iXOR3AQp-NY) | 29 per dag (28 nov tot 15 dec). Oud, maar de gratis versie verkoopt minder direct |
| 5 | **armature not moving mesh** · Click Bind · "Mesh Not Moving with Armature? 4 Checks in Blender 5" | [346.782, 5 jaar](https://www.youtube.com/watch?v=4LAnlovSaEI); [146.568, 4 jaar, 1:07](https://www.youtube.com/watch?v=s2BkEVxUXKE); [3.156, 1 jaar](https://www.youtube.com/watch?v=icXh1GHfJ9Q) | Veel vraag, maar vaak is het een gratis klik (verkeerd gekoppeld). Pas na 1, met dezelfde modellen |

Reserve, na een ja van Thijs: Film 1 over de helm (Click Cuts) uit `m38-catpin-2312.md`.
**Verwachting per maand na twee maanden (GOK):** #1: 300 tot 1.200 weergaven, 2% klikt, 6 tot 24 bezoeken, 0 tot 1 verkoop. #2: 30 tot 150 weergaven, 14% klikt (zoals onze lange video: 10 op 71), 4 tot 20 bezoeken, 0 tot 1 verkoop. Een film alleen verandert dus weinig; ze tellen op omdat ze blijven staan.

## 2. Script nummer 1 · liggend 1920x1080 · 6:10 · geen stem
**Titel:** Fix "Bone Heat Weighting: Failed to Find Solution" in Blender 5 (Free Fixes)
**Miniatuur:** links bot omhoog en arm omlaag met Blenders melding, rechts arm omhoog. Twee woorden: "FAILED? FIXED."
**Vorm:** witte tekst onderin, hooguit twee regels, minstens 3,5 s. Elke toets groot in beeld. Bij elk menu inzoomen en 1 s stilstaan. Muziek: YouTube-audiobibliotheek, filter "geen naamsvermelding nodig", zacht. Dezelfde teksten ook als Engels ondertitelbestand uploaden.
**Modellen:** A = proeffiguur met 5 losse plaatjes, B = met open naden, C = binnenstebuiten (alle drie uit `v1b-gratisstappen-test.py`), D = VRoid AvatarSample_D.

| Tijd | In Blender | Te zien | Tekst in beeld (Engels) |
|---|---|---|---|
| 0:00 | A, armbot draait (R) | bot omhoog, lijf stil, Blenders melding vergroot | The bones move. The character doesn't. |
| 0:07 | zelfde beweging na fix 1 | arm gaat mee | You can fix this for free. Fix 1 cleared the warning on both of our test models. |
| 0:15 | Edit Mode, punten kiezen (1), Select > Select All by Trait > Ungrouped Vertices | hele figuur licht op | Not one vertex got a weight. |
| 0:27 | inzoomen op de borst, van opzij | plaatjes zweven voor het lijf | Five loose plates. The body sits between them and the bone. / One blocked part can make the whole mesh fail. |
| 0:42 | Object Mode, File > Save Copy, dan Ctrl+Z tot de koppeling weg is | Armature-modifier verdwijnt | Save a copy. Then undo the failed parenting. |
| **0:52** | **FIX 1.** Mesh kiezen, Tab, P > By Loose Parts | 1 object wordt 6 in de Outliner | Fix 1: separate the loose parts. |
| 1:10 | Tab. Outliner: eerste deel, Shift-klik laatste deel, Ctrl-klik de rig | rig licht op als laatste | Meshes first, armature last. The order matters. |
| 1:25 | Ctrl+P > With Automatic Weights | geen melding | No warning this time. |
| 1:35 | rig, Ctrl+Tab (Pose Mode), arm en knie | lijf en plaatjes bewegen mee | Now the body follows. |
| 1:50 | Object Mode, alle delen, lijf als laatste, Ctrl+J | 6 objecten worden 1, arm beweegt nog | Want one mesh again? Join them, body last. The weights stay. |
| 2:05 | alleen een oog of knoop faalt: Ctrl+P > With Empty Groups, Edit Mode, A, Vertex Groups, bot kiezen, Weight 1, Assign | een plaatje volgt het borstbot | Does one small hard part still fail? Give it to one bone by hand. |
| **2:25** | **FIX 2.** B, Ctrl+P geeft de melding. Ctrl+Z, Tab, A, M > By Distance | Blender meldt 40 punten weg | Fix 2: merge doubles. Exports often split the mesh at the seams. |
| 2:45 | paneel linksonder: Merge Distance | getal in beeld | Keep the distance small, or lips and fingers melt together. |
| 2:55 | Tab, koppelen als bij fix 1 | geen melding, arm beweegt | It worked on this model. On the first one there was nothing to merge. |
| **3:05** | A opnieuw: Ctrl+A > Scale, koppelen | melding komt terug | Applying the scale did not clear it in our test. / Still do it before rigging: the Blender manual recommends it. |
| 3:20 | C: Overlays > Face Orientation, Edit Mode, A, Shift+N | rood figuur is niet meer rood | Red outside? The faces point inwards. Shift+N turns them. / This gives bad weights without any warning. |
| **3:40** | **FIX 3.** A: rig en mesh, Ctrl+A > Scale. Mesh, Shift+D, Enter, naam "proxy" | tweede object in de Outliner | Fix 3, for layered characters: calculate the weights on a simple copy. |
| 3:55 | proxy: Object Data > Remesh > Voxel, 0.01 m, Voxel Remesh | dicht rooster | Voxel Size 0.01 m for a character of about 1.7 m. |
| 4:08 | Edit Mode, Alt+A, muis op lijf, L, H. Rest: A, X > Vertices. Alt+H | kruimel blijft over en gaat weg | Delete loose crumbs inside or next to the body. |
| 4:25 | proxy, dan rig: Ctrl+P > With Automatic Weights. Origineel, dan rig: Ctrl+P > With Empty Groups | geen melding | Copy: Automatic Weights. Original: Empty Groups. |
| 4:42 | Outliner: origineel, Ctrl-klik proxy als laatste. Object > Link/Transfer Data > Transfer Mesh Data > Vertex Group(s) | keuzelijst, 2 s stil | Original first, copy last. Transfer the vertex groups. |
| 4:55 | paneel linksonder: Nearest Face Interpolated, All Layers, By Name. Proxy verbergen | drie velden een voor een omkaderd | Set these three. Then hide the copy. |
| **5:08** | Ungrouped Vertices, daarna arm en knie | niets licht op | Check it: nothing selected means every vertex has a weight. / Then pose it. You may still need to paint. |
| **5:22** | D: Ctrl+P, melding. Ctrl+Z, alles kiezen, N > Click Bind > Bind to rig | verslag, arm en vingers bewegen | We make Click Bind. It does fix 3 with one button. / A VRoid avatar, its own weights removed first. Processing time cut. |
| 5:45 | D: knie buigt diep | schoen in beeld, niet wegsnijden | Deep knee bends still tore the shoe. Your character needs a rig that already fits. |
| 5:57 | D zwaait | link in beeld | Try the free fixes first. Which one worked for you? |

**Hoofdstukken:** 0:00 The error · 0:52 Fix 1: separate loose parts · 2:25 Fix 2: merge doubles · 3:05 Scale and normals · 3:40 Fix 3: voxel copy · 5:08 Check your weights · 5:22 One button: Click Bind
**Beschrijving:** Automatic Weights failed and your character stays put? Three free fixes, step by step, in Blender 5.3. We make Click Bind, the add-on at the end, so we're biased: try the free fixes first. The test figures are simple models we made for this error, so your result can differ. All steps in text: `dortus.com/click-bind/gids/bone-heat-weighting-failed/?utm_source=youtube-bone-heat` · Click Bind, $14.99: `dortus.com/click-bind/?utm_source=youtube-bone-heat-bind`

## 3. Nagekeken, en wat nog niet
- Menunamen en velden: taalbestand van onze lokale Blender 5.3.0. Sneltoetsen (P, M, L, H, Shift+N, Ctrl+P, Ctrl+J, Ctrl+A, Shift+D, Ctrl+Tab en klikken in de Outliner): lokaal toetsenbestand (GEZIEN). Volgorde van de stappen: onze live gids. Uitkomsten: `v1c-artikel-definitief-2312.md` (5.3.0 en 4.2.23).
- Eerder deze ronde las ik negen keer een pagina op docs.blender.org, voor de regel dat we die site met rust laten. Dit stuk leunt daar niet meer op.
- **Niet in Blender gedraaid door mij.** Drie punten eerst proberen: 2:05 (los deel met de hand), 4:42 (in de proef ging het overzetten via Weight Paint, daar staan de velden andersom) en fix 1 op D. **Lost splitsen D gratis op, dan moet 5:22 anders;** `m27-bindmeting-2312/draai.py --alleen vroid-d` geeft dat antwoord.
- Neem op met de versie van Click Bind die dan in de winkel staat. De site noemt nu 0.2.3.

## 4. Wat er al is en hoeveel werk (GOK, tijd van een agent, vooral rekentijd)
| Hergebruik uit `ontwerp/winkelset/` | Voor |
|---|---|
| `bind_opname.py`, `bind_opname.sh` | 0:00 en 5:22 tot 6:10: menu, vergrote melding, knop, arm, vingers, knie. Verwacht VRoid-botnamen: voor A, B en C een eigen lijst maken |
| `film()` in datzelfde script | knippen, inzoomen, muispijl en tekst op tijd staan er al in. Maakt film zonder geluid |
| `short_a_opname.py`, `opname_vloeiend.py` | muis, klikken, camera, venster |
| Niet hier: `v1b-gratisstappen-test.py` | bouwt A, B en C |

- **#1: ongeveer 2 uur.** Nieuw script voor de gratis stappen 20 min, drie proeven 30, volle opname 20 tot 35 (0,2 s per beeld, gemeten bij short_a), montage 15, keuring en herstel 20.
- **#2: ongeveer 30 tot 45 minuten.** Film: [release yt-lang-1](https://github.com/thijsduinhouwer2002-coder/dortus-hq/releases/tag/yt-lang-1), `yt-lang.mp4`, bijgewerkt 15 dec. Spoor met de stem eraf, muziek eronder, controleren of de tekst zonder stem lang genoeg staat, de regels over de stem in `commercie/plaatsrij/2026-12-12-youtube-lang.md` vervallen dan (zonder die stem kloppen ze niet meer), keuren. Opgenomen met Pro 1.2.29, de winkel heeft 1.2.30: nakijken of er iets zichtbaar anders is.

## 5. Volgorde en stopregel
#2 deze week, dan #1, dan #3. Elke film een vaste reactie en een Short met "Related video" ernaartoe. Na 28 dagen in Studio kijken: minder dan 100 zoekvertoningen per film, dan geen vierde op dit recept (regel van 8 dec). Goed teken: 5 bezoeken via de eigen meetlink (GOK).
