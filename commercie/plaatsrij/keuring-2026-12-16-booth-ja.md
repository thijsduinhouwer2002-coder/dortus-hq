# Keuring BOOTH Click Joints Pro, nieuwe Japanse pagina, di 15 dec 2026 20:15 NL, Lotte (aparte keurder)
Wat ik keurde: `commercie/plaatsrij/2026-12-16-booth-ja.md` (kaart van agent booth-ja), item https://booth.pm/ja/items/9296907
Vergeleken met: live `booth.pm/ja/items/9296907.json` (GEZIEN 15 dec 20:10 NL, 16 スキ, ¥3,000), Kisetter 7721082 (19.996 スキ), Merge Armatures 6551022 (2.718), VRMかんたんにいじるやつ 8821789 (2.322), gratis 9296940; Gumroad click-joints-pro (curl: $19, Studio $49, upgrade $30, GEZIEN); `2026-12-11-twijfelblok-booth.md`, `organisatie/hoofdchat/HANDOFF.md` regel 16, `commercie/antwoorden/sjabloon-pro-demo.md`, `keuring-sjabloon-pro-demo.md`.
Beelden met Read bekeken: ons beeld 1 (BOOTH), `artstation-2026-12-14/vroid-front.jpg`, `vroid-exploded.jpg`, Kisetter beeld 1.
Akkoord: **nee** (4 moet-punten, alle klein; na de fix is één nakeuring op alleen die punten genoeg)

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | De opbouw volgt de toppers echt: korte kop (±800 tekens) met droom, 「必要なものは3つだけ」, prijs, daarna 9 blokken met drielandige kopjes zoals Kisetter. Live is nu één blok van 4.294 tekens. Duidelijke winst. | feit | hoog | |
| A2 | De live tekst zegt bij 使い方: 「VRM 1.0 で書き出したファイルは、まだ個別に確認していません。」 (ook in twijfelblok r.71). Die zin is in de nieuwe kaart **verdwenen**. VRoid Studio exporteert tegenwoordig standaard VRM 1.0, dus juist deze lezer loopt erop. Eerlijkheid gaat achteruit. | feit | hoog | grep in de kaart: geen "VRM 1.0" |
| A3 | Blok 3: 「顔・目・髪の毛先は元のモデルより**少し**粗くなります」. HANDOFF r.16 zegt "ruw gezicht, ogen en haarpunten ... Dat ziet een VTuber als eerste", en de kaart zelf (2d) schrijft "het ruwe voxelgezicht valt meteen op". vroid-front.jpg bevestigt: haar en gezicht duidelijk blokkerig. 「少し」 zwakt een zichtbaar nadeel af. | feit | hoog | vroid-front.jpg met Read |
| A4 | Blok 3 zin 「VRoidのように閉じていないモデルは」 is dubbelzinnig: "modellen die niet gesloten zijn, zoals VRoid" of "modellen die niet zo gesloten zijn als VRoid". Een Japanse lezer kan het tweede lezen en denken dat VRoid geen probleem heeft. | feit (taal) | midden | moedertaallezer |
| A5 | Blok 5 (demo): vraagt om een model te mailen, ook "VRChatアバター". Bij gekochte BOOTH-avatars verbieden veel 利用規約 het doorgeven van de data aan derden. Japanse kopers zijn hier zeer gevoelig voor; zonder zin erbij nodig je uit tot een overtreding en dat kost vertrouwen. | vermoeden (geen klacht gezien) | midden | 3 populaire avatar-規約 lezen (bijv. 第三者への譲渡・送付) |
| A6 | Q&A 「MeshyやTripoなどのツールで作ったモデルも、リグがあれば使えます」: Meshy met Mixamo-namen draait in de e2e (`toetsen_meshy_rig.py`, 2 figuren), Tripo nooit (sjabloon-pro-demo r.45). "使えます" zegt meer dan getest is voor Tripo. | feit | midden | run op een Tripo-GLB met rig |
| A7 | Alle andere feiten kloppen met bron: ¥3,000, Studio $49 en $30 upgrade (Gumroad GEZIEN), 9/7/2 gewrichten, 90/115/135°, 0,20 mm en strip 0,10 tot 0,30, magneet 6 x 3 mm, heup als voorwaartse hinge bij VRoid (twijfelblok r.81, r.97), 0,5 mm voxel bij 30 cm (600 voxels, HANDOFF r.16), model wissen na demo (sjabloon "I'm deleting it now"), 14 dagen terug, Blender-versies, 1.2.25 tot 1.2.29. Geen v1.3-functies, geen bewering over printen of klikken. | feit | hoog | |
| A8 | Links: gids `dortus.com/ja/click-joints/vroid/` 200, gratis 9296940 200 (curl, GEZIEN). | feit | hoog | |
| A9 | Tags: 36 + 7 = 43; Kisetter heeft er 54, dus BOOTH laat dit toe. VTuber, VRoid Studio, ガレージキット, ドール zijn goede vindwoorden. | feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | `python3 organisatie/controle/check.py` op de kaart: "Controle openbare repo: OK", exit 0. | feit | hoog | 2 |
| B2 | Alleen thijs@dortus.com (openbaar zakelijk, staat al live) en de openbare GitHub-issuelink. Geen persoonsgegevens. | feit | hoog | 2 |
| B3 | utm_source `booth-ja-pro` op gratis versie (2x), gids en Gumroad Studio. De GitHub-issuelink heeft geen utm, dat is goed (geen verkooplink). | feit | hoog | meten |
| B4 | 「画像はすべてBlenderのレンダーで、プリントした写真ではありません」 en 「色はレンダーのもの」: eerlijk volgens regel 5. "Blender未経験でもOK" mag (CLAUDE.md). | feit | hoog | 5 |
| B5 | A2 en A3 hierboven raken regel 5 ("beloof niet meer dan getest is"). | feit | hoog | 5 |
| B6 | Kaart staat op CONCEPT en zegt "naam, prijs, categorie niet wijzigen": prijs blijft besluit van Thijs. | feit | hoog | 1 |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | De eerste twee regels zijn goed Japans en raken de VRoid-maker: 「うちの子」 is precies het woord dat deze mensen voor hun eigen personage gebruiken. Ik zou na deze twee regels doorlezen. | laten staan | |
| C2 | Regel 3 en 4 vallen terug in vertaalstijl: 「…フィギュアのデータにするBlenderアドオンです」 en vooral 「止まる角度が決まったヒンジ」 (letterlijk "een hinge waarvan de stopplek vastligt"). Een Japanner zegt 「ストッパー付きのヒンジ」, zoals de live tekst al doet. Dit staat in de eerste 5 regels, dus het telt zwaar. | zie Moet 1 | klein |
| C3 | 「③ 3Dプリンター」: de meeste VRoid-makers hebben geen printer. Zij haken hier af. | Kan 5 | klein |
| C4 | Beeld 1 (figuur op bureau, 「あなたのアバターを、その手に。」, レンダー-label) is de juiste keuze. Naast vroid-front en vroid-exploded (T-pose op wit, vlakke kleuren per deel, blokkerig haar en gezicht) wint het ruim: personage groot, belofte in groot Japans, een echte plek. Naast Kisetter (glanzend, beweging, pijl, logo) is het rustiger en minder "BOOTH", maar het verkoopt de droom wel. | houden | |
| C5 | Beeld 1 toont een glad, getextureerd gezicht; blok 3 zegt nu (terecht) dat de uitvoer een ruwer gezicht en geen kleur geeft. Een koper die beide leest kan zich bedrogen voelen. Ik kan niet zien of beeld 1 uit Pro-uitvoer na Make watertight is gemaakt. | vermoeden, zie Kan 6 | midden |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 7 | Opbouw nu op het niveau van Kisetter (7721082) en beter dan Merge Armatures (6551022) en VRMかんたん (8821789), die alleen een kort blok hebben. Maar de kop heeft twee vertaalzinnen (C2) en er zijn twee eerlijkheidsgaten (A2, A3). Na de vier Moets: 8 tot 9. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 7 | Als VRoid-maker lees ik de eerste 5 regels door (C1), het gratis proberen en de demo halen drempels weg. Ik twijfel bij 「3Dプリンター」 (C3) en bij de demo met een gekochte avatar (A5). |
| Zou Thijs er trots op zijn? | 8 | Eerlijk, droom eerst, duidelijk beter dan live. Het blok 「正直に」 is sterk en past bij hoe Merge Armatures vertrouwen wint. |

