# Keuring winkelset-teksten, 22 dec 2026, 13:19 tot 13:24 NL, V1 (niet meegeschreven)
Wat ik keurde: `ontwerp/winkelset/teksten/` en `docs-before-you-buy-2212.md`. Vergeleken met de live pagina's (curl vandaag: Gumroad, itch, BOOTH, docs), `KAART.md` en `claimlijst.md`. **Superhive geeft 403**: daar vergeleek ik met onze plaktekst van 14 dec, niet met de live pagina. Alleen tekst, geen beelden.

| Tekst | Akkoord | Wat nog moet |
|---|---|---|
| **Gumroad** | **nee, op 3 zinnen na** | G1, G2, G3 |
| Superhive | nee, op dezelfde 3 plus de gratis versie | G1 en G2 samen, G3, S1 |
| itch | nee, op dezelfde 3 zinnen na | G1, G2, G3 |
| BOOTH | nee | B1, B2, B3, en eerst een Japanse lezer |
| Docs | nee, op 2 zinnen na | D1, D2 |

**Neemt V2 de zinnen letterlijk over, dan zijn Gumroad, Superhive, itch en docs akkoord zonder nieuwe keuring.** Zet G1 en G3 ook in `landing.html`: daar ontbreken ze ook, en dat zag ik in mijn vorige keuring over het hoofd.

## Gumroad (gaat als eerste live)
1. **G1, gezicht en fijne details.** Nergens staat dat een VRoid-gezicht grover uit Pro komt. Onze BOOTH-pagina zegt dat nu wel. Met een mooi gezicht op beeld 3 verwacht de koper te veel. Voeg toe bij "Before you buy":
   `<p><strong>Will the face look as sharp as on screen?</strong><br>No. VRoid models are open meshes, so Click Joints rebuilds them in steps of about 0.5 mm. Faces, eyes and hair tips come out coarser, and small details can disappear.</p>`
2. **G2, onderschriften bij de beelden.** Die staan wel in `landing.html` maar niet hier. Zonder deze zinnen leest "nine joints" als belofte (claimlijst A3) en lijkt de opname even snel als het echt gaat:
   - onder BEELD 3: `3D render. Colors and faces are painted on for these renders.`
   - onder BEELD 6: `Recorded in Blender with our sample robot. Sped up.`
   - onder BEELD 7: `3D render of our sample robot: 10 parts.`
   - onder BEELD 8: `3D render. Pro placed nine joints on this sample robot. Results vary by model.`
3. **G3, je model blijft van jou.** De live pagina zegt dat bij de gratis demo, de nieuwe tekst niet. Wie een eigen personage opstuurt, wil dat weten. Vervang het losse "Free." door: `Free, and your model stays yours.`

**Klopt:** de korting. XMAS30 staat vanzelf op Personal en Studio tot 27 dec 06:59 NL. Ook de hoeken, 9 van 9, 25 cm, 4.5, de Personal-zin en 14 dagen kloppen. "18 since November 19" staat zo op de live pagina. Geen macOS, geen verboden woorden.
**Kan:** (a) stap 1: `VRoid? Rename .vrm to .glb first, and set Bone Dir to Temperance.` (b) `Already have Personal? Upgrade to Studio for $30: email your order number.` (c) `The code is GPL-3.0-or-later.` (d) bij de laatste vraag: `Email us first: often it is the size or the import, and we help.`

## Superhive
- **Korting: mag.** Beide prijzen zijn vannacht in Chrome gezien ($13.30 en $34.30, `geplaatst.md` r957). Bij plaatsen nog één keer kijken.
- **Terugbetalen: goed dat het er niet staat.** Wel opletten: onze tekst van 14 dec beloofde daar zelf 14 dagen geld terug. Staat die belofte nog live, dan beslist de hoofdchat of hij blijft. Niet stil weghalen.
- **Moet:** G1 en G2, G3, en:
  **S1, gratis proberen is weg.** De tekst van 14 dec verwees naar de gratis versie. Voeg toe boven Personal: `<li><strong>Free version:</strong> ball and pin joints, one at a time. Find Click Joints on Blender Extensions.</li>`
- **Kan:** `One payment. 12 months of updates included, and every version you download is yours to keep.` Dat staat zo in de docs en neemt de angst voor een abonnement weg.

## itch
- **Moet:** G1, G2 en G3. De rest klopt, ook "Within 14 days of buying": dat staat nu ook live.
- **Kan:** hulp aanbieden vóór het terugbetalen, zoals nu live: `Email us or leave a comment first: often it is the size or the import.`

