# Keuring Zenn-artikel buigbereik kogelgewricht (feiten en regels), 11 dec 2026 11:30 NL, keurder feiten
Wat ik keurde: `commercie/plaatsrij/2026-12-11-zenn.md` (werkboom, niet gecommit), met `click_joints/beweeg.py`, `maat.py`, `uit_elkaar.py`, `architectuur.md` r. 18 en 47, `e2e/toetsen_beweeg.py`, `beelden/zenn/meet_zenn.py` en de drie beelden.
Akkoord: nee

Hoe getoetst: eigen gratis zip (21 bestanden, geen `betaald/`, geen `__pycache__`) in mijn scratchmap, `meet_zenn.py` twee keer gedraaid in Blender 5.3.0 (`-b --factory-startup`, eigen BLENDER_USER_RESOURCES). Daarnaast een eigen blokproef op dezelfde pop (blok 6 mm breed aan deel A in richting 0) en de codeblokken uit het artikel in Blender gedraaid. Zenn-regels met curl gelezen. Webpagina's lees je met `curl` in Bash, nooit met WebFetch.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Mijn twee runs: plaats FINISHED in 0,54 en 0,43 s, kogel 3,5 mm (Auto), `cj_passing` groen, stand 20, `cj_grens_graden` 20,5, `cj_buig_graden` 20,4 in alle 8 richtingen, `cj_buig_toetsen` 128, `cj_buig_vlakken` [64, 64, 528, 628], `cj_buig_opnieuw` 0, pose 15: 0 rode vlakken, pose 30,4: 29 rode vlakken. Alles gelijk aan de kaart. | Feit (GEZIEN, log) | hoog | |
| A2 | `cj_buig_duur_s` bij mij 0,089 en 0,076. Het artikel ("約 0.07〜0.09 秒", "0.1 秒以下") klopt; de kaart zegt "0,066 tot 0,085", mijn 0,089 valt daarbuiten. | Feit | hoog | kaart bijwerken naar 0,066 tot 0,089 |
| A3 | Uitleg van 128 klopt: grens 20,5, grof 2,5 t/m 22,5 = 9 toetsen (+1 op 0 graden), bisectie 21,25 raak, 20,625 raak, 20,3125 vrij, 20,469 vrij, 20,547 raak = 5 toetsen (interval 2,5 naar 0,078), vrij 20,469 afgekapt 20,4. 8 × 15 = 120, plus 8 controles met de grote meter (snoeihoek 22,9 > 20,4, dus geen volle meter) = 128. Mijn naspeling van het eerste codeblok met een nep-raakt op 20,5 geeft ook 15 toetsen en 20,4. | Feit | hoog | |
| A4 | Tabel "Elke bewering naast de code": alle regelnummers kloppen (r. 27 tot 30, 37, 41, 52 tot 79, 140, 166, 167, 194 tot 196, 211, 212, 217 tot 223, 228 tot 239, 264, 268 tot 275, docstring 6 tot 7; `architectuur.md` r. 18 `maat.py` MARGE_STAND 0,5, r. 47 pose/STL/3MF en blok; `toetsen_beweeg.py` r. 59 `def blok`). Inhoud ook: 8 richtingen loodrecht op de as (`uit_elkaar.richtingen`), draaien om het kogelmidden, 2,5 tot 60, bisectie 0,1 met floor, overlap plus find_nearest/normaal op de klikrand, 1,6 × (r+s), kogel en kom weg (alles binnen r+s+0,05r), 6r-controle en opnieuw zoeken. | Feit | hoog | |
| A5 | **Fout:** "腕の横にブロックを付けたテストでは、その方向だけ限界が小さくなります". Mijn blokproef op dezelfde pop: voor [20,4 × 8], na [5,7, 8,1, 20,4, 20,4, 20,4, 20,4, 20,4, 8,1], opnieuw 3. Dus ook de twee buurrichtingen (45 graden) zakken, niet "alleen die richting". De toets `blok` toetst alleen richting 0, niet dat de rest gelijk blijft. | Feit (eigen run) | hoog | zin aanpassen, bv. "ブロックのある側の方向だけ限界が小さくなります（ブロックの幅によっては隣の方向も）" |
| A6 | "二分探索の結果は 20.4〜20.5 度の間" is los: de bisectie eindigt met vrij 20,469 en raak 20,547 (de echte grens ligt dus tussen 20,47 en 20,55, rekensom 20,5). Niet fout genoeg om te blokkeren. | Feit | midden | "20.47 度まではぶつからず、0.1 度単位で切り捨てて 20.4 度" |
| A7 | "腕が円柱なので、8 方向すべてが同じ": de echte reden is dat nek en klikrand rondom gelijk zijn en verder niets in de weg zit (de kleine uitsnede ziet alleen nek en klikrand). Het arm-argument is half. | Vermoeden | midden | "関節の形が軸のまわりで同じで、腕も円柱なので" |
| A8 | "大きい切り出し（ボール半径の 6 倍）" met in de tabel "大 528 / 628": die 528/628 zijn na het snoeien (`snoei_maskers`, ronde n), niet alle vlakken binnen 6r. Het artikel noemt snoeien niet. | Feit | hoog | één zin "さらに、その角度では絶対にぶつからない面を省いています" of de tabelregel uitleggen |
| A9 | "肩の近く", "太さ 8 mm の腕" (arm_r 4,0), "ボール径 3.5 mm" (kogel_r 1,75), "すき間 0.2 mm": kloppen met `meet_zenn.py` en `figuren.pop` (lijf straal 7, cursor x 11). "Blender 4.2 以降" klopt met `blender_version_min = "4.2.0"`. STL en 3MF zitten in de gratis zip (`exporteer.py`, `drie_mf.py`). | Feit | hoog | |
| A10 | Codeblok 1 (grens): werkt los zoals getoond (Blender 5.3 Python), maar geeft 20.400000000000002 (zwevende komma; de add-on rondt in `meet` af met `round(g, 2)`). | Feit (gedraaid) | hoog | `round(..., 1)` toevoegen of noemen |
| A11 | Codeblok 2 (draai + BVH): imports en namen kloppen (`Matrix.Rotation(rad, 3, Vector)`, `np.array(Matrix)`, `BVHTree.FromPolygons`, `overlap`); met twee kubussen gedraaid: 0 graden False, 30 graden True. `punten_a`, `vlakken_a`, `c`, `as_` (moet een mathutils Vector zijn voor `.cross`), `richting`, `hoek` zijn niet gedefinieerd: een fragment. | Feit (gedraaid) | hoog | |
| A12 | Codeblok 3 (find_nearest) heeft `return True` buiten een functie en gebruikt `pb`, `rand`, `zoek`, `bvh_a` zonder uitleg: los geplakt geeft het een SyntaxError. | Feit | hoog | in een `def binnen(bvh_a, pb, rand, zoek):` zetten |
| A13 | Beeld `zenn-delen.png`: twee delen uit elkaar, links (buitenarm, deel B) met de bolle bolnaad, rechts (lijfkant, deel A) de kogel op de nek en de holle bolnaadzitting. Onderschrift "片方にボールとネック、もう片方に受け" klopt, maar de kom zelf zit binnen de bol van deel B en is niet te zien; de enige holte in beeld zit aan de kogelkant. De kaart zegt "met de kogel, de nek en de kom": de kom is niet zichtbaar. | Feit (Read) | hoog | camera iets draaien zodat de klikopening van B in beeld komt, of onderschrift "受けはもう片方の内側" |
| A14 | Beeld `zenn-binnen.png`: 15 graden gebogen, delen sluiten aan, geen doordringing te zien. Onderschrift klopt (0 rode vlakken, GEZIEN). | Feit | hoog | |
| A15 | Beeld `zenn-voorbij.png`: 30,4 graden; de bovenrand van deel B schuift net in deel A, onderaan raakt de bol. Klopt met 29 rode vlakken in het log, maar je ziet het nauwelijks: geen rood in beeld (de rode vlakken zitten verborgen achter B), en wie het niet weet ziet twee armdelen die elkaar raken. Onderschrift "パーツがめり込む" is waar maar het beeld bewijst het niet. | Feit (Read) | hoog | doorsnede, X-ray of B half doorzichtig, zodat het rood te zien is |
| A16 | Mijn renders hebben dezelfde bestandsgrootte als die in de repo (945223, 830996, 834199 bytes); de bytes verschillen (vermoedelijk tijdstempel in de PNG). | Feit | midden | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | **Fout:** slotzin "ここに書いた値は、計算とレンダーで確かめた結果で、実際に印刷して確かめたものではありません。" is letterlijk "not print tested" in het Japans. Dat is verboden (`organisatie/besluiten.md` r. 20, `lat/wat-thijs-wil.md` r. 13, CLAUDE.md regel 5). Wel toegestaan: de fit-teststrip-zin, maar de teststrip zit alleen in de betaalde versie (`betaald/testkaart.py`), dus in een artikel over de gratis add-on liever: "値は Blender 上の形から測ったものです。プリンターごとに差があるので、すき間は実際のプリンターで確かめてください。" | Feit | hoog | regel 5, besluit 24 nov 15:32 |
| B2 | Geen bewering dat wij printten of dat het klikt; "Click Joints" alleen als naam. Beelden heten overal "Blender のレンダー". | Feit | hoog | regel 5 |
| B3 | VRChat niet genoemd. Geen v1.3-functies (pin-standaard, dubbele knie/elleboog, graden zelf invullen, voorbeeld snede, elastiekkanalen, wisselgezichten). "20/25/30-standen" zijn bestaande functies. | Feit | hoog | masterplan, regel 5 |
| B4 | Geen AI in de titel. AI-vermelding onderaan, eerlijk en nagekeken: past bij Zenn ("生成AIの活用は禁止していません…内容の正確性を確認せずに投稿すること…は控えて", GEZIEN curl 11 dec) en bij onze regel. | Feit | hoog | regel 5, Zenn |
| B5 | Reclame alleen in de slotregel na `---` (Zenn: "宣伝は記事末尾の固定メッセージ程度が望ましい"); in de intro alleen "私たちが作っている Blender アドオン" zonder naam of link. 実体験: echte meting, eigen getallen en beelden. Titel overdrijft niet. | Feit | hoog | Zenn-richtlijn |
| B6 | Link `https://dortus.com/ja/avatar/?utm_source=web-zenn`: 200, eigen utm_source, titel "VRoid・VRMアバターを3Dプリントできる可動フィギュアに｜Click Joints Pro（Blenderアドオン）", geen noindex. Maar het label "（日本語ガイド）" klopt niet: het is een productpagina, het woord ガイド komt er niet op voor. | Feit (curl) | hoog | regel 5 (beloof niet meer) |
| B7 | Geen persoonsgegevens. `python3 organisatie/controle/check.py`: "Controle openbare repo: OK". | Feit | hoog | regel 2 |
| B8 | Cijfers op de kaart met GEZIEN. De tijdsrange op de kaart (0,066 tot 0,085, "drie runs") is achterhaald door mijn 0,089 (A2). | Feit | hoog | regel 5 |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Sterk voor Zenn: echte meting, nagerekende 128, eerlijke beperking (2,5-gradengat), korte code. Een bpy-lezer leert er echt iets van. | | |
| C2 | Het belangrijkste beeld (voorbij de grens) laat de botsing niet zien; de lezer moet het onderschrift geloven. | rood zichtbaar maken (doorsnede of X-ray), zoals de add-on het in de weergave toont | klein |
| C3 | Het onderdelenbeeld toont de kom niet; juist die "受け" is wat de lezer wil zien. | camera zo dat de klikopening van B zichtbaar is | klein |
| C4 | Codeblok 3 en de fragmenten in blok 2 zijn niet te plakken; Zenn-lezers proberen dat. | blok 3 in een functie, en bij blok 2 "抜粋" zetten | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 7 | Tekst en opbouw op het niveau van goede Zenn-bpy-artikelen (overzicht, 対象と前提, code, meting, まとめ), maar het kernbeeld (めり込み) bewijst niets en de kom ontbreekt in het onderdelenbeeld. Geen concurrent naast elkaar gelegd (geen vergelijkbaar Zenn-artikel over kogelgewricht-bereik gevonden in deze keuring). |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Als bpy-lezer: ja, de BVH-plus-normaaltruc en de uitsnede zijn bruikbaar. |
| Zou Thijs er trots op zijn? | 7 | Niet met de "niet geprint"-slotzin (zijn eigen verbod) en een beeld waarop je de botsing niet ziet. Na de moet-punten wel 8. |

