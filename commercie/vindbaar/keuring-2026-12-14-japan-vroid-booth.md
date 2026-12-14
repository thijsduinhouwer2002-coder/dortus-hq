# Keuring Japanse VRoid-gids en Japanse BOOTH-tekst Click Joints Pro, 14 dec 2026, aparte keurder (Claude, leest Japans)
Wat ik keurde:
1. `dortus-site/ja/click-joints/vroid/index.html` (wordt https://dortus.com/ja/click-joints/vroid/), naast de gekeurde Engelse gids `dortus-site/click-joints/vroid/index.html`; schermafdrukken `ja_click-joints_vroid.png` en `_m.png`.
2. `commercie/plaatsrij/2026-12-15-japan.md`, sectie 2 (afgekeken op BOOTH) en sectie 3 (nieuwe BOOTH-tekst voor 9296907).

Akkoord:
- Onderdeel 1, Japanse gids: **nee** (1 Moet-punt, klein; na die fix ja)
- Onderdeel 2, BOOTH-tekst: **nee** (3 Moet-punten, klein; na die fixes ja). Sectie 2 klopt met de bron.

Bronnen (14 dec, curl, GEZIEN): `booth.pm/ja/items/{9296907,9296940,7721082,6551022,7175261,2436054,9089234}.json`, de HTML van 7721082 (kopjes), de VRoid-helpartikel in het Japans via de Zendesk-API (`vroid.pixiv.help/api/v2/help_center/ja/articles/15760756822297.json`, de gewone pagina geeft een Cloudflare-scherm), `dortus.com/click-joints/docs/`, lokale server 127.0.0.1:8765.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Gids: de vertaling volgt het Engels stap voor stap (6 stappen, tip, "プリントしてもいいの？", start, FAQ 4 vragen, bronnen). Eén toevoeging die klopt: de BOOTH-zip via Install from Disk (staat zo in de BOOTH-tekst van 9296907). | Feit | hoog | naast elkaar gelezen |
| A2 | Gids stap 4 en JSON-LD zeggen 「約0.3 mになるまで**拡大**します」 en 「約30cmに**拡大**します」. Een VRoid-avatar komt op ongeveer 1,5 m binnen in Blender; naar 0,3 m is **verkleinen**. Het Engels zegt neutraal "scale". De Japanse lezer gaat de verkeerde kant op denken. | Feit (VRoid-hoogte), vertaling fout | hoog | AvatarSample_D importeren en Dimensions Z lezen |
| A3 | Gids stap 2: 「右上の**書き出し**アイコン」. De officiële Japanse help zegt letterlijk 「右上の**エクスポート**アイコンから「VRMエクスポート」を押し」. 「VRMエクスポート」 zelf klopt. | Feit | hoog | Zendesk-API artikel 15760756822297 (ja) |
| A4 | Gids: na 「VRMエクスポート」 volgt in VRoid nog een scherm (エクスポート, keuze VRM0.0/VRM1.0, タイトル en 作者 verplicht). Dat staat er niet, ook niet in het Engels. De BOOTH-tekst zegt dat VRM 1.0 nog niet apart getest is; de gids zegt niet welke te kiezen. | Feit | hoog | VRoid-helpartikel |
| A5 | Gids: alle interne links en ankers bestaan lokaal en live (#fit-test, docs #check #clearance #convert #format #from-rig #place, /ja/avatar/#pro-demo, /ja/avatar/free-kit/, /ja/avatar/gids/vroid-figure-3d-print/, beelden). BOOTH-links 200, extensions 200, Steam 200. vroid.pixiv.help en blender.org geven 403 aan curl (Cloudflare), niet aan een browser. De eigen canonical https://dortus.com/ja/click-joints/vroid/ geeft nu 404: nog niet live. | Feit | hoog | curl |
| A6 | Gids: JSON-LD geldig (HowTo met 6 stappen, FAQPage met 4 vragen), FAQ-tekst gelijk aan de zichtbare `<details>`, geen dubbele id's, hreflang ja/en/x-default wederzijds met de Engelse pagina. | Feit | hoog | json.loads |
| A7 | Gids: ¥3,000 en gratis item 9296940 kloppen met BOOTH (9296907 price "¥ 3,000", 9296940 "¥ 0"). Studio $49 Gumroad klopt met de BOOTH-tekst. | Feit | hoog | BOOTH json |
| A8 | BOOTH sectie 2: alle cijfers kloppen met de bron: Kisetter 19.975 ♡, ¥2.500~, 8 beelden, 344 tekens, 54 tags, versie in de naam, kopjes in JA｜EN｜KO (GEZIEN in de HTML: 使い方｜How to Use｜사용방법, よくある質問｜Q&A｜자주 묻는 질문, 動作環境, 利用規約, 更新履歴); VRCQuestTools ¥500, 2 beelden, 424 tekens (♡ nu 22.002, was 22.001); Merge Armatures 2.717 ♡, ¥850~, 3, 765, citaat 「VRMやVRoidは動作確認できてないので…」 letterlijk; VRoid Bone Fix 769, ¥0, 3, 397; Pose to Print 3 ♡, ¥3.500, 6, 303; ons 7 ♡, 5 beelden, 4.008 tekens, 9 ■-kopjes. | Feit | hoog | BOOTH json en HTML |
| A9 | BOOTH 3b ③ 「3Dプリンター（自分のもの、**またはプリントサービス**）」 staat niet in de huidige BOOTH-tekst en niet in de docs. Ook botst het met de rest: de clearance stel je af met de Fit test strip op je eigen printer. | Feit (niet herleidbaar) | hoog | grep op docs en 9296907 |
| A10 | BOOTH 3b 「▶ **3クリック**：読み込む → Figure from rig → STL / 3MF で書き出す」: "3 klikken" is een nieuwe bewering. De huidige tekst zegt 「読み込んで、Figure from rig を押して、パーツを書き出すだけ」, maar de echte stappen zijn ook hernoemen naar .glb, Bone Dir, schalen naar 30 cm, Check mesh, Make watertight. Belooft meer dan het is. | Feit | hoog | huidige 9296907, docs |
| A11 | BOOTH 3b linkt 「日本語ガイド：https://dortus.com/ja/click-joints/vroid/」; die pagina geeft nu 404. | Feit | hoog | curl |
| A12 | BOOTH: de rest is herleidbaar: droomzin, VRoid・VRChat・Mixamo, kogelgewrichten schouders en nek, scharnieren ellebogen en knieën, geen Blender-ervaring, 2 armen 2 benen .vrm/FBX, Blender 4.2+, 9 van 9 op de VRoid-sample, reden bij overgeslagen gewricht, BOOTH-avatars niet getest, ¥3,000 买い切り persoonlijk, Pro 1.x updates gratis. Blokken 3c zijn verplaatste huidige tekst. | Feit | hoog | 9296907 json |
| A13 | BOOTH 3b 「画像はBlenderのレンダーで」: als 3d de echte schermafdruk `stap3-avatar.png` toevoegt, is niet elk beeld een render. | Feit | midden | beeldenlijst na plaatsen |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen bewering dat wij printten of dat het klikt; geen "not print tested". Beide teksten zeggen eerlijk "render, geen foto van een print", gids FAQ 「いいえ。Blenderのレンダー画像です」. | Feit | hoog | 5 |
| B2 | Geen v1.3-functies (standaard pin, dubbele knie, graden invullen, voorbeeld snede, elastiek, wisselgezichten). 「90°・115°・135°で止まるヒンジ」 is v1.2 en staat in de docs. | Feit | hoog | masterplan, 5 |
| B3 | Geen gedachtestreepjes (U+2013, U+2014, U+2015) in beide bestanden; geen AI in titels; `check.py`: OK. | Feit | hoog | 2, 8 |
| B4 | GEZIEN/DERDEN/GOK staan bij de cijfers in sectie 1, 2 en 5. | Feit | hoog | 5 |
| B5 | A9 en A10 zijn beweringen die verder gaan dan getest of beschreven. | Feit | hoog | 5 ("beloof niet meer dan getest is") |
| B6 | Mailadres thijs@dortus.com staat al openbaar in de huidige BOOTH-tekst en blijft in blok 4; zakelijk adres, geen nieuw persoonsgegeven. | Feit | hoog | 2 |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Gids leest als natuurlijk Japans, niet als machinevertaling: 「キャラクターのことは誰よりも知っている。3Dプリンターもある。足りないのは3Dモデルだけ。」 is sterk. Termen kloppen (アーマチュア, 3Dカーソル, ストッパー付きのヒンジ, ガタつかずに回る, クリアランス). | | |
| C2 | Bijschrift 「9か所中9か所の関節」 is stroef. | 「関節は9か所すべて入りました」 | klein |
| C3 | Stap 4 「（Proは4.5以降がおすすめ）」 en stap 3: Windows verbergt extensies standaard; een beginner ziet geen ".vrm" om te hernoemen. | Halve zin: 「拡張子が見えない場合は、エクスプローラーの「表示」で「ファイル名拡張子」をオンに」 | klein |
| C4 | Start-blok 「VRoidのキャラクター全体をスケルトンからワンクリックで**仕上げます**」 en FAQ 「全身の関節を入れ」 klinken als "alles klaar"; Figure from rig zet de hoofdgewrichten (docs: "each main bone"). | 「主な関節をワンクリックで入れます」 | klein |
| C5 | De Japanse lede rendert met een spatie na 。 tussen zinnen (regeleinde in de bron): 「作れます。 Click Joints」. Ziet er in Japans net iets slordig uit. | regels in de bron aan elkaar zetten | klein |
| C6 | /ja/avatar/ linkt nog niet naar de nieuwe gids; de Engelse gids wel. Zonder interne link vindt Google hem trager. | link vanaf /ja/avatar/ | klein |
| C7 | Engelse gids heeft de link "All results" in het bijschrift; Japans niet. Bron VRM-export linkt naar het Engelse helpartikel; voor een Japanse lezer beter `vroid.pixiv.help/hc/ja/articles/15760756822297`. | | klein |
| C8 | BOOTH 3b: 「止まる角度つきのヒンジ」 is stroef Japans. 「VRoid・VRChatアバターやMixamoなど」: Mixamo is een dienst, geen personage. | 「ストッパー付きのヒンジ（90°・115°・135°）」; 「Mixamoのキャラクターなど」 | klein |
| C9 | BOOTH Koreaanse zin 「VRoid·VRChat 아바타를 3D 프린팅용 관절 피규어로 만드는 블렌더 애드온입니다. 블렌더 경험이 없어도 됩니다.」 is correct en natuurlijk Koreaans. Gangbaarder woord voor beweegbare figuur is 「가동 피규어」; 「관절 피규어」 is ook begrijpelijk en past bij /ko/avatar/. | eventueel 「관절 가동 피규어」 | klein |
| C10 | BOOTH 3b ① noemt geen rig, terwijl de 3 stappen Figure from rig gebruiken. Een koper met een statisch model denkt dat het werkt. | 「① 腕2本・脚2本のキャラクター（リグ付きが最適：VRoidの .vrm、FBXなど）」 | klein |

## Deel C: is het goed genoeg?
Geen hoofdbeeld gewisseld (sectie 3d zegt dat ook), dus geen blinde test nodig. Vergeleken met Kisetter (7721082, 19.975 ♡): zelfde opbouw (korte belofte, ✅ 必要なものは3つだけ ①②③, kopjes JA｜EN｜KO).

| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Gids: ziet het er top uit? | 8 | Schermafdruk desktop: drie renders, nette stappen, echte Blender-schermafdruk; mobiel leesbaar (afsnijding komt van headless Chrome). Op niveau van de Engelse gids. |
| Gids: zou ik hem lezen/volgen? | 8 | Ja, na de 拡大-fix. |
| Gids: Thijs trots? | 8 | Ja. |
| BOOTH: op niveau van de beste? | 8 | Opbouw nu als Kisetter (https://booth.pm/ja/items/7721082); 600 tekens bovenaan in plaats van 4.008. |
| BOOTH: zou ik kopen? | 8 | Belofte, eerlijkheid en prijs in één scherm. |
| BOOTH: Thijs trots? | 8 | Ja, na de Moet-punten. |

## Moet (blokkeert akkoord)
1. **Gids, stap 4 en JSON-LD** (A2): 「キャラクターが約0.3 mになるまで拡大します。」 wordt 「キャラクターが約0.3 mになるまで縮小します（VRoidのキャラクターは読み込むと約1.5 mあります）。」. In de JSON-LD-stap 「細い腕にも関節が入るように、キャラクターを約30cmに拡大します。」 wordt 「細い腕にも関節が入るように、キャラクターの高さを約30cmにします。」
2. **Gids, stap 2 en JSON-LD** (A3): 「右上の書き出しアイコンをクリックし」 wordt 「右上のエクスポートアイコンをクリックし」 (letterlijk zo in de Japanse VRoid-help).
3. **BOOTH 3b ③** (A9): 「③ 3Dプリンター（自分のもの、またはプリントサービス）」 wordt 「③ 3Dプリンター」.
4. **BOOTH 3b** (A10): 「▶ 3クリック：読み込む → Figure from rig → STL / 3MF で書き出す」 wordt 「▶ 流れ：読み込む → Figure from rig → STL / 3MF で書き出す（詳しい手順は下の「使い方」）」.
5. **BOOTH 3b** (A11): de BOOTH-tekst pas plaatsen als https://dortus.com/ja/click-joints/vroid/ live 200 geeft (curl), anders verwijst de eerste link naar een 404.

## Kan (mag later)
- C2 tot C10 hierboven; A4 (VRM0.0/1.0-keuze en タイトル・作者 in stap 2, ook in het Engels); A13 (「画像はBlenderのレンダーと画面のスクリーンショットで」 als de schermafdruk erbij komt).

## Nakeuring Moet 1 tot 5, 14 dec 2026, zelfde keurder
Gecontroleerd in de bestanden en lokaal (127.0.0.1:8765 geeft 200; live nog 404). JSON-LD is na de wijziging nog geldig (HowTo en FAQPage). Er staan geen gedachtestreepjes in.
| Moet | Uitslag |
|---|---|
| 1 拡大 | Opgelost. 拡大 komt 0 keer voor; stap 4 zegt 「約0.3 mになるまで縮小します（VRoidのキャラクターは読み込むと約1.5 mあります）」 en de JSON-LD 「高さを約30cmにします」. |
| 2 エクスポートアイコン | Opgelost. 書き出しアイコン komt 0 keer voor; エクスポートアイコン staat in stap 2, in de JSON-LD en in de bronnen. |
| 3 プリントサービス | Opgelost. Er staat 「③ 3Dプリンター」. |
| 4 3クリック | Opgelost. Er staat 「▶ 流れ：読み込む → Figure from rig → STL / 3MF で書き出す（詳しい手順は下の「使い方」）」. |
| 5 link naar een 404 | **Open.** In `2026-12-15-japan.md` staat nog nergens dat de BOOTH-tekst pas geplaatst mag worden als de gids 200 geeft. De hoofdchat plaatst en leest dat bestand, dus de voorwaarde moet erin staan. Voorstel, één regel onder "Bewerkpagina" in sectie 3: "Pas plaatsen als `curl -s -o /dev/null -w '%{http_code}' https://dortus.com/ja/click-joints/vroid/` 200 geeft." |
Verwerkte Kan-punten, gezien: 主な関節 (FAQ in HTML en JSON-LD, 全身の関節 komt 0 keer voor), ストッパー付きのヒンジ（90°・115°・135°）, ① リグ付きキャラクター. 「仕上げます」 in het start-blok staat er nog (Kan C4, mag later).

Akkoord, onderdeel 1, de Japanse gids: **ja**.
Akkoord, onderdeel 2, de BOOTH-tekst: **ja voor de tekst**. Plaatsen pas als de regel uit Moet 5 erin staat en curl op de gids 200 geeft.
