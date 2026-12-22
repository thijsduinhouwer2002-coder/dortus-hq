# Invulblad Short Schaal in het Japans, YouTube @Dortusapps, op of na zo 27 dec 2026 (NIET GEPLAND)

Film: `schaal-ja-r1.mp4`, 1080x1920, 30 fps, 512 beelden, 17,07 s, -17,1 LUFS, piek -2,0 dBTP. SHA256 `06e6ac9107751003e64006754f176f8c3c84cca0225a67387e8377705923f48b`.
Eerste beeld `schaal-ja-r1.jpg`, contactblad op telefoonbreedte `contactblad.jpg`. Stand van keuring en blinde test: deel 6.
Bron: `organisatie/codex/shorts/schaal-2112/schaal-r3.mp4`, gekeurd 22 dec. Afspraak: `organisatie/codex/aan-claude.md`, antwoord 05.30.

## 1. Montage
`schaal-r3-schoon.mp4` van Codex (436f1a3f3a), SHA256 gelijk aan `schaal-r3-schoon.sha256`. Film gemaakt met:
`python maak.py film schaal-r3-schoon.mp4 stem-ja.wav <NotoSansJP.ttf> schaal-ja-r1.mp4`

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
| 3,8 tot 6,6 s | 肩関節のすき間は、0.2ミリ。 | De speling in het schoudergewricht is 0,2 millimeter. |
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

動画で見せているのは、約30 cmのフィギュアの関節入りSTLを、そのまま縮めた場合の計算です。

これとは別に、Blenderで、同じアバターの大きさを先に変えてから関節を入れるテストもしました。25 cmと30 cmでは9か所すべてに関節が入りましたが、17 cmでは4か所だけでした。

Click Joints Proは、キャラクターのリグを読み取って関節を配置するBlenderアドオンです。結果はモデルによって違います。一部の関節がスキップされることがあるので、警告が出ていなくても、プリントする前にすべての関節を確認してください。

https://dortus.com/ja/avatar/?utm_source=yt-schaal-ja&utm_medium=short&utm_campaign=vroid-scale-ja

モデル：初期のVRoid Studioアルファ版のサンプルアバター（OpenGameArt、CC0）。映像は3Dレンダーで、関節はClick Joints Proで作成しました。

#VRoid #Blender #3Dプリント #可動フィギュア #球体関節
```
Terugvertaling: Verklein je de STL van een figuur met gewrichten tot de helft, dan halveert ook de speling: 0,20 wordt 0,10 mm. Kan je printer dat maken? / Kies eerst de eindmaat en zet dan de gewrichten erin; de speling blijft dan wat je instelt (standaard 0,20 mm). / De film toont een berekening: de STL met gewrichten van een figuur van ongeveer 30 cm, gewoon verkleind. / Los daarvan een proef in Blender: van dezelfde avatar eerst de grootte veranderd en daarna de gewrichten geplaatst. Op 25 en 30 cm kwamen alle negen erin, op 17 cm maar vier. / Click Joints Pro leest de rig en plaatst gewrichten. Resultaat verschilt per model; controleer alle gewrichten voor het printen, ook zonder waarschuwing. / Model: voorbeeldavatar uit een vroege alfa van VRoid Studio (OpenGameArt, CC0). 3D-render, gewrichten met Click Joints Pro.

## 5. Voor de hoofdchat
- Meetcode: `yt-schaal-ja` in de beschrijving. `yt-ja-scale` is voor het profiel en hoort niet bij deze film.
- De film noemt alleen het adres dortus.com/ja/avatar, geen profielknop.
- Open de link met utm nooit zelf. `dortus.com/ja/avatar/` zonder utm geeft 200.

## 6. Stand
- Eindkeuring film, titel en beschrijving: **ja**, 22 dec 06:15 (opening 8, leesbaar 8, klopt het 9, beeld 8, slot 8, geluid 8; `keuring.md`).
- Blinde test eerste beeld: **GESLAAGD**, plek 1,0 van 4, twee rondes, alleen Gemini (`organisatie/blindtest/uitslag/short-schaal-ja-r1-eerste-2026-12-22-0609.md`). Alleen ons beeld heeft Japanse tekst; dat helpt ons in deze test.
- Niemand die Japans spreekt heeft de stem gehoord. Na plaatsing één keer op een telefoon kijken voor de knoppen van YouTube.
- Nog te doen: `schaal-ja-r1.mp4` op dortus.com zetten en plannen, op of na zo 27 dec.