## Moet (blokkeert akkoord)
1. **B1** Slotzin "実際に印刷して確かめたものではありません" weg (is "not print tested"); vervangen door een zin over de Blender-meting en zelf de speling op je printer nagaan (geen teststrip noemen, die zit alleen in Pro).
2. **A5** "その方向だけ限界が小さくなります" klopt niet (eigen run: richting 0 naar 5,7 en beide buren naar 8,1). Zin aanpassen naar "ブロックのある側".
3. **A15 / C2** `zenn-voorbij.png` toont de doordringing nauwelijks en geen rood: opnieuw renderen met het rood zichtbaar (doorsnede, X-ray of deel B half doorzichtig), zodat het beeld het onderschrift waarmaakt.

## Kan (mag later)
- A2/B8: tijdsrange op de kaart naar 0,066 tot 0,089.
- B6: "（日本語ガイド）" wordt "（日本語ページ）".
- A8: snoeien noemen bij de 528/628, of de tabelregel uitleggen.
- A6: "20.47 度まではぶつからず" in plaats van "20.4〜20.5 度の間".
- A7: reden voor 8 gelijke richtingen: rond gewricht plus ronde arm.
- A10 tot A12: `round()` in blok 1, blok 3 in een functie, blok 2 als 抜粋 markeren.
- A13/C3: onderdelenbeeld met de klikopening van B in beeld.

