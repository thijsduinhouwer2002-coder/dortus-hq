# Keuring betaalde winkeltekst Click Bind, 16 dec 2026, keurder (rol Daan)
Wat ik keurde: `gumroad.md`, `superhive.md` en `booth.md` in deze map (stand 16 dec 07:29), plus de beelden in `producten/bind-to-rig/winkel/` (zelf bekeken met Read: `1-hoofdbeeld-1200x1200.jpg`, `-2400x1200.jpg`, `-1920x1080.jpg`, `3-meetbewijs.jpg`, `4-handen.jpg`, `5-grenzen.jpg`). Getoetst tegen `organisatie/codex/click-bind/winkel-gratis.md`, `keuring-winkeltekst.md`, `testmodellen.md`, `producten/bind-to-rig/LEESMIJ.md`, `winkel/LEESMIJ.md`, `winkel/meting/avatar-meting.json` en `binden-avatar-log.txt`, `click_bind/__init__.py` en `blender_manifest.toml`, het besluit van 16 dec 07:25 in `organisatie/besluiten.md`. Concurrenten met curl (16 dec): BOOTH-json 9078933 (SkinKit) en 8484493, Superhive SkinKit en Voxel Heat Diffuse Skinning, Superhive refund-FAQ, Blenders `ja.po`.
Akkoord: nee (vier moet-punten; de tekst zelf is bijna klaar, de beelden en de BOOTH-prijs niet)

