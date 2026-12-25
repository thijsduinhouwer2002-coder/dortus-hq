# X27 · Opnamelijst: VRM naar STL · voor één bouwer, één run

**Straat:** `commercie/filmpjes/touch-lang/` (cloud, Linux met Xvfb): `neem_op.sh` + stappen-json, `render.py`, `stem.py`, `montage.py`. Daar valt het beeld vanzelf op de stem, en de Click Together-film (live 25 dec) kwam eruit. Die straat draait niet op de HP. Kopieer hem naar een eigen map, wijzig het origineel niet. Moet het toch op de HP: `lang_bind_opname.py` heeft Remesh, L en Voxel Size al (`kopie_verloop`), maar die montage heeft geen stem.
**Figuur:** AvatarSample_G (CC0), `avatarsample_g.zip` van https://opengameart.org/content/vroid-studio-cc0-models. De .vrm erin is byte voor byte ons `avatar_g.glb`: sha256 begint met `ad5750ce944b7081` (GEZIEN). OpenGameArt weert AI-agents in robots.txt (GEZIEN 25 dec), dus niet zelf ophalen: de hoofdchat zet `dortus-uitgaven/recept-video/avatars/avatar_g.glb` als `avatar.glb` klaar voor de bouwer (CC0, delen mag). **Dit is de enige stap die op iemand wacht.**
**Blender:** 5.3.0, `ui_scale` 1.4, Engels, geen Click Joints geïnstalleerd: deze film heeft de add-on niet nodig.

