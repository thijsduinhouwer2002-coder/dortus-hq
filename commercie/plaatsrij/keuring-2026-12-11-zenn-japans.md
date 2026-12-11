# Keuring Zenn-artikel (Japans), vr 11 dec 2026, Daan

Gekeurd door een aparte keurder-agent in de rol van Daan (de geplande Daan-taak staat uit). Ik bouw en verbeter niets in de kaart; hieronder alleen een oordeel, met voorgestelde Japanse zinnen.

Wat ik keurde: `commercie/plaatsrij/2026-12-11-zenn.md`, het artikel tussen de `~~~~markdown`-regels (r. 47 tot 179), plus de drie beelden in `commercie/plaatsrij/beelden/zenn/`.
Akkoord: **nee** (de inhoud is eerlijk en technisch sterk; het Japans en de code-leesbaarheid zijn nog niet op Zenn-niveau, zie Moet)

Gecontroleerd met curl (vr 11 dec): `https://zenn.dev/guideline` (AI niet verboden mits gecontroleerd; reclame "記事末尾の固定メッセージ程度"; geen 誇張したタイトル), `https://dortus.com/ja/avatar/?utm_source=web-zenn` geeft 200 en is Japans (`<title>VRoid・VRMアバターを3Dプリントできる可動フィギュアに｜Click Joints Pro…`). Zenn-topics via de api: `3dプリンタ` = 83 artikelen (zelfde topic als 3dプリンター), `blender` 534, `bpy` 3, `vroid` 39. In de code nagekeken: `BEREIK = 1.6` keer (kogelstraal + speling), `BEREIK_GROOT = 6.0` keer kogelstraal (`beweeg.py` r. 30 tot 31), `blender_version_min = "4.2.0"`, Auto geeft een diameter (`maat.py` r. 83 tot 88). Rekensom 128 = 8 × (1 + 9 + 5) + 8 klopt.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Titel past bij de inhoud (bpy, BVH-botsing, bisectie), geen clickbait, geen AI in de titel. | Feit | hoog | |
| A2 | Alle getallen in tabel en tekst komen overeen met het meetlog in de kaart (20,4 graden, 128 toetsen, 0,066 tot 0,085 s afgerond 0,07 tot 0,09, vlakken 64/64 en 528/628, 0 keer opnieuw). | Feit | hoog | |
| A3 | Beweringen over de werkwijze kloppen met `beweeg.py` (1,6 keer, 6 keer, 2,5 graden, 60 graden, 0,1 graden, afkappen). | Feit | hoog | |
| A4 | De tabelregel 切り出した面の数「小 64 / 64、大 528 / 628」 zegt niet wat de twee getallen zijn. Een lezer raadt niet dat het パーツ A / B is. | Feit | hoog | Toevoegen「（パーツ A / パーツ B）」 |
| A5 | Beeld 3 (`zenn-voorbij.png`) laat het doordringen nauwelijks zien: naast beeld 2 lijkt het vooral een grotere hoek. Het onderschrift belooft「パーツがめり込む」. Zie Moet 5. | Feit (met Read bekeken) | hoog | Een render met de rode vlakken van de pose aan, of een uitsnede ingezoomd op de rand |
| A6 | Beeld 1 (`zenn-delen.png`) klopt met het onderschrift, maar de kom (受け) zelf zit in de linker bol en is niet te zien; je ziet kogel, nek en de holte rond de nek. Mag, maar het onderschrift kan dat zeggen. | Feit | midden | |
| A7 | Beeld 2 (`zenn-binnen.png`) klopt: 15 graden, niets door elkaar. | Feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Slotregel staat alleen na `---` aan het eind, twee zinnen, één link met eigen `utm_source=web-zenn`. Bescheiden genoeg voor Zenn ("固定メッセージ程度"). | Feit | hoog | Zenn 広告目的の投稿, CLAUDE.md meten |
| B2 | AI-vermelding staat erin en is eerlijk (「生成AIの手を借りて書き、…照らし合わせて確認しました」). Past bij de Zenn-regel (AI mag, mits gecontroleerd). | Feit | hoog | Zenn 生成AI, harde regel 5 |
| B3 | Geen bewering dat het klikt of dat wij printten; r. 172 zegt letterlijk dat het geen print is. Geen "not print tested". | Feit | hoog | harde regel 5 |
| B4 | Niets uit v1.3 (pin, dubbele knie, graden invullen, snedevoorbeeld, elastiek, wisselgezichten). Pose, 8 richtingen, blok-toets bestaan in 0.1.9. | Feit | hoog | plan Click Joints |
| B5 | Geen VRChat-claim. "VRoid・VRMのリグから可動フィギュア" klopt met de landingspagina. | Feit | hoog | harde regel 5 |
| B6 | Geen persoonsgegevens. "私たち" onder de naam van Thijs is prima (Dortus). | Feit | hoog | harde regel 2 |
| B7 | Renders staan als "Blender のレンダー" in elk onderschrift; geen foto's gesuggereerd. | Feit | hoog | harde regel 5 |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | De code gebruikt Nederlandse namen (`GROF`, `FIJN`, `MAX_HOEK`, `grens`, `raakt`, `hoek`, `vrij`, `raak`, `draai`, `punten`, `vlakken`, `rand`, `zoek`). Een Japanse lezer kan ze niet lezen en stopt daar. | Engelse namen in de vereenvoudigde code (`COARSE, FINE, MAX_ANGLE`, `limit`, `hits`, `angle`, `free`, `hit`, `rotate`, `verts`, `faces`, `rim_idx`, `max_dist`), of minstens een Japanse comment per naam. Zie Moet 1. | klein |
| C2 | In het tweede en derde codeblok zijn `punten_a`, `vlakken_a`, `c`, `as_`, `rand`, `zoek` niet uitgelegd. | Eén regel comment boven elk blok:「# verts_a: (N,3) の numpy 配列、faces_a: 面のインデックスのリスト、c: ボールの中心」 | klein |
| C3 | Een hobbyist mist hoe hij dit zelf draait (waar plak je het, Scripting-tab, `bpy.context.object`). | Kort blokje「Blender の Scripting タブで試す」met hoe je mesh-data naar numpy haalt (`obj.data.vertices.foreach_get`). | midden |
| C4 | Er is geen echt figuur-voorbeeld (VRoid-arm, mouw, haar). De doelgroep wil zien dat 8 richtingen verschil maken. | Later: tweede meting op een asymmetrische vorm (blok-toets of mouw) met de 8 waarden in een tabel. Nu niet verplicht. | midden |
| C5 | Topic `bpy` heeft 3 artikelen; `vroid` (39) bereikt de doelgroep beter, maar het artikel noemt VRoid alleen in de slotregel. | Topics `blender`, `python`, `3dプリンタ`, `3dcg` of `vroid` (dan VRoid één keer in de inleiding noemen als toepassing). | klein |
| C6 | Titel spreekt programmeurs aan, minder de 3D-print-hobbyist. | Optie:「3Dプリント用フィギュアの関節はどこまで曲がる？ Blender(bpy)で可動域を測る」 Niet verplicht; de huidige titel is goed. | klein |

