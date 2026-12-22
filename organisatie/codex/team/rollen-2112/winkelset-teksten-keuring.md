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

# Keuring gratis versie, bundel en profiel (V1, 22 dec 14:55 NL)
Naast de live Gumroad-pagina's gelegd (curl, 22 dec), naast de code van gratis 0.1.14, onze meetverslagen en de beelden F1, F2 en 8. F3 en `tegel-bundel` bestaan nog niet.

| Tekst | Oordeel |
|---|---|
| `gumroad-free-klaar.html` | **ja** |
| `gumroad-bundel-klaar.html` | **ja, na B1 tot en met B3** |
| `gumroad-profiel-klaar.html` | **ja** |
| Alt-teksten in LEESMIJ | **ja, één beter (bundel, beeld 6)** |

## 1. "A full figure takes a few minutes": alleen waar voor een eenvoudige figuur. Geldt voor ALLE teksten
| Meting (GEZIEN in de repo, Blender 5.3.0) | Tijd |
|---|---|
| VRoid D, alleen de knop, 11 dec (`producten/blender-gewrichten/keuring/2026-12-11-kopersreis.md`) | 170 tot 185 s |
| VRoid D, hele kit met export en 26 pasproeven, 16 dec (`proef/2026-12-16-watertight/verslag.md`) | 236 s |
| Dezelfde D, zelfde aantal vlakken, zelfde uitkomst, `pro-schouder/uitslag/D-voor.json` en `D-na.json` | 804 en 773 s |
| VRoid E en F op 30 cm, hele kit (`proeven/1071-zoom`, `1163-jurk`, `1180-e`) | 577 tot 943 s |
| VRoid E en G, hele kit, 17 dec en later (`kits-eg-opnieuw`, `pro-schouder/uitslag`) | 1.614 tot 2.437 s, dus 27 tot 41 minuten |
| Robot, opname van beeld 6 terwijl er ook gerenderd werd | 600 s |

Dezelfde figuur D liep dus van 4 naar 13 minuten. Oorzaak waarschijnlijk drukte op de computer (GOK; er is niet bij gemeten wat er verder liep). E en G zijn ook echt zwaarder: meer vlakken en meer mislukte pogingen. Een koper met een gedetailleerde avatar denkt na tien minuten dat Blender vastzit. Ik liet deze zin eerder zelf door.
- **Moet, overal waar de zin staat:** `A full figure takes a few minutes, a detailed one 10 minutes or more. Blender can look frozen while it works.`
- **BOOTH:** `全身で数分、細かいモデルでは10分以上かかることがあります。計算中はBlenderが止まったように見えます。` (geen moedertaalcontrole)
- Staat in: `landing.html`, beide Gumroad Pro-teksten, bundel, itch, Superhive, BOOTH, en live in de docs.
- "In seconds", "instantly" en Japanse varianten: nergens gevonden in `teksten/`, `landing.html` en `reeks.json`.

## 2. Click Bind op Mixamo, Meshy en Tripo: V2 heeft gelijk
- **Live fout:** op de bundel staat "we have not tested Mixamo, Meshy or Tripo models with it yet". Op 16 dec zijn vijf figuren met een Mixamo-skelet getest, waaronder een uit Meshy en een uit Tripo (`producten/bind-to-rig/LEESMIJ.md`, tabel "Mixamo, Meshy en Tripo", en `proef/breedte/v023/`).
- **De nieuwe zin klopt:** twee goed; bij drie bleef iets kleins over (riemtasjes, een puntoor, een jasflap). Dat is de stand van 0.2.3, de versie die nu verkocht wordt.
- "Every vertex got a weight" op drie VRoid-figuren: zelfde claim als op de live Click Bind-pagina.
- **Grens:** getest met glTF-bestanden, niet met een echte Mixamo-FBX. "Characters with a Mixamo skeleton" zegt dat goed; maak er nooit "Mixamo downloads" van.

