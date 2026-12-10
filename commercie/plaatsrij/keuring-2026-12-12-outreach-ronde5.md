# Keuring outreach ronde 5, voor za 12 dec 2026, aparte keurder (agent)
Wat ik keurde: `commercie/plaatsrij/2026-12-12-outreach-ronde5.md` (4 eerste berichten, Japans, BOOTH-makers)
Getoetst aan: CLAUDE.md (regel 2, 4, 5, 8), de gekeurde ronde 4 en haar keuring, de live Pro-pagina op Superhive. Alles met curl gelezen op do 10 dec 2026: BOOTH via `booth.pm/ja/items/<id>.json` (items 8615941, 7959337, 6395973, 6044846, 8703575, plus de bronitems van de hele reeks まめふれんず), de winkelpagina's `<winkel>.booth.pm/items` (bij afro-da-afro alle 4 pagina's), de site van CHAOS FRAME (home, contact, zilant, manual) en https://superhivemarket.com/products/click-joints-pro. Hoofdbeelden van de items met Read bekeken. Het adressenbestand buiten de repo gelezen.
Akkoord: nee (bericht 1 en 2 na een kleine wijziging; bericht 3 en 4 akkoord)

## Oordeel per bericht
| # | Maker | Akkoord | Kort waarom |
|---|---|---|---|
| 1 | CHAOS FRAME | ja, na moet-punt 1 | Haak klopt: 8615941 "エンボディフレーム「龗-ユラン-」組み立てカラーキット", 17 jul 2026, ¥11.500, 約13cm, "別途市販の関節パーツが必要になります", フルカラーの3Dプリントキット, `is_adult: false`. Eigen personages: site heeft per personage een pagina met eigen verhaal (UMA, ステガノ). Andere kits kloppen (レプス ブリジット 11 jun 2026, イミウト Discolor 25 mrt 2026). Formulier op /contact geeft 200, velden 名前, メール, メッセージ, knop 送信する. Winkel 17 items, 0 adult. Maar: de mail zegt "15cm前後以上が得意です", terwijl Superhive zegt "Works best ... at about 200 mm tall or more. On a realistic figure at 150 mm the arms are too thin for a hinge". Dat belooft meer dan de winkel zelf zegt. |
| 2 | 清水重工 | ja, na moet-punt 2 | Haak klopt: 7959337 "スタック 1/12スケール", 8 feb 2026, ¥8.000 (ミリタリー en デザート), ボールジョイント, 全高17cm, フレーム ABS en 外装 PLA, ハンドメイド, "関節...微調整が必要になる場合があります". Hoofdbeeld: tweebenige robot met twee armen. Winkel 3 items (スタック 1/12 en 1/7, コンポッド), 0 adult, bij ワンフェス 2025 zomer en 2026 winter. Eerlijk over de route zonder rig. Maar het vraagt geen printfoto: de zin "気に入っていただけたら、印刷した写真を..." ontbreekt, en dat is de helft van de ruil. |
| 3 | afro-da-afro | ja | Haak klopt: 6395973, 19 dec 2024, ¥2.000, 106 wishlists, "VRChatのアバターデータを使用した3Dプリンタ製組み立てキット", bron 6044846 "イサナイ・ヌク / オリジナル3Dモデル" (29 aug 2024, 6.329 wishlists) in hun eigen winkel. Personage echt van henzelf: van de 9 figuren in de reeks まめふれんず gaan er 8 terug op avatars uit andere winkels (まめひなた en キプフェル van もち山金魚, ノラフィリカ van #のらなべや, イルネル van 塩トローチ, ウルタラ van rls-house, みつまめ van 1058mart, ウズルハ van かなﾘぁさんち, クロンカ van アマノソラ); alleen イサナイ・ヌク is hun eigen. De mail noemt alleen die: goed. Nieuwste item 8995252 白骸騎士, 16 okt 2026 (klopt). Alle 4 winkelpagina's: 59 items, 0 adult (wel zwemkleding als スク水 en アクアビキニ voor avatars, `is_adult: false`, zelfde lat als Marie Gold in ronde 4). Hoofdbeeld: chibi-meisje met twee armen en benen. |
| 4 | ザバイオーネ研究室 | ja | Haak klopt: 8703575, 11 aug 2026, ¥0, 1 wishlist, "長年使用してきた権利者自身のオリジナル画像をもとに、Tripo AIの有料プランで作成", 41ボーン, スキニングあり, tag AI補助制作. Hoofdbeeld: tweebenige chibi-man in T-pose, dus past. Winkel 3 items (ook twee MZ-2500-spellen), 0 adult. Pro aanbieden en Studio als ze gaan verkopen: past bij gratis uitdelen. Koude lead, maar de vraag is eerlijk en vriendelijk. |

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Vorm zoals ronde 4: eerst iets echts over hun werk, één vraag, geen link, geen prijs, "義務は一切ありません", "よろしくお願いいたします。" boven de naam. | feit | hoog | tekst gelezen |
| A2 | Productzin overal "球体関節とヒンジを入れてくれる", nergens "すべて" of "全部". Geen v1.3-functies (geen pin-standaard, dubbele knie, graden invullen, snede, elastiek, wisselgezichten). | feit | hoog | tekst gelezen |
| A3 | Tweebenig met rig: bericht 1, 2 en 4 zeggen "腕と脚が2本ずつのキャラクター向け"; bericht 2 ook de route zonder rig. Bericht 3 zegt het niet, maar イサナイ・ヌク is een gerigde mensavatar (VRChat Avatar3.0, VRM, フルボディートラッキング), dus geen valse belofte. | feit | hoog | item-JSON 6044846, hoofdbeeld |
| A4 | Bericht 1: "15cm前後以上が得意です" botst met Superhive ("about 200 mm tall or more", "at 150 mm the arms are too thin for a hinge"). De eerlijke twijfel over 13 cm is goed, maar de drempel moet 20 cm zijn. | feit | hoog | superhivemarket.com/products/click-joints-pro, "Good to know" |
| A5 | Bericht 1: CHAOS FRAME raadt op hun site een merk gewrichtsdelen aan (ホビーベース 関節技EX) en verdient via Amazon-associate ("Amazonのアソシエイトとして...収入を得ています"). Hun kits zijn bewust zo ontworpen, zoals plastic modelbouw. De vraag kan lezen als kritiek op hun keuze; de toon is beleefd genoeg, maar de kans op "ja" is lager dan het bestand denkt. Ook: harde mecha-onderdelen uit CAD hebben meestal geen rig, dus "リグを読み取り" geldt hier waarschijnlijk niet. | feit (site), vermoeden (rig) | hoog, midden | pagina's /zilant en /manual |
| A6 | Bericht 2: de printfoto-vraag ontbreekt (bij xiaoqiang in ronde 4 stond hij er wel). Zonder die zin is het een gratis licentie zonder vraag terug, terwijl bewijs (printfoto's) juist de meter is. | feit | hoog | tekst naast ronde 4 |
| A7 | Bericht 3: de harsfiguur is uitverkocht en de verkoop gesloten (`is_end_of_sale: true`, `is_sold_out: true`). "レジンフィギュアにされていて" is niet fout, maar "されたのですね" past beter bij iets van dec 2024. | feit | hoog | item-JSON 6395973 |
| A8 | Bericht 3: een まめ-figuur van ¥2.000 is klein (maat staat niet in het item). Chibi-benen zijn kort; bij 20 cm of meer gaat het beter. Niet in de mail; geen fout, wel iets wat ze snel zelf merken. | vermoeden | midden | maat vragen of meten op foto |
| A9 | Geen van de vier staat eerder in onze mappen: rg op chaosframe, CHAOS FRAME, simizu-hi, 清水重工, afro-da-afro, イサナイ, zabaglione, ザバイオーネ in dortus-hq en dortus-uitgaven gaf alleen dit bestand en het adressenbestand. | feit | hoog | rg |
| A10 | Eerlijk dat het er 4 zijn: ja. De uitleg klopt met de regels (geen botcontrole omzeilen bij Printables, dat is ook in deze opdracht verboden) en met de lange lijst afgevallen makers per reden (fanart, volwassen, niet tweebenig, stil, te groot). Liever 4 schone dan 10 met twijfel; ronde 4 verloor er 2 bij de keuring om precies die redenen. | feit | hoog | punt 4 van het bestand, keuring ronde 4 |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen adressen of persoonsgegevens in het repo-bestand; het adressenbestand buiten de repo bevat alleen openbare formulier- en winkellinks. `check.py`: "Controle openbare repo: OK". | feit | hoog | regel 2 |
| B2 | Cijfers in het bestand die ik naliep kloppen (datums, 13 cm, 17 cm, ABS/PLA, 106 en 1 wishlist, 41 botten, 3 items) en zijn als GEZIEN gemerkt. De "15 cm" in de twijfel bij CHAOS FRAME (ook in het bestand zelf) klopt niet met de winkelpagina (A4). | feit | hoog | regel 5 |
| B3 | Nergens dat wij printten of dat het klikt. Tripo alleen als soort model van de klant (in de notitie, niet eens in de mail). Pose to Print staat alleen in de notitie voor de hoofdchat. | feit | hoog | regel 5 |
| B4 | Geen R-18 in de vier winkels (0 van 17, 3, 59 en 3 items met `is_adult: true`). | feit | hoog | lat ronde 3 en 4 |
| B5 | Geen gedachtestreepjes in de berichten. Za 12 dec 2026 is inderdaad een zaterdag. | feit | hoog | regel 8 |
| B6 | Affiliatelink pas na een ja: klopt, staat alleen in "Voor het versturen". | feit | hoog | opdracht |

## Deel C: zou een ontvanger het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Het Japans is natuurlijk en beleefd: "と申します", "拝見しました", "ひとつ質問させてください", "ご担当者様", "ご容赦ください", slotformule erbij. Bericht 4 is het warmst en meest precies ("長く使ってこられたご自分のキャラクター" spiegelt hun eigen "長年使用してきた"). | geen | |
| C2 | Bericht 1: "得意です" voor een gereedschap klinkt wat menselijk. | "20cm前後以上を想定しています" (zie moet-punt 1). | klein |
| C3 | Bericht 1: één echt detail uit hun verhaal maakt het persoonlijker dan "世界観がとても素敵". | Bijv. "ユランのステガノアーマーの設定も面白く読みました。" | klein |
| C4 | Bericht 1: de vraag kan als kritiek op hun gekozen gewrichtsdelen lezen (A5). | Zachter: "市販の関節パーツを使う今の形もとても良いと思いますが、関節そのものをプリントに組み込む選択肢を考えたことはありますか？" en "モデルにリグがない場合は、関節の位置をクリックで指定します。" zoals in bericht 2. | klein |
| C5 | Bericht 2: "ボールジョイントのオリジナルロボットで" klinkt iets stroef. | "ボールジョイント採用のオリジナルロボットで" (hun eigen woord). | klein |
| C6 | Bericht 3: "されていて" bij een gesloten verkoop. | "レジンフィギュアにされたのですね。とても可愛いです。" | klein |
| C7 | Bericht 3: voor de lijn met de andere berichten de zin over tweebenig en de maat. | "腕と脚が2本ずつのキャラクター向けで、20cm前後以上のサイズが向いています。" | klein |
| C8 | "印刷した写真" kan, maar voor 3D-print is "プリントした写真" gewoner. Ronde 4 had ook 印刷; geen blokkade. | eventueel overal "プリントした写真" | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Op niveau van een goede reply-first mail (kort, één echt detail, één vraag, geen druk)? | 1: 7 (8 na fix), 2: 7 (8 na fix), 3: 8, 4: 9 | Vergeleken met ronde 4 bericht 4 (xiaoqiang) en 7 (Meechu). Bericht 4 heeft het meest precieze detail; bericht 1 mist nog een echt verhaaldetail en heeft de verkeerde maat. |
| Zou ik als maker antwoorden? | 1: 6, 2: 7, 3: 7, 4: 7 | CHAOS FRAME verdient aan aanbevolen gewrichtsdelen en ontwerpt bewust zo; afro-da-afro is groot (6.329 wishlists) en krijgt veel berichten; ザバイオーネ wil misschien niet printen, maar het aanbod is gratis en vriendelijk. |
| Zou Thijs er trots op zijn? | 8 na de moet-punten | Schone keuze (geen R-18, geen fanart, eigen personages, de まめふれんず-val netjes vermeden), eerlijke twijfels in de mail. |

## Moet (blokkeert akkoord)
1. **Bericht 1 (CHAOS FRAME): de maat.** Vervang "（15cm前後以上が得意です）" door "（20cm前後以上を想定しています）". Zelfde correctie in de regel "Twijfel:" van het bestand ("vanaf ongeveer 20 cm", zoals Superhive zegt).
2. **Bericht 2 (清水重工): de printfoto-vraag toevoegen.** Na "商用ライセンス付きのStudio版を無料でお送りします。" de zin "気に入っていただけたら、プリントした写真を見せていただけるとうれしいです。" (of 印刷した, zoals in de andere berichten).

Na punt 1 en 2 zijn bericht 1 en 2 akkoord zonder nieuwe keuring. Dan mogen alle 4 de deur uit op za 12 dec.

## Kan (mag later, maakt het beter)
1. Bericht 1: zachtere vraag en de zin over geen rig (C4), en één detail uit het verhaal van ユラン (C3). Aanrader, want hun kits zijn waarschijnlijk niet gerigd.
2. Bericht 2: "ボールジョイント採用の" (C5).
3. Bericht 3: "されたのですね" (C6) en de zin over tweebenig en 20 cm (C7).
4. Overal "プリントした写真" (C8).
5. Bij een antwoord van CHAOS FRAME of 清水重工: eerst vragen of hun model een rig heeft, en de route zonder rig (zes knoppen, 3D-cursor) uitleggen voor je de code stuurt.