Twee cijfers onder 8, dus **Akkoord: nee**.

## Japans, zin voor zin (voorstellen; alleen de vetgedrukte zijn Moet)
Kop (2a):
1. 「自分のVRoidキャラを、ポーズを変えられるフィギュアに。」 Natuurlijk. Houden.
2. 「腕を上げたり、ひざを曲げたり、首をかしげたり。机の上の「うちの子」のポーズを、その日の気分で変えられます。」 Natuurlijk, sterk. Houden.
3. 「…リグ付きのキャラクターを、関節で動かせる3Dプリント用フィギュアのデータにするBlenderアドオンです。」 Begrijpelijk maar vertaald. Voorstel: 「…リグ付きのキャラクターから、関節が動く3Dプリント用フィギュアのデータを作るBlenderアドオンです。」 (Kan 1)
4. **「肩と首にはボールジョイント（球体関節）、ひじとひざには止まる角度が決まったヒンジが入ります。」** Onnatuurlijk. Voorstel: 「肩と首にはボールジョイント（球体関節）、ひじとひざにはストッパー付きのヒンジが入ります。」 (Moet 1)
5. 「Blenderを使ったことがなくても大丈夫です。」 Natuurlijk.
6. 「▶ 自分のキャラで使えるか、買う前に無料で確認できます（下の「無料デモ」）」 Goed.
7. 「¥3,000 の買い切り（個人利用）。」 Kan, BOOTH-stijl is eerder 「買い切り ¥3,000（個人利用）」. Klein.
8. 「画像はすべてBlenderのレンダーで、プリントした写真ではありません。」 Natuurlijk.

