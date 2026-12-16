STATUS: GEPLAATST 16 dec (Lotte nakeuring ja 8/8/8): Bind naam + 27 tags, Pro naam + 53 tags live (curl .json GEZIEN). Kop stap 6 nog niet (beeld). Was: STATUS: GEKEURD (Lotte, keuring nee 8/8/6 om 商用利用 en 販売OK, nakeuring akkoord ja 8/8/8: commercie/plaatsrij/keuring-2026-12-16-booth-namen-tags.md). Hoofdchat plaatst; niets is al op BOOTH veranderd.

# BOOTH: nieuwe namen en tags voor Click Bind en Click Joints Pro (wo 16 dec 2026, stap 1, 2, 4, 5 en de kop van stap 6)

Onderzoek en nulmeting: `commercie/vindbaar/2026-12-16-booth-zoeken.md`. Webpagina's lees je met `curl` in Bash, nooit met WebFetch.
Plaatsen doet de hoofdchat in één ronde: manage.booth.pm/items/9410457/edit en manage.booth.pm/items/9296907/edit. Alleen naam en tags wijzigen; beschrijving, prijs, categorie en bestanden blijven.

Bron van de oude namen en tags: `booth.pm/ja/items/<id>.json`, curl wo 16 dec ±19:15 NL (GEZIEN).

**Maximumlengte naam: 191 tekens** (GEZIEN: elke BOOTH-pagina heeft `<meta content="191" name="js_const_item_name_max_length">`, en de beheer-JS weigert een naam met `length >= item_name_max_length`; houd dus 190 als bovengrens). Beschrijving: 6000 (zelfde meta, klopt met eerdere plaatsingen). Onze nieuwe namen zijn 47 en 66 tekens. Let op: in de zoekuitslag zet BOOTH alleen de eerste ±25 tekens in de kaart (`data-product-name` in de zoek-HTML, GEZIEN); daarom staat het zoekwoord vooraan.

## 1. Click Bind (9410457)

### Naam (stap 2)
Oud (50 tekens):
```
Click Bind｜「自動のウェイトで」が失敗するキャラをリグにバインド【Blenderアドオン】
```
Nieuw (47 tekens):
```
【Blenderアドオン】自動ウェイトで失敗するキャラも、リグにバインド｜Click Bind
```
Waarom: 【Blenderアドオン】 en 自動ウェイト staan nu vooraan, zoals bij de Blender-toppers (Merge Armatures, ボーン分割ツール). 「自動ウェイトで失敗する」 is hoe een Japanse gebruiker het zegt; も geeft hoop zonder belofte (keurder Kan 1). Het Blender-woord 「自動のウェイトで」 staat al in de eerste regels van de beschrijving (■ こんな人に) en blijft daar.

### Tags (stap 1): 8 naar 27
Plak deze regel (alle 27, in deze volgorde):
```
Blender, Blenderアドオン, アドオン, blender addon, ツール, ブレンダー, リギング, rigging, リグ, アーマチュア, ボーン, バインド, ウェイト, 自動ウェイト, ウェイト調整, ウェイトペイント, ウェイト付け, スキニング, ボーンヒートウェイト, auto weight, weight paint, Automatic Weights, Bone Heat Weighting, VRoid, VRM, Mixamo, アバター
```
Erbij (19): Blenderアドオン, blender addon, ツール, ブレンダー, rigging, リグ, アーマチュア, ボーン, バインド, ウェイト調整, ウェイトペイント, ウェイト付け, auto weight, weight paint, Automatic Weights, Bone Heat Weighting, VRM, Mixamo, アバター.
Eraf: geen.

Waarom deze woorden kloppen (bron `producten/bind-to-rig/LEESMIJ.md` en de live BOOTH-tekst, GEZIEN):
- Bind zet gewichten (ウェイト, スキニング) van een mesh op een bestaande armature (アーマチュア, ボーン, リグ, バインド = de knop "Bind to rig"); Blender's eigen Automatic Weights / Bone Heat Weighting is de knop die faalt (letterlijke Engelse en Japanse foutmelding staat in de tekst).
- ウェイト調整: wat Japanse makers typen als hun weights niet goed zijn (zoek 4.635 uitslagen, telling keurder); Bind maakt de weights opnieuw.
- VRoid en VRM: getest op drie VRoid-sampleavatars (VRM, als glTF ingeladen). Mixamo: getest op 5 figuren met Mixamo-skelet, met wisselende uitslag; dat staat eerlijk in ■ 注意. アバター: de VRoid-avatars.
- Niet opgenomen: **VRChat** (Bind is niet getest in VRChat of Unity, en niet op een avatar van BOOTH; de tag geeft een VRChat-badge die iets belooft wat we niet weten), **ボーン入れ** en **リグ入れ** (dat is een rig maken; Bind maakt geen rig), **ウェイト転送** (Bind kopieert geen gewichten van een andere mesh), **Meshy** en **Tripo** (elk maar één figuur, uitslag matig), **FBX** (één KayKit-figuur als FBX; past niet bij wat kopers zoeken), 推し活 en うちの子 (horen bij figuren, niet bij een weight-tool).

## 2. Click Joints Pro (9296907)