## 3. Bundel
- **B1, moet:** de tijdzin uit deel 1, bij stap 3.
- **B2, moet:** de opname toont geen export. "Steps 3 and 4 with Click Joints Pro." wordt `Step 3 with Click Joints Pro.`
- **B3, moet, licentie:** live staat "one person, your own projects", nu "your own figures". Dat is smaller, en de licentie zou gelijk blijven: `This bundle has the Personal licence: one person, your own projects.` De rest is hetzelfde: niet verkopen, anders Studio plus Click Bind.
- **Garantie: ja.** Woordelijk gelijk: 30 dagen, hele bundel terug.
- **Blender: ja.** 4.2 of nieuwer, voor Pro 4.5 of nieuwer. In 4.2 plaatste Pro 2 van 9 gewrichten op de VRoid (docs).
- **Ter info:** tot en met 26 dec kosten de losse producten samen $28.29 ($13.30 plus $14.99) en de bundel $27. Het voordeel is dan $1.29. Noem dus geen besparing.

## 4. Gratis versie
- **Belooft niets van Pro: ja.** Kogel en pin, Make watertight, Load sample character, de ring, het buigbereik en STL zitten in de gratis code. Scharnieren met stop, Fit test en Figure from rig staan er alleen bij Pro.
- **Blender 4.2 of nieuwer: ja**, zo staat het in het manifest. De raad 4.5 geldt alleen voor Pro; kan bij de Pro-alinea: `For Pro we recommend Blender 4.5 or newer.`
- "Works offline, needs no account": ja, het manifest vraagt alleen toegang tot bestanden. "About 50 clicks" is een telling op papier (GOK) en staat al live.
- Zonder F3 ook het bijschrift weg, zoals V2 zegt.

## 5. Profiel
Ja. 10 delen en 9 gewrichten kloppen met de kit, en "Results vary by model" staat bij Pro.

## 6. Alt-teksten
- F1, F2, 8 en bundel 5: **ja**, naast het beeld gelegd (5 in de oude versie).
- F3: **ja, voorlopig**; na de opname nakijken wat er te zien is.
- Bundel 6: **beter**: `Blender recording: Figure from rig adds the joints to our sample robot, then Exploded view pulls it apart`

# Laatste keuring Gumroad Pro, `gumroad-klaar-met-vroid.html` (V1, 22 dec 15:30 NL)
Verschil gekeurd tussen 5f572137de en c71ad953fb, daarna helemaal gelezen als koper met een eigen VRoid-avatar. Bekeken: 1e, 5, 6, de render van 3 en de lus van 15:09. Eindbeeld 3 en een lus met G bestaan nog niet.

**Akkoord: ja, na M1, M2 en M3.**

## Moet
| # | Wat | Waarom | Zin |
|---|---|---|---|
| M1 | **Ogen en patronen zijn alleen kleur.** De regel "Colors and faces are painted on" is weg, terwijl G nu in het hoofdbeeld staat. | Haar ogen, wimpers en jurkpatroon zijn textuur op de render (`kleur_vroid.py`), geen vorm in de STL. De VRoid-pagina op dortus.com zegt ook "Eyes and face are textures in VRoid, so you paint them after printing". Zonder deze zin koopt iemand op een gezicht dat niet zo uit de printer komt. | In het onderschrift van beeld 2, in plaats van "Colors are for show: STL files carry no color.": `Colors, eyes and clothing patterns are painted on for the pictures: STL files carry no color, so you paint them after printing.` |
| M2 | **De lus toont G niet.** Het onderschrift zegt "with a VRoid sample avatar". | In `bevries/2-1280x720.gif` zitten alleen robot, hond en pop. | Lus met G plaatsen. Komt die niet op tijd, dan: `3D renders of our own dog, robot and artist's mannequin.` en de VRoid uit de alt. M1 moet dan onder de galerijzin (K1). |
| M3 | "It needs two import settings" | De ene is een bestandsnaam wijzigen, geen instelling. Wie twee instellingen zoekt, vindt er een. | `VRoid? Two small steps first: the VRoid guide shows both.` Zelfde link; `#blender` bestaat. |