## Deel A: doet het wat beloofd is? (elke claim tegen de bron)
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | VRoid-cijfers kloppen in alle drie: 25.152 punten, Automatic Weights 25.152 zonder gewicht, Click Bind 0, 11,9 s, Blender 5.3.0, glTF-import met TEMPERANCE, 3 keer de Blender-waarschuwing (`avatar-meting.json`, `binden-avatar-log.txt`). "glTF importer", niet VRM: de fout uit de vorige nakeuring is niet teruggekomen. | Feit | Hoog | |
| A2 | Bediening klopt met de code: tab "Click Bind", knop "Bind to rig" (`__init__.py:81,89`), menu Object > Parent > "Click Bind: bind to rig" (`:46,108`), Object Mode (`poll`, `:55`), opties Smooth, Fine hands, Keep left and right apart (`:49-51`), weigeringen vooraf (gedeelde data, Mirror, vergrendelde groep) met "nothing changed". Tot 4 botten per punt (LEESMIJ stap 6). | Feit | Hoog | |
| A3 | Blenderversies: "4.2 LTS, 4.3 and 5.3" klopt: 4.2.23 en 5.3.0 in `proef/paneel.py` en `codex.py` (LEESMIJ r54-56), 4.3.2 in de tienmodellenproef (`testmodellen.md` r5, alleen achtergrond op Linux). "4.2 and newer" is breder dan getest (4.4, 4.5, 5.0 tot 5.2 niet); het manifest heeft geen bovengrens, dus technisch juist. | Feit | Hoog | |
| A4 | **Gumroad en Superhive FAQ: "every vertex got a weight ... on ten more free characters (KayKit and an early VRoid sample)".** Nul lege punten klopt (`testmodellen.md` r5), maar de bron zegt er zelf bij: "Geen visuele beoordeling van deze tien poses", "tien bestanden uit drie bronnen, geen tien onafhankelijke rigs" en "Een lagere gewichtsafwijking alleen is onvoldoende voor een verkoopclaim" (r3, r20, r24). Op de vraag "Will it work on my model?" leest een koper dit als "werkt op tien modellen". Ook is op die tien niet gemeten of Automatic Weights daar faalde. | Feit | Hoog | Een poseproef met beeld op de tien, of de zin aanvullen met "we have not checked their poses yet". |
| A5 | Geen Ctrl+Z-belofte, wel "save a separate copy first" in alle drie: goed, Ctrl+Z is niet getest (LEESMIJ r57). Mixamo, Meshy en Tripo staan in alle drie als "niet getest": goed (LEESMIJ r63, r70). | Feit | Hoog | |
| A6 | Grenzen staan er eerlijk in: schoen scheurt bij diepe kniebuiging, arm trekt romp mee, kleding kan het verkeerde bot volgen, schone modellen niet beter (LEESMIJ r41, r60-62). Beeld 5 laat de schoen ook echt zien. | Feit | Hoog | |
| A7 | Refund Gumroad: "reply to your Gumroad receipt within 30 days": Gumroad laat de maker zelf terugbetalen, past. Refund Superhive: hun FAQ (support.superhivemarket.com/article/246) geeft recht op refund binnen 30 dagen "if the product doesn't work properly", eerst via de maker, dan voert Support het uit. "message us through Superhive within 30 days" past; "we will refund you" is strikt genomen Superhive die terugbetaalt na ons akkoord. BOOTH belooft geen refund: goed, BOOTH heeft geen refundknop voor digitale waar. | Feit (Gumroad, Superhive), vermoeden (BOOTH) | Hoog / midden | |
| A8 | De refundvoorwaarde verschilt binnen dezelfde pagina: FAQ "if the result is not usable for your character", refundkop "if Click Bind does not bind your model". Click Bind geeft bijna altijd 0 lege punten, dus "does not bind" is vaag; "not usable" is ruimer. Kies één zin. | Feit | Hoog | |
| A9 | Het product zelf: LEESMIJ r67-71 noemt voor "een verkoopbare versie" nog arm-naar-lijf lekken, Ctrl+Z met de hand en meer echte modellen. De tekst verzwijgt dat niet (A5, A6), en de refund vangt het op. Het besluit om nu te verkopen ligt bij de hoofdchat (besluit 16 dec 07:25), niet bij deze keuring. | Feit | Hoog | |
| A10 | BOOTH-Japans: de foutzin "ボーンヒートウェイト：一つ以上のボーンで解決に失敗しました" en "自動のウェイトで" en "ディスクからインストール" staan letterlijk zo in Blenders `ja.po` (GEZIEN). Maar Blender noemt "Extensions" in het Japans "エクステンション" (ja.po), niet "拡張機能"; "Bone Dir" heet "ボーンの方向", niet "ボーン方向". SkinKit schrijft ook 拡張機能, dus kopers snappen het, maar de menupaden kloppen niet letterlijk met wat ze zien. "オブジェクト → ペアレント": ja.po heeft voor Parent zowel "親" als "ペアレント" (context Operator); welke het menu toont heb ik niet in een Japanse Blender gezien. | Feit (eerste twee), vermoeden (Parent) | Hoog / laag | Blender op Japans zetten en het Object-menu bekijken. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | **Alle hoofdbeelden zeggen "Free Blender add-on"** in groen onder de naam: vierkant 1200x1200 (Gumroad-thumbnail), 2400x1200 en 1200x600 (Superhive), 1920x1080. Bij een betaald product zonder gratis versie is dat een onware belofte op het eerste wat een koper ziet. Gumroad en Superhive melden het zelf in de kop, BOOTH noemt geen beeld en zou ook het vierkant gebruiken. | Feit (zelf gezien) | Hoog | regel 5, eerlijk |
| B2 | Kopregels Gumroad en Superhive wijzen naar `../beelden/1-hoofdbeeld-...`; die map bestaat niet, de beelden staan in `producten/bind-to-rig/winkel/`. De hoofdchat pakt dan het verkeerde of niets. | Feit | Hoog | |
| B3 | Geen AI in titels; geen AI-beelden (echte Blender-renders, winkel/LEESMIJ r3). Geen persoonsgegevens: contact via Gumroad-bon, Superhive-bericht en BOOTH-bericht, geen mailadres. | Feit | Hoog | regel 2, 5 |
| B4 | Image credits kloppen met de beelden: AvatarSample_D CC0 (VRoid Project), CesiumMan by Cesium CC BY 4.0 met link; beeld 5 heeft de vermelding ook in beeld. BOOTH zet beide onder ご利用について. | Feit | Hoog | |
| B5 | Niet op extensions.blender.org, dus geen botsing met regel 6.1/6.3 van die site. GPL-3.0 staat er eerlijk bij (manifest `SPDX:GPL-3.0-or-later`). | Feit | Hoog | |
| B6 | Cijfers herleidbaar (GEZIEN in meting en LEESMIJ). De BOOTH-prijsregel zegt zelf "koers GOK": goed gemarkeerd. | Feit | Hoog | GEZIEN/DERDEN/GOK |

## Prijs (Daan keurt prijs)
| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| P1 | Superhive: SkinKit $19, Voxel Heat Diffuse Skinning $30 (curl, 16 dec, `"price":1900` en `3000`). $14,99 is de goedkoopste van de drie. Gumroad volgt Superhive. Akkoord met $14,99. | Feit | Hoog |
| P2 | **BOOTH: SkinKit ¥1.500 (curl 9078933)**, de andere weegtools ¥600 tot ¥980. SkinKit doet op BOOTH aantoonbaar meer in de tekst: kleding volgt de huid eronder, haar- en rokketens, Test Pose, Undo in één keer, 1 tot 8 botten, video, en dezelfde VRoid-vergelijking (29.002 van 34.059 punten leeg, "10秒"). Wij vragen ¥2.300 (53% meer) voor minder functies en met eerlijke grenzen. Een BOOTH-koper die beide pagina's naast elkaar ziet, kiest SkinKit. De BOOTH-markt prijst lager dan Superhive (SkinKit ¥1.500 tegen $19 daar). | Feit | Hoog |