Blok 1:
- 「VRoidのサンプルアバター（高さ30 cm）では、9か所すべてに入りました。」 Het onderwerp ontbreekt. Voorstel: 「…では、9か所すべてに関節が入りました。」 (Kan 2)
- 「逆向きにも止まるので、ひざが反対に曲がりません。」 Voorstel: 「逆方向にもストッパーがあるので、ひざが逆に曲がりません。」 (Kan 2)
- 「股関節：入るときはボールジョイント。」 Stroef. Voorstel: 「股関節：入る場合はボールジョイント、VRoidでは脚を前に振るヒンジになります（…）。」 (Kan 2)
- 「動かさない飾り用に、丸い台座と磁石用の穴（6 x 3 mm）付きの一体フィギュアも作れます。」 Voorstel: 「関節のない飾り用フィギュアも作れます。丸い台座と磁石用の穴（6×3 mm）付き。」 (Kan 2)

Blok 2:
- 「1. インストール：zipは解凍せずに、Blenderで Edit > … > Install from Disk を選びます。」 Wat je kiest ontbreekt. Voorstel: 「1. インストール：Blenderで Edit > Preferences > Get Extensions を開き、右上の矢印 > Install from Disk でzipを選びます（zipは解凍しないでください）。」 (Kan 3)
- **Na stap 2 terugzetten:** 「（VRM 1.0 で書き出したファイルは、まだ個別に確認していません。）」 (Moet 2)
- 「4. Nキーで「Click Joints」タブを開き、「Check mesh」。」 Voorstel: 「…タブを開き、「Check mesh」を押します。」 (Kan 3)

Blok 3:
- **「顔の仕上がり：VRoidのように閉じていないモデルは、「Make watertight」で形を細かいブロックから作り直します。高さ30 cmで約0.5 mm単位なので、顔・目・髪の毛先は元のモデルより少し粗くなります。」** Dubbelzinnig en te zacht. Voorstel: 「顔の仕上がり：VRoidのモデルはすき間のある（閉じていない）形なので、「Make watertight」で約0.5 mmの細かいブロック（ボクセル）から形を作り直します（高さ30 cmの場合）。そのため、顔・目・髪の毛先は元のモデルより粗くなり、細かい部分はつぶれることがあります。」 (Moet 3)

Blok 5:
- 「…正直なメモを、無料でお返しします」 → 「無料でお送りします」 (Kan 4)
- **Na 「…お送りください。」 toevoegen:** 「購入したアバターを送る場合は、利用規約で第三者への送付が認められているかご確認ください。VRoid Studioで自作したキャラクターなら安心です。」 (Moet 4)

Blok 4: 「最大5人。」 → 「最大5人まで使えます。」 (Kan 4)

