STATUS: GEKEURD (aparte keurder-agent, keuring-2026-12-11-eerlijkheid.md; moet 1 en 2 en kan 1 tot 5 verwerkt). Sitedeel GEPLAATST door de maker; plakregels A tot F wachten op de hoofdchat. Hoofdchat 11 dec: B (Superhive, itch, Gumroad, curl GEZIEN), D (BOOTH gratis 0.1.9 aan, 0.1.4 uitgevinkt, niet gewist) en E (Superhive Lite-tekst 0.1.9; Lite-versie had 0.1.9 al) GEPLAATST. A, C en F terug naar maker: A botst met twijfelblok (standaard Mixamo 7), BOOTH Pro heeft geen ruimte (5982 van 6000).

# Eerlijkheidsronde: wat zeggen de winkels en dortus.com, en klopt het?

Webpagina's lees je met `curl` in Bash, nooit met WebFetch. Alle pagina's met gewone curl gelezen op vr 11 dec. Bronnen voor de waarheid: code in `producten/blender-gewrichten/click_joints/` (gratis) en `click_joints/betaald/` (Pro), de zips in `uitgave/`, `KAART.md`, `architectuur.md`, `e2e/toets_namen.py` en `organisatie/voorraad/bevindingen-mixamo-2026-12-10.md`.

Afkortingen: SH Superhive, GR Gumroad, IT itch, BO BOOTH, EX extensions.blender.org, CJ dortus.com/click-joints/, DO docs, AV dortus.com/avatar/, HO homepage.

