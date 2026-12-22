# Keuring Japanse startpagina ja/click-joints/docs/, 22 december 2026, aparte keurder

Wat ik keurde: `ja/click-joints/docs/index.html`, `bend.png`, `cursor.jpg`, `export.png`, `fit-test.png`, `joint.png` en de regel in `sitemap.xml`, in de losse worktree `site-ja-docs-wt` (nog niet live).

**Akkoord: nee**

De tekst is eerlijk, rustig en grotendeels goed Japans. De feiten over Pro kloppen bijna allemaal met de code van 1.2.30. Vier dingen laten de eerste poging vastlopen: de menunamen kloppen niet in een Japanse Blender, Home laat de proefstukken niet zien, de controle van de cursor kan niet slagen, en de cursorstand klopt alleen voor een hangend been terwijl het beeld een liggend been toont.

Hoe ik keek: code van 1.2.30 en gratis 0.1.14 gelezen, vertaalbestanden van Blender 4.2.23 en 5.3.0 uitgelezen, broncode en Japanse handleiding van Blender met curl, pagina bekeken op 390, 768 en 1280 breed. Blender is niet gestart. Er is niets op een scherm in Blender nagedaan.

## Moet (blokkeert akkoord)

### Moet 1. In een Japanse Blender heten de menu's en vier van onze knoppen anders
De pagina zegt dat de knopnamen Engels zijn "zoals op het scherm van Blender". Dat klopt alleen als Blender op Engels staat. Blender vertaalt bij de taal Japans "alle labels van menu's, knoppen en panelen" (Japanse handleiding, Preferences, Interface, Translate). In de vertaalbestanden van 4.2.23 en 5.3.0 staat:

| Op de pagina | In een Japanse Blender |
|---|---|
| Edit, Preferences, Get Extensions | 編集, プリファレンス, エクステンションを入手 |
| Install from Disk | ディスクからインストール |
| Object Mode, Item, Dimensions | オブジェクトモード, アイテム, 寸法 |
| View, 3D Cursor, Rotation | ビュー, 3Dカーソル, 回転 |
| Ball, Auto, Bend (onze knoppen) | ボール, 自動, ベンド |
| Export STL (onze knop) | STLをエクスポート |

De andere knoppen van Click Joints op deze pagina staan niet in die bestanden en blijven dus Engels. Dat Blender ook knoppen van add-ons opzoekt, staat in de broncode (`rna_ui_api.cc` regel 385, 426 en 468; `wm_operator_type.cc` regel 520 tot 523). Zekerheid hoog voor de menu's, hoog tot midden voor onze vier knoppen: niet op een scherm gezien. Eén schermbeeld van het paneel in een Japanse Blender bevestigt het.

1a. Intro
- Oud: `ボタン名は、Blenderの画面どおり英語で書いています。`
- Nieuw: `Blenderのメニューは「日本語（英語）」、Click Jointsのボタンは英語で書いています。Blenderを日本語で使っている場合、一部のボタンは日本語で表示されます（Ball＝ボール、Auto＝自動、Bend＝ベンド、Export STL＝STLをエクスポート）。`

1b. Stap 1
- Oud: `Blenderで <strong>Edit &gt; Preferences &gt; Get Extensions</strong> を開きます。右上の矢印から <strong>Install from Disk</strong> を選び、Proのzipを指定します。`
- Nieuw: `Blenderで <strong>編集 &gt; プリファレンス &gt; エクステンションを入手</strong>（Edit &gt; Preferences &gt; Get Extensions）を開きます。右上の矢印から <strong>ディスクからインストール</strong>（Install from Disk）を選び、Proのzipを指定します。`

1c. Stap 3
- Oud: `<strong>Object Mode</strong> で、関節を入れたいメッシュを1つクリックして選びます。`
- Nieuw: `<strong>オブジェクトモード</strong>（Object Mode）で、関節を入れたいメッシュを1つクリックして選びます。`
- Oud: `<strong>N</strong> キーのパネルで <strong>Item</strong> タブを開き、<strong>Dimensions</strong> の <strong>Z</strong> で高さを確認します。`
- Nieuw: `<strong>N</strong> キーのパネルで <strong>アイテム</strong>（Item）タブを開き、<strong>寸法</strong>（Dimensions）の <strong>Z</strong> で高さを確認します。`