## Nakeuring
11 dec 2026 11:36 NL, zelfde keurder. Alleen M1 tot M3 plus de nieuwe zinnen en codeblokken in de herschreven kaart. Opnieuw gedraaid in Blender 5.3.0 met mijn gratis zip: pose 30,4 graden richting 2 geeft 29 rode vlakken, alle 29 op straal 0,95 mm van de as en 2,5 tot 3,4 mm onder het kogelmidden aan de kant van A (de nek). `check.py`: OK. Webpagina's lees je met `curl` in Bash, nooit met WebFetch.

| Punt | Opgelost | Toelichting |
|---|---|---|
| M1 "not print tested" | ja | Nieuwe slotzin: "本記事の数値は、Blender 上でメッシュの形状から測ったものです。実際のすき間の具合はプリンターや素材によって変わるので、お使いのプリンターで確かめてください。" Geen excuus, geen teststrip, geen bewering dat wij printten. |
| M2 "その方向だけ" | ja | Nu "ブロックのある側の方向（幅によっては両どなりの方向も）": klopt met mijn blokproef (5,7 en twee buren 8,1). |
| M3 beeld voorbij | deels | `zenn-voorbij-xray.png` (Read): de rode band op de nek is te zien, maar zwak (bruin-oranje onder het groen) en het beeld is zo dicht ingezoomd dat het abstract oogt. **Onderschrift klopt niet:** "パーツ B を半透明にすると" maar `meet_zenn.py` zet Workbench `show_xray` aan, en dat maakt alle delen half doorzichtig, ook A. |

