STATUS: GEPLAATST 15 dec (alle platforms, zie geplaatst.md; Jim-mail gepland 15:07); GEKEURD 15 dec (keuring nee, nakeuring 1 ja; commercie/plaatsrij/keuring-2026-12-15-kits-kogelsteel.md). Plaatsen: hoofdchat.

# Gratis kits D en G opnieuw met de kogelsteel (opening 0,98), di 15 dec 2026 10:30 NL, agent kits-kogelsteel

Waarom: de gratis kit D en voorbeeldfiguur G waren nog gemaakt met een klikopening van 0,85 keer de kogel. Jim printte D: de kogels gingen er niet in en een nek brak. Sinds Click Joints gratis 0.1.13 en Pro 1.2.28 (commit 9bc64ce74) is de opening 0,98 keer de kogel en is de steel dikker. Beide kits zijn opnieuw gebouwd met Pro van main. Niet geprint: wij printen niet, ook deze kit niet. Plaatsen doet de hoofdchat. Webpagina's lees je met `curl` in Bash, nooit met WebFetch.

## 1. Runs (GEZIEN)
| Kit | Run | Commit | Uitslag |
|---|---|---|---|
| D | 49504908286 | 362a6db3 | FOUT: README week af van de gekeurde: linkerheup meet nu 0 tot 56 graden (was 0 tot 60). Voorbeeld-README en release-tekst aangepast |
| D | 49506326654 | efcdc1d4 | groen, release printkit-d-30cm bijgewerkt 15 dec 09:25 UTC |
| G | 49504908300 | 362a6db3 | groen, alleen G (matrix [G]), release voorbeeldfiguur-G bijgewerkt 15 dec 09:21 UTC |

## 2. Wat ik zelf zag
- D: 10 delen, 9 gewrichten, 26 fit-test-bestanden (was 20: nu ook 3 kogels met opening 96, 98 en 100%). Hoogte 303,3 mm. Gewrichten: ellebogen en knieën 0 tot 135, nek en schouders ±20, linkerheup 0 tot 56, rechterheup 0 tot 60 (GEZIEN in het log).
- G: 9 delen, 8 gewrichten, nek overgeslagen ("only a tiny ball fits here"), hoofd vast aan de romp zoals eerder. Beide heupen 0 tot 56, rest als D (GEZIEN, `AvatarSample_G_uitslag.json`).
- Maten, zelf gemeten in de STL's uit de release (bol gepast op de vlakken, numpy; mm), naast de tabel van de meetrun (berichten/hoofdchat.md 15 dec 08:37):

| Gewricht | Kogel | Opening | Opening/kogel | Steel bij de kogel | Tabel (kogel/opening/steel) |
|---|---|---|---|---|---|
| D nek | 8,49 | 8,32 | 0,980 | 5,66 | 8,5 / 8,33 / 5,66 |
| D rechterschouder | 10,98 | 10,76 | 0,980 | 6,66 | 11 / 10,78 / 6,66 |
| D linkerschouder | 10,48 | 10,28 | 0,980 | 7,06 | 10,5 / 10,29 / 7,06 |
| G rechterschouder | 8,49 | 8,32 | 0,980 | 5,66 | 8,5 / 8,33 / 5,66 |
| G linkerschouder | 7,99 | 7,82 | 0,979 | 4,78 | 8 / 7,84 / 4,78 |

  Verschil hooguit 0,02 mm: mijn meting neemt de hoekpunten van het net, de tabel de maat uit Blender. De kogels zitten op de romp, de kom in het hoofd en de bovenarmen.
- Beelden bekeken met Read: D exploded (10 delen, kogel op de nek en de schouders, hoofd los), G exploded (9 delen, hoofd aan de romp), G render geposeerd (staand, linkerbeen opgetrokken) en G render uit elkaar. Niets vreemds gezien; de kogels zien er even groot uit als eerder, het verschil zit in de rand van de kom (0,3 mm).
- README's: geen "0.85", geen "firm", geen "email" in de gratis README's (GEZIEN). Nieuw: de fit test noemt de drie openingen (96, 98, 100%), "The figure uses 0.20 mm and 98%", "This free kit comes in 0.20 mm and 98% only", in elkaar zetten zegt "98% of the ball" en "some even pressure". De betaalde README (`AvatarSample_D_print_kit_30cm.zip`) houdt "reply to our email", zoals bedoeld.
- Fout hersteld: zonder aanpassing waren beide gratis README's niet gemaakt (maak_kit noemt nu "reply to our email" bij de schuif Opening; `gratis_readme.py` en `vrij_readme.py` stoppen dan). Beide vervangen die regels nu door de zin hierboven. Ook de release-tekst van D zei "hips 0 to 60"; nu "left 0 to 56, right 0 to 60".

