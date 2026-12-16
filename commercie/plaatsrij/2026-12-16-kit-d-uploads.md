STATUS: GEKEURD (dezelfde bestanden met dezelfde opbouw als `2026-12-15-kits-kogelsteel.md`, alleen opnieuw gebouwd uit de nieuwe STL's; README alleen getallen; geen nieuwe tekst). Plaatsen: hoofdchat.

# Kit D na de watertight-fix: alle uploadbestanden klaar (wo 16 dec 2026 21:36 NL, agent uploads-kit-d)

Bron: release `printkit-d-30cm` (assets 16 dec 2026 20:21 GMT), opgehaald met curl via de GitHub API, elke sha256 en grootte
gelijk aan de digest van GitHub (GEZIEN). Alles staat bij Thijs in `C:/Users/thijs/dortus-lokaal/upload-kit-d-2026-12-16/`:
- `release/`: de 15 assets zoals ze in de release staan;
- hoofdmap: de 5 BOOTH-zips, de 3MF van hoofd en romp, `README_booth.txt`;
- `los/`: alles voor Printables, Thangs en Cults3D in één map (10 STL's, 2 3MF's, `fit_test/` met 26 STL's, fit-zip, README).

Wat nieuw is: haar, kraag en strik zijn dichte vlakken; nek ±15°, heupen 0 tot 60° links en rechts, schouders ±20°,
ellebogen en knieën 0 tot 135°. Wij printten niet; geen belofte dat het past of klikt. Webpagina's lees je met `curl` in Bash, nooit met WebFetch.

## Volgorde
1. Gumroad free-vroid-figure
2. BOOTH 9318023
3. Printables 1944474
4. Thangs 1677781
5. Cults3D

Op Printables, Thangs en Cults3D niets plaatsen zonder de bestanden hieronder (tekst en bestanden in één keer).

## Gecontroleerd (GEZIEN)
- Open randen: `randen.py` op de 5 BOOTH-zips en op de release-kit-zip: alle 18 STL's in `parts/` 0 open randen, 0 randen met 3 vlakken.
  Omdat `randen.py` alleen `parts/*.stl` leest, ook een eigen variant op alle 36 vormen in de BOOTH-zips (2 3MF's, 8 STL's van armen
  en benen, 26 fit-STL's): 36 keer 0 open randen, 0 randen met 3 vlakken. Raakpunten (rand met 4 vlakken): hoofd 11, romp 12,
  linkerbovenarm 1, rechterbovenarm 2, rechterdij 1, de rest 0.
- 3MF: hoofd 177.706 en romp 344.204 driehoeken, gelijk aan de STL.
- Alle 5 BOOTH-zips onder 3,8 MB, `testzip` zonder fout. In elke zip dezelfde README (sha256 d392cbd1..., gelijk aan `README_booth.txt`).
- README's: grep op "56" geeft niets; nek staat op ±15° (geen ±20° bij de nek). `README_booth.txt` is de README van 15 dec met
  alleen twee regels anders: `Neck · Ball · ±15°` (was ±20°) en `Left hip · Hinge · 0–60°` (was 0–56°). Verder is hij gelijk aan de
  nieuwe release-README op het deel "Files" en "(zip 5)" na, zoals de vorige keer.
- Romp-3MF: met `ontwerp/voorbeeldfiguur/bron/stl_naar_3mf.py` werd hij 4,1 MB (de romp heeft nu meer driehoeken). Dezelfde
  inhoud (`3D/3dmodel.model` byte voor byte gelijk) opnieuw ingepakt met 7-Zip, Deflate, sterkste stand: 3,2 MB. Hoofd-3MF komt
  rechtstreeks uit het script.

## Bestanden
| Bestand | Bytes | sha256 |
|---|---|---|
| AvatarSample_D_booth_1_head.zip (parts/Body_head.3mf + README.txt) | 2.103.652 | a832e26c55b5331ce9b364f8c720de9d48bc397eee76f978b853f9fb20480d28 |
| AvatarSample_D_booth_2_torso.zip (parts/Body_torso.3mf + README.txt) | 3.023.227 | 28d20aa2ae99e4b31423585b3cb89e494e336ceac52a574a509926ddee7f048d |
| AvatarSample_D_booth_3_arms.zip (4 STL + README.txt) | 1.858.115 | 33c2988fd3b3debbe10f17168813147e591740fd88279319a10d3da471a0a0e2 |
| AvatarSample_D_booth_4_legs.zip (4 STL + README.txt) | 3.155.135 | 7dc5fce03577c017e98a4cb7ba3e66090b7bee3b5b857e6e97c047801d6052e1 |
| AvatarSample_D_booth_5_fit_test.zip (26 STL + exploded.jpg + README.txt) | 2.247.087 | cf6693e7c6dc3a6c5e20bcaab95339ef9c3d8c096f0d4af5e792e0a4a8f7be7c |
| README_booth.txt | 3.999 | d392cbd1ac9dd4db3aa1b168ea6278a9d9e9f6386772c3a6f0e8b4d696bbe30f |
| AvatarSample_D_Body_head.3mf | 2.125.203 | 8498f5f08b4bb571802307f17a5d14493a59e7cdf62365cb9627e9c129e55469 |
| AvatarSample_D_Body_torso.3mf | 3.233.584 | dbbdb636a22a235dbdac3f6928af08f9cad28daa61f8c83af840834d9067a808 |
| AvatarSample_D_free_README.txt | 3.767 | 2a347868ce4ec686acd0bc5ea8ea8fa17d4629c36167e97d1529f3ad2db308f8 |
| AvatarSample_D_fit_test.zip | 2.166.095 | 2a9c240d7ed8eee03d44f5ea1bd0b790dda21b0fc5d6fcccd9aeb97be8d3600f |
| AvatarSample_D_free_poseable_figure_30cm.zip | 18.031.218 | 7ffa37f6db264807dbc74adaf2d4b3b5665cb88ec10bb71a1ea432178c21a49b |
| AvatarSample_D_Body_head.stl | 8.885.384 | 9e968ad08863f04dae83800d58635d9db8b92301240de710964cb254980f032b |
| AvatarSample_D_Body_torso.stl | 17.210.284 | 08ce6ce2d4264c6668df948ad7bfdac54e1786df3e69a563327cb293e6dae8f4 |
| AvatarSample_D_Body_left_upper_arm.stl | 1.087.384 | e02ef8d94716b5d9f48fb38b081fafe281fcadcac97b4240cb45746cb153bfd7 |
| AvatarSample_D_Body_right_upper_arm.stl | 1.427.284 | d6a38a8b09a3ee4ffaef91225c8402c6444daeb1f94dc4ead0396bfc286155c0 |
| AvatarSample_D_Body_left_forearm.stl | 1.084.084 | e71d4e56606c6633b4b29e943abac45471a4f25eb4ae561f936832e3e12093e3 |
| AvatarSample_D_Body_right_forearm.stl | 1.082.084 | df9cc543509b657f70afd329f2e7951d9c2c0df32c956e312dcd9fc1d096b882 |
| AvatarSample_D_Body_left_thigh.stl | 1.513.084 | 883a54fa32505a75f945d88d1a3746534501bf2642c616c7caa847c8e0fc7198 |
| AvatarSample_D_Body_right_thigh.stl | 1.375.184 | cb3766dac9463cc33e8dbbcb689d64a91f08d0a662da9ae341293aeb791a190c |
| AvatarSample_D_Body_left_shin.stl | 2.585.784 | 887baae31ccc1cd9055e1309a36fe707411089d2d97497fd779b4079f6941d2f |
| AvatarSample_D_Body_right_shin.stl | 2.583.284 | 3d283f665ea29b73e2ea00ddf6a99a1a8a9df77e733d4bbe427a6c980fff43dc |

De 26 fit-STL's in `los/fit_test/` komen uit `AvatarSample_D_fit_test.zip` (namen als `fit_ball_0_20_A.stl`; sha256 van hun
`sha256sum`-lijst: cd3f8bb8...).

## Per winkel

### 1. Gumroad free-vroid-figure (product uelwya)
- Erin: `release/AvatarSample_D_free_poseable_figure_30cm.zip` (18.031.218 bytes). Eruit: de oude `AvatarSample_D_free_poseable_figure_30cm.zip`
  van 15 dec (17.956.780 bytes). Is de inhoud alleen een link naar de release, dan is er niets te uploaden: de release is al nieuw.
- Tekst (hoeken) staat al goed sinds 16 dec 21:33 (geplaatst.md). Updateregel mag, hoeft niet.
- EN: `Updated 16 Dec 2026: the hair, collar and bow are now closed. Neck: 15° each way. Hips: 0° to 60° each.`

### 2. BOOTH 9318023
- Erin: de 5 `AvatarSample_D_booth_*.zip` uit de hoofdmap (namen gelijk aan 15 dec).
- Eruit: de 5 zips van 15 dec met dezelfde namen (`AvatarSample_D_booth_1_head.zip` sha256 d3507484..., `_2_torso` 0459614d...,
  `_3_arms` adc14087..., `_4_legs` 7949cd82..., `_5_fit_test` 4daf869b...). Zelfde namen: let op dat de oude uitgevinkt worden.
- Tekst (hoeken) staat al goed sinds 16 dec 21:33.
- JA (bovenaan bij de update van 15 dec): `2026年12月16日更新：髪、襟、リボンのメッシュを閉じました。首は各方向15°、股関節は左右とも0°〜60°です。`

### 3. Printables 1944474
- Erin (uit `los/`): `AvatarSample_D_Body_head.3mf`, `AvatarSample_D_Body_torso.3mf`, de 8 andere `AvatarSample_D_Body_*.stl`,
  de 26 STL's uit `los/fit_test/`, en `AvatarSample_D_free_README.txt`.
- Eruit: dezelfde namen van 15 dec (2 3MF's, 8 STL's, 26 fit-STL's, README; samen 37 bestanden).
- Tekst: heupen en nek zoals Gumroad (`2026-12-16-printkit-d-hoeken.md`):
  Oud `Hips: hinges that bend 0° to 56° (left) and 0° to 60° (right)` en `Neck and shoulders: ball joints, 20° each way`;
  nieuw `Hips: hinges that bend 0° to 60° each`, `Neck: ball joint, 15° each way`, `Shoulders: ball joints, 20° each way`.
- EN: `Updated 16 Dec 2026: the hair, collar and bow are now closed. Neck: 15° each way. Hips: 0° to 60° each.`

### 4. Thangs 1677781
- Erin (uit `los/`, nieuwe versie zoals v2): `AvatarSample_D_Body_torso.3mf` (de STL is te groot), `AvatarSample_D_Body_head.stl`,
  de 8 andere STL's en de 26 fit-STL's. Licentie CC0-1.0.txt blijft.
- Eruit: de 30 delen van v2 (15 dec) met dezelfde namen.
- Tekst, zonder ° (Thangs weigert het teken): `Hips: hinges that bend 0 to 60 degrees each`, `Neck: ball joint, 15 degrees each way`,
  `Shoulders: ball joints, 20 degrees each way`.
- EN: `Updated 16 Dec 2026: the hair, collar and bow are now closed. Neck: 15 degrees each way. Hips: 0 to 60 degrees each.`

### 5. Cults3D (D)
- Erin (uit `los/`): `AvatarSample_D_Body_torso.3mf`, `AvatarSample_D_Body_head.stl`, de 8 andere STL's, `AvatarSample_D_fit_test.zip`,
  `AvatarSample_D_free_README.txt`.
- Eruit: de 12 bestanden van 15 dec met dezelfde namen. Downloaders niet mailen.
- Tekst: zoals Printables hierboven.
- EN: `Updated 16 Dec 2026: the hair, collar and bow are now closed. Neck: 15° each way. Hips: 0° to 60° each.`

Niet veranderen: "we did not print this figure ourselves", de zinnen over 0.20 mm en 98%, de bron en licentie. Beelden mogen blijven.
