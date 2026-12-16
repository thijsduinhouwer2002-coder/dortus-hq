# Keuring winkeltekst Click Bind (gratis), 16 dec 2026, keurder
Wat ik keurde: `organisatie/codex/click-bind/winkel-gratis.md` (Extensions, Gumroad, Superhive) en `organisatie/codex/click-bind/winkelbeelden.md`, van Codex. Getoetst tegen `producten/bind-to-rig/LEESMIJ.md`, de code in `producten/bind-to-rig/click_bind/` (stand na baa5e7acf1), `proef/codex-na.txt`, `keuring/2026-12-16-codex-punten.md`, `proef/testset/avatar_d-verslag.json` en het beeld `avatar_d-voor-na.jpg` (zelf bekeken), en `organisatie/codex/click-bind/README.md`.
Akkoord: nee (drie kleine moet-punten; na die fixes is de tekst plaatsbaar)

## Deel A: klopt elke claim met code of proef?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Foutzin "Bone Heat Weighting: failed to find solution for one or more bones" staat als eerste regel in alle drie beschrijvingen (r17, r45, r79) en in de Gumroad- en Superhive-samenvatting (r41, r75). Zoekterm vooraan: goed. | Feit | Hoog | |
| A2 | VRoid-cijfers kloppen: 25.152 punten, Ctrl+P 25.152 zonder gewicht, Click Bind 0, Blender 5.3.0, T-pose (`avatar_d-verslag.json`, LEESMIJ r27). "Arms followed the rig" en "the shoe still tore" zie ik zelf in `avatar_d-voor-na.jpg`. | Feit | Hoog | |
| A3 | Bediening klopt met de code: N-balk, tab "Click Bind", knop "Bind to rig" (`__init__.py:90,98`); menu "Object > Parent > Click Bind: bind to rig" (`__init__.py:55,117`); Object Mode vereist (`poll`, r64). "Replaces existing weights for deform bones" klopt met `kern._schrijf` (r151-156). "Up to four deform bones per vertex" klopt (`MAX_BOTTEN = 4`). Rapport toont punten zonder gewicht en "No weight: ..." botten (`melding`). | Feit | Hoog | |
| A4 | **Superhive r91 noemt de optie "Keep limbs apart".** Die heet sinds baa5e7acf1 "Keep left and right apart" (`__init__.py:60`, Codex-punt B2). Een koper zoekt een optie die niet bestaat. | Feit | Hoog | |
| A5 | **Tagline Extensions (r13) "Bind messy character meshes to an existing armature" wijkt af van het manifest** (`blender_manifest.toml:6`: "Fixes Bone Heat Weighting: failed to find solution"). Op extensions.blender.org komt de tagline uit het manifest, dus een van beide is fout. De tekst van Codex mist de zoekterm in de tagline; het manifest belooft "Fixes", wat op schone modellen en bij Mixamo (niet getest) te sterk is. | Feit | Hoog | Eén tagline kiezen en in manifest plus winkeltekst gelijk zetten. |
| A6 | **Gumroad r53 noemt "a generated mesh" als gebruikssituatie.** Meshy, Tripo en andere gegenereerde modellen zijn niet getest (LEESMIJ r70 "Meer echte rommelige modellen (Meshy, Tripo, Mixamo)" staat nog open; winkelbeelden r30 geeft het zelf als GOK). Een koper met een Meshy-model leest dit als "werkt voor mij". | Feit | Hoog | Een proef op een echt Meshy- of Tripo-model; tot die tijd weglaten. |
| A7 | "Kit character built from separate meshes" (Superhive r81) en "a character assembled from a kit" (Gumroad r53): gedeeltelijk gedekt. VRoid bestaat uit 3 meshes (verslag) en de twee-blokproef slaagt; maar het enige echte kitmodel (RobotExpressive) gaf 0 lege punten terwijl Hips, Torso, Head, UpperArm en UpperLeg geen gewicht kregen, "geen bruikbaar beeld" (LEESMIJ r38). | Feit | Midden | |
| A8 | "Automatic Weights left all 25,152 vertices" geldt voor de glTF-import met `bone_heuristic="TEMPERANCE"`. Met de standaardimport waren het 17.575 (LEESMIJ r39). Wie het nadoet kan een ander getal zien; de tekst is niet onwaar, wel smal. | Feit | Hoog | |
| A9 | Eerlijke grenzen staan erin, per winkel: schone modellen niet beter (r31, r61, r97; LEESMIJ zegt "gelijk of iets slechter"), kleding kan het verkeerde bot volgen, arm trekt romp mee (r91), schoen scheurt, handwerk kan nodig zijn. Geen Ctrl+Z-belofte, wel "save a separate copy first" (r25, r57, r95): goed, want Ctrl+Z is niet getest. Mixamo wordt nergens genoemd: goed. | Feit | Hoog | |
| A10 | De weigeringen vooraf (gedeelde mesh, Mirror, vergrendelde botgroep, geen deform-bot; `controle.py`) staan niet in de tekst. Geen fout, maar een Mirror-gebruiker loopt er direct tegenaan. | Feit | Hoog | |
| A11 | Kopregel r3 zegt "wacht tot de blokkerende fouten zijn herkeurd": die nakeuring is gedaan en akkoord (`keuring/2026-12-16-codex-punten.md` r54-62). Winkelbeelden r30 noemt gedeelde meshes, Mirror en vergrendelde groepen als "geen belofte"; die worden nu geweigerd. Verouderd, niet schadelijk. | Feit | Hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen AI in titels of namen. "Generated mesh" staat alleen in de body (zie A6 voor de testreden). | Feit | Hoog | geen AI in titel |
| B2 | Extensions-tekst (r5-31) heeft geen prijs, geen Pro, geen link naar een winkel, geen upsell. | Feit | Hoog | extensions.blender.org 6.1 en 6.3 |
| B3 | Naam "Click Bind" past in de Click-familie. Op Gumroad en Superhive (eigen winkels, daar mag het) wordt Click Joints nergens genoemd: gemiste kruisverwijzing. FitClick bestaat al op Superhive (README r27); "Click Bind" verschilt genoeg. | Feit | Hoog | familie Click Joints |
| B4 | Cijfers zijn GEZIEN en herleidbaar; de link in winkelbeelden r28 wijst naar commit b98d12e, die bestaat en voorouder is van baa5e7acf1, en het verslag daar heeft dezelfde getallen. | Feit | Hoog | GEZIEN/DERDEN/GOK |
| B5 | Geen persoonsgegevens. Wel een GitHub-link met de accountnaam van de repo in winkelbeelden r28; dat is een interne notitie, niet voor de winkel. | Feit | Hoog | regel 2 |
| B6 | Geen meetlinks (utm) in Gumroad/Superhive-tekst; er staan ook geen uitgaande links in, dus nu niets te taggen. Bij een Click Joints-link (zie B3) wel een eigen `utm_source`. | Feit | Hoog | meten |