## Jouw vragen
| Punt | Oordeel | Betere zin of reden |
|---|---|---|
| Alt van 1e | **ja** | Volgorde, figuren en kop kloppen met het beeld. |
| Onderschrift van 3 | **ja** | Klopt met `figuren/vroid-g.log`: 8 gewrichten, 9 delen, nek overgeslagen. Staat het in het beeld zelf, laat "3D render · STL files, no color" er dan bij staan. |
| Label "Blender recording" op 6 als stilbeeld | **ja, kan beter** | Een stilbeeld is geen opname: `Still from a Blender recording`. Zelfde woorden in de tekst: `Still from a Blender recording with our sample robot.` Haal de "1" uit de pil "1 Figure from rig": er is geen stap 2 te zien. |
| "Red means too far" | **ja** | Staat al live op dortus.com, en de code kleurt rood voorbij de grens. |
| "Pose it on your desk" | **ja** | Zegt niet dat wij printten. De FAQ "Can it take any pose?" begrenst het. |

## Verschil
Ja op de rest: rekentijd, 8 gewrichten en vaste nek, "nine-joint VRoid sample", "another VRoid sample figure, not the one in the gallery", en het onderschrift van 5. De korting staat echt aan (code XMAS30, tot en met 26 dec, GEZIEN met curl).

## Als koper: kan
- **K1:** "The gallery shows our own dog and robot..." herhaalt het onderschrift erboven. Gumroad toont geen bijschrift in de galerij, dus zeg daar iets nieuws: `The gallery shows our own dog and robot, with a VRoid sample avatar. Pro placed 8 joints on that avatar and skipped the neck.`
- **K2, rokken:** veel avatars dragen er een, G ook, en de tekst zegt er niets over. Onze eigen VRoid-gids wel. Bij "Check first": `A long skirt or coat over the hips can leave no room for hip joints.`
- **K3, haar van G:** in beeld 3 en 1e loopt een zwarte, rafelige spleet midden in haar pony. Een koper ziet dat als een fout. Geen tekstpunt; laat N4 kijken.

**Zou ik kopen?** Ja, na M1. De demo met mijn eigen model haalt de meeste twijfel weg. Zou ik kopen: 8. Vertrouwen: 9. Droom: 8.

# Keuring `winkelset-site-g.patch` (V1, 22 dec 15:45 NL)
Gelezen: de patch, en de zichtbare tekst rond `vroid-pose.jpg` op alle tien pagina's. Beelden van de gratis kit bekeken op de live site: D heeft donker haar en een schooluniform, G wit haar en een jurk.

**Akkoord: nog niet. De zinnen van V5 kloppen, maar op vier andere pagina's komt G naast een tekst die over D gaat (P1 en P2), en op de twee avatarpagina's staat nergens zichtbaar welk beeld de gratis kit is (P3).**

## Moet
| # | Pagina | Wat er misgaat | Zin |
|---|---|---|---|
| P1 | `ko/avatar/`, `zh-hans/avatar/`, `zh-hant/avatar/` | De patch wijzigt alleen de alt. Direct onder het beeld van G blijft staan: AvatarSample_D, alle 9 gewrichten geplaatst. Dat is dan onwaar voor het grote beeld. | Erachter: KO `포즈를 잡은 이미지는 다른 무료 VRoid 샘플 아바타(CC0)입니다. 관절 9곳 중 8곳이 들어갔고 목은 건너뛰었습니다.` ZH-HANS `摆姿势的图片是另一个免费的 VRoid 示例角色（CC0）：9 个关节中放好 8 个，颈部被跳过。` ZH-HANT `擺姿勢的圖片是另一個免費的 VRoid 範例角色（CC0）：9 個關節中放好 8 個，頸部被略過。` (geen moedertaalcontrole) |
| P2 | `/click-joints/` | Meteen onder G: "On the VRoid sample avatar Pro placed 9 of 9 joints". Lezer denkt dat dit over G gaat. | `On one VRoid sample avatar Pro placed 9 of 9 joints in Blender 5.3. On the posed one above it placed 8 and skipped the neck; results differ per model.` De alt: `a VRoid sample avatar`, niet `the`. |
| P3 | `/avatar/` en `/avatar/vroid-figure/` | Zie hieronder. | Zie hieronder. |