## 3. Downloadlinks en sha256 (GEZIEN, gelijk aan de digest van GitHub)
Release D: https://github.com/thijsduinhouwer2002-coder/dortus-hq/releases/tag/printkit-d-30cm
| Bestand | sha256 |
|---|---|
| AvatarSample_D_free_poseable_figure_30cm.zip (18,0 MB) | ca9ea080dff25f5c635b21d892cde0673621c293be4061a2da7b77d6d414a03e |
| AvatarSample_D_print_kit_30cm.zip (betaalde README) | 8cfd8807cfcda9a3a3e6e61d22712193a8e037736bd39752368ac89fb0c4e983 |
| AvatarSample_D_fit_test.zip | b76f7eb7f564a362007d3a39d58f8689888812d62baa36431a18a52f1415dc75 |
| AvatarSample_D_free_README.txt | f099ec52e7817a3052a7c78698fdec2f6f20dfbe394e18116ae9897f243f447f |
| AvatarSample_D_30cm_exploded.jpg | 50ff8c59eab85392016d84b840b1bdf8542ed4a9d4c7ce5010b931d1bb01b6ec |
| AvatarSample_D_Body_head.stl | 50439acba6752b23c9c5a0ae06cfe21e4c9969228ce2b08a7fd7969485935604 |
| AvatarSample_D_Body_torso.stl | 88732813b522f3cb89f35720573e46867e7b197a3fa5b5641cefeef58b6c5f26 |
| AvatarSample_D_Body_left_upper_arm.stl | c8731b299b72137283565d2fbe50a78b0c9b7c96b51314acf83e1babb154c84d |
| AvatarSample_D_Body_right_upper_arm.stl | 62551cce94d8a2cfae11616dca514314b2dc07949fcd2c5be51645e6fe1d1717 |
| AvatarSample_D_Body_left_forearm.stl | 4fdbf907870645c55f69325c262e1958314d2dba8b88d4f1479bd25c48685f43 |
| AvatarSample_D_Body_right_forearm.stl | 99738475934cec10a6dd75445011243bbd43af2f2bfe00566f6fbb5912319d37 |
| AvatarSample_D_Body_left_thigh.stl | 9abed4b85186cad98d246c162e048f7e6095938d5e21c5b3d07bc4bfd56ca475 |
| AvatarSample_D_Body_right_thigh.stl | a44dd05639fe069f43f1e85ac80049ac706f29491cac59c2c1d510e2963e1f11 |
| AvatarSample_D_Body_left_shin.stl | 3763ef29175c6533d2e958ecb7ab59174f61e255cfa390da9bc50f2abd2f0c4a |
| AvatarSample_D_Body_right_shin.stl | e63942ff35d369be9dbb229156c455f64be3f1ceded1d7916dece6ac97af743f |