## BOOTH
1. **B1, twee waarschuwingen verdwenen.** Neem ze terug van de live pagina, onder 使えるキャラクター:
   `・VRoidのモデルは約0.5 mmの細かさで形を作り直すため、顔・目・髪の毛先は元のモデルより粗くなり、細かい部分はつぶれることがあります。`
   `・アドオンの画面表示は英語です。`
2. **B2, modellen zonder rig en poppen.** Die alinea is vandaag gekeurd en staat live, maar is hier weg. Zet hem letterlijk terug, van `自作ドールの3Dデータなど` tot en met de docs-link.
3. **B3, wat gebeurt er met mijn model?** Ook live en hier weg. Zet terug onder de demo: `モデルはこのデモにだけ使い、終わったら削除します。`

**Zinnen waar ik over twijfel.** Ik ben geen Japanse lezer; laat iemand die het wel is deze lijst nalopen.
| Nu | Twijfel | Voorstel |
|---|---|---|
| 画面の中のあの子を、机の上でポーズ。 | を met een los ポーズ klinkt afgekapt | 画面の中のあの子に、机の上でポーズを。 |
| VRoidは .vrm を .glb に名前変更 | stroef | VRoidの場合は、拡張子を .vrm から .glb に変更 |
| 赤くなったら曲げすぎです | klinkt als een verwijt | 赤くなったら、パーツ同士がぶつかっています |
| はめ合いがきついとき | vaktaal | ボールと受けのすき間が小さいとき |
| プリンターの試し刷り用パーツ | 試し刷り doet aan papier denken | すき間を確かめるテスト用の関節 |
| 正直なメモ | letterlijk vertaald, staat al live | スキップした関節もそのままお伝えします |
| 販売しないでください | beleefd genoeg, maar hard; eerder goedgekeurd | 販売はご遠慮ください |

De rest leest beleefd en consequent (です en ます). Niets beweerd over een korting, en de VN3-zin is de gekeurde.

## Docs: Before you buy
1. **D1, terugbetalen geldt breder.** Nu lijkt het alleen voor Gumroad, terwijl itch en BOOTH ook 14 dagen beloven (live gezien). Beter: `Bought on Gumroad, itch.io or BOOTH? Within 14 days of buying you can get your money back.`
2. **D2, het gezicht.** Voeg dezelfde vraag en hetzelfde antwoord toe als G1.

De plek klopt: `#privacy` en `#results` bestaan. De link naar de gratis VRoid-figuur werkt. VN3 en licentie kloppen.
**Kan:** `Free, and your model stays yours.` ook hier.

## Cijfers
| Vraag | Gumroad | Superhive | itch | Docs |
|---|---|---|---|---|
| Niveau van de beste | 8 | 7 | 8 | 8 |
| Zou ik kopen | 7 | 7 | 7 | 8 |
| Trots | 8 | 8 | 8 | 8 |

De 7 bij "zou ik kopen" komt vooral door G1: ik wil het vooraf weten als het gezicht grover wordt. Met de zinnen erin wordt het overal een 8. BOOTH geef ik geen cijfer: daarvoor moet een Japanse lezer kijken.

**Vóór plaatsen:** haal de regel met CONCEPT en alle `[BEELD n]` weg, en op 27 december vóór 07:00 NL de actieregel.

# Nakeuring van het verschil na de definitieve beelden (V1, 22 dec 14:30 NL)
Gekeurd: alleen `git diff` op `teksten/` en `landing.html`, de koppen op T, en `winkelset-site.patch`. Beelden 1, 5, 7 en 8 bekeken in `winkel/` (stand 14:16); 4, 6 en de lus alleen via losse beeldjes en het script. N4 maakt 4, 5 en 7 opnieuw, dus die alt-teksten daarna nog naast het nieuwe beeld leggen.
**Akkoord: zonder VRoid ja, na punt 1 tot en met 4. Met VRoid nog niet: G is niet af (`figuren/vroid-g.log` stopt na het dichtmaken, geen gewrichten geteld).**