Nieuwe zinnen en codeblokken:
| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| N1 | Codeblok 1 (`bend_limit`) gedraaid: 20.4 in 15 toetsen, nu zonder zwevende-kommarest. Klopt met `beweeg.grens`. | Feit | hoog |
| N2 | Codeblok 2 (`rotate`, BVH) gedraaid met twee kubussen: 0 graden False, 30 graden True. Namen en imports kloppen; als 抜粋 gemarkeerd met uitleg van de invoer. | Feit | hoog |
| N3 | Codeblok 3 (`rim_inside`) is nu een functie; gedraaid: punt binnen True, buiten False, te ver False. `find_nearest` geeft 4 waarden, uitpakken klopt. | Feit | hoog |
| N4 | **Fout:** "ボールと受けの面は常に接しているうえ、回転の妨げにはならないので除外します". Ze raken niet: er zit 0,2 mm speling tussen, en de reden in de code is dat draaien om het kogelmidden de afstand tot het midden niet verandert (alles binnen r + s + 0,05r valt weg, `straal_in`). | Feit | hoog |
| N5 | "約 20.47 度まではぶつからず" (vrij 20,469), "(省いたあとの数)", "0.1 秒未満" (0,076 en 0,089), "日本語ページ", "左のパーツ B の穴が受け" (nieuwe `zenn-delen.png` toont de opening in B, Read): kloppen. | Feit | hoog |
| N6 | Geen VRChat, geen v1.3-functies, geen AI in de titel, `utm_source=web-zenn`. | Feit | hoog |

Deel C na de nakeuring: tekst 8, onderdelenbeeld nu goed (8), voorbijbeeld 7 (rood zwak, beeld abstract).

### Moet (nog)
1. Onderschrift en alt-tekst van `zenn-voorbij-xray.png`: niet "パーツ B を半透明にすると" maar bv. "X 線表示（全体を半透明）にすると". Liefst ook het rood sterker (xray_alpha lager, of alleen B half doorzichtig via een materiaal met alpha) en iets verder uitzoomen, zodat de lezer ziet waar hij kijkt.
2. N4: "ボールと受けの面は常に接しているうえ" vervangen door de echte reden, bv. "ボールの中心で回すので、ボールと受けの面の距離は変わらず、ぶつかることがないので除外します".

Akkoord: nee (twee kleine tekstfouten en een zwak kernbeeld; na punt 1 en 2 hoeft alleen dat nog nagekeken)