## Welk figuur krijg ik gratis?
**Nu niet zonder twijfel.** De lezer ziet bij G wat het niet is, maar nergens zichtbaar wat het wel is. Op `/avatar/` heet D alleen "Sample D". Op `/avatar/vroid-figure/` staat de kit alleen in de alt van beeld 3, en die ziet niemand; zichtbaar is daar "Colours are illustrative".
| Beeld | Zichtbaar bijschrift |
|---|---|
| D, `/avatar/` beeld 1 (Parts) en `/avatar/vroid-figure/` beeld 3 (Parts) | `Blender render · This is the figure in the free kit · 10 parts, 9 joints` |
| G, op beide pagina's (Pose) | `Blender render · Not the free kit figure: another VRoid sample, 8 joints, colours painted on` |

"Colours painted on" vervangt "Colours are illustrative", dat onder G op `/avatar/` anders verdwijnt. De alt van G op beide pagina's: `Blender render of another VRoid sample avatar, posed on its joints.` "The sample character" laat open welk.
**Kan:** de link "Free sample kit" wordt `Free kit (the dark-haired sample)`. Dan is er geen twijfel meer, ook zonder te bladeren.

## De drie zinnen van V5
| Zin | Oordeel | Beter |
|---|---|---|
| `/avatar/`: "Another VRoid sample avatar (CC0), not the one in the free kit" | **ja, klopt** (mijn zin); met P3 duidelijker | zie P3 |
| `/avatar/vroid-figure/`: "The VRoid sample avatar from the free kit, before and after..." | **ja** | Alleen alt, dus P3 blijft nodig |
| Merch: "On one VRoid sample avatar Pro placed 9 of 9 joints in Blender 5.3, on another 8; on other characters..." | **ja, kan lopender** | `In Blender 5.3 Pro placed 9 of 9 joints on one VRoid sample avatar and 8 on another, where it skipped the neck. On other characters, or in Blender 4.2, more joints can be skipped, so check every joint before you print.` |

## De rest van de patch
- Deelbeeld, creators en de alt-teksten met drie figuren: **ja**, gelijk aan `1e`.
- "ZIP, 0.0 MB" op creators is een plekhouder; `winkelset-site.py klaar` vult de echte grootte in. Alleen nakijken.
- Merch en vroid, "8 of 9 joints placed, the neck skipped", Engels en Japans: **ja**, klopt met `vroid-g.log`.
- Japanse vraag op merch (あるVRoidサンプルアバターで9か所すべて、別の1体では8か所): **ja**, zelfde inhoud; niet door een Japanse lezer bekeken.

## Superhive, zin over de hond
**Ja, neem de zin van V5:** `The dog in our main picture uses arm bone names for its front legs.` Op Superhive staat de hond alleen in het uitgelichte beeld, dus zo weet de lezer welke hond. Hij staat nu nog in de oude vorm in `superhive-product-page.html`, regel 13. Alleen daar gebruiken; op Gumroad en de landing staat de hond in het beeld erboven.

# Nakeuring `winkelset-site-g.patch`, alleen de drie punten (V1, 22 dec 15:45 NL)
**Akkoord: ja, zodra de linktekst van de gratis kit is aangepast (punt 4).**

| # | Punt | Oordeel | Reden of betere zin |
|---|---|---|---|
| 1 | Koreaanse en Chinese pagina's | **ja** | Onder het beeld staat nu dat het een ander figuur is, met 8 van 9 en de nek overgeslagen. Geen moedertaalcontrole. |
| 2 | `/click-joints/`, "On the posed one above it placed 8" | **ja** | Het beeld van G staat er direct boven. |
| 3 | Bijschriften op `/avatar/` en `/avatar/vroid-figure/` | **ja** | Bij D staat "This is the figure in the free kit", bij G "Not the free kit figure". Nu is het zonder twijfel. |
| 4 | "Free kit (the dark-haired sample)" | **nee, mijn fout** | Ik keek alleen naar `figuren-2.jpg`. Op `kit-d.jpg`, waar de link heen gaat, heeft D wit haar, net als G. De zin van V5 is **goed**: `Free kit (the one in school uniform)`. Vest, strik en kniekousen staan op allebei de beelden van D, en G draagt een jurk. Staat op twee plekken in de patch. |
| 5 | "AvatarSample_D" in de alt van het tweede beeld, `/click-joints/vroid/` (EN en JA), KO en ZH | **ja** | Dat beeld is D. "The same avatar" zou nu naar G verwijzen. |