Release G: https://github.com/thijsduinhouwer2002-coder/dortus-hq/releases/tag/voorbeeldfiguur-G
| Bestand | sha256 |
|---|---|
| AvatarSample_G_free_poseable_figure_30cm.zip (24,0 MB) | 8d357cf7f2740d054519ba2289293c84ee623ee9acc1ae322a4b9b8fd169c63e |
| AvatarSample_G_fit_test.zip | d23a70088973245f86d1dc3ac5152e585d17e4467ed193f0f5d5b781b9fba00c |
| AvatarSample_G_free_README.txt | 6cf412d5c11ce76e6b2f939dd40e2d5d80c6d40d89fa6467556a1cdc1a8e0de0 |
| AvatarSample_G_exploded.jpg | ca0b2e3fb0fb6ccdf5c8bcf42665982851e5eb24cb1bf1916012a908bcaef2f6 |
| AvatarSample_G_Body_torso.stl (40,0 MB) | 8ceee9056be4f7e497ead3ba5ddb484b27c69068a9597b4f30cc0b258bd3a7f8 |
| AvatarSample_G_Body_left_upper_arm.stl | e6e6f3c182006d8932f42d339d673a2adbceb20a99881a1447bf5a712d774b80 |
| AvatarSample_G_Body_right_upper_arm.stl | cfa3a5d554e3308ca94954e7c893579034556d596663ecae945b8ca9726abcdd |
| AvatarSample_G_Body_left_forearm.stl | 83bc1e9c7171706e7739fc72c11f0b337f56d1de539bff3af29b2cd22774062d |
| AvatarSample_G_Body_right_forearm.stl | 5ecaefcf1c0c532b81f9cf94c100e3c7fdae9f77183b92028268f0382fc83a80 |
| AvatarSample_G_Body_left_thigh.stl | 61bed4237ddb720378fcbd2aea3966d5fa961610303df6f4bcee26de684ecf5e |
| AvatarSample_G_Body_right_thigh.stl | 1048c7d8161d851de783ff05525209b3efaae6a9076237864ee5cf3e51405f26 |
| AvatarSample_G_Body_left_shin.stl | 01d581d3d9d17e43977ebbab2a8cd2a84b28c3a6237b9c8f247785974654e4e3 |
| AvatarSample_G_Body_right_shin.stl | c3b7369590ff01558a110e1b89a640755efb0e1ebb8bcda77395e4252de7b4e8 |
| AvatarSample_G_render_kit_figuur.png | 7dc6d3d0bae04ebffaa53166bcb11638da4b98b183809acaf238a22dd1af97ed |
| AvatarSample_G_render_kit_uit.png | 631b85317caf24eccb15e00919e8c6339f02413c04da98ad41e8e8bee96b4445 |