## Moet (blokkeert akkoord)
1. Kop, regel 3: 「止まる角度が決まったヒンジ」 vervangen door 「ストッパー付きのヒンジ」. Volledige zin: 「肩と首にはボールジョイント（球体関節）、ひじとひざにはストッパー付きのヒンジが入ります。」 (C2)
2. Blok 2, na stap 2, de live eerlijkheidszin terugzetten: 「（VRM 1.0 で書き出したファイルは、まだ個別に確認していません。）」 (A2, regel 5)
3. Blok 3, zin over het gezicht vervangen door: 「顔の仕上がり：VRoidのモデルはすき間のある（閉じていない）形なので、「Make watertight」で約0.5 mmの細かいブロック（ボクセル）から形を作り直します（高さ30 cmの場合）。そのため、顔・目・髪の毛先は元のモデルより粗くなり、細かい部分はつぶれることがあります。」 (A3, A4, regel 5)
4. Blok 5, na de zin met thijs@dortus.com toevoegen: 「購入したアバターを送る場合は、利用規約で第三者への送付が認められているかご確認ください。VRoid Studioで自作したキャラクターなら安心です。」 (A5)

## Kan (mag later)
1. Kop regel 3: 「…リグ付きのキャラクターから、関節が動く3Dプリント用フィギュアのデータを作るBlenderアドオンです。」
2. Blok 1: de vier taalvoorstellen hierboven (onderwerp 関節が, ストッパー, 入る場合は, 6×3 mm met ×).
3. Blok 2: stap 1 en 4 als hierboven.
4. Blok 4 en 5: 「最大5人まで使えます」, 「お送りします」.
5. Bij ③ 3Dプリンター iets voor wie geen printer heeft, alleen als het getest of door derden bevestigd is (bijv. een printservice die STL aanneemt). Niet verzinnen.
6. Q&A Meshy/Tripo: 「Meshyのモデル（Mixamo形式のリグ）でテスト済みです。Tripoはまだテストしていません。」 (A6)
7. Nagaan of beeld 1 uit Pro-uitvoer na Make watertight komt; zo niet, dan een tweede beeld met de echte uitvoer van dichtbij (C5).

## Nakeuring, di 15 dec 2026 ±20:25 NL, Lotte
Wat ik keurde: de verwerkte punten in `commercie/plaatsrij/2026-12-16-booth-ja.md` (regels 38, 43, 61 tot 69, 74 tot 78, 87, 88, 99, 106, 107, 117, sectie 2f). `check.py` op de kaart: OK.
Akkoord: **ja**

| Punt | Uitslag |
|---|---|
| Moet 1 | Gedaan, r.38: 「ひじとひざにはストッパー付きのヒンジが入ります」. Natuurlijk. |
| Moet 2 | Gedaan, r.76: VRM 1.0-zin staat terug na stap 2. |
| Moet 3 | Gedaan, r.87: letterlijk, geen 「少し」 meer, ボクセル erbij. |
| Moet 4 | Gedaan, r.107: 利用規約-zin na het mailadres. |
| Kan 1 tot 4 | Gedaan (r.38, 61, 63, 64, 69, 74, 78, 99, 106). Natuurlijk Japans. |
| Kan 5 (r.43) | 「自分のものでなくても大丈夫。STLデータを受け付ける出力サービスや、プリンターを持っている友だちに頼む方法もあります」: eerlijk (geen dienst genoemd, geen belofte over resultaat), goed Japans, haalt de grootste afhaakdrempel weg. |
| Kan 6 (r.117) | Klopt met `toetsen_meshy_rig.py` (heupen en knieën) en zegt eerlijk dat Tripo niet getest is. Kleine kanttekening: in die toets werden de heupen met reden overgeslagen; 「テストしました」 zegt niet dat ze erin kwamen, dus geen overdrijving. Mag zo. |
| Nieuw r.88 | 「画像の色や目は、レンダーで元のモデルの色を重ねたものです。」 Klopt met 2f (figuur_kern.py), begrijpelijk Japans. |
| 2f | Eerlijke en juiste risicobeschrijving van beeld 1; het extra grijze close-upbeeld blijft een Kan (besluit hoofdchat). |

| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Opbouw als Kisetter (7721082), kop nu zonder vertaalzinnen, eerlijker dan Merge Armatures (6551022). Beeld blijft rustiger dan Kisetter. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Droom in 2 regels, geen printer nodig, gratis proberen en demo; de eerlijke blokken maken het geloofwaardig. |
| Zou Thijs er trots op zijn? | 8 | Eerlijk, droom eerst, duidelijk beter dan live. |

Blijft Kan: extra beeld met de echte grijze uitvoer van het hoofd (Kan 7, 2f). Hoofdbeeld zelf: blinde test (set click-joints-pro-booth-ja-16dec) apart.
