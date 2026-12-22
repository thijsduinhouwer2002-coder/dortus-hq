# Invulblad Short Schaal in het Japans, YouTube @Dortusapps, op of na zo 27 dec 2026 (NIET GEPLAND)

Status: teksten, stem en tekstlaag klaar. **De film bestaat nog niet**: er is geen montage zonder Engelse tekst (deel 1).
Bron: `organisatie/codex/shorts/schaal-2112/schaal-r3.mp4`, gekeurd 22 dec. Afspraak: `organisatie/codex/aan-claude.md`, antwoord 05.30.

## 1. Wat Codex moet leveren
`schaal-r3-schoon.mp4` in deze map, plus SHA256:
- dezelfde montage als R3, beeld voor beeld: 1080x1920, 30 fps, 512 beelden, wissels op beeld 24, 108, 308 en 391;
- **zonder** alle tekst: het label "VRoid D / 3D render" met het gele streepje, beide kopregels, "Shoulder joint", "Ball and socket", het percentage, de millimeters, "Cross-section", "Can your printer keep that open?", "Then add the joints.", "Results vary by model.", het webadres en de gele lijn eronder;
- **met** de donkere banden achter de tekst en met de twee zwarte pijlen bij de spleet;
- zonder geluid mag;
- krimp gelijk aan R3: 100% tot en met beeld 214, 50% vanaf beeld 249. De teller in `maak.py` volgt per beeld de getallen uit R3.

Beeldnummers tellen vanaf 0 (eerste beeld is 0, laatste is 511). Neem de montage uit de bron van R3, niet door de tekst uit schaal-r3.mp4 te poetsen. Buiten de tekstvakken gelijk aan R3. Lever H.264, yuv420p, bt709, crf 14 of lager, want er volgt nog een codering. Klaar uiterlijk za 26 dec 12:00 NL (voorstel), anders schuift 27 dec op.

Daarna zet deze opdracht tekst en stem erop:
`python maak.py film schaal-r3-schoon.mp4 stem-ja.wav <NotoSansJP.ttf> schaal-ja-r1.mp4`
Script getest op een egale achtergrond: 512 beelden, 17,07 s, beeld en geluid in orde.

## 2. Schermtekst
| Tijd | Beeld | Tekst | Terugvertaling |
|---|---|---|---|
| hele film | alles | VRoid D / 3Dレンダー | VRoid D / 3D-render |
| 0,0 tot 3,6 s | figuur krimpt, dan schouder | 半分に縮めてプリント / 関節のすき間は？ | Verkleind tot de helft printen. En de speling in de gewrichten? |
| 0,8 tot 2,0 s | schouder | 肩の関節 | Schoudergewricht |
| 2,0 tot 3,6 s | schouder | ボールと受け | Kogel en kom |
| 3,6 tot 10,3 s | doorsnede | 肩関節のすき間 / 大きさ 100% tot 50% / 0.20 mm tot 0.10 mm | Speling in de schouder / grootte |
| 3,6 tot 8,4 s | doorsnede | 断面 | Doorsnede |
| 8,4 tot 10,3 s | doorsnede op 50% | プリントできる？ | Kun je dat printen? |
| 10,3 tot 13,0 s | schouder schuift samen | 大きさを決めて、/ それから関節 / すき間は設定どおり | Kies de grootte, dan pas de gewrichten. De speling blijft zoals ingesteld. |
| 13,0 tot 17,1 s | slot | Click Joints Pro / Blenderアドオン / 結果はモデルによって違います / dortus.com/ja/avatar | Blender-add-on / resultaat verschilt per model |

Proefblad naast R3: `tekstproef.jpg` (alleen tekst, op een egale achtergrond).

## 3. Geluid
Gekozen: Japanse stem uit Kokoro (jf_alpha), al op de HP. **Kosten: nul.** Geen achtergrondtoon, geen muziek, geen Engelse stem. Bestand `stem-ja.wav`, script `stem.py`.