**Kan:** de alt van G op `/click-joints/vroid/` en `/click-joints/merch/` zegt nog "the VRoid sample avatar"; `a VRoid sample avatar` past beter, zoals al op `/click-joints/`.
**Voor de tweede ronde:** `kit-d.jpg` toont D met een korte broek. De kit zelf heeft een rok; dat staat op Gumroad ("The pictures show an earlier version with shorts"). Een nieuw beeld van D in de nieuwe stijl lost ook het haar op.

# Te grote beloftes op dortus.com (V1, 22 dec 16:00 NL)
Gezocht met `git grep` in dortus-site op origin/main (`dd046d5`), alle html, op de belofte zelf en op andere woorden ervoor, ook Japans, Koreaans, Chinees, Duits, Spaans, Frans, Portugees en Indonesisch. Schermbeelden `stap3-avatar.png` en `pro-rig.jpg` bekeken.

## Jouw punten
| # | Punt | Oordeel | Betere zin of reden |
|---|---|---|---|
| 1a | /tt/, alinea en eerste lijstregel van /yt/ | **ja** | "tries to place up to nine joints" en "some joints may be skipped" kloppen; heupen staan er goed in. |
| 1b | /tt/, kop van /yt/ | **ja** | `Turn your rigged character into a figure you can 3D print, with joints that move.` |
| 1c | /tt/, meta description: "a hinge and end stop at every elbow and knee" | **moet ook weg**, V5 heeft hem nog niet | `Turn your rigged character into a figure you can 3D print, with joints that move. Click Joints Pro for Blender tries to place up to nine joints in one click; results vary by model.` |
| 1d | /tt/ en /yt/, lijstregel "The end stop comes from your rig." | **moet**, zelfde fout als in de kop | `<strong>End stops from your rig, if it sets them.</strong> A Limit Rotation constraint sets the angle (30° to 150°). No limit? You get a preset per body part.` |
| 2 | Openingszin op /yt/ naast 1e | **ja** | Past precies: avatar (VRoid), game hero (robot), own design (hond). Mag ook op /tt/. |
| 3 | /ja/avatar/, schermopname | **ja** | Beeld, alt en onderschrift kloppen; dezelfde tekst staat al live op /ja/click-joints/vroid/. Het beeld toont D, het figuur van de gratis kit. |
| | Onderschrift bij `pro-rig.jpg` op /yt/ en /tt/ | **ja** | Het scherm toont 9 gewrichten en Blender 5.3.0. |

## 4. Andere live plekken
**Letterlijk dezelfde belofte: nergens anders.** Wel twee kopieerteksten voor affiliates zonder voorbehoud. Die zijn belangrijk, want anderen plaatsen ze onder hun eigen naam.
| Plek | Nu | Beter |
|---|---|---|
| `click-joints/creators/index.html` r143, "For X or Bluesky" | "cuts it into 3D print parts with joints at the elbows, knees, shoulders, hips and neck, so it can stand on your desk in the pose you choose" | `Made an avatar in VRoid? Click Joints Pro, a Blender add-on, turns it into 3D print parts with up to 9 joints, so you can pose it on your desk. Results vary by model. $19. (affiliate link)` |
| Zelfde pagina, r164, X向け | ひじ・ひざ・肩・股関節・首に関節のある3Dプリント用パーツに分けられます | `VRoidで作ったアバター、机の上に飾ってみませんか？BlenderアドオンのClick Joints Proで、関節付きの3Dプリント用パーツに分けられます（関節は最大9か所、結果はモデルによって違います）。$19。#PR` (geen moedertaalcontrole) |
| Zelfde pagina, onderaan: "The avatar in the images is a VRoid sample model released under CC0." | klopt nog, maar 1e toont er twee figuren bij | `The avatar in the images is a VRoid sample model released under CC0. The dog and the robot are our own.` |
| `click-joints/gids/ai-3d-model-poseable/index.html` r106 | "It places the joints and hinges for you." | Kan: `It places the joints and hinges for you, where there is room.` Verderop staat al dat gewrichten overgeslagen kunnen worden. |