## Deel C: zou een koper het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Gumroad opent sterk: foutzin, dan "You raise the arm bone. The arm stays put." Herkenbaar probleem in één beeld. | | |
| C2 | De "niet beter op schone modellen"-zin staat in elke winkel aan het eind; eerlijk en niet storend. Goed. | | |
| C3 | Een Mirror- of linked-duplicate-gebruiker krijgt een weigering zonder dat de pagina het aankondigt. | Eén regel: "Click Bind changes nothing and tells you why if a mesh is shared, has a Mirror modifier or has locked bone groups." Dat is ook een vertrouwenspunt (veilig). | klein |
| C4 | Extensions-beschrijving is droog ("gives Automatic Weights another surface to work on"). Voor die site is neutraal prima. | | |

## Beeldenlijst (winkelbeelden.md)
| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| D1 | Alle vijf zijn echte Blender-opnames van bestaande proefmodellen; geen gegenereerde beelden (r3). Opname 1 en 3 zijn al bijna aanwezig als render (`avatar_d-voor-na.jpg`, zelf bekeken: links T-pose stil, rechts armen omhoog). Haalbaar. | Feit | Hoog |
| D2 | Opname 1 vraagt "twee Blender-vensters" en een clip: dat vraagt een opname van de echte interface, niet de achtergrondrender. Haalbaar maar nog niet gedaan; de foutbalk alleen als Blender hem echt toont (r20): goed. | Vermoeden | Midden |
| D3 | Opname 2 (eigen rommelig figuur): het onderbeen draait daar tot een lint (LEESMIJ r49). Kies een pose zonder knieknik, of laat het zien als grens. | Feit | Hoog |
| D4 | Licenties: AvatarSample_D CC0, CesiumMan CC-BY 4.0 met naamsvermelding (r24 regelt het). Goed. | Feit | Hoog |
| D5 | Het hoofdbeeld (opname 1) moet voor plaatsing door de blinde test en Daan of Lotte (CLAUDE.md, keuren). Niet in de lijst genoemd. | Feit | Hoog |