Losse bestanden voor uploads (niet in de release, staat bij Thijs: `C:\Users\thijs\Projects\dortus-uitgaven\kits-kogelsteel-2026-12-15\`, gemaakt met `ontwerp/voorbeeldfiguur/bron/stl_naar_3mf.py`, zelfde driehoeken):
| Bestand | Grootte | sha256 |
|---|---|---|
| AvatarSample_D_Body_head.3mf | 2,1 MB | aa5d6d7eca9d8389c787bccd757e34f599fd1942bd3cb708c84132bb2bf26e61 |
| AvatarSample_D_Body_torso.3mf | 3,6 MB | 20fdab988a0917cf6d8daf32760bc5774202ee7f191a2e1629fbfc2ad6b9a3ab |
| AvatarSample_G_Body_torso.3mf | 9,3 MB | effd624cb12d5456e5291b65d6f5761662f367ea5e08f72871ada300f689d568 |
| AvatarSample_D_booth_1_head.zip (Body_head.3mf + README) | 2,13 MB | d3507484baf491302e17e4714d61e52c05c0dab03571eb13f19a6e623bfbe85e |
| AvatarSample_D_booth_2_torso.zip (Body_torso.3mf + README) | 3,69 MB | 0459614d4620862502160fd6e96587ff20a074f779ae551821601225b2f18567 |
| AvatarSample_D_booth_3_arms.zip (4 STL + README) | 2,26 MB | adc14087b6ad3c3c4afce350e2a7f2c0c998fe7abebc253673e587931de532d6 |
| AvatarSample_D_booth_4_legs.zip (4 STL + README) | 3,25 MB | 7949cd825c4a72a319287a4282ec1dfc0885961d932c59a646ae0f1ca48b55a9 |
| AvatarSample_D_booth_5_fit_test.zip (26 STL + exploded.jpg + README) | 2,02 MB | 4daf869b9999094ab8b5762d804b92ac245822563268d415febeabf712e28615 |

BOOTH-zips opnieuw gemaakt na de keuring (15 dec): in alle vijf een eigen BOOTH-README (`README_booth.txt` in dezelfde map, sha256 b9c3a9e50c63ed1674432267aebeb5795e73f7e93293de13f50a543fc2e408b7). Die is de gratis D-README met een ander deel "Files": welke zip wat heeft, dat hoofd en romp .3mf zijn en de rest .stl, en "Look at exploded.jpg (zip 5) first". De 3MF's heten in de zip nu `parts/Body_head.3mf` en `parts/Body_torso.3mf`, zoals de STL's. `exploded.jpg` (= `AvatarSample_D_30cm_exploded.jpg` uit de release, sha256 50ff8c59...) zit in zip 5. Alle vijf onder 3,8 MB, `testzip` zonder fout (GEZIEN).
De oude 3MF van G in `dortus-uitgaven\voorbeeldfiguur-G\` is van de oude opening: niet meer gebruiken.

## 4. Per platform: wat vervangen
Alles wat vervangen wordt: alle onderdelen (STL of 3MF), de fit test (nu 26 bestanden) en de README. Beelden mogen blijven: de figuur, de delen en de pose zijn gelijk, alleen de rand van de kom is anders (0,3 mm), dat zie je niet op de winkelbeelden.

0. **dortus.com /avatar/free-kit/ en /ja/avatar/free-kit/ (D)**: geen upload, de knop linkt al naar de release-zip. Tekst vervangen met deel 5, EN: A1 tot en met A5, JA: D1 tot en met D5 (bron: repo dortus-site, `avatar/free-kit/index.html` en `ja/avatar/free-kit/index.html`). Dit doet de hoofdchat (HTML in dortus-site), daarna controleren met curl: geen "0° to 60°", "0°〜60°", "firm" en "15 MB" meer.
1. **Printables 1944474 (D)**: alle 10 delen vervangen (hoofd en romp als de nieuwe 3MF, de 8 andere STL's uit de release), de 20 oude fit-STL's weg en de 26 nieuwe erbij (uit `AvatarSample_D_fit_test.zip`), README vervangen door `AvatarSample_D_free_README.txt`. Tekst: deel 5 A2 tot en met A5. Updateregel A hieronder.
2. **Printables 1957720 (G, staat in DRAFT)**: torso door de nieuwe `AvatarSample_G_Body_torso.3mf`, de 8 andere STL's, fit test en README vervangen. Tekst: deel 5 C1 en C2. Updateregel B hieronder (of geen: dit model heeft nooit publiek gestaan met de oude opening). Pas publiceren als de hoofdchat dat beslist (stond in concept na de printfeedback van Jim).
3. **Thangs 1677781 (D)**: de 10 STL's, de fit test en README vervangen; licentiebestand CC0-1.0.txt blijft. Tekst: deel 5 B. Updateregel A hieronder.
4. **Cults3D (D)**, https://cults3d.com/en/3d-model/game/poseable-anime-action-figure-from-a-vroid-sample-avatar-articulated-30-cm-9-j : 10 STL's, `AvatarSample_D_fit_test.zip` en README vervangen. Tekst: deel 5 A2 tot en met A5. Updateregel A hieronder.
5. **Gumroad gratis "free-vroid-figure" (product uelwya)**: de inhoud is een link naar de release printkit-d-30cm; die bestanden zijn al vervangen. Niets te uploaden. Tekst: deel 5 A2 tot en met A5 (alle vier staan er, GEZIEN met curl). Updateregel A hieronder mag, hoeft niet.
6. **BOOTH 9318023 (D, gratis)**: de 5 oude zips vervangen door de 5 `AvatarSample_D_booth_*.zip` hierboven (elk onder 3,8 MB, elk met de BOOTH-README). Tekst: deel 5 D2 tot en met D5, updateregel D6 (Japans).
7. **GitHub-releases**: al vervangen door de runs (D 09:25 UTC, G 09:21 UTC). Niets meer te doen.
8. **Jim**: krijgt de nieuwe delen van D via de hoofdchat (antwoord staat in `commercie/antwoorden/2026-12-15-update-jim.md`). Link: de release D hierboven of `AvatarSample_D_free_poseable_figure_30cm.zip`.

Updateregel A, voor Printables 1944474, Thangs en Cults3D (Engels, letterlijk; BOOTH krijgt D6 in het Japans):

> Updated 15 Dec 2026: the socket opening is now 98% of the ball (was 85%), and the stem under each ball is thicker. The fit test now also has three ball joints with a 96%, 98% and 100% opening. Print the fit test first.

Updateregel B, alleen voor Printables 1957720 (G, nooit publiek met 85%):

> Updated 15 Dec 2026: the socket opening is now 98% of the ball, and the stem under each ball is thicker. The fit test now also has three ball joints with a 96%, 98% and 100% opening. Print the fit test first.

Nooit schrijven dat het nu klikt of past (niet geprint, regel 5), en nooit "not print tested". "We did not print this kit ourselves" blijft staan waar het staat.

## 5. Vervangende zinnen (letterlijk plakken)
Gelezen met curl op 15 dec 2026: dortus.com /avatar/free-kit/ en /ja/avatar/free-kit/ (bron: repo dortus-site, `avatar/free-kit/index.html` en `ja/avatar/free-kit/index.html`), Gumroad free-vroid-figure en BOOTH 9318023 (`items/9318023.json`). Printables 1944474, Printables 1957720, Thangs 1677781 en Cults3D gaven met curl geen tekst (Cloudflare); hun tekst komt uit dezelfde bron (`producten/blender-gewrichten/winkel/plak-gratis-avatarkit.md`, voor G `commercie/plaatsrij/2026-12-15-voorbeeldfiguur.md` deel 6). De hoofdchat zoekt daar de oude zin in Chrome en zet de nieuwe ervoor in de plaats. Wat klopt (GEZIEN in de README's van de releases, sha256 f099ec52... en 6cf412d5...): D linkerheup 0 tot 56, rechterheup 0 tot 60; G beide heupen 0 tot 56; fit test 26 bestanden (13 testgewrichten van elk 2 delen: 5 kogels en 5 scharnieren met speling 0,10 tot 0,30 mm, 3 kogels met opening 96, 98 en 100%); de figuur gebruikt 0,20 mm en 98%; de zip van D is 17.956.780 bytes (18 MB, curl Content-Length).

De slicertijd (7,5 uur, 134 g) is gemeten op de delen van voor deze update. Het verschil is klein (rand van de kom 0,3 mm, steel iets dikker), maar opnieuw gesliced is er niet; daarom krijgt die zin "before the 15 Dec 2026 update".

### A. Engelse zinnen (dortus.com /avatar/free-kit/, Gumroad free-vroid-figure, Printables 1944474, Cults3D)
A2, A4 en A5 staan zo op dortus.com en Gumroad (GEZIEN) en in de bron van Printables en Cults3D. A1 alleen op dortus.com; A3 op dortus.com en Gumroad (niet in de bron van Printables en Cults3D: staat hij daar niet, dan overslaan).

**A1. Downloadknop (alleen dortus.com)**
Oud: `Download the kit (ZIP, 15 MB)`
Nieuw: `Download the kit (ZIP, 18 MB)`

**A2. Heupen**
Oud: `Hips: hinges that bend 0° to 60°`
Nieuw: `Hips: hinges that bend 0° to 56° (left) and 0° to 60° (right)`

**A3. Slicertijd**
Oud: `These are PrusaSlicer's estimates; we did not print this figure ourselves.`
Nieuw: `These are PrusaSlicer's estimates, made before the 15 Dec 2026 update; we did not print this figure ourselves.`

**A4. Fit test** (op Gumroad, Printables en Cults3D staat "Print the fit test first." in dezelfde alinea; die blijft staan)
Oud: `fit_test has five ball joints and five hinges with clearances from 0.10 to 0.30 mm, each marked on top. Print them with the same printer and settings as the figure. If 0.20 is too tight or too loose on your printer, the figure parts will be too.`
Nieuw: `fit_test has 26 files, 13 small test joints of two parts each: five ball joints and five hinges with clearances from 0.10 to 0.30 mm, and three ball joints with a socket opening of 96%, 98% and 100% of the ball, each marked on top. Print them with the same printer and settings as the figure. The figure uses 0.20 mm and 98%; if those are too tight or too loose on your printer, the figure joints will be too.`

**A5. Kogel indrukken ("firm" weg)**
Oud: `The ball sits on one part and the socket on the other; the socket opening is a little narrower than the ball, so it takes firm, even pressure to push the ball in.`
Nieuw: `The ball sits on one part and the socket on the other; the socket opening is a little narrower than the ball (98% of the ball), so it takes some even pressure to push the ball past the rim. Line the ball up straight with the opening and press; don't twist it in at an angle.`

### B. Thangs 1677781 (D)
Zelfde als A2 tot en met A5, maar Thangs weigert het teken °: daar "degrees". Geen README-zin (stond er al niet).
Oud (GOK over de precieze vorm; zoek de heupregel op "60"): `Hips: hinges that bend 0 degrees to 60 degrees`
Nieuw: `Hips: hinges that bend 0 to 56 degrees (left) and 0 to 60 degrees (right)`
A4 en A5 (en A3 als hij er staat): letterlijk de Engelse zinnen hierboven (er staat geen ° in).

### C. Printables 1957720 (G, staat in concept)
Heupen staan al goed ("0° to 56°"). Twee zinnen uit deel 6 van `2026-12-15-voorbeeldfiguur.md`:
**C1. Fit test**
Oud: `fit_test has five ball joints and five hinges with clearances from 0.10 to 0.30 mm, each marked on top. Print them with the same printer and settings as the figure. If 0.20 is too tight or too loose on your printer, the figure joints will be too.`
Nieuw: `fit_test has 26 files, 13 small test joints of two parts each: five ball joints and five hinges with clearances from 0.10 to 0.30 mm, and three ball joints with a socket opening of 96%, 98% and 100% of the ball, each marked on top. Print them with the same printer and settings as the figure. The figure uses 0.20 mm and 98%; if those are too tight or too loose on your printer, the figure joints will be too.`
**C2. Schouders**
Oud: `Shoulders: the ball sits on one part and the socket on the other. The socket opening is a little narrower than the ball, so it takes firm, even pressure to push the ball in.`
Nieuw: `Shoulders: the ball sits on one part and the socket on the other. The socket opening is a little narrower than the ball (98% of the ball), so it takes some even pressure to push the ball past the rim. Line the ball up straight with the opening and press; don't twist it in at an angle.`

### D. Japanse zinnen (BOOTH 9318023 en dortus.com /ja/avatar/free-kit/)
Elke zin hieronder staat zo op BOOTH en op de JA-pagina (GEZIEN). Op BOOTH begint de heupregel met "・".

**D1. Downloadknop (alleen dortus.com JA)**
Oud: `キットをダウンロード（ZIP、15 MB）`
Nieuw: `キットをダウンロード（ZIP、18 MB）`

**D2. Heupen**
Oud: `股関節：ヒンジ（0°〜60°）`
Nieuw: `股関節：ヒンジ（左0°〜56°、右0°〜60°）`

**D3. Slicertijd**
Oud: `PrusaSlicerの推定値で、私たち自身では印刷していません。`
Nieuw: `2026年12月15日の更新前のパーツでのPrusaSlicerの推定値で、私たち自身では印刷していません。`

**D4. Fit test**
Oud: `fit_test にはすき間0.10〜0.30 mmのボールジョイント5個とヒンジ5個が入っていて、上面にすき間の数字があります。フィギュアと同じプリンター・同じ設定で印刷してください。0.20がきつすぎる、またはゆるすぎる場合は、フィギュアの関節も同じです。`
Nieuw: `fit_test には26ファイル（小さなテスト関節13個、各2パーツ）が入っています。すき間0.10〜0.30 mmのボールジョイント5個とヒンジ5個、それに受け側の口がボールの96%・98%・100%のボールジョイント3個で、上面に数字があります。フィギュアと同じプリンター・同じ設定で印刷してください。フィギュアはすき間0.20 mm・口98%です。これがきつすぎる、またはゆるすぎる場合は、フィギュアの関節も同じです。`

**D5. Kogel indrukken**
Oud: `受け側の口はボールより少し狭いので、まっすぐ均等に押し込んでください。`
Nieuw: `受け側の口はボールより少し狭い（ボールの98%）ので、ボールを口にまっすぐ合わせて、均等に押し込んでください。斜めにねじ込まないでください。`

**D6. Updateregel BOOTH (Japans, onderaan of bovenaan de beschrijving)**
`2026年12月15日更新：受け側の口をボールの98%に広げ（以前は85%）、ボールの下の軸を太くしました。フィットテストに、口が96%・98%・100%のボールジョイント3個を追加しました。まずフィットテストを印刷してください。`

### E. Niet veranderen
"Every joint has 0.20 mm clearance." / 「すべての関節のすき間は0.20 mmです。」, "Don't force a tight joint, a part can break.", "we did not print this figure ourselves" en de bron- en licentiezinnen blijven zoals ze zijn.

## 6. Keuring
Eerste keuring: nee (2 moet-punten, zie `keuring-2026-12-15-kits-kogelsteel.md`). Verwerkt: dortus.com in het overzicht (punt 0), deel 5 met vervangende zinnen, kan-punten 1 tot en met 3 (BOOTH-zips, "stem", G zonder "(was 85%)"). Nakeuring: zie onderaan het keuringsbestand.