**Nagekeken en goed:** merch, docs, press, de gids "articulated figure" ("where there is room"), de VRM-, VRChat-, MMD- en VTuber-gidsen (daar gaat "every elbow, knee" over botten, niet over gewrichten), de Chinese en Koreaanse avatarpagina's (voorbehoud in dezelfde regel). Duits, Spaans, Frans, Portugees en Indonesisch zeggen "gewrichten aan schouders, hals en heupen", maar noemen ook dat de uitslag per model verschilt en tonen een testfiguur met 7 van 9. `prints` r158 zegt "places the joints ... in one click" zonder voorbehoud, maar linkt naar de pagina waar het staat: kan `Results vary by model.` erachter.

# Belastingzin op de site en laatste verschil Gumroad (V1, 22 dec 16:20 NL)
De sitepatch toegepast op een losse kopie van origin/main (`dd046d5`) en elke zin gelezen naast de knop. Gumroad-teksten: `git diff` van 16:14.

**Akkoord: Gumroad Pro, bundel, profiel en landing: ja. Sitepatch: ja, na punt 1. Beeld 3: nog niet plaatsen.**

## 1. Plek en korting
- **28 van de 29 pagina's: ja.** De zin staat direct onder of naast de koopknop. Home, `/click-joints/`, `/ja/avatar/` en de Duitse, Spaanse, Franse, Portugese en Indonesische pagina hadden al een belastingzin.
- **`/click-bind/`: moet erbij.** De zin staat alleen bij de bundel van $27. Bovenaan staat een koopknop van $14.99 zonder de zin. Zet hem ook onder die eerste knop.
- **Naast de korting: ja.** De zin noemt geen bedrag, dus hij klopt bij $19 en bij de kerstprijs, en ook na 26 dec.
- `/click-joints/press/` is goed: de zin staat vóór de BOOTH-prijzen, die niet via Gumroad lopen.

## 2. Japans, Koreaans en Chinees (geen moedertaalcontrole)
| Taal | Oordeel | Beter |
|---|---|---|
| Japans | **ja, kan duidelijker** | "必要な地域" laat een Japanse lezer denken dat het niet voor Japan geldt. Volgens de broncode heft Gumroad daar wel belasting (DERDEN): `Gumroadの価格は税抜です。日本を含む対象地域では、購入時に税が加算されます。` "Gumroadの" is goed, want BOOTH staat ernaast. |
| Koreaans | **ja, kan duidelijker** | Zelfde punt, Korea staat ook in die lijst: `Gumroad 가격은 세금 별도입니다. 한국을 포함한 해당 지역에서는 결제할 때 세금이 추가됩니다.` |
| Chinees, vereenvoudigd en traditioneel | **ja** | Zelfde inhoud als het Engels. |

## 3. Pro-links met voorgekozen versie
**Ja.** In de hele kopie staat geen Pro-link meer zonder `option=`: 72 keer Personal, 28 keer Studio. Beide waarden zijn gelijk aan die op de live Gumroad-pagina. Alle acht herstelde links kiezen Personal. De twee kooplinks op de merchpagina's kiezen Studio, en dat hoort zo.