## Taal: zin voor zin (regelnummers van het kaartbestand)
Algemeen: です・ます is consequent in de lopende tekst; lijstjes in vlakke vorm mag. Woordkeus 受け, 切り出し, 二分探索 is gangbaar. ネック is ingeleid met 首（ネック）, dus geen verwarring met "bottleneck". Het grootste probleem is **限界**: het staat zowel voor de grenshoek (tabel, onderschriften) als voor "zwakte van de methode" (r. 103). En de **spatiëring** tussen Japans en Latijn/cijfers is niet consequent.

| Regel | Wat er mis is | Betere versie |
|---|---|---|
| 49 titel | Goed. Kleine stijl: spaties zoals in de rest. | 「Blender (bpy) でボールジョイントの可動域を測る：BVH の衝突判定と二分探索」 (of alles zonder spaties, zie spatiëring) |
| 58 | 「形から測る」 is vaag. | 「ボールジョイントが何度まで曲がるかをメッシュの形状から測る方法を紹介します。」 |
| 62 | Twee voorwaarden in één bullet. | 「- Blender 4.2 以降」「- Python と bpy の基本がわかる方」 als twee regels |
| 64 | Stroef: 「ボールジョイントで、腕を 2 つのパーツに分けたあと（…）を測ります」 | 「- 腕をボールジョイントで 2 つのパーツに分割した状態を対象にします（ボールとネックが付いたパーツ A、受けが付いたパーツ B）」 |
| 66-67 | Spatie ontbreekt (「2つ」) en de kom is niet zichtbaar. | 「*2 つのパーツを少し離して表示したところ。右がボールとネック、受けは左のパーツの内側にあります（Blender のレンダー）*」 (controleer links/rechts tegen het model) |
| 71 | Goed; "8 方向" kan concreter. | 「方向は、関節の軸に垂直な 8 方向（45 度おき）です。」 |
| 75 | 「測った値より大きくは言わない」 is spreektaal. | 「結果は 0.1 度単位で切り捨てます（実際より大きい値を返さないため）」 |
| 103 | 「限界として覚えておくと安心です」: 限界 botst met de grenshoek, en een zwakte kennen maakt niet 安心. | 「注意点がひとつあります。2.5 度より狭い範囲でだけぶつかってすぐ離れるような形状だと、粗い探索ではすり抜けてしまうことがあります。ネックと縁の当たり方ではまず起きませんが、この方法の弱点として覚えておいてください。」 |
| 107 | Goed. | |
| 125 | Logica staat in de verkeerde volgorde (eerst "geen kruising", dan waarom overlap faalt). | 「`overlap` は面と面が交差したときにしか反応しません。縁の頂点が相手のメッシュの中にすっぽり入ってしまうと、面同士は交差しないので検出できませんが、実際にはめり込んでいます。そこで縁の頂点だけ `find_nearest` でいちばん近い面を探し、その面の法線の向きと比べて、頂点が相手の内側にないかも確かめています。」 |
| 134 | Kop kan duidelijker. | 「## 高速化：判定に使う面を切り出す」 |
| 136 | 「ぶつかっても動きを止めないので」 is onduidelijk. Ook full-width 「＋」. | 「ボールと受けの面は常に接しているうえ、回転の妨げにはならないので除外します。」 en 「ボール半径 + すき間」 |
| 138 | 「そこで」 drie keer kort na elkaar (r. 125, 136 niet, 138 twee keer); tweede 「そこで」 is dubbelzinnig (daar/dus). | 「…見つけた角度で一度だけ、ボール半径の 6 倍まで大きく切り出したメッシュで確かめます。ここでぶつかった場合は、大きい切り出しのまま探し直します。」 |
| 146 | 限界 zonder 角度. | 「8 方向の限界角度」 |
| 149 | Onduidelijk wat de twee getallen zijn. | 「切り出した面の数（パーツ A / B）」「小：64 / 64、大：528 / 628」 |
| 154-155 | Spatie ontbreekt in alt (「15度」); 限界. | alt 「15 度曲げたところ。まだぶつかっていない」, onderschrift 「*15 度：限界角度の内側（Blender のレンダー）*」 |
| 157-158 | Zie Moet 5; spatie in alt. | Bij gelijk beeld: 「*30.4 度：限界角度を 10 度超えた姿勢。縁の部分でパーツが重なっている（判定では 29 面が交差、Blender のレンダー）*」 |
| 162 | 「左右対称」 is niet het juiste begrip: het gaat om symmetrie rond de as. | 「方向ごとに測る意味が出てくるのは、袖や装飾などで形が軸まわりに対称でないときです。」 |
| 163 | 「段階」 voor de hoekstand is onduidelijk; tweede zin is een fragment zonder です. | 「このアドオンでは、ネックが縁に当たる角度が、選んだ可動角の設定（ここでは 20 度）より 0.5 度大きくなるように、ネックの太さを決めています。つまり計算上の限界は 20.5 度です。二分探索の結果は 20.4〜20.5 度の間に入り、切り捨てて 20.4 度になりました。設計どおりの値が形状から測れた、という確認にもなっています。」 |
| 169 | Full-width 「＋」. | 「粗い探索（2.5 度）+ 二分探索（0.1 度）で、128 回・0.1 秒未満で 8 方向を測れる」 |
| 172 | Goed en eerlijk; "印刷" vs "3Dプリント" door elkaar. | 「本記事の数値は Blender 上の計算とレンダーで確かめたもので、実際にプリントして確かめたものではありません。」 |
| 176 | Bescheiden, goed. Spaties (「Blender用」「VRoid・VRMの」) wijken af; kale url na een dubbele punt wordt geen linkkaart. | 「この測り方は、Blender 用の無料アドオン Click Joints に入っています。VRoid・VRM のリグから可動フィギュアを作る有料版 Pro もあります。」 en daaronder de url op een eigen regel (Zenn maakt er dan een kaart van), of 「[日本語ガイド](https://dortus.com/ja/avatar/?utm_source=web-zenn)」 |
| 178 | Goed; alleen spatie als de rest spaties krijgt. | 「※この記事は生成 AI の手を借りて書き、内容はアドオンのコードと Blender での実行結果と照らし合わせて確認しました。」 |

Spatiëring: nu staat er meestal een spatie ("Blender の", "8 方向", "2.5 度"), maar niet in r. 66, 67, 154, 157, 176, 178, de titel ("BVHの") en bij full-width 「＋」. Kies één stijl en houd die overal aan (beide zijn gangbaar op Zenn; met spaties is het minste werk, want dat is de meerderheid nu). Woord "印刷"/"3Dプリント": kies 「プリント」 (of 「出力」) consequent.

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste op Zenn? | 7 | Opbouw, eigen meting, rekensom en eerlijkheid zijn beter dan veel Blender-artikelen op Zenn (topic `blender`, 534 artikelen). Maar Nederlandse code-namen, wisselende spaties, het dubbele 限界 en een paar stroeve zinnen verraden meteen een niet-Japanse schrijver; een Japanse lezer struikelt daar. Beeld 3 toont niet wat het onderschrift zegt. |
| Zou ik het zelf lezen of liken op basis van dit? | 7 | Als hobbyist met wat Python: ja, het idee is nuttig, maar de code kan ik niet volgen zonder uitleg van de namen en zonder te weten hoe ik het in Blender draai. |
| Zou Thijs er trots op zijn? | 7 | De inhoud wel; onder zijn naam wil je geen code met onleesbare namen en een slordige spatiëring. Na de Moet-punten verwacht ik 8 tot 9. |

Elk cijfer onder 8, dus **Akkoord: nee**.

## Moet (blokkeert akkoord)
1. **Code leesbaar voor een Japanse lezer**: Engelse namen in alle drie codeblokken (of per naam een Japanse comment), plus één comment-regel die `verts_a/faces_a/c/axis/rim_idx/max_dist` uitlegt (C1, C2).
2. **限界 ontwarren**: r. 103 wordt 「この方法の弱点」 (zin hierboven); de grenshoek heet overal 「限界角度」 (r. 146, 155, 158).
3. **Spatiëring en tekens consequent**: één stijl voor Japans naast Latijn/cijfers in titel, tekst, alt-teksten en onderschriften; 「＋」 wordt 「+」; 「印刷」/「プリント」 één woord.
4. **Stroeve zinnen herschrijven**: r. 64, 75, 125, 136, 138, 162, 163 (versies hierboven), en r. 149 met 「（パーツ A / B）」.
5. **Beeld 3 en onderschrift gelijk trekken**: of een render waarin het doordringen te zien is (rode vlakken aan of ingezoomd op de rand), of het onderschrift aanpassen naar wat te zien is (versie bij r. 157-158).

## Kan (mag later)
- r. 62 in twee bullets; r. 58 「メッシュの形状から」; r. 71 「（45 度おき）」; kop r. 134.
- Onderschrift beeld 1 zeggen waar de kom zit (A6).
- Url in de slotregel op een eigen regel of als `[日本語ガイド](…)`.
- Topic `bpy` (3 artikelen) vervangen door `3dcg` of `vroid`; titelvariant voor hobbyisten (C5, C6).
- Kort stukje "zo draai je het in de Scripting-tab" en later een asymmetrisch voorbeeld (C3, C4).

Nakeuring: alleen de vijf Moet-punten, één keer.

## Nakeuring
Vr 11 dec 2026, dezelfde aparte keurder-agent in de rol van Daan, op verzoek van webzicht. Alleen de vijf Moet-punten. Ik heb het artikel opnieuw gelezen (r. 52 tot 198 van de kaart), de nieuwe `zenn-delen.png` en `zenn-voorbij-xray.png` met Read bekeken en spaties en tekens met grep nagelopen.

| Punt | Opgelost | Toelichting |
|---|---|---|
| M1 code leesbaar | ja | Engelse namen in alle drie blokken (`COARSE`, `bend_limit`, `hits`, `rotate`, `rim_inside`...), Japanse comments per constante, en een kop-comment die `verts_a/faces_a/center/axis/direction` en `rim_idx/max_dist` uitlegt. Blok 2 is als 抜粋 gemarkeerd, blok 3 is een complete functie. De comments lezen natuurlijk (「法線と逆向き = 面の内側」, 「ここまでぶつからなければ 60 度とする」). |
| M2 限界 | ja | r. 111 is nu 「この方法の弱点として覚えておいてください」; tabel en onderschriften zeggen 「限界角度」. Eén keer staat nog 「計算上の限界は 20.5 度」 (r. 180, mijn eigen voorstel); in die context is het duidelijk. Nit, geen blokkade. |
| M3 spaties en tekens | ja | grep vindt geen Japans direct naast Latijn of cijfers meer, geen 「＋」 en geen 「印刷」. Titel, alt-teksten en onderschriften volgen dezelfde stijl. |
| M4 stroeve zinnen | ja | r. 64, 75, 125, 136, 138, 149, 162, 163 zijn herschreven en lezen natuurlijk. De nieuwe zin over het snoeien (「その角度までなら絶対にぶつからないと計算で示せる面も省いています」) is goed Japans. De blokzin 「ブロックのある側の方向（幅によっては両どなりの方向も）」 is helder. |
| M5 beeld 3 | ja | `zenn-voorbij-xray.png`: B is half doorzichtig, de kogel is zichtbaar en de nek van A is als oranjerode balk te zien door de rand van B heen. Het onderschrift beschrijft precies dat. Nieuwe `zenn-delen.png` toont nu echt de opening van de kom links (B) en kogel met nek rechts (A), gelijk aan het onderschrift. |

Overig gezien, geen blokkade:
- De slotzin is nu 「本記事の数値は、Blender 上でメッシュ の形状から測ったものです。…お使いのプリンターで確かめてください。」 Eerlijk: er staat niet dat wij printten en ook geen "not print tested". Akkoord.
- Kan: het rood in het xray-beeld is eerder oranje en vrij flets; feller rood en iets minder ingezoomd maakt het in één oogopslag leesbaar. 「計算上の限界角度は 20.5 度です」 in r. 180 voor volledige eenheid.
- Kan (blijft staan): stukje over de Scripting-tab en een asymmetrisch voorbeeld als vervolgartikel.

Deel C opnieuw:
| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste op Zenn? | 8 | Natuurlijk, consequent Japans, leesbare code met uitleg, eigen meting en nagerekende getallen. Beelden passen bij de onderschriften; het xray-beeld is functioneel maar niet mooi. |
| Zou ik het zelf lezen of liken? | 8 | Als hobbyist met wat Python kan ik de code nu volgen en het idee overnemen. |
| Zou Thijs er trots op zijn? | 8 | Eerlijk, technisch, bescheiden slotregel; niets dat een Japanse lezer laat struikelen. |

Akkoord: ja