1d. Stap 4
- Oud: `次に <strong>N</strong> キーのパネルで <strong>View</strong> タブを開き、<strong>3D Cursor</strong> の <strong>Rotation</strong> を確認します。`
- Nieuw: `次に <strong>N</strong> キーのパネルで <strong>ビュー</strong>（View）タブを開き、<strong>3Dカーソル</strong>（3D Cursor）の <strong>回転</strong>（Rotation）を確認します。`

### Moet 2. Stap 2: Home laat de proefstukken niet zien zolang camera en lamp er nog staan
Alleen de kubus weghalen is goed voor de plek (`testkaart.py` regel 24 en 154 tot 157). Maar Home past alles in beeld wat zichtbaar is, ook de camera en de lamp van het startbestand (Blender `view3d_navigate_view_all.cc`, functie `view3d_object_skip_minmax`: de camera wordt alleen bij een vergrendeld camerabeeld overgeslagen; gelijk in 4.2, 4.5 en 5.0). Camera en lamp staan meters weg, de drie staafjes zijn samen ongeveer 8 cm breed en 6 cm hoog. Ze worden een stipje. Zekerheid hoog.
- Oud: `新しいファイルを開き、最初からある立方体（Cube）を消します。`
- Nieuw: `新しいファイルを開き、3Dビューの上で <strong>A</strong> キー、<strong>Delete</strong> キーの順に押して、最初からあるもの（立方体、カメラ、ライト）をすべて消します。`
- De zin met Home mag dan blijven staan.

### Moet 3. Stap 4: de cursor staat na Shift + rechtermuisklik nooit in het midden
Blender zet hem standaard op het oppervlak (Japanse handleiding, 3D Cursor: "By default, the Cursor is projected onto the surface"). Van opzij zie je hem dus aan de rand. De lezer moet controleren of hij in het midden staat, ziet van niet, en krijgt geen uitweg. Dat hoeft ook niet: Pro schuift hem bij Place joint zelf naar het midden, ook met **3D cursor** aan (`cursor_lid.py` regel 3 tot 5, 57 tot 59 en 160 tot 183; `gewricht.py` regel 344 en 345). Zekerheid hoog voor de code. De Blender-proef testte alleen een cursor die al binnen het been stond, dus laat de bouwer dit één keer met een echte klik nadoen.
- Oud: `分けたい場所で <strong>Shift + 右クリック</strong> します。正面と横の両方から見て、カーソルが腕や脚の中心にあるか確認します。`
- Nieuw: `腕や脚を正面から見て、分けたい場所で <strong>Shift + 右クリック</strong> します。カーソルは表面につきますが、そのままで大丈夫です。<strong>Place joint</strong> を押すと、Proが腕や脚の中心に合わせます。`
- Hoort erbij, bij de melding Too thin. Oud: `カーソルがパーツの中にあるか、`
- Nieuw: `カーソルがパーツの表面か中にあるか、`

### Moet 4. Stap 4: de stand 0 staat onder een beeld van een liggend been
`cursor.jpg` is een echte uitsnede van `click-joints/gids/hinge-joint-3d-print-blender/1-before.jpg`. Dat been ligt langs de X-as. Wie het beeld volgt en 0, 0, 0 invult, snijdt in de lengte in plaats van dwars. Ook de meest voorkomende arm (recht opzij) krijgt geen waarde. Voor een lid langs X is dat Y 90 (Z draait dan naar X). Zekerheid hoog.
- Oud: `まっすぐ下ろした脚なら、X・Y・Zをすべて0にします。`
- Nieuw: `まっすぐ下ろした脚なら、X・Y・Zをすべて0にします。上の画像のように左右にまっすぐ伸びた腕や脚なら、Yだけを90にし、XとZは0にします。`
- Oud bijschrift: `赤と白の小さな円が3Dカーソルです。`
- Nieuw bijschrift: `赤と白の小さな円が3Dカーソルです。この例の脚は横向きに寝ています。`

## Voor de hoofdchat: een keuze, geen fout van de maker
De opdracht vraagt om te zeggen dat er niet geprint is. Harde regel 5 zegt nooit "not print tested". De zin `プリントでは確認していないので` komt daar bijna letterlijk op neer. Voorstel dat eerlijk blijft en binnen de regel valt:
- Oud: `手順はBlenderの中だけで確認しました。プリントでは確認していないので、最初に小さな試作をしてください。`
- Nieuw: `この手順は、Blenderの画面で確認したものです。はめ合いはプリンターや素材で変わるので、まず関節1か所だけをテストプリントしてください。`