## 4. Gumroad-teksten
| Punt | Oordeel | Reden |
|---|---|---|
| Belastingzin op Pro, bundel en landing | **ja** | Direct onder de kortingsregel, en hij blijft staan als de actieregel weggaat. |
| "Not sure it works on your character? Email us your model first..." | **ja** | Staat nu bovenaan. Dat de latere verwijzing naar de demo weg is, is goed: de uitleg zelf staat er nog. |
| Garantie bovenaan de landing vervangen, lager teruggezet | **ja** | "14 days to get your money back" staat ook in de nieuwe regel bovenaan. |
| `option=` in bundel en profiel | **ja** | Personal, juiste waarde. |
| Onderschrift van beeld 2 | **ja** | In de lus van 16:05 zit G nu echt. Mijn eerdere voorwaarde is vervuld. |

## Beeld 3
- **Alt: ja, zodra het beeld er is.** In `drie-uit/3-en-1920x1080.jpg` (16:03) staat drie keer dezelfde houding, uit elkaar getrokken. Dan klopt de alt niet, en de kop "A new pose every day." ook niet. Pas plaatsen met drie echte houdingen.
- **Let op bij het kopiëren:** in `def-proef3-1797949129` en `bevries-test2` heet een beeld ook `3-en-1920x1080.jpg`, maar dat toont hond, G en pop. Waarschijnlijk een proefbestand (GOK).
- **Onderschrift: ja, het blijft kloppen**; het is hetzelfde figuur. Met drie vakken is "here" vaag, dus liever: `VRoid sample avatar. Pro placed 8 joints on it and skipped the neck.`
- **Geen beeld 3 om 17:00?** De tekst kan zonder: beeld 3 staat alleen in de galerij en 1e toont G al.

# Slotkeuring Gumroad Pro voor plaatsing na 17:00 (V1, 22 dec 16:25 NL)
Gelezen: `gumroad-klaar-met-vroid.html` van 16:19 (commit edd9de0b96), helemaal. Bekeken in de map `winkel/`: 1e, 2, 4, 6 en 7 (16:05 tot 16:11).

**Akkoord: ja, met één zin anders. Diezelfde zin klopt met en zonder beeld 3, dus er is geen tweede versie nodig.**

| Plek | Nu | Wordt |
|---|---|---|
| Onder "You know them. Now hold them." | "The gallery shows our own dog and robot, with a VRoid sample avatar. Pro placed 8 joints on that avatar and skipped the neck." | `The gallery shows our own dog, robot and artist's mannequin, with a VRoid sample avatar. Pro placed 8 joints on that avatar and skipped the neck.` |

- **Waarom zonder beeld 3 ook goed:** G staat al in 1e en in de lus. De tekst noemt nergens drie houdingen, en "the one in the gallery" (twee keer) blijft waar.
- **Beelden en tekst passen:** het haar van G is heel, op 6 staat "Still from a Blender recording" zonder de losse "1", en 7 is nu Before en After.
- **Alt van 7:** `3D render: our sample robot in one piece, and next to it the same robot in ten parts. Text: One robot. Ten STL parts.`
- **Beeld 3:** alleen met drie echt verschillende houdingen. De versie van 16:03 toonde er drie keer dezelfde.

**De rest**
| Bestand | Oordeel |
|---|---|
| Bundel, profiel | **ja**, ongewijzigd sinds mijn keuring van 16:20 |
| Gratis versie | **ja**, de belastingzin staat bij Pro, waar hij hoort |
| Landing | **ja, maar niet zonder beeld 3 bouwen.** `vul_in.py` kiest de VRoid-tekst alleen als de link van beeld 3 is ingevuld. Zonder 3 komt de tekst zonder VRoid op de pagina, terwijl G in 1e en de lus staat. |

# Live-controle Gumroad Pro (V1, 22 dec 16:54 NL; pagina live sinds 16:48)
GEZIEN met curl, geen browser, geen kassa.
- **Tekst: ja.** 57 van 57 alinea's gelijk aan `gumroad-def/gumroad-klaar-met-vroid.html`. Alle 11 links gelijk; de webadressen geven 200, de ankers bestaan. Het YouTube-filmpje bestaat en het citaat van Digital Production klopt letterlijk.
- **Beelden: ja.** Zes covers, vier beelden in de tekst en de tegel zijn de bevroren beelden, alleen kleiner opgeslagen door Gumroad.

