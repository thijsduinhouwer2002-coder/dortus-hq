# Keuring D52 drie Japanse VRoid-gidsen, do 24 dec 2026, 01:15 NL, aparte keurder (D58)
Wat ik keurde: `d52-japanse-gidsen-2312.patch` op een kopie van site 39bd2ea, na D46 en D49. A = `ja/click-joints/vroid`, B = `vroid-figure-3d-print`, C = `vroid-figure-after-pixivfactory`.
**Akkoord: nee, cijfer 7.** Met moet 1 tot en met 7 letterlijk erin: ja, 8, zonder nieuwe keuring. Veel beter dan wat nu live staat; de volgorde (mm, houding, dan samenvoegen) klopt met de broncode.
## Moet (elke oude tekst staat precies een keer in de genoemde pagina, GEZIEN)
1. **A, gratis versie: dun haar en rok kunnen gaten krijgen of verdwijnen, en A zegt dat niet.** De gratis 0.1.14 (die nu live is) geeft dunne vlakken geen dikte (GEZIEN in de zip: geen Solidify; latere code beschrijft de gaten). B rekent in mm vanaf 1,5 m, dus halverwege overstappen gaat 5 keer fout. Zet achter `顔や髪の先は、画面で見るより少し粗くなります。`:
   `無料版では、髪やスカートのような薄い部分に穴があいたり、消えたりすることがあります。その場合は、新しいファイルに .glb を読み込み直し、<a href="/ja/avatar/gids/vroid-figure-3d-print/#scale">こちらのガイドの手順3と4</a>で厚みをつけてください。`
2. **A, B en C: op het lichaam klikken pakt vaak het skelet.** De import zet de botten altijd voor het lichaam (GEZIEN: `show_in_front = True`, 4.2 en 5.3); dan is Check mesh grijs. Dat de klik misgaat is een sterk vermoeden, niet nagedaan. A `<li>キャラクターの体をクリックします。` wordt `<li>一覧でアーマチュアの左の ▶ をクリックして開き、体（Body）の行をクリックします。`; B `<li>アバターの体をクリックし、` wordt `<li>一覧でアーマチュアの左の ▶ をクリックして開き、体（Body）の行をクリックします。マウスを3Dビューの上に戻し、`; C `体をクリックし、<strong>N</strong> キーの` wordt `一覧でアーマチュアの左の ▶ を開いて体（Body）をクリックし、3Dビューの上で <strong>N</strong> キーの`.
3. **A, B en C: Temperance heet in het Japans anders.** Blender toont テンペランス（平均的） (GEZIEN in beide taalbestanden). Vervang in de stap `<strong>Temperance</strong>` door `<strong>テンペランス（平均的）</strong>（Temperance）`.
4. **B, dikte: het veld heet in het Japans 幅, niet 厚み** (GEZIEN in beide taalbestanden). `厚みの値（Thickness）は1〜2 mmです` wordt `<strong>幅</strong>（Thickness、厚みのこと）を1〜2 mmにします`.
5. **A, stap herhalen:** Exploded view staat na de eerste keer al uit. Wie stap 4 opnieuw doet, zet hem weer aan. `2から4を繰り返します。` wordt `2と3を繰り返します（Exploded view はオフのままで大丈夫です）。`
6. **B, met de hand: modifiers toepassen weigert bij het gezicht.** Blender meldt dan letterlijk "cannot be applied to a mesh with shape keys" (melding GEZIEN; dat het VRoid-gezicht shape keys heeft is algemeen bekend, niet nagemeten). `手作業なら、各モディファイアーを適用し、` wordt `手作業なら、体・顔・髪・服をすべて選び、<strong>オブジェクト &gt; 変換 &gt; メッシュ</strong>（Object &gt; Convert &gt; Mesh）でポーズと厚みを確定し、`. Ook ontbreekt waar Remesh zit: `<strong>リメッシュ</strong>（Remesh）の` wordt `<strong>モディファイアーを追加 &gt; 生成 &gt; リメッシュ</strong>（Remesh）の`.
7. **B, export: eerst opslaan ontbreekt.** Anders gaan de STL's naar een tijdelijke map (GEZIEN, `exporteer.py`). `最後に <strong>Export STL</strong> で、` wordt `最後に、<strong>ファイル &gt; 名前を付けて保存</strong>（File &gt; Save As）で保存してから、<strong>Export STL</strong> で`.
## Kan
- B, waar het paneel zit: `体をクリックして <strong>Check mesh</strong>` wordt `体を選び、<strong>N</strong> キーの <strong>Click Joints</strong> タブで <strong>Check mesh</strong>`. C stap 4 noemt installeren niet: zet voor `体を選んだまま、` de zin `先に<a href="/ja/click-joints/free/">無料版を入れて</a>おきます。`
- A, voor het eerst Blender: `Blenderを開き、` wordt `Blenderを開き、最初に出る画面の外側をクリックして閉じます。`; en een zin erbij `キーを押しても反応しないときは、日本語入力をオフ（半角英数）にしてください。` (GOK, bekend bij Japanse Windows). Windows 10 heeft het vinkje voor extensies direct onder het tabblad 表示.
- C zegt dat gratis alleen kogels zet; pin kan ook (GEZIEN). `ボールジョイントを1か所ずつ` wordt `ボールジョイントかピンジョイントを1か所ずつ`.
- Gumroad staat tot en met 26 dec op $13,30; B en C zeggen $19. Niet in het nadeel van de koper, daarna klopt het weer.
## Japans (ik ben geen moedertaalspreker)
Overal です・ます en ください, even beleefd; geen fout gevonden die de betekenis raakt (redelijk zeker). Vier woorden voor een beginner:
- `控えを残す` wordt `バックアップを残す`, `控えのファイル` wordt `バックアップのファイル` (vrij zeker: 控え klinkt naar papier).
- `はめ合い` wordt `はまり具合` (vrij zeker: はめ合い is vaktaal; A 3 keer, B en C 1 keer, let op de JSON van A).
- B, eerste keer 置物: `置物（ポーズを固定したフィギュア）` (redelijk zeker). B `リグに曲がる範囲の設定があれば` wordt `ボーンに曲がる範囲の設定があれば` (redelijk zeker; リグ wordt nergens uitgelegd).
- `穴をふさぐ` als kopje is goed (vrij zeker). Een Japanner laten lezen blijft verstandig.
## Klopt (GEZIEN)
- S 0.2 en S 200, 1,5 mm, alles kiezen voor schaal toepassen, houding blijft in Make watertight, origineel verborgen, rug bij Front, Rig found alleen in Pro, Too thin snijdt niets. Alle andere menunamen staan zo in de taalbestanden van 4.2.23 en 5.3.0.
- Prijzen: BOOTH ¥3.000, gratis ¥0, kit ¥0. Geen bewering dat wij printten; beelden heten render; "getest" hoort bij het voorbeeldfiguur in Blender.
- HTML sluit, geen dubbele id's, interne links en ankers goed, vragen gelijk aan de JSON, sitemap 77 zonder dubbele. m61: geen fout in deze drie; enige fout is de bekende van D46 (`up to 40% off`).
- **Volgorde:** `/ja/click-joints/free/` geeft live nog 404. D52 dus samen met of na D49 plaatsen.
## Niet gecontroleerd
Stappen in Blender nagedaan, pagina in een browser, Studio-prijs, extensions.blender.org en blender.org.