Dit haalt ook een misverstand weg: `小さな試作` kan gelezen worden als "verkleind printen", en dan klopt de speling niet meer.

## Deel A: doet het wat beloofd is?

| # | Bevinding | Feit of vermoeden | Zekerheid | Bron |
|---|---|---|---|---|
| A1 | Acht stappen, keuze A en B vooraf, B heet "未確認" (niet nagekeken) | feit | hoog | pagina |
| A2 | Eén winkelknop naar Pro op BOOTH, utm precies zoals gevraagd, pagina geeft 200. De gratis versie is een gewone link met eigen utm, ook 200 | feit | hoog | curl |
| A3 | Geen prijs, korting, macOS, makersnaam of gedachtestreepje gevonden | feit | hoog | doorzocht |
| A4 | Drie meldingen letterlijk goed. Naam en aantal zijn als "..." geschreven en uitgelegd | feit | hoog | `maat.py` 78, `exporteer.py` 47, `gewricht.py` 316 |
| A5 | "Too thin" snijdt niets, het rode draadmodel is een teken | feit | hoog | `gewricht.py` 396 tot 409 |
| A6 | Achter "Too thin" en achter de melding van Check mesh staat op het scherm nog andere tekst. Check mesh zegt "... Use Make watertight." | feit | hoog | `gewricht.py` 405, `gesloten.py` 283 |
| A7 | Fit test: ball opening geeft 96, 98 en 100%, drie paren, speling 0,20. Alleen zichtbaar als Ball gekozen is; dat zegt de pagina | feit | hoog | `testkaart.py` 16, 180, 230 |
| A8 | Opening van 0,90 tot 1,00, dus 0,96 kan. Speling standaard 0,20. Auto en Collar gap standaard aan | feit | hoog | `eigenschappen.py` 27 tot 47 |
| A9 | Convert to mm komt onder 5 of boven 500 mm, gemeten over de langste zijde. Bij een pop boven 50 cm maakt de knop hem veel te klein; "niet drukken" is goed. De waarschuwing houdt Place joint niet tegen | feit | hoog | `schaal.py` 17 tot 33 en 49 tot 64, `paneel.py` 111 |
| A10 | Het gaat om de langste zijde, niet om de hoogte. Een pop van 45 cm met armen wijd kan de waarschuwing ook krijgen. De pagina zegt alleen "poppen boven 50 cm" | feit | hoog | `schaal.py` 26 |
| A11 | 3D cursor volgt de Z-as. Kogelmidden ligt verder langs die as | feit | hoog | `gewricht.py` 72 en 371, `paneel.py` 75 |
| A12 | Na Place joint is niets geselecteerd, deel A blijft actief, dus stap 3 van het paneel blijft staan. De raad om niet te klikken klopt | feit | hoog | `gewricht.py` 466 tot 472 |
| A13 | Delen heten _A en _B, het origineel blijft verborgen. Tight is een wand van 0,8 tot 1,5 mm | feit | hoog | `gewricht.py` 442 en 459, `passing.py` 6 en 7 |
| A14 | Bend kleurt botsingen rood en gaat alleen over het beeld. De regel "Bends ±" bestaat | feit | hoog | `eigenschappen.py` 71 tot 75, `paneel.py` 62 |
| A15 | Bend draait deel B, dus de kant waar de Z-as heen wijst. Bij een knie met Z omhoog beweegt het lichaam, niet het onderbeen. Dat staat er niet | feit | hoog | `uit_elkaar.py` 46 tot 59, `gewricht.py` 188 en 189 |
| A16 | Stap 8 klopt: het volgende gewricht rekent met de echte plek, dus een verschoven beeld geeft een verkeerde cursor | feit | hoog | `gewricht.py` 330, `uit_elkaar.py` 73 |
| A17 | Export STL neemt alle zichtbare gewrichtsdelen mee en schrijft de echte plek | feit | hoog | `exporteer.py` 31, 32 en 54 |
| A18 | Scharnier: 90, 115 en 135, View direction, van opzij kijken, Flip bend. Klopt | feit | hoog | `scharnier.py` 546 tot 561, `scharnier_vorm.py` 62 tot 91 |
| A19 | Pro zet de gratis versie uit | feit | hoog | `betaald/__init__.py` 34 tot 57 |
| A20 | Gratis 0.1.14 heeft Ball, Pin, Clearance, Opening, Bend, STL en 3MF, en geen Fit test, scharnier of Figure joints | feit | hoog | zip, `eigenschappen.py` en doorzocht |
| A21 | Zes knoppen voor lichaamsdelen werken zonder rig. Figure from rig vraagt een rig | feit | hoog | `figuur.py` 20 tot 27 en 280 tot 296, Engelse docs |
| A22 | Blender 4.2 of nieuwer, 4.5 aangeraden; minuten bij grote modellen | feit | hoog | `blender_manifest.toml`, Engelse docs, `paneel.py` 65 en 138 |
| A23 | Ongeveer 25 cm staat bij de gratis versie op BOOTH, niet in de code of de Engelse docs. Die zeggen getest op 30 cm, kleiner niet getest | feit | hoog | BOOTH 9296940, docs |
| A24 | Geen maat van een bestaande helft en geen kanaal voor elastiek in Pro | feit | hoog | code doorzocht, Blender-proef |