## 1. Tabel: bewering, waar, klopt het?
| # | Bewering (kort) | Waar | Klopt? | Bron |
|---|---|---|---|---|
| 1 | Gratis: ball en pin joints, één tegelijk, bereik in graden, fitkleur, Auto size, speling in mm, Make watertight, STL en 3MF | SH, GR, IT, BO, CJ, EX | **ja** | gratis code: gewricht.py, waaier.py, kleur.py, gesloten.py, exporteer.py, drie_mf.py |
| 2 | Pro: Figure from rig, scharnieren met eindstop op 90, 115, 135, zes lichaamsdeelknoppen, enkels, Make figurine (magneet 6 x 3 mm), VRoid | SH, GR, IT, BO, HO | **ja** | betaald/rig.py, scharnier*.py, beeldje.py |
| 3 | "Fit test strip" staat in de Pro-lijst | SH, GR, IT, BO, EX | **ja**: de knop zit in Pro (betaald/testkaart.py) | testkaart.py |
| 4 | "The free fit test strip" (ball-joint-gids) | dortus.com gids | **half**: de STL op /click-joints/#fit-test is gratis, de knop in Blender is Pro. Stond door elkaar | CJ #fit-test, testkaart.py |
| 5 | "Pro: ... and the Fit test strip" (regel onder de knoppen, 4 gidsen) en "Fit test strip (Pro)" | dortus.com gidsen | **half**, zelfde reden | idem |
| 6 | In het gratis paneel zie je de Pro-knoppen met een slotje | IT gratis, BO gratis | **ja** voor de zips van onze eigen winkels (click_joints_direct-0.1.4 en 0.1.9 hebben `direct.py` met LOCKED); **nee** voor extensions.blender.org (daar geen slotjes, zo hoort het) | zips in uitgave/ |
| 7 | BOOTH gratis biedt `click_joints_direct-0.1.4.zip` | BO gratis | **verouderd**: nieuwste is 0.1.9 (0.1.4 mist o.a. Load sample character en de Mixamo-schaalfix van 0.1.7) | CHANGELOG.md, uitgave/ |
| 8 | "Lite is the same code as the free Click Joints 0.1.4" | SH | **verouderd**: gratis is nu 0.1.9 | CHANGELOG.md |
| 9 | Herkent Rigify, Mixamo, Auto-Rig Pro, Unreal, Character Creator, VRoid, 3ds Max Biped, Daz (en MMD) | SH, GR, IT, BO, CJ, HO, DO | **ja**, als namen: elke naam staat in `e2e/toets_namen.py` | toets_namen.py, kern/botten.py |
| 10 | "Reads Mixamo, CATS and Unity humanoid bone names" | SH, GR, IT, BO, DO | **ja** | rig.py (#1152, #1153) |
| 11 | "Figure from rig reads ... VRChat avatars" en titels "Turn your VRChat avatar into ..." | CJ, SH, GR, IT, BO | **te ruim**: getest op een eigen testfiguur met CATS- en Unity-humanoid-namen (9 van 9), nog nooit op een gekochte VRChat-avatar. Nergens staat dat erbij | KAART.md #1152/#1153 |
| 12 | Mixamo: "turns your Mixamo character into a poseable figure" | SH, GR, IT, BO, CJ | **te ruim**: 9 van 9 op een MakeHuman-figuur met Mixamo-namen; op één echt Mixamo-model van een koper (10 dec, 300 mm, Blender 5.2) alleen beide ellebogen. Op de winkels staat geen Mixamo-testregel | bevindingen-mixamo, architectuur.md r. 80 |
| 13 | Furry | nergens | geen bewering gevonden; niets te doen (ter info: op een eigen furry-testfiguur gaf Pro vóór #1073 7 van 9, KAART r. 21) | KAART.md |
| 14 | VRoid AvatarSample_D op 300 mm: alle 9 gewrichten | GR, BO ("1.2.15 で ... 9つの関節がすべて") | **ja**: 9 van 9 sinds 1.2.15 op 300 mm | KAART.md r. 31 (GEZIEN Bram) |
| 15 | /avatar/: "version 1.2.15 ... 8 joints in 9 parts ... neck skipped (the video above)" | AV | **botst met 14**: zelfde versie, ander getal. Het filmpje is mogelijk met een eerdere build gemaakt (GOK). Ik heb erbij gezet dat de gratis kit 9 gewrichten heeft; de oude zinnen laat ik staan tot de maker van het filmpje het bevestigt | KAART.md r. 31, filmonderschrift AV |
| 16 | Gratis kit: 30 cm, 10 delen, 9 gewrichten, 0,20 mm, fit_test met 5 kogels en 5 scharnieren | GR gratis, BO kit, AV | **ja** | plak-gratis-avatarkit.md, levering/maak_kit |
| 17 | Vier VRoid-avatars op 300 mm in 5.2, één van 6 naar 8 | AV, GR, BO | **ja** | KAART #953 |
| 18 | Getest op een MakeHuman-figuur op 300 mm in Blender 4.2 | SH, GR, IT | **ja** | architectuur.md |
| 19 | "Make it about 30 cm tall: select the armature ... until the Item tab shows a height of about 0.3 m" | SH, GR, IT, BO (JP) | **onnauwkeurig**: de Item-tab van de armature toont de botten, niet de mesh. Docs en Mixamo-gids zeggen sinds vandaag: lees Dimensions Z van de mesh | docs (site d98c57b) |
| 20 | "Works best at about 200 mm or more" naast "make it about 30 cm" | overal | **ja**, geen tegenspraak (30 cm is de geteste maat) | proeven op 300 mm |
| 21 | "On a realistic figure at 150 mm the arms are too thin for a hinge" | SH, GR, IT, BO | **niet opnieuw gemeten** sinds de reparatie (met oudere code: ellebogen "Too thin" op 150 en 180 mm) | ontwerp-1.1.md r. 133 |
| 22 | Tested on Blender 4.2 LTS, 5.2 LTS (en 5.3) | alle | **ja** (EX noemt 5.3 niet, dat is geen fout) | e2e |
| 23 | Updates: "12 months of updates" | SH, GR, IT, BO | **botst** met CJ "$19 once, all Pro 1.x updates included" | plak-jinxxy-artstation.md r. 109: "12 months" is Superhive-beleid |
| 24 | "Pro does the whole figure in one click" | CJ, DO, IT gratis, GR gratis | **ja voor de knop**; bij Mixamo en VRChat eerst schalen (staat op SH, GR, IT, BO en DO). Niet aangepast | |
| 25 | Ball joints op schouders, heupen en nek; scharnieren op ellebogen en knieën | CJ, HO, DO, SH, GR, IT | **ja** voor een gewone rig. Bij VRoid wordt de heup een scharnier als er geen kogel past (rig.py r. 1275); dat staat op AV en BO | rig.py |

## 2. Rechtgezet op dortus.com (site-commit volgt na keuring)
- **Ball-joint-gids** (punt 4): "The free fit test strip (an STL download, made with Click Joints Pro) prints five joints ... Pro can also build one in Blender with its Fit test buttons."
- **Vier gidsen, regel onder de knoppen** (punt 5): "Pro: hinges with end stops, Figure from rig for a rigged character, and Fit test buttons that build a test strip in Blender. The ready-made fit test strip (STL) is free."
- **Poseable-gids**: "Fit test strip: five joints ... The ready-made strip is a free STL download; Pro can also build one in Blender." **Print-in-place-gids**: "Fit test strip (a free STL download, or built in Blender with Pro): five joints ..."
- **/avatar/ bovenaan** (kan-punt keurder): "hinges ... that stop where your rig stops" wordt "hinges at the elbows, knees and hips, each with an end stop (from your rig if it sets limits, otherwise a preset for that body part)". Een VRoid-rig heeft geen grenzen, dus daar is het een preset.
- **/avatar/ "What we tested (honest)"** (punten 11 en 15): erbij "Our free print kit of the same avatar, made with a later version, has 9 joints in 10 parts. VRChat avatars: we tested the bone names from CATS and Unity humanoid on our own test figure, not yet on an avatar bought from BOOTH."
- **/click-joints/** (punt 11): "VRChat avatars" wordt "VRChat avatars with CATS or Unity humanoid bone names".

## 3. Plakregels voor de hoofdchat
**A. Superhive, Gumroad en itch (Pro).** Direct na de zin `It reads Mixamo, CATS and Unity humanoid bone names.` (staat letterlijk op alle drie, in de alinea "Mixamo or VRChat FBX?") een nieuwe zin:
```
Mixamo and VRChat: Figure from rig placed all 9 joints on our test figures with Mixamo, CATS and Unity humanoid bone names. On one customer's Mixamo character, scaled to 30 cm in Blender 5.2, it placed only the elbows, and we have not yet tested an avatar bought from BOOTH. Not sure about yours? Send it for a free Pro demo.
```
**B. Zelfde drie winkels, schaalstap** (punt 19). Vervang `select the armature, press S and scale it until the Item tab shows a height of about 0.3 m.` door:
```
select the armature, press S and scale it until the mesh is about 0.3 m tall (select the mesh, press N and read Dimensions Z in the Item tab).
```
**C. BOOTH Pro (9296907).** In "テストした結果（正直に）", aan het eind van die alinea:
```
Mixamo・VRChat：Mixamo、CATS、Unity Humanoid のボーン名を使ったテスト用フィギュアでは、9つの関節がすべて入りました。お客様の Mixamo キャラクター1体（高さ30 cmにスケール、Blender 5.2）では、入ったのは両ひじだけでした。BOOTH で購入した VRChat アバターでは、まだテストしていません。ご自分のキャラクターで試したい方は、無料デモをご利用ください。
```
En vervang `2. アーマチュアを選んで S キーで拡大・縮小し、高さを約30 cm（Item タブで約0.3 m）にします。` door:
```
2. アーマチュアを選んで S キーで拡大・縮小し、メッシュの高さを約30 cmにします（メッシュを選んで N キーを押し、Item タブの Dimensions Z で確認できます）。
```
**D. BOOTH gratis (9296940)** (punt 7): vervang het bestand `click_joints_direct-0.1.4.zip` door `producten/blender-gewrichten/uitgave/click_joints_direct-0.1.9.zip` (staat in de repo).
**F. BOOTH Pro, tweede alinea (kan-punt keurder).** Vervang `ひじとひざはストッパー付きのヒンジ、肩と首はボールジョイントにして` door:
```
ひじとひざはストッパー付きのヒンジ、肩・股関節・首はボールジョイント（VRoidでは股関節は前に振るヒンジ）にして
```
**E. Superhive Lite** (punt 8): zet de gratis 0.1.9 als Lite-bestand en verander `the free Click Joints 0.1.4` in `the free Click Joints 0.1.9`. Kan dat niet, laat de tekst staan: die klopt dan nog voor het oude bestand (zeg dan niet "on extensions.blender.org", want daar staat nu 0.1.9).

## 4. Voor Thijs (besluit, niet aan mij)
- **Updates** (punt 23): de winkels zeggen "12 months of updates", dortus.com zegt "all Pro 1.x updates included". Eén van de twee moet het worden; dat is een prijsbesluit.
- **/avatar/** (punt 15): wie het filmpje maakte, weet of het 8 of 9 gewrichten toont en met welke build. Dan de oude zin rechtzetten.
