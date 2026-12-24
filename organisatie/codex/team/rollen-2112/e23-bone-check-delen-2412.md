# E23 · Waar we de Bone Heat-check delen · do 24 dec 2026, 03:50 NL
**Uitslag: vijf plekken met tekst klaar. Hoofddag: di 12 jan bij CGinterest (Japan), di 19 jan bij BlenderNation. Eerst de pagina deelbaar maken: het deelbeeld is nu reclame voor Click Bind.** Teksten zijn CONCEPT, niet gekeurd. Niets ingestuurd. 12 zoekvragen gebruikt. Zonder teken = GEZIEN met curl, 24 dec.
## 1. De vijf plekken, op volgorde van datum
| # | Plek | Bereik en waarom hier | Regels over eigen werk |
|---|---|---|---|
| 1 | **CGDive**, zo 27 of ma 28 dec | Hun [film over precies deze fout](https://www.youtube.com/watch?v=FuiY0wtxdHQ) heeft 125.763 weergaven. Ons artikel ligt er al en krijgt nog een correctie (D64) | zij vroegen zelf om het artikel; dus geen losse tip, wel twee zinnen in die correctie |
| 2 | **Khronos glTF Project Explorer**, ma 4 jan | lijst van alle glTF-hulpmiddelen; bereik onbekend, vooral een blijvende link (GOK) | open [formulier](https://ecosystem.khronos.org/submit/), geen regels gevonden. hCaptcha: puzzel lost Thijs op |
| 3 | **GameDev.tv**, wiki met gratis Blender-hulpmiddelen, wo 6 jan | [wiki](https://community.gamedev.tv/t/wiki-free-blender-related-tools-and-addons/161718) 4.863 keer bekeken, open. Een [vraag met deze fout](https://community.gamedev.tv/t/bone-heat-weighting-failed-to-find-solution-for-one-or-more-bones/230350) 10.710 keer, maar gesloten | "it can be edit by everyone"; [regels](https://community.gamedev.tv/faq): "Don't post spam". Account nodig |
| 4 | **CGinterest** (Japan), di 12 jan | vaste rubriek [gratis CG-hulpmiddelen](https://cginterest.com/2026/12/20/cg-tools-roundup-2026-12-20/), 22 nov, 6 dec, 20 dec; op 20 dec stonden er drie browsertools in. Volgende dus 3 en 17 jan (GOK) | [beleid](https://cginterest.com/editorial-policy/): plaatsen is gratis, "プレスリリースや情報提供を歓迎します" (tips welkom) |
| 5 | **BlenderNation**, di 19 jan | plaatste in 2023 [oplossingen voor deze fout](https://www.blendernation.com/2023/05/19/solutions-to-bone-heat-weighting-error/) en op 29 nov [21 gratis browsertools](https://www.blendernation.com/2026/11/29/ef-tools-21-free-browser-based-tools-for-blender-artists/). Ons eerste bericht gaf 45 bezoeken (E17) | [formulier](https://www.blendernation.com/submit-news/): reclame kost €25, "refrain from using clickbait-y" titels, beeld zonder tekst |

**Waarom deze dagen:** BlenderNation krijgt op 29 dec al Click Joints 0.1.15, dus drie weken ertussen. CGinterest kreeg op 23 dec Click Joints Pro; D8 zette de tweede tip op zijn vroegst op 12 jan. Deze tekst **vervangt** daar de Click Bind-tip en bij BlenderNation het gidsbericht uit D8 (punt 3 en 5). CGPress en 3DPrint.com niet: zij krijgen 29 dec al iets. Op 13 jan is de stopgrens van E17: haalden de tips van 29 dec niets, dan beslist de hoofdchat of 19 jan nog doorgaat.
**Geen van de vijf vraagt om mensenwerk of vraagt naar AI**, voor zover gelezen. Vraagt iemand het later: eerst Thijs.
## 2. Teksten
**1 · CGDive**, onderaan de correctie uit `keuring-d56-2412.md`, voor "Sorry for the extra work":
> One more thing your readers may find useful, and it is free: we made a page where you drop a .glb, .obj or .stl and see which parts can't see their nearest bone, with the free fixes in order. It runs in the browser and nothing is uploaded. Feel free to link it in the article, or leave it out: https://dortus.com/click-bind/bone-heat-check/?utm_source=cgdive-check&utm_medium=artikel

**2 · Khronos.** Name `Bone Heat Check` · URL `https://dortus.com/click-bind/bone-heat-check/?utm_source=khronos-gltf&utm_medium=lijst` · Task `validate, view` · Type `application` · License `Proprietary (free to use)` · Language `JavaScript` · Input `glTF 2.0, OBJ, STL` · Output leeg.
> Browser page for Blender users who get "Bone Heat Weighting: failed to find solution". It reads a .glb with its skeleton, marks the mesh parts that cannot see their nearest bone, and lists free fixes in order. Files stay on the user's computer. Draco and meshopt compression are not supported. Made by Dortus, which also sells a Blender add-on.

**3 · GameDev.tv**, regel in de wiki onder "Various"; mag het account de wiki niet bewerken, dan als antwoord eronder:
> [Bone Heat Weighting check](https://dortus.com/click-bind/bone-heat-check/?utm_source=gamedevtv&utm_medium=wiki) - free browser page for the "Bone Heat Weighting: failed to find solution" error. Drop a .glb, .obj or .stl and it shows which parts can't see their nearest bone and which free fix to try first. Nothing is uploaded. (Made by Dortus, who also sell a paid Blender add-on.)

**4 · CGinterest**, zelfde formulier als 23 dec:
> 【無料ツール情報】Blenderの「Bone Heat Weighting」エラーの原因をブラウザで調べられる「Bone Heat Check」
> CGinterest編集部 御中　先日「Click Joints Pro」の件でご連絡した、オランダのDortusのThijsです。無料のCGツールをまとめた記事を拝見し、当方が公開した無料のWebページをお知らせします。
> Blenderの「自動のウェイトで」を使うと「Bone Heat Weighting: failed to find solution for one or more bones」と表示されることがあります。このページに.glb、.obj、.stlのファイルをドロップすると、一番近いボーンが他の面に隠れているパーツをオレンジ色で示し、Blenderだけでできる無料の対処法を、試す順に表示します。
> ・価格：無料（登録不要）　・対応：Webブラウザ。ファイルはアップロードされず、ブラウザ内で処理されます
> ・画面は英語です。対処法の日本語ガイドもあります：https://dortus.com/ja/click-bind/gids/bone-heat-weighting-failed/?utm_source=cginterest-check&utm_medium=nieuws
> ・結果は目安です。Blender 5.3で確認した17体のうち、ウェイトのない頂点が残った13体すべてで、隠れたパーツを検出しました
> ・当方は有料アドオン「Click Bind」も販売していますが、このページの利用に購入は不要です
> https://dortus.com/click-bind/bone-heat-check/?utm_source=cginterest-check&utm_medium=nieuws　Thijs（Dortus）

*Nederlands:* gratis webpagina die laat zien waarom Blender de fout geeft; bestand erin slepen, verborgen delen worden oranje, gratis stappen op volgorde; niets geupload; scherm Engels, uitleg ook in het Japans; uitslag is een aanwijzing (alle 13 van de 17 figuren waar punten zonder gewicht bleven); wij verkopen ook Click Bind, niet nodig.

**5 · BlenderNation.** Full post · commercial **No** (de laatste alinea noemt de betaalde add-on; willen ze €25, dan eerst Thijs) · Patreon No · categorie **3D News** · beeld `e23-bone-check/nieuws-bone-check.jpg` (1456x672, geen tekst).
**Titel:** `Bone Heat Check: free browser page shows why Automatic Weights fails`
> Bone Heat Check is a free web page for anyone stuck on "Bone Heat Weighting: failed to find solution for one or more bones". Drop a .glb, .obj or .stl and it marks the loose parts that can't see their nearest bone, because another surface is in the way. Blender can't give those parts any weight.
>
> Below the picture you get the fixes in the order that suits your file, such as merging doubled points or separating loose parts. All the fixes are free. There is no account, and your file is not uploaded.
>
> The result is likely, not certain. We compared it with 17 rigged models that we had bound in Blender 5.3. It found hidden parts in all 13 models where Blender left points without weights, and none in the other 4. It works best on a .glb that includes the armature. Without bones it is a rougher estimate.
>
> The image shows the Knight from KayKit's Adventurers pack (CC0), drawn as points. Orange marks the hidden parts.
>
> We are Dortus. We also sell Click Bind, an add-on for this problem. You don't need it for this page.
>
> https://dortus.com/click-bind/bone-heat-check/?utm_source=bn-check&utm_medium=nieuws
## 3. Eerst aan de pagina doen (map `e23-bone-check/`)
`deelbaar.patch` past op de live pagina van 24 dec 03:50, waar D56 al in zit (git apply). Met de hand nog kopieren naar `click-bind/bone-heat-check/`: `og-bone-check.jpg` en `sample-knight.glb`. Nog keuren en in een browser bekijken.
1. **Moet: eigen deelbeeld.** Nu toont een gedeelde link "Automatic Weights" rood tegenover "Click Bind" groen: een advertentie, terwijl wij "gratis controle" zeggen. Nieuw beeld is getekend uit onze eigen meting, geen render.
2. **Moet: knop "Try it with a sample knight"** (176 KB, KayKit, [CC0](https://raw.githubusercontent.com/KayKit-Game-Assets/KayKit-Character-Pack-Adventures-1.0/main/LICENSE.txt)). CGinterest noemde zo'n knop bij EF Tools apart. In de nagespeelde pagina: 20 verborgen delen, 0 na samenvoegen; Blender 5.3 gaf bij dit figuur echt de fout. `test-keuring.js` geeft 24 van 26, net als de live versie (9 en 12 zijn oud: nieuwe tekst en noindex). Eigen meetnaam `bone-heat-check-proef`, zodat proefklikken niet meetellen.
3. **Deeltitel** wordt "Why does Bone Heat Weighting fail? Drop your mesh and see". De gewone titel blijft.
4. **Kan, voor D48:** wie een gedownload model uit Blender probeert, leest als kop "this mesh looks fine", ook als Blender er de fout op geeft (Knight, 19 verborgen delen). De uitleg eronder klopt wel. Voorstel: "19 hidden parts now, 0 once the doubled points are merged".
## 4. Reserve en afgevallen
- **awesome-blender** (8.142 sterren): weigert "Day-0 or untested" en "Generic web services", en wil geen utm. Niet voor 1 feb, en dan alleen met gebruikscijfers. **3d-resources** (1.091 sterren) wil "a track record", nam Click Joints al op; zelfde datum.
- **Af:** Stack Exchange (robots.txt sluit ons uit, niet gekeken), Addon Radar (alleen add-ons), 3DxDEV (wil bestanden), CG Cookie (blokkade), jessyleite.dev (weert Claude, verkoopt zelf een add-on), Cinevva (verkoopt een eigen rigger), 3D人 (laatste tip is voor Click Cuts, D8).
## 5. Meten
Per plek de eigen utm en `bone-heat-check-klaar`. Op 2 feb tellen: samen 40 bezoeken of 10 echte controles is doorgaan (GOK als grens).