**Niet in de bronnen gevonden:** dat te hard duwen iets kan breken bij deze proefstukken (gewoon verstandig, mag blijven), dat de winkel op BOOTH nu precies 1.2.30 uitlevert (niet openbaar te zien), en dat de klikroute van stap 4 met de muis is gedaan.

## Deel B: houdt het zich aan onze regels?

| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Zin over printen, zie de keuze hierboven | feit | hoog | harde regel 5 |
| B2 | Alleen het gewone supportadres, geen persoonsgegevens | feit | hoog | harde regel 2 |
| B3 | Html sluit goed, geen dubbele id's, alle interne links en ankers bestaan, alle beelden hebben tekst en de juiste maat. CSP is gewoon en alle bestanden laden lokaal | feit | hoog | eigen controle |
| B4 | `sitemap.xml` is geldig en de regel klopt | feit | hoog | ingelezen |
| B5 | Beelden zijn schermbeelden van Blender. `cursor.jpg` is herleid tot de scharniergids. Van de andere vier heb ik de herkomst niet nagezocht; ze passen bij het paneel in de code | feit | midden | Read, `paneel.py` |

## Deel C: per alinea, gelezen als Japanse poppenmaker

Woorden vergeleken met BOOTH 4446211 (球体関節人形, 嵌合, パーツ分割, ゴム), het Japanse Wikipedia-artikel over 球体関節人形 (受け, ゴム紐), de Japanse handleiding van Blender en die van de VRM Add-on. BOOTH 7403397 is een kant-en-klare print zonder uitleg over gewrichten; die hielp niet.

| Deel | Terugvertaling, kort | Oordeel en betere zin |
|---|---|---|
| Titel en intro | "Een bewegend gewricht voor je eigen pop. Korte gids, eerst één plek, acht stappen" | Goed en natuurlijk. Zie moet 1a |
| Printzin | "Alleen in Blender nagekeken, niet in print, maak eerst een kleine proef" | Zie de keuze voor de hoofdchat |
| Keuze A | "Een nieuw gewricht in een verbonden deel" | `つながったパーツ` is vaag. Beter: `A. まだ分かれていないパーツに、新しい関節を入れる` |
| Keuze B | "Passend maken op één kant van de pop die je hebt" | Beter: `B. すでにある関節の片側に合わせる` |
| Nodig | "Blender, zip, ongeveer 25 cm, dunne ledematen soms niet" | Goed |
| Stap 1 | "Installeren en paneel openen" | Duidelijk na moet 1b. `3Dビュー` heet officieel `3Dビューポート`, maar iedereen begrijpt het |
| Stap 2 | "Eerst de proefstukken printen, kies wat inklikt en blijft zitten" | Goed Japans. Zeg erbij dat je niet hoeft te wachten: `画面で試すだけなら、プリントを待たずに手順3へ進めます。` |
| Stap 3 | "Ander bestand, maat, eenheid, gesloten mesh" | Vier taken in één stap, wel te volgen. Hoe je een STL opent ontbreekt |
| Stap 4 | "Cursor zetten, Z-as langs het lid" | Moeilijkste stap, hier loop ik vast. Zie moet 3 en 4 |
| Stap 5 | "Ball, Auto, Place joint, Good fit" | Te lang. De alinea over het scharnier onderbreekt de eerste poging; zet hem in stap 8 |
| Stap 6 | "Beweging bekijken, rood is botsen" | Goed. Zeg welk deel beweegt |
| Stap 7 | "Opslaan, exporteren, eerst rond het gewricht printen" | `関節のまわりだけをプリント` klinkt goed, maar hoe je dat doet staat er niet |
| Stap 8 | "Volgend gewricht, vier dingen voor hulp" | Goed en vriendelijk. `次の4つがあると、早くお答えできます` is natuurlijk |
| Meldingen | "Past niet, niets zichtbaar, gaten" | Goed. `細かい造形がなめらかになる` is te mild; beter `細かい造形がつぶれることがある` |
| Gratis en Pro | "Wat gratis kan, waar Pro voor nodig is" | Helder en niet opdringerig |