### Naam (stap 4)
Oud (72 tekens):
```
【Blenderアドオン】Click Joints Pro｜VRoid・VRChatアバターを3Dプリントの可動フィギュアに（球体関節・ヒンジ）
```
Nieuw (66 tekens):
```
VRoid・VRMアバターをフィギュア化｜3Dプリントで作る可動フィギュア【Blenderアドオン】Click Joints Pro
```
Waarom: de woorden waarop Pro al op plek 3 tot 7 staat (VRoid 3Dプリント, VRM 3Dプリント, アバター フィギュア化) staan nu in de naam en vooraan; VRM en フィギュア化 stonden alleen in de tags. VRChat, 球体関節 en ヒンジ blijven in tags en beschrijving, dus de zoekuitslag op die woorden verandert niet door de naam. Eerlijk: Pro maakt de printbestanden; "3Dプリントで作る" zegt dat de koper (of een printdienst) print, niet dat wij printten of dat het past.

### Tags (stap 5): 43 naar 53
Plak deze regel (alle 53; de 38 die blijven in de huidige volgorde, daarna de 15 nieuwe):
```
ツール, フィギュア, Blender, 可動, アバター, フィギュア化, アドオン, 球体関節, STL, 3Dプリンタ, 3Dプリント, 3Dプリンター, VTuber, VRM, VRChat, リギング, VRoid, 可動フィギュア, VRoid Studio, 関節, アクションフィギュア, addon, ブレンダー, add-on, Blender3D, Mixamo, blender addon, Blenderアドオン, 3Dプリントデータ, ボールジョイント, 3D print, Rigify, 3MF, ヒンジ, フィギュア制作, ball joint, VRoidフィギュア, アバターフィギュア, うちの子, オリキャラ, 3Dデータ, STLデータ, フィギュアデータ, 3Dプリント用データ, VRMフィギュア, VTuberフィギュア, VRoidモデル, VRMモデル, 自作フィギュア, フィギュア作り, リグ, Blender拡張機能, 3Dプリンター用
```
Eraf (5):
- **ポーズ集** (we verkopen geen poses).
- **ガレージキット** (op BOOTH zijn dat fysieke kits; trekt de verkeerde koper).
- **商用利用** en **販売OK** (keurder Moet 1): het BOOTH-item is Pro ¥3.000 個人利用, en de pagina zegt zelf 「作ったSTL・プリント・フィギュアは販売しないでください」. Deze tags beloofden dat verkopen mag. Commercieel gebruik is Studio, alleen op Gumroad.
- **ドール** (keurder Kan 6): op BOOTH vooral echte poppen en poppenkleding, zelfde verkeerde koper als ガレージキット.
Erbij (15): うちの子, オリキャラ, 3Dデータ, STLデータ, フィギュアデータ, 3Dプリント用データ, VRMフィギュア, VTuberフィギュア, VRoidモデル, VRMモデル, 自作フィギュア, フィギュア作り, リグ, Blender拡張機能, 3Dプリンター用.
Na de keuring niet genomen: STL書き出し (niemand zoekt het, vervangen door 3Dプリンター用), ヒンジ関節 (ヒンジ en 関節 staan er los), 3Dアバター (op BOOTH de tag van avatars die je koopt voor VRChat; wie daarop filtert zoekt een avatar, geen add-on).

Waarom deze woorden kloppen:
- Pro schrijft STL en 3MF per onderdeel (STLデータ, 3Dプリンター用, 3Dデータ, 3Dプリント用データ, フィギュアデータ); de toppers en de enige echte soortgenoot (蓮田３号, 7187192) gebruiken STLデータ en 3Dデータ.
- うちの子 en オリキャラ: je eigen figuur; de beschrijving gebruikt 「うちの子」 al. VRoid-, VRM- en VTuber-modellen: Pro leest de VRoid-rig (VRoid-sample getest, 9 van 9 gewrichten).
- Blender拡張機能: Pro is een Blender-extensie (zip, Get Extensions).
- **VRChat blijft staan**, geen extra varianten (geen VRChat可 of VRChat向け: die betekenen "bruikbaar in VRChat", en Pro maakt een printfiguur, geen VRChat-spul). VRChat-avatars uit VRoid hebben de VRoid-rig; CATS- en Unity-botnamen zijn getest op onze eigen testfiguur, niet op een avatar van BOOTH (staat zo in de beschrijving).
- **推し活 niet**: een figuur van een andermans oshi vraagt het model en de rechten van die maker; dat beloven we niet. うちの子 wel.
- Niet opgenomen: 球体関節人形 en BJD (Pro maakt een figuur met kogels in schouders en nek en scharnieren in ellebogen en knieën, geen pop met overal kogels), Meshy en Tripo (Pro daarop niet getest), slicernamen.

## 3. Stap 6: Japanse kop voor het eerste beeld van Pro (alleen tekst)
Kop (17 tekens):
```
うちの子を、動かせるフィギュアに。
```
Kleine regel eronder (mag weg als het beeld te vol wordt):
```
VRoid・VRMアバター → 3Dプリント用データ｜Blenderアドオン
```
Op het huidige geposeerde avatarvierkant (won de blinde test). 動かせる = je kunt de houding veranderen; geen belofte dat het klikt of past. Het beeld zelf maakt een beeldmaker, met blinde test (`organisatie/blindtest/LEESMIJ.md`) en keuring.

## 4. Na het plaatsen
- Met curl op `booth.pm/ja/items/9410457.json` en `9296907.json`: `name` en `tags` gelijk aan hierboven (27 en 53 tags). De gratis versie (9296940) heeft geen 商用利用 of 販売OK (curl .json, 16 dec, GEZIEN)..
- Opnieuw meten: `python3 meters/zoekplek.py --winkel BOOTH` (kent Bind nu, term 自動ウェイト; nulmeting 16 dec 19:22 NL: Bind plek 10) en de woorden uit de nulmeting. Na 2 en 7 dagen.