| Tijd | Zin | Terugvertaling |
|---|---|---|
| 0,2 tot 3,5 s | 半分に縮めてプリントすると、関節のすき間は？ | Wat gebeurt er met de speling als je het tot de helft verkleint en print? |
| 3,8 tot 6,2 s | 肩関節のすき間は、0.2ミリ。 | De speling in het schoudergewricht is 0,2 millimeter. |
| 7,2 tot 10,1 s | 半分にすると、0.1ミリになります。 | Bij de helft wordt dat 0,1 millimeter. |
| 10,4 tot 12,9 s | 大きさを決めてから、関節を入れます。 | Kies eerst de grootte, zet dan de gewrichten erin. |
| 13,2 tot 15,7 s | Blenderのアドオン、Click Joints Pro。 | De Blender-add-on Click Joints Pro. |

Controle: door spraakherkenning teruggeschreven; de zinnen en getallen komen goed terug. **Niemand die Japans spreekt heeft de klemtoon gehoord.** Klinkt hij niet goed, dan is alleen tekst met korte geluiden bij de wissels de terugval, ook gratis.

## 4. YouTube
Label Altered/synthetic: ja (synthetische stem). Niet voor kinderen. blogId 8156503. Taal van video en titel: Japans.
Titel: `VRoidフィギュアを半分に縮めてプリントすると、関節のすき間はどうなる？`
Tags: VRoid, 3Dプリント, Blender, 可動フィギュア, 球体関節
Beschrijving:
```
関節入りのフィギュアのSTLを半分に縮めると、関節のすき間も半分になります。0.20 mmは0.10 mmに。お使いのプリンターで再現できますか？

先に仕上がりの大きさを決めて、それから関節を入れてください。そうすれば、すき間は設定した値（初期値0.20 mm）のままです。

動画のフィギュアは約30 cmで、半分にしたときのすき間は計算上の値です。同じアバターをBlenderで試したところ、25 cmと30 cmでは9か所すべてに関節が入りましたが、17 cmでは4か所だけでした。

Click Joints Proは、キャラクターのリグを読み取って関節を配置するBlenderアドオンです。結果はモデルによって違います。一部の関節がスキップされることがあるので、警告が出ていなくても、プリントする前にすべての関節を確認してください。

https://dortus.com/ja/avatar/?utm_source=yt-schaal-ja&utm_medium=short&utm_campaign=vroid-scale-ja

モデル：初期のVRoid Studioアルファ版のサンプルアバター（OpenGameArt、CC0）。映像は3Dレンダーで、関節はClick Joints Proで作成しました。

#VRoid #Blender #3Dプリント #可動フィギュア #球体関節
```
Terugvertaling: Verklein je de STL van een figuur met gewrichten tot de helft, dan halveert ook de speling: 0,20 wordt 0,10 mm. Kan je printer dat maken? / Kies eerst de eindmaat en zet dan de gewrichten erin; de speling blijft dan wat je instelt (standaard 0,20 mm). / Het figuur in de film is ongeveer 30 cm, de speling bij de helft is berekend. Met dezelfde avatar kwamen in Blender op 25 en 30 cm alle negen gewrichten erin, op 17 cm maar vier. / Click Joints Pro leest de rig en plaatst gewrichten. Resultaat verschilt per model; controleer alle gewrichten voor het printen, ook zonder waarschuwing. / Model: voorbeeldavatar uit een vroege alfa van VRoid Studio (OpenGameArt, CC0). 3D-render, gewrichten met Click Joints Pro.

## 5. Voor de hoofdchat
- Keuring: [keuring.md](keuring.md).
- **Twee meetcodes.** Deze taak noemt `yt-schaal-ja`; Codex noemt in `aan-claude.md` `yt-ja-scale` voor een link op het kanaalprofiel. Links in een Short-beschrijving zijn niet klikbaar (DERDEN: https://support.google.com/youtube/answer/13748639), dus de profiellink telt het meest. Advies, ook van de keurder: allebei houden, `yt-ja-scale` op het profiel en `yt-schaal-ja` in de beschrijving.
- De profiellink naar de Japanse pagina bestaat nog niet of is niet nagekeken. Daarom noemt de film alleen het adres. Beslis dit vóór de film gemaakt wordt: staat de link er, dan komt `プロフィールにリンクがあります` klein onder het adres.
- Open de link met utm niet zelf. `dortus.com/ja/avatar/` zonder utm geeft 200.
- `/ja/avatar/` zegt nog `それより小さいサイズは未テストです` (kleiner dan 30 cm niet getest). Dat spreekt deze beschrijving tegen.
