Akkoord: ja

# Keuring BOOTH-namen en tags Click Bind en Click Joints Pro, wo 16 dec 2026, Lotte (aparte keurder)
Wat ik keurde: `commercie/plaatsrij/2026-12-16-booth-namen-tags.md` (namen, tagregels, Japanse kop voor beeld 1 van Pro).
Getoetst tegen: `commercie/vindbaar/2026-12-16-booth-zoeken.md` (stap 1, 2, 4, 5, 6), `producten/bind-to-rig/LEESMIJ.md`, `organisatie/lat/click-joints-pro.md`, CLAUDE.md regel 5, en de live pagina's met curl (wo 16 dec ±20:00 NL): `booth.pm/ja/items/9410457.json`, `9296907.json`, de HTML van 9296907, en ter vergelijking SkinKit 9078933, Bone & Weight Splitter 6762014, Merge Armatures 6551022.

Telling per woord (GEZIEN, curl wo 16 dec ±20:00 NL): "tag" = aantal items met die tag (`booth.pm/ja/items?tags[]=<woord>`, regel 対象商品 N 件), "zoek" = uitslagen op `booth.pm/ja/search/<woord>` (naam, tekst en tags samen).

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Maximumlengte klopt: `<meta content="191" name="js_const_item_name_max_length">` op de Pro-pagina. Nieuwe namen 46 en 66 tekens (zelf geteld met Python len), ruim onder 190. | feit | hoog | |
| A2 | Tagtellingen kloppen: Bind 26 (8 oud, alle 8 blijven, 18 erbij), Pro 58 (41 oud in dezelfde volgorde, 17 erbij, ポーズ集 en ガレージキット eraf). Geen dubbele tags. | feit | hoog | |
| A3 | Zoekwoord vooraan: de kaart toont ±25 tekens. Bind: 「【Blenderアドオン】自動ウェイトが失敗するキ」, Pro: 「VRoid・VRMアバターをフィギュア化｜3Dプリ」. Beide tonen het woord waar we op meten. Zelfde opbouw als Merge Armatures (【Blenderアドオン】 vooraan). | feit | hoog | |
| A4 | Stap 4 uit het onderzoek had 「3Dプリントで動く可動フィギュアに」 (動く en 可動 dubbel); de maker maakte er 「3Dプリントで作る可動フィギュア」 van. Beter. | feit | hoog | |
| A5 | Stap 5 noemde ook 「VRoid 3Dプリント」 en 「アバター 3Dプリント」 als tag. Niet overgenomen. Terecht: BOOTH zoekt met spatie als EN over naam, tekst en tags, en de losse woorden staan er al. | feit | midden | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | **De Pro-tagregel houdt 商用利用 en 販売OK.** De BOOTH-pagina van Pro zegt zelf: 「Pro（¥3,000・個人利用・このページ）」 en 「Pro（個人利用）：作ったSTL・プリント・フィギュアは販売しないでください。」 Studio (商用利用) is alleen op Gumroad te koop; het BOOTH-item heeft één variant van ¥3.000. Op BOOTH betekenen 商用利用 (1.722 items met die tag) en 販売OK dat wat je koopt commercieel of voor verkoop gebruikt mag worden. De tags beloven dus precies wat de licentie op dezelfde pagina verbiedt. Ze stonden er al, maar deze regel zet ze opnieuw neer. | feit | hoog | 5 (eerlijk, niet meer beloven dan waar is) |
| B2 | VRChat niet bij Bind: terecht. LEESMIJ noemt VRoid D, E en F (VRM als glb), KayKit, Mixamo, Meshy en Tripo; geen VRChat-avatar van BOOTH en geen Unity. De tag VRChat geeft een badge die dat wel suggereert. | feit | hoog | 5 |
| B3 | 推し活 niet bij Pro: terecht, de pagina zegt zelf 「キャラクター自体をプリント・販売する権利は別に必要です」. Maar zie Kan K5: VTuberフィギュア trekt deels dezelfde koper. | feit | midden | 5 |
| B4 | Namen en kop: geen AI, geen gedachtestreepjes, geen "wij printten", geen "klikt" of "past". 可動フィギュア stond al in de oude naam en de pagina zegt 「画像はすべてBlenderのレンダーで、プリントした写真ではありません」. | feit | hoog | 5, 8 |
| B5 | Geen persoonsgegevens in het bestand. | feit | hoog | 2 |
| B6 | Bind-tag Mixamo: getest op 5 figuren met wisselende uitslag, staat eerlijk in ■ 注意 op de pagina. VRM: VRoid-samples zijn VRM. Klopt. Let op: in `producten/bind-to-rig/LEESMIJ.md` regel 108 staat nog "Mixamo-, Meshy- en Tripo-modellen zijn niet getest"; regel 112 en verder zeggen dat het wel getest is (v0.2.1). Niet aan mij om te verbeteren, wel te melden aan de Bind-bouwer. | feit | hoog | |

## Japanse controle