| # | Wat | Ja of nee | Betere zin of reden |
|---|---|---|---|
| 1 | Alt van beeld 6, "click Figure from rig and the robot is in parts" | **nee** | In de opname gaat de robot pas uit elkaar na een tweede klik, Exploded view. `Blender recording: Figure from rig adds the joints, then Exploded view pulls the robot apart` |
| 2 | Onderschrift 6, "Sped up." (beide Gumroad-teksten en landing) | **nee** | Het script knipt de rekentijd eruit; "sped up" klinkt als versneld afgespeeld. Gelijk aan de regel bij YouTube: `Recorded in Blender with our sample robot. Processing time cut.` |
| 3 | Alt van beeld 4, "bends its elbows and knees" | **nee** | Eén knie buigt (`reeks.json`, BUIG0 tot BUIG2). `Animated 3D render: our sample robot bends its elbows and one knee` |
| 4 | Onderschrift T, "wooden doll" | **nee, mijn eigen eerdere zin** | De pop is nu paars, groen en rood. `3D render. Our own robot, dog and artist's mannequin. The dog's front legs use arm bone names. Results vary by model.` Met VRoid: `..., plus a VRoid sample avatar.` De rest van de inkorting is goed. |
| 5 | "Most pictures show our own sample robot. Coming from VRoid? See our free print kit of a VRoid sample figure." | **ja** | Klopt: de kit is CC0, 10 delen, 9 gewrichten (GEZIEN op Gumroad, 22 dec). |
| 6 | Kop "Three sample figures. Nine joints each." | **ja** | Robot, hond en pop hebben er elk 9 (logs en renderverslagen). |
| 7 | Kop "Four sample figures. 8 or 9 joints each." | **nee, nu niet te bewijzen** | G had er 8 op 15 dec, maar 7 in `kits-eg-opnieuw/G-uitslag.json`. Veilig bij elke uitslag tot 9: `Four sample figures. Up to nine joints each.` Goud: `Up to nine`. In `reeks.json` staat nog "Nine joints each", Engels en Japans; die mag niet mee met G. |
| 8 | Nieuwe volgorde, YouTube onder de stappen, FAQ over de gratis kit omhoog | **ja** | Eerst zien hoe het werkt, dan de grenzen. Niets eerlijks is verdwenen: "only the two elbows" staat er nog. |
| 9 | Onderschrift 3, "Colors and faces are painted on for these renders." | **ja** | "STL files carry no color" staat al bovenaan. |
| 10 | Onderschrift 8 zonder "Free places one joint at a time" | **ja** | De gratis versie staat nog bij Pick yours. |
| 11 | Alt van 2, 5, 8 en T | **ja** | Passen bij wat er te zien is. |
| 12 | Alt van 7, "ten parts of our sample robot, pulled apart" | **ja, voor het huidige beeld** | Komt de versie Before en After: `3D render: our sample robot in one piece, and next to it the same robot in ten parts` |

## Sitepatch van V5
| Wat | Ja of nee | Betere zin of reden |
|---|---|---|
| Alt van `og-droom` en de Engelse makersbeelden | **ja** | Kop en robot kloppen met `1-en-1200x630.jpg`. |
| Japanse alt met うちの子を、可動フィギュアに。 | **ja** | Letterlijk de kop op `1-ja-1200x630.jpg`. |
| Creators, "Characters as printable parts" | **nee** | Alle beelden daar tonen één robot. `Free to post. Our sample robot as printable parts, made with Click Joints Pro and rendered in Blender. Every image is marked as a render.` |
| Bijschrift 1, `avatar/vroid-figure`, "Free VRoid sample avatar (CC0)" | **nee, belangrijkste punt** | Die pagina biedt de gratis kit van D aan. Met G als groot beeld denkt een bezoeker dat G in de kit zit. `Blender render · Another VRoid sample avatar (CC0), not the one in the free kit` |
| Bijschrift 2, `merch` Engels | **ja, met toevoeging** | Slaat G iets over, dan hoort dat erbij: `A free VRoid sample avatar (CC0) after Figure from rig in Click Joints Pro: [n] of 9 joints placed, then posed on its joints. A render in Blender, not a photo of a print.` [n] uit het nieuwe verslag. |
| Bijschrift 3, `vroid` Engels | **ja** | "another free VRoid sample avatar" houdt D en G goed uit elkaar. |
| Bijschrift 4, `merch` Japans | **ja, met toevoeging** | Na 関節を入れ: `（9か所中[n]か所）` |
| Bijschrift 5, `vroid` Japans | **ja** | 別の無料VRoidサンプルアバター zegt hetzelfde als het Engels. |
| Kortere alt-teksten VRoid (EN, JA, KO, ZH) | **ja** | Alleen de houding is eruit. Ik lees geen Japans, Koreaans of Chinees als moedertaal. |

**Volgorde:** het deel met G (`vroid-pose.jpg`, bijschriften 1 tot 5) pas plaatsen als het verslag van G er is. Valt G af, dan dat deel uit de patch laten. Het deel met de robot kan los.