Opmaak: op 390, 768 en 1280 breed geen afgesneden tekst, geen overlap, beelden scherp genoeg. Op de telefoon staat het nummer netjes boven de kop. Op 1280 blijft rechts veel leeg; dat stoort niet.

| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste? | 7 | Rustiger en beter te lezen dan de Japanse handleiding van Blender en de VRM Add-on (https://vrm-addon-for-blender.info/ja-jp/). Maar er is geen enkel beeld van het resultaat, een gesneden gewricht met kogel, en het cursorbeeld past niet bij de tekst |
| Zou ik het zelf gebruiken op basis van dit? | 6 | De VRM Add-on noemt de menu's zoals ze in een Japanse Blender staan (ファイル, エクスポート). Hier moet ik zelf vertalen, zie ik de proefstukken niet en kom ik bij de cursor niet verder |
| Zou Thijs er trots op zijn? | 7 | Eerlijk en vriendelijk, met goede uitleg over poppen. Na de vier punten verwacht ik 8 |

Alle drie onder 8, dus nee.

## Kan (mag later, belangrijkste eerst)

1. Poppenmakers verwachten elastiek. Zeg in kaart A dat dit anders werkt: `ゴム紐は使わず、ボールを受けに押し込んで組み立てる作りです。`
2. Stap 3, voor wie geen .blend heeft: `STLなどは、ファイル &gt; インポート（File &gt; Import）で読み込みます。`
3. Stap 3, als het goed is zie je onderaan iets: `画面の下に「... is watertight」と出れば、閉じています。`
4. Stap 3, als de hoogte na Convert to mm niet klopt: `高さが違うときは、S キーで拡大・縮小して合わせます。` De Engelse docs noemen S ook.
5. Stap 3, `50 cmを超えるドールでは` wordt `高さか横幅が50 cmを超えるモデルでは` (A10).
6. Melding Too thin: verkeerde eenheid is volgens de Engelse docs de meest voorkomende oorzaak. Voeg toe: `どこで試しても出るときは、手順3の大きさを確認してください。`
7. Melding niet gesloten: zeg dat je de knop ook indrukt: `<strong>Make watertight</strong> が出るので、押します。`
8. Stap 6: `動くのは、カーソルのZ軸が向いている側のパーツです。` (A15)
9. Stap 4, schuine arm: na Shift + rechtermuisklik met **View direction** schat Pro de richting zelf (`kogel_huid.py` 54 tot 67, Engelse docs). Eén zin helpt wie geen hoek weet.
10. Eén beeld van een los getrokken kogelgewricht bij stap 5. Het beeld `3-exploded.jpg` bestaat al.
11. Er is nog geen link naar deze pagina gezien vanaf de Engelse docs of `/ja/avatar/`. Zet die er pas bij na akkoord.
12. `/ja/avatar/` en de gratis BOOTH-tekst zeggen ook dat het scherm Engels is. Zelfde fout als moet 1.

Nakeuring: alleen moet 1 tot en met 4 en de gekozen printzin.

# Nakeuring, 22 december 2026, 04:25 NL, dezelfde keurder

**Akkoord: nee, nog één regel in de kop van de html.** Moet 1 tot en met 4 en de printzin zijn goed verwerkt. Bij het nazoeken van een resultaatbeeld vond ik een nieuw punt dat ik in de eerste ronde heb gemist.

Hoe ik keek: het hele bestand opnieuw gelezen, 390 en 1280 breed opnieuw bekeken. Geen Blender gestart.

| Punt | Uitslag | Wat ik zag |
|---|---|---|
| Moet 1, taal van de menu's | opgelost | Stap 1, 3 en 4 noemen eerst het Japans, dan het Engels. De uitleg staat onder de keuzekaarten, vlak voor stap 1. Dat is een betere plek dan de intro. Onze vier vertaalde knoppen zijn nog niet op een scherm in een Japanse Blender gezien |
| Moet 2, Home | opgelost | A en Delete halen kubus, camera en lamp weg, daarna werkt Home |
| Moet 3, cursor op het oppervlak | opgelost | Tekst en melding Too thin zijn allebei aangepast. Mijn vraag om het na te doen is al gedekt: `e2e/toetsen_huid.py` regel 69 tot 93 toetst precies dit geval (cursor op de huid, 3D cursor, Z langs de staaf, snijpunt binnen 0,3 mm van het midden). Ik heb de toets gelezen, niet gedraaid |
| Moet 4, stand van de cursor | opgelost | 0 voor een hangend been, Y 90 voor een lid van links naar rechts, bijschrift past bij het beeld |
| Printzin | opgelost | Eerlijk, geen bewering over printen, en "één gewricht" in plaats van "klein" |
| Scharnier naar stap 8 | goed | Stap 5 leest nu in één keer door |
| Verwerkte kan-punten | goed | Zonder elastiek, STL importeren, "is watertight", hoogte of breedte, Make watertight indrukken en stap 3 bij Too thin kloppen met de code |
| Opmaak | goed | Niets afgesneden, geen overlap op 390 en 1280 |

## Moet 5 (nieuw, blokkeert akkoord)
Het deelbeeld `3-exploded.jpg` is van 21 november en toont de oude vorm: een kogel op een lange dunne hals met een grote ronde naad. Sinds 14 december staat **Collar gap (short neck)** standaard aan, en stap 5 zegt dat je dat zo laat. Wie de link deelt, laat dus een gewricht zien dat dit stappenplan niet maakt. Bron: `CHANGELOG.md` regel 11 tot 13, git log van het beeld. Om dezelfde oude hals is vandaag ook `pro-delen` tegengehouden (`booth-ja-beelden-keuring.md`, moet 3). Zekerheid hoog. De bezoeker ziet dit alleen bij het delen, niet op de pagina zelf.

- Oud: `<meta property="og:image" content="https://dortus.com/click-joints/gids/ball-joint-3d-print-blender/3-exploded.jpg" />`
- Nieuw: `<meta property="og:image" content="https://dortus.com/ja/click-joints/docs/cursor.jpg" />`
- Oud: `<meta property="og:image:alt" content="Blenderの画面。腕に入れたボールジョイントを、少し離して表示したところ。" />`
- Nieuw: `<meta property="og:image:alt" content="Blenderの画面。脚のメッシュの、ひざの位置に3Dカーソルがある。" />`

Worden precies deze twee regels geplaatst, dan is het akkoord **ja** en is geen derde keuring nodig. Nakijken met grep is genoeg.

## Cijfers

| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste? | 8 | Rustig, goed leesbaar, beelden passen bij de tekst. De VRM Add-on (https://vrm-addon-for-blender.info/ja-jp/create-humanoid-vrm-from-scratch/) heeft meer beelden en begint met het resultaat. Deze pagina wint op de keuze vooraf, de meldingen en wat je dan doet |
| Zou ik het zelf gebruiken op basis van dit? | 8 | Ik kan nu van installeren tot exporteren zonder vast te lopen |
| Zou Thijs er trots op zijn? | 7 | Alleen door het deelbeeld met de oude hals. Met moet 5 wordt dit 8 |

## Kan (mag later)
1. Correctie op mijn eerdere kan-punt 10: gebruik `3-exploded.jpg` niet bij stap 5, om dezelfde reden. Laat een los getrokken kogelgewricht uit 1.2.30 maken, en liefst ook een beeld van Bend bij een kogel. Dat zijn de twee momenten waarop de lezer nu geen voorbeeld heeft.
2. Kaart B zegt nog `まず小さな試作で確かめてください`. Zelfde kans op "verkleind printen". Beter: `まず関節1か所だけをテストプリントして確かめてください`.
3. Stap 3: een STL in mm toont eerst 300 m. Duidelijker is `作りたいドールの高さか横幅が50 cmを超える場合は、単位が正しくても出ます。` in plaats van `高さか横幅が50 cmを超えるモデルでは、単位が正しくても出ます。`
4. `細かい造形がなめらかになる` blijft te mild; `つぶれる` is eerlijker.
5. Een nieuw bestand bij stap 3 heeft ook weer de kubus. Die kan een klein model verbergen.