## Deel C: zou een koper het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Opening is sterk en droom-eerst zonder overbelofte: foutzin, "You raise the arm bone. The arm stays put.", dan "so you can finally pose it". Gumroad ook "Your character is modeled, the rig fits, and nothing moves". Herkenbaar. | | |
| C2 | Gumroad mist een zin waarom het werkt (Superhive en BOOTH hebben "How it works"/しくみ). Een betalende koper wil weten dat het niet hetzelfde trucje als Ctrl+P is. | Eén zin uit Superhive overnemen: "temporary voxel surface, Blender's own heat weighting, transferred back". | klein |
| C3 | De opties staan in het paneel "Adjust Last Operation", niet in de zijbalk; geen van de teksten zegt waar. | "After binding, open the Adjust Last Operation panel to change Smooth, Fine hands ..." | klein |
| C4 | Geen woord over updates. SkinKit belooft "アップデートは購入履歴から無料". Bij betaald is dat een koopreden. | "Updates for 0.x are free" in alle drie (alleen als de hoofdchat dat wil beloven). | klein |
| C5 | Geen video of GIF in de tekst genoemd, terwijl `2-clip-arm-omhoog.mp4` bestaat. SkinKit linkt een video. | Clip als tweede medium op Gumroad en Superhive, op BOOTH als beeld of link. | klein |
| C6 | BOOTH-Japans leest natuurlijk en volgt de opbouw van SkinKit en 8484493 (■-koppen, こんな人に, 比較, 使い方, 対応環境, 注意, 内容物, インストール, ご利用について, 【English】). Korte zinnen, です/ます, geen vertaalstijl. "キャラ" is gangbaar op BOOTH. Alleen de UI-termen (A10). | エクステンション en ボーンの方向 gebruiken. | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 7 | Tekst op het niveau van [SkinKit op BOOTH](https://booth.pm/ja/items/9078933) en [Superhive](https://superhivemarket.com/products/skinkit) qua opbouw, met een echte meting en eerlijke grenzen. Maar het eerste beeld zegt "Free" (B1), en zonder clip of video is de pagina kaler dan SkinKit. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 7 | Op Superhive en Gumroad ja, $14,99 is onder SkinKit ($19) en er is een refund. Op BOOTH nee: ¥2.300 tegen SkinKit ¥1.500 dat meer belooft (P2). |
| Zou Thijs er trots op zijn? | 8 | Eerlijk, concreet, droom eerst, geen overbelofte behalve de tien-modellenzin (A4). |

Elk cijfer onder 8, dus akkoord nee.

## Moet (blokkeert akkoord)
1. **Beelden:** "Free Blender add-on" weg uit alle hoofdbeelden (1200x1200, 2400x1200, 1200x600, 1920x1080), bijvoorbeeld vervangen door de belofte of "Blender add-on". Alleen die regel; opbouw blijft, dus geen nieuwe blinde test nodig, wel zelf nakijken op 300 px. Daarna kopregels in `gumroad.md` en `superhive.md` naar het echte pad (`producten/bind-to-rig/winkel/1-hoofdbeeld-...`) en in `booth.md` noemen welk beeld (B1, B2).
2. **BOOTH-prijs omlaag naar ¥1.500 of lager** (gelijk aan of onder SkinKit). $14,99 op Gumroad en Superhive blijft (P1, P2). Prijsregel onderaan `booth.md` bijwerken.
3. **Tien-modellenzin (Gumroad en Superhive FAQ):** aanvullen met dat de poses niet zijn bekeken, bijvoorbeeld "... every vertex got a weight on ten more free characters (KayKit and an early VRoid sample); we have not checked their poses yet." Of de tien weglaten (A4).
4. **Refund één voorwaarde** per winkel, gelijk in FAQ en refundkop, bijvoorbeeld "If the result is not usable for your character, ... within 30 days ... full refund." Op Superhive "we will approve a full refund" (Superhive voert het uit) (A7, A8).

## Kan (mag later)
- BOOTH: "拡張機能" wordt "エクステンション" (zoals in Blender), "ボーン方向" wordt "ボーンの方向"; Parent-menunaam nakijken in een Japanse Blender (A10).
- Gumroad: één zin "how it works" (C2).
- Overal: waar de opties staan, "Adjust Last Operation" (C3).
- Gratis updates noemen als de hoofdchat dat wil beloven (C4).
- Clip `2-clip-arm-omhoog.mp4` als tweede medium (C5).
- "Blender 4.2 and newer" eventueel "4.2 to 5.3" tot er meer versies getest zijn (A3).
- Gumroad en Superhive: "From the makers of Click Joints" met eigen `utm_source` (kan-punt uit de vorige keuring, nog niet gedaan).

## Nakeuring 16 dec, keurder (rol Daan)
Gekeurd: `gumroad.md`, `superhive.md`, `booth.md` na de wijzigingen van bind-tekst (16 dec, ca. 07:40). Alleen de moet-punten en de nieuwe zinnen. Getoetst tegen `click_bind/__init__.py`, `LEESMIJ.md` r57, `keuring/2026-12-15-v01.md` A5 en Blenders `ja.po` (curl, 16 dec).
**Akkoord tekst: nee, één klein moet-punt (N1). Beelden: blokkeren nog (moet 1 staat open).**

| # | Moet-punt of nieuwe zin | Uitkomst |
|---|---|---|
| 1 | "Free" op de hoofdbeelden | **Open.** Niet in tekst/ op te lossen; de kopregels melden het eerlijk en noemen nu het juiste pad (`producten/bind-to-rig/winkel/1-hoofdbeeld-...`, bestaat). BOOTH noemt het vierkant, "pas als Free eruit is". Blokkeert plaatsen tot de vier hoofdbeelden zonder "Free" zijn en iemand ze op 300 px heeft nagekeken. |
| 2 | BOOTH-prijs | Opgelost: ¥1,500, gelijk aan SkinKit; prijsregel bijgewerkt met GOK-koers en GEZIEN-concurrent. |
| 3 | Tien-modellenzin | Opgelost in Gumroad en Superhive: "...; we have not checked their poses yet." BOOTH noemt de tien niet. |
| 4 | Refund één voorwaarde | Opgelost: Gumroad FAQ en refundkop allebei "If the result is not usable for your character ... within 30 days"; Superhive allebei "we will approve a full refund". De Gumroad-FAQ "Will it work" verwijst ook naar dezelfde voorwaarde. |
| 5 | Nieuw: Gumroad how-it-works ("does not just run Ctrl+P again ... temporary voxel surface ... Blender's own heat weighting ... transferred back") | Klopt met LEESMIJ stap 1 tot 4. |
| 6 | Nieuw: BOOTH エクステンション, ボーンの方向 | Klopt met ja.po ("Extensions" = エクステンション, "Bone Dir" = ボーンの方向). |
| 7 | Nieuw: 「最後の操作を調整」 | De term klopt: ja.po r112429-112430 `msgid "Adjust Last Operation"` = `msgstr "最後の操作を調整"`. Maar zie N1 voor de inhoud. |
| N1 | **Nieuw: "open the Adjust Last Operation panel right after binding" (Gumroad, Superhive) en 「バインド直後に「最後の操作を調整」パネルで変更できます」 (BOOTH)** | **Moet.** Dat paneel (F9) werkt via de undo-stap: Blender draait de bind terug en voert hem opnieuw uit met de nieuwe waarden. Ctrl+Z en F9 zijn niet getest (LEESMIJ r57; keuring 15 dec A5 noemt "binden, Ctrl+Z, F9" juist als handtest die nog moet). Dit was mijn eigen kan-punt C3; ik had er moeten bijzeggen dat het eerst getest moet zijn. Oplossing: de zin in alle drie weg tot de handtest (agent bind-undo) slaagt, of na die test laten staan met een verwijzing naar het testverslag. De optienamen zelf mogen blijven. |

Verder geen nieuwe claims die het product niet waarmaakt. Na N1 is de tekst akkoord zonder nieuwe keuring; de beelden blijven het plaatsen blokkeren tot moet 1 klaar is.

## Na de nakeuring (maker, 16 dec)
N1 opgelost: de Adjust Last Operation-zin is weg uit alle drie, ook 「最後の操作を調整」 op BOOTH. Tekst daarmee akkoord volgens de nakeuring. Open: moet-punt 1, "Free Blender add-on" uit de hoofdbeelden (niet in deze map, hoort bij de maker van de beelden of de hoofdchat).