## Stap 0. Tussenstanden maken (zonder scherm)
Kopieer `naspelen-x23.py` naar je werkmap (hij schrijft STL's naast zichzelf). Hij speelt de hele route na: `blender -b --factory-startup --python naspelen-x23.py -- avatar.glb goed 0.5`, en nog eens met `zonder`. Zet in je eigen kopie na elke `STAP`-regel een `save_as_mainfile`, zodat elke opname los te starten is en een fout niet alles overdoet. Gebruik in deze kopie ook `bone_heuristic="TEMPERANCE"` en de factor 173.

| Stand | Na | Moet kloppen, anders stoppen |
|---|---|---|
| s1 | import | hoogte 1,737; 3 meshes; `belicht()` gedraaid |
| s2 | armen omlaag (60 graden), één elleboog, hoofd recht | hoogte nog 1,737 |
| s3 | Convert + By Distance | geen rig-modifier meer; open randen haar rond 148 (was 8.242) |
| s4 | mm + schaal 173 + Apply | hoogte 300,5 mm; schaal 1,1,1 |
| s5 | By Material + Solidify | jurk Complex 1,5; haar en achterhaar Simple 1,5 |
| s6 goed / s6 zonder | Convert, Join, Remesh 0,5 | goed: 0 open randen, jurk van onderen open. zonder: noteer het aantal stukken voor scène 9 |

## Schermopnames
Muis en toetsen echt, elke toets groot in beeld, bij elk menu 1 s stil. Voor elk veld inzoomen (`kaders` in `maak_film.py`): de letters van de eigenschappen zijn anders te klein.

| Code | Begin | Stappen (woorden uit `opname.py`) | Eis | Scène |
|---|---|---|---|---|
| A1 | s1 | `beeld` van voren naar schuin onder de jurk, `beeld` naar de haarpunten, `python`: gezicht en haar 0,25 m opzij en terug | rand van de jurk zichtbaar als dun vel | 2 |
| A2 | leeg bestand met kubus | `klik` kubus, `toets` Delete, `klik` File, Import, glTF 2.0, `avatar.glb`, Bone Dir op Temperance, Import glTF 2.0 | avatar in beeld; neutrale map, geen eigen pad | 3 |
| A3 | s1 | `klik` rig in de Outliner, `klik` modusmenu, Pose Mode, `bot_echt` `J_Bip_L_UpperArm` en `J_Bip_R_UpperArm`, dan `J_Bip_L_LowerArm` | `vangnet` in film.json is leeg | 4 |
| A4 | s2 | Object Mode, `klik` + ctrl op Body, Face, Hair001, Object, Convert, Mesh; rig klikken, `toets` h; weer drie meshes, Tab, a, m, By Distance, Tab | melding "Removed ... vertices" leesbaar | 5 |
| A5 | s3 | Scene-tab, twee velden; `toets` shift+d, Escape, ctrl+j, n; Dimensions Z; Delete; drie meshes, s, 173, Return; View, Frame Selected; ctrl+a, Scale | Z toont 1.737 en daarna 300 op het figuur; som als kaart naast het beeld | 6 |
| A6 | s4 | Body, Tab, a, p, By Material, Tab; jurk klikken, Modifiers, Add Modifier, Generate, Solidify, Complex, 1.5; haar en achterhaar: Simple, 1.5 | jurkrand van onderen zichtbaar dikker; geen pieken in het haar | 7 |
| A7 | s5 | alle meshes, Object, Convert, Mesh, ctrl+j, ctrl+s; Data-tab, Remesh, Voxel Size 0.5, Voxel Remesh, `wacht_tot` klaar (`film` 1 s) | één object, label "Waiting time cut" | 8 |
| A8 | s6 goed | Tab, alt+a, muis op figuur, l, ctrl+i, `beeld` dicht op een kruimel, x, Vertices | alleen kruimels gekozen, figuur blijft heel | 9 |
| A9 | na A8 | toets 2, alt+a, Select, Select All by Trait, Non Manifold; Tab; File, Export, STL; Selection Only aan, Scene Unit uit; opslaan | 0 randen gekozen; STL rond 300 mm hoog, rond 62 MB | 10 |
| B1 | browser of eigen beeld | `dortus.com/click-joints/joint-check/` met hetzelfde bestand, uitslag met groene en witte punten. Eerst `localStorage.setItem('umami.disabled','1')` | uitslag eerlijk laten zien, ook de witte | 12 |

Valkuilen: in de Outliner heet na By Material het achterhaar `Body` en de jurk `Body.002`: hernoem ze **niet** stil, zoom in op de klik · lijf en remesh in Material Preview worden grijs na het samenvoegen: dat hoort zo.

## Renders (Cycles, elk één stilstaand beeld van 2560 breed; `montage.py` zoomt langzaam)
| Code | Wat | Bron | Scène |
|---|---|---|---|
| R1 | s6 goed op een houten bureau, in kleur, camera op ooghoogte van het figuur, zacht raamlicht, meetlint of kopje voor de maat | kleur: `kleur()` in `ontwerp/winkelset/kleur_vroid.py`; bureau: eiken blad en HDRI's (Poly Haven) in `dortus-uitgaven/recept-video/assets` op de HP | 1, 11, 13 |
| R2 | precies R1, maar het figuur in één lichtgrijze kleur | zelfde scène | 11 |
| R3 | s6 zonder en s6 goed, zelfde camera van schuin onder, zelfde licht; ook elk los | `render.py` als voorbeeld; opzet zoals `3-skirt.jpg` in onze gids | 1, 9, miniatuur A |
| R4 | gezicht dichtbij, grijs | R2 | 11 |

R1 is het beeld waar de film op staat of valt: bekijk hem zelf naast een echte figuurfoto. Oogt het bureau nep, neem dan de donkere plank van `atelier.py`; die kent Thijs. Niet gebruiken: `renders/3.png` en `lang-vroid/platen` in scène 1, want daar zie je de gewrichten van Pro, en deze route geeft een vast beeld.

## Bestaat al, niet opnieuw maken
- Lus open en dicht: `dortus-uitgaven/winkelset-2212/renders/lus-vroid-d/0001.png` tot `0028.png` (scène 12, met label `3D render`).
- Kaart hernoemen: `dortus-uitgaven/winkelset-2212/lang-vroid/platen/hernoemen.png` (P2; tekst nakijken). P1 is een nieuwe kaart met alleen woorden, geen nagemaakt VRoid-scherm.
- Vergelijking met de ridder: `dortus.com/click-joints/gids/make-manifold-deletes-object/3-skirt.jpg`. Alleen als noodgreep voor R3, met andere tekst: daar waren het 3.388 stukken.

## Stem en montage
1. Tekst per scène letterlijk uit `script.md`, `am_michael`, snelheid .96. Uitspraak: VRoid "V-Roid", VRM "V R M", GLB "G L B", STL "S T L", glTF "G L T F", 0.001 "zero point zero zero one", 1.737 "one point seven three seven", 173 "one seventy-three".
2. `muziek` op `aan: False`. De ingebouwde muziek komt ook uit code; pas aanzetten als Thijs een nummer kiest.
3. Eerst `--proef alles` (contactblad) bekijken, dan de film. Uit de montage komen `uit.srt` en `uit-hoofdstukken.txt`: tijden overnemen in `teksten.md`.
4. Klaar als: figuur en kapotte jurk binnen 10 s, product hooguit 20 s, geen stilstand langer dan 8 s, elke waarde leesbaar op een telefoon, elk hoofdstuk langer dan 10 s.
5. Uploaden (hoofdchat): eerst privé, "Altered content" op Yes (computerstem), niet voor kinderen, Engelse en Japanse ondertitels.