### Namen
- **Bind** 「【Blenderアドオン】自動ウェイトが失敗するキャラをリグにバインド｜Click Bind」: natuurlijk en duidelijk, leest als een BOOTH-maker. バインド is eerder Maya-taal, maar het is de naam van onze knop (Bind to rig) en staat zo in de tekst. Iets vloeiender is 「自動ウェイトで失敗するキャラも、リグにバインド」 (zie Kan K1). Geen vertaalgevoel dat blokkeert.
- **Pro** 「VRoid・VRMアバターをフィギュア化｜3Dプリントで作る可動フィギュア【Blenderアドオン】Click Joints Pro」: natuurlijk. フィギュア twee keer is gebruikelijk op BOOTH (zoekwoorden). 【Blenderアドオン】 in het midden is ongewoon maar komt voor; het staat voor de productnaam, dus leest als "Blender-add-on Click Joints Pro". Goed.
- **Kop** 「うちの子を、動かせるフィギュアに。」: goed, natuurlijk, warm, de droom eerst. 動かせる belooft geen klik of pasvorm. Kleine regel 「VRoid・VRMアバター → 3Dプリント用データ｜Blenderアドオン」: zakelijk en duidelijk.

### Tags: wat een koper typt (tag / zoek)
Goed gekozen (echte woorden, in gebruik): Blenderアドオン 396/1.792, blender addon 82/702, ブレンダー 390/837, rigging 87/1.431, ボーン 103/26.645, アーマチュア 45/2.119, ウェイトペイント 17/329, スキニング 20/1.132, Mixamo 11/269, VRM 14.454/25.645 (Bind); うちの子 1.863/7.266, オリキャラ 9.619/13.136, 3Dデータ 5.210/103.408, STLデータ 426/3.807, 3Dプリント用データ 215/3.107, 自作フィギュア 320/1.035, VRMモデル 1.234/14.114, VRoidモデル 370/20.542, Blender拡張機能 19/422 (Pro).

Zwak of zinloos (nergens als tag in gebruik, weinig zoekuitslagen):
| Tag | tag / zoek | Oordeel |
|---|---|---|
| STL書き出し (Pro) | 0 / 34 | Geen koper typt dit; het is een stap in de add-on, geen zoekwoord. Vervang door **3Dプリンター用** (152 / 7.807). |
| ヒンジ関節 (Pro) | 0 / 12 | Bestaat als woord, maar niemand zoekt het; ヒンジ en 関節 staan er al los. Schrappen of vervang door **フィギュア用データ** (0 / 1.257, maar wel 1.257 uitslagen in tekst). |
| フィギュア作り (Pro) | 0 / 140 | Natuurlijk Japans, maar 自作フィギュア en フィギュア制作 dekken het al. Mag blijven, lage waarde. |
| フィギュアデータ (Pro) | 3 / 2.697 | Natuurlijk, zoek 2.697. Houden. |
| VRMフィギュア (Pro) | 0 / 121 | Logisch naast VRoidフィギュア. Houden. |
| ウェイト付け (Bind) | 0 / 256 | Natuurlijk CG-Japans (ウェイトを付ける), komt in 256 teksten voor. Als zoekwoord nuttig, als tagfilter niet. Houden. |
| ボーンヒートウェイト (Bind) | 1 / 1 | Alleen wij. Wie de foutmelding plakt, vindt ons via de tekst al. Houden kan (bestaande tag), weinig waarde. |
| Bone Heat Weighting / Automatic Weights / auto weight (Bind) | 0 / 4, 0 / 57, 0 / 79 | Engelse Blender-knopnamen; Japanse Blender-gebruikers met Engelse UI typen dit wel. Houden. |
| バインド (Bind) | 3 / 263 | Houden (knopnaam). |

Ontbreekt bij Bind: **ウェイト調整** (3 / 4.635) is wat Japanse makers typen als hun weights niet goed zijn; Bind maakt de weights, dus het past. **スキンウェイト** (3 / 109) mag ook. Niet nemen: ボーン入れ en リグ入れ (dat is een rig maken; Bind maakt geen rig), ウェイト転送 (Bind doet dat niet, terecht weggelaten).

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Bind-naam staat naast SkinKit 「SkinKit｜体・服・髪のウェイトをワンクリック【Blenderアドオン】」 (9078933) en Merge Armatures 「【Blenderアドオン】衣装と素体を簡単マージ！」 (6551022): zelfde opbouw, zoekwoord vooraan, net zo helder. Pro-naam zet de droom vooraan; kop is goed. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Bind: ja, als mijn 自動ウェイト faalt is dit precies mijn zoekwoord en mijn foutmelding. Pro: うちの子 en フィギュア化 spreken de juiste koper aan. |
| Zou Thijs er trots op zijn? | 6 | Niet zolang de Pro-tags 商用利用 en 販売OK zeggen dat verkopen mag, terwijl dezelfde pagina dat verbiedt. Eén klant die daarop verkoopt en dan de licentie leest, kost meer dan alle tags opleveren. |

Eén cijfer onder 8, dus akkoord nee. Na het schrappen van B1 is dit voor mij een 8, 8, 8.