## Twee verbeteringen buiten de set
| Plek | Nu | Probleem | Wordt |
|---|---|---|---|
| Summary | "...ball joints, and hinges that stop where your rig stops..." | Klopt alleen als de rig een limiet heeft; anders gebruikt Pro een vaste stand. Er staat ook niet dat het per model verschilt. | `Your VRoid, VRChat or Mixamo character as a poseable figure you can 3D print. This Blender add-on reads the rig and places the joints in one click. Results vary by model. No Blender experience needed.` |
| Optie Personal | "...(not for sale). Planning to sell what you make? Studio is $34.30 through Dec 26, $21 more than Personal. Upgrading later costs $30..." | "Not for sale" leest alsof Personal niet te koop is. Drie bedragen op het keuzemoment maken twijfel, en de zin verloopt op 26 dec. | `For one person and your own figures. Please do not sell the STLs, prints or figures you make with it. Want to sell later? Upgrade to Studio for $30.` |
De optietekst van Studio, de prijzen ($13.30 en $34.30) en de eigenschappen spreken de tekst niet tegen.

## Script `winkelset-controle-gumroad.py live`
Vergelijkt nu op maat en pixelverschil (gemiddeld hooguit 2 van 255); GIF's op totale duur, eerste beeld en het beeld halverwege. **Extra grens:** het slechtste van 32 x 18 vakjes, hooguit 12. Zonder die grens kwam het oude beeld 6 met de pil "2 Exploded view" er gewoon door (gemiddeld 1,5). Gumroad zelf geeft 0,9 tot 1,2 en 5.
- Echte pagina: GOED, uitgang 0. Tegenproef met vijf verkeerde beelden: zes keer FOUT (een ervan staat op twee plekken), uitgang 1.

# Keuring familie op Gumroad: Click Cuts, Click Bind, zwaard, VRoid-figuur (V1, 22 dec 17:35 NL)
Gelegd naast de live teksten (curl), `producten/` en de live Pro-pagina. Alle links geven 200, behalve het testblok op Printables: 403 met curl, de plaatsing staat wel in `geplaatst.md`.
| Tekst | Oordeel | Vervangen |
|---|---|---|
| Click Cuts | **ja, na 1 en 2** | 1. Belastingzin van de eerste regel naar onder de alinea "Click Cuts is a Blender add-on...", zoals bij de bundel: de droom staat dan bovenaan. 2. De vraag over "acquire(): cookie doesn't exist!" weg: hij staat in de gids en maakt een koper bang voor een fout die hij nog niet heeft. |
| Click Bind | **ja, na 1 en 2** | 1. Belastingzin verplaatsen, zelfde als bij Click Cuts. 2. "Automatic Weights left all 25,152 vertices without weights" geldt alleen met Bone Dir op Temperance; met de standaard-import waren het er 17.575 (`producten/bind-to-rig/LEESMIJ.md`). Wordt: `We imported a VRoid sample avatar with Bone Dir set to Temperance, removed its weights and tried both in Blender 5.3. Automatic Weights left all 25,152 vertices without weights.` |
| Zwaard | **ja** | Licentie CC BY 4.0 staat in `producten/blender-splitser/voorbeeld-zwaard/README.txt`. |
| VRoid-figuur | **ja, na 1** | 1. Heupen: Pro zegt over hetzelfde figuur "up to about 55°", hier staat 60°. Wordt: `<strong>Hips:</strong> hinges that swing the leg forward, about 55° to 60°.` Zolang het oude paarse beeld er staat, moet de zin over de korte broek erbij. |

**`gumroad-familie.md`: ja**, Summary's, opties en kenmerken. Titels: figuur ja; zwaard liever `Free Cosplay Sword STL: full-size, to 3D print`, want "cosplay sword" blijft dan bij elkaar staan. Pro-titel laten.
**Koppen:** "Make it life-size." ja · "A full-size sword. Free STL." ja · "An anime figure you can pose." ja · "Pose your character." nee: dat belooft hetzelfde als Pro. Wordt `The arm finally follows.`, past bij Before en After en bij de eerste kop.