## Deel C: is het goed genoeg? (tekst; beelden bestaan nog niet)
| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Zelfde opbouw als [SkinKit](https://superhivemarket.com/products/skinkit) (falende Automatic Weights, dan de letterlijke fout), maar met een echt meetgetal en eerlijke grenzen, wat SkinKit en Voxel Heat niet doen. Zonder beelden niet hoger. |
| Zou ik het zelf kopen of downloaden op basis hiervan? | 8 | Als ik die foutmelding heb: ja, het is gratis, de stappen zijn kort en kloppen. |
| Zou Thijs er trots op zijn? | 8 | Eerlijk en concreet; na de drie fixes geen claim die het product niet waarmaakt. |

## Moet (blokkeert akkoord)
1. **Superhive r91:** "Keep limbs apart" wordt "Keep left and right apart" (naam in `__init__.py:60`).
2. **Tagline Extensions r13 en manifest gelijk zetten**, met de zoekterm erin en zonder "Fixes" (te sterk). Bijvoorbeeld "Bind to rig when Bone Heat Weighting fails to find a solution" (61 tekens, onder de 64, zonder punt). Het manifest wordt dan in de bouwer zijn eigen map aangepast, niet door de tekstschrijver.
3. **Gumroad r53:** "or a generated mesh" weg, tot er een proef op een echt Meshy- of Tripo-model is.

## Kan (mag later)
- Gumroad r53 en Superhive r81: "kit character" verzwakken of weglaten (RobotExpressive gaf lege kernbotten, A7).
- Eén zin over de weigeringen vooraf toevoegen in alle drie (C3).
- Gumroad en Superhive: "From the makers of Click Joints" met link en eigen `utm_source` (B3, B6). Nooit op Extensions.
- Bij het VRoid-getal kort de import noemen ("imported as glTF") of het verslag linken (A8).
- r3 en winkelbeelden r30 bijwerken: nakeuring is akkoord, weigeringen bestaan nu (A11).
- Winkelbeelden: blinde test en Daan of Lotte voor opname 1 toevoegen (D5); opname 2 zonder knieknik (D3).

## Nakeuring 16 dec 03:20, keurder
Gekeurd: `winkel-gratis.md` en `winkelbeelden.md` na 7e4518ada1, manifest na 2dea6fa. Getoetst tegen `producten/bind-to-rig/LEESMIJ.md`, `click_bind/__init__.py`, `controle.py` en `proef/meet.py`.
Akkoord: ja, na één woordwijziging hieronder (geen nieuwe keuring nodig)

| # | Moet-punt of nieuwe claim | Uitkomst |
|---|---|---|
| 1 | Superhive optienaam | Opgelost: "Keep left and right apart", gelijk aan `__init__.py:60`. |
| 2 | Tagline | Opgelost: tekst en `blender_manifest.toml:6` allebei "Bind to rig when Bone Heat Weighting fails to find a solution"; "Fixes" weg. |
| 3 | "or a generated mesh" | Opgelost: weg; ook "kit character" is weg (kan-punt A7). |
| 4 | Nieuw: zin over weigeringen vooraf (gedeelde meshdata, Mirror, vergrendelde groep van een deform-bot) in alle drie | Klopt met `controle.py:16-26`. |
| 5 | Nieuw: Superhive-uitleg Smooth, Fine hands, voxel-huid, 4 botten per punt, menupad | Klopt met `__init__.py:55-60`, `huid.py:117`, LEESMIJ stap 1 tot 6. |
| 6 | **Nieuw: Gumroad en Superhive "with the VRM/glTF importer (bone heuristic set to TEMPERANCE)"** | Onjuist genoemd: de proef gebruikte alleen Blender's glTF-import (`proef/meet.py:43`), niet de VRM-add-on; LEESMIJ noemt de gelijkenis met de VRM-add-on een GOK. Moet: "with Blender's glTF importer (bone heuristic set to TEMPERANCE)" in beide winkels. `winkelbeelden.md` r30 zegt het al goed. |

Verder geen nieuwe claims die het product niet waarmaakt. Hoofdbeeld (opname 1) blijft voor plaatsing naar de blinde test en Daan of Lotte (D5).