## Moet (blokkeert akkoord)
1. **Pro: 商用利用 en 販売OK uit de tagregel** (B1). Vervanging: schrappen. Wil je de plek vullen, dan **個人利用** (eerlijk, zegt wat de licentie is) of **3Dプリンター用** (152 / 7.807). De regel wordt dan:
   `ツール, フィギュア, Blender, 可動, ドール, アバター, フィギュア化, アドオン, 球体関節, STL, 3Dプリンタ, 3Dプリント, 3Dプリンター, VTuber, VRM, VRChat, リギング, VRoid, 可動フィギュア, VRoid Studio, 関節, アクションフィギュア, addon, ブレンダー, add-on, Blender3D, Mixamo, blender addon, Blenderアドオン, 3Dプリントデータ, ボールジョイント, 3D print, Rigify, 3MF, ヒンジ, フィギュア制作, ball joint, VRoidフィギュア, アバターフィギュア, うちの子, オリキャラ, 3Dデータ, STLデータ, フィギュアデータ, 3Dプリント用データ, VRMフィギュア, VTuberフィギュア, 3Dアバター, VRoidモデル, VRMモデル, 自作フィギュア, フィギュア作り, ヒンジ関節, リグ, Blender拡張機能, STL書き出し` (56 tags), en de controle na het plaatsen in stap 4 van het bestand van 58 naar 56.
   Bij de gratis versie (9296940) en Studio elders niet nagekeken; als de gratis versie ook 商用利用 of 販売OK draagt, geldt daar hetzelfde wanneer de licentie het niet toestaat.

## Kan (mag later)
1. **Bind-naam iets vloeiender:** 「【Blenderアドオン】自動ウェイトで失敗するキャラも、リグにバインド｜Click Bind」 (48 tekens). で失敗する is hoe een Japanse gebruiker het zegt ("met auto-weights mislukt"), も geeft hoop zonder belofte. Kaart toont dan 「【Blenderアドオン】自動ウェイトで失敗するキ」, zelfde zoekwoord.
2. **STL書き出し vervangen door 3Dプリンター用** (0 / 34 tegen 152 / 7.807).
3. **ヒンジ関節 schrappen** of vervangen door **フィギュア用データ** (0 / 12 tegen 0 / 1.257).
4. **Bind: ウェイト調整 erbij** (3 / 4.635); eventueel スキンウェイト (3 / 109).
5. **Pro: VTuberフィギュア en 3Dアバター nog eens wegen.** VTuberフィギュア (0 / 1.144) trekt deels fans die een figuur van een andermans VTuber willen, dezelfde reden waarom 推し活 eruit bleef; voor VTubers die hun eigen model hebben klopt het wel. 3Dアバター (1.262 / 89.927) is op BOOTH de tag van avatars die je koopt voor VRChat: wie op die tag filtert zoekt een avatar, niet een add-on (zelfde reden als ガレージキット eraf). Mijn advies: 3Dアバター eraf, VTuberフィギュア mag blijven.
6. **Pro: ドール (4.473 / 46.321)** staat er al, maar op BOOTH zijn dat vooral echte poppen en poppenkleding: dezelfde verkeerde koper als ガレージキット, en de maker liet BJD en 球体関節人形 om die reden weg. Overwegen te schrappen.
7. **Bind-LEESMIJ regel 108** spreekt regel 112 tegen over Mixamo, Meshy en Tripo (zie B6). Melden aan de Bind-bouwer.

## Nakeuring (wo 16 dec 2026, Lotte)
Akkoord: ja

Alleen de verwerkte punten opnieuw gekeurd, met Python op de codeblokken van het bestand en curl:
- Moet 1: 商用利用 en 販売OK staan niet meer in de Pro-regel (GEZIEN). De gratis versie 9296940 heeft ze ook niet (curl .json, 29 tags, GEZIEN).
- Kan 1: Bind-naam 「【Blenderアドオン】自動ウェイトで失敗するキャラも、リグにバインド｜Click Bind」, 47 tekens (ik schreef eerder 48; 47 klopt). Natuurlijk Japans, kaart toont nog steeds 【Blenderアドオン】自動ウェイト vooraan.
- Kan 2 tot 6: Bind 27 tags, ウェイト調整 erbij; Pro 53 tags, 3Dプリンター用 erbij, STL書き出し, ヒンジ関節, 3Dアバター en ドール eraf. Geen dubbele tags (GEZIEN). VTuberフィギュア blijft, zoals ik adviseerde.
- Controle na plaatsen in het bestand zegt nu 27 en 53. Pro-naam en kop ongewijzigd en waren al goed.

| Vraag | Cijfer |
|---|---|
| Ziet het er top uit? | 8 |
| Zou ik het kopen of bekijken? | 8 |
| Zou Thijs er trots op zijn? | 8 |

Geen Moet-punten meer. Kan 7 (Bind-LEESMIJ regel 108 tegen 112 over Mixamo) blijft open voor de Bind-bouwer; raakt deze plaatsing niet.
