# Keuring eerlijke zinnen Click Bind na posetest, 16 dec 2026, keurder (rol Daan)
Wat ik keurde: `commercie/plaatsrij/2026-12-16-click-bind-eerlijk.md`, de werkkopie van `gumroad.md`, `superhive.md`, `booth.md` in deze map, en `git diff` van `dortus-site/click-bind/index.html` (nog niet live) naast https://dortus.com/click-bind/ (curl, 16 dec). Getoetst aan `organisatie/codex/click-bind/breedtetest.md` en zelf bekeken: D.jpg, E.jpg, F.jpg, Knight.jpg, Mage.jpg.
Akkoord: nee (één kleine moet: de woorden "again" en "needed", zie onder; na die fix mag het zonder nieuwe volledige keuring door)

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | "On three VRoid sample avatars where Blender failed": klopt. D, E en F gaven alle drie de Bone Heat-fout en lieten 23.024, 11.619 en 9.822 punten leeg (tabel breedtetest). | feit | hoog | tabel in breedtetest.md |
| 2 | "the raised arm and the bent knee followed the rig **again** with Click Bind": klopt alleen volledig voor D. In D.jpg blijft bij Automatic Weights de arm in T-pose en het been recht; Click Bind brengt beide terug. In E.jpg en F.jpg gaat de arm bij Automatic Weights **ook** omhoog en buigt de knie ook; daar zit het verschil in de kapotte schoen en de lege punten, niet in arm en knie. "Again" (en in het Japans "動くようになりました") laat een koper denken dat Blender bij alle drie arm en knie stil liet. Dat is te veel gezegd. | feit (eigen blik op de renders) | hoog | E.jpg en F.jpg, middelste kolom |
| 3 | "skirts, sleeves and shoes still **needed** a check and some weight painting": wij hebben niets bijgeschilderd, de test stopte bij de render. Verleden tijd klinkt als een gedane handeling. Inhoud klopt wel: rok volgt minder (D, E, F), schoen trekt uit tot een punt (E, F). Mouwen zijn eerder het goede nieuws (E: "losse mouw volgt de arm"); schouders noemt breedtetest wel als controlepunt. | feit | hoog | breedtetest, secties D, E, F |
| 4 | "not made for low-poly characters built from separate rigid pieces (like KayKit kits)": klopt en is nodig. Alle 6 KayKit-figuren fout; in Knight.jpg en Mage.jpg zie ik bij Click Bind de hand als spitse punten naast het hoofd en de jas/riem die bij de knie omhoog trekt. | feit | hoog | Knight.jpg, Mage.jpg |
| 5 | "...or scanned statues: there, armor, tunics and hands often follow the wrong bone": voor KayKit dekt dit het beeld (hand, jas, riem). Voor de scans niet: het Monster bewoog helemaal niet (1 van 11 botten), bij de danseres rekt hals en bovenlijf. "Armor" zie ik in de renders niet duidelijk terug; het zijn riem, jas, gewaad en mantel. Dat "verkeerd bot" de oorzaak is, is in breedtetest een vermoeden ("mogelijke oorzaak"). | feit (beeld) / vermoeden (oorzaak) | midden | Scan.jpg, Dancer.jpg; breedtetest "Wat ik eerst zou veranderen" |
| 6 | "We have not tested real Mixamo, Meshy or Tripo characters": eerlijk, en terecht omdat F een eigen FBX-export met mixamorig-namen is. Nergens in de teksten wordt F een Mixamo-personage genoemd. Goed. "Real" is wel een vreemd woord voor een koper die F niet kent. | feit | hoog | breedtetest, werkwijze, punt F |
| 7 | Oude belofte "ten more free characters ... every vertex got a weight; we have not checked their poses yet" is weg uit alle drie bronteksten en uit de werkkopie van de site. Live staat hij nog (regel 168 via curl), dat is verwacht tot de maker live zet. | feit | hoog | curl dortus.com/click-bind/ na live zetten |
| 8 | Nog leunend op oud cijfer: Gumroad, Superhive, BOOTH (ook de Engelse samenvatting) en de site zeggen "25,152 vertices without weights" voor D. De nieuwere posetest telde 23.024 en zegt: "Gebruik het aantal uit de getoonde proef." Beide zijn gemeten (avatar-meting.json tegen breedte), dus geen onwaarheid, maar wie D.jpg ernaast ziet, ziet 23.024. | feit | hoog | avatar-meting.json tegen breedtetest |
| 9 | Voor wie het wel is: Gumroad "When it helps" en Superhive tweede alinea zeggen nu helder "characters like VRoid avatars, with layered clothing, overlapping surfaces or open edges". BOOTH こんな人に idem. Een koper snapt nu wie de doelgroep is. Superhive-titel "Automatic weights for messy Blender characters" is breed, maar de tekst eronder trekt het recht. | feit | midden | lezen als koper |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen "8 van 13 fout" als verkoopzin; het nee staat als "not made for". Goed. | feit | hoog | opdracht, droom voorop |
| 2 | Elk getal (three, raised arm, bent knee) is herleidbaar naar breedtetest; zie wel A2 voor de strekking. | feit | hoog | regel 5 |
| 3 | Geen persoonsgegevens, geen AI in titels, geen "we printed". | feit | hoog | regel 2 en 5 |
| 4 | Op de site staat de KayKit-zin nu twee keer bijna gelijk ("Where it still needs your hand" en FAQ). Niet fout, wel herhaling. | feit | hoog | stijl |
| 5 | Japans: grotendeels natuurlijk leesbaar. Drie dingen stroef: "ローポリの硬いキャラ" (硬い klinkt als een stijve persoon; beter "パーツが分かれたローポリキャラ"), "3Dスキャンの像" (beter "3Dスキャンした彫像"), en "実際のMixamo" ("実際の" is in het Japans vreemd zonder context; gewoon weglaten). "動くようになりました" heeft hetzelfde probleem als "again" (A2). | feit | midden | opdracht: natuurlijk Japans |

## Deel C: zou een koper het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De FAQ opent nu met wat het wel is ("made for anime-style characters like VRoid avatars"). Dat geeft een VRoid-maker vertrouwen. | zo laten | klein |
| 2 | De FAQ-alinea is lang voor een FAQ (5 zinnen). | korter: één zin voor wie, één voor wat je nog nakijkt, één voor wat niet | klein |
| 3 | Een koper met een KayKit-achtig figuur weet nu dat hij niet moet kopen: dat scheelt refunds. | zo laten | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Eerlijker en duidelijker dan SkinKit (booth.pm/ja/items/9078933) over waar het niet werkt; de doelgroep staat er nu. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Als VRoid-maker met Bone Heat-fout ja; ik weet wat ik moet nakijken. |
| Zou Thijs er trots op zijn? | 7 | Eén woord ("again") zegt meer dan E en F laten zien; dat is precies het soort kleine overdrijving dat regel 5 verbiedt. Na de fix een 8. |

## Moet (blokkeert akkoord)
1. **"again" en "needed" eruit, in alle vier de plekken (Gumroad, Superhive, BOOTH, site).** Voorstel Engels: "On three VRoid sample avatars where Blender's Automatic Weights failed and left thousands of vertices without weight, Click Bind weighted every vertex and the raised arm and bent knee followed the rig. On one of them, Blender had left the arm and leg completely still. Check skirts, shoes and shoulders; you may still need some weight painting." Japans: "VRoidのサンプルアバター3体では、「自動のウェイトで」が失敗して数千の頂点にウェイトが入りませんでしたが、Click Bind ではすべての頂点にウェイトが入り、上げた腕と曲げたひざがリグについて動きました。スカート、靴、肩は確認して、必要ならウェイトを手で直してください". De bouwer mag eigen woorden kiezen, zolang niet staat of gesuggereerd wordt dat Blender bij alle drie arm en knie stil liet.

## Kan (mag later)
1. Scans: "or scanned statues" los zetten van "follow the wrong bone", bv. "...like KayKit kits: hands near the head stretch and coats bend at the knee. Scanned statues are not a fit either." "Armor" vervangen door "belts, coats".
2. "real" weglaten in "We have not tested real Mixamo..." (Engels) en "実際の" (Japans).
3. Japans: "パーツが分かれたローポリキャラ（KayKitなどのキャラクターキット）や、3Dスキャンした彫像には向いていません".
4. 25,152 tegen 23.024 voor D gelijk trekken in alle teksten en de site (breedtetest zegt: het getal van de getoonde proef). Kleine wijziging, maar dan ook de beelden checken die het getal tonen.
5. Op de site de KayKit-zin maar één keer (FAQ of grenzen-sectie), niet twee keer.

## Nakeuring 16 dec, keurder (rol Daan)
Wat ik keurde: de nieuwe zinnen in `gumroad.md`, `superhive.md`, `booth.md`, de plakkaart `commercie/plaatsrij/2026-12-16-click-bind-eerlijk.md` en de werkkopie van `dortus-site/click-bind/index.html` (grep op de gewijzigde regels).
Akkoord: ja

| # | Punt | Uitslag |
|---|---|---|
| Moet 1 | "again" en "needed" weg | Op alle vijf plekken gelijk. De zin zegt nu wat bij D, E en F echt gebeurde: Bone Heat-fout met duizenden lege punten, Click Bind gaf elk punt gewicht, arm en knie volgden. Het stuk "check ... you may still need some weight painting" belooft niets wat we niet deden. Japans volgt hetzelfde. Opgelost. |
| Kan 1 | KayKit en scans apart | "hands near the head stretch and coats bend at the knee" klopt met Knight.jpg en Mage.jpg; "Scanned statues are not a fit either" claimt geen oorzaak meer. Goed. |
| Kan 2 | "real" en 実際の | Weg. Goed. |
| Kan 3 | Japans ローポリキャラ | Natuurlijk. Klein puntje (mag later): "コートがひざで曲がったりします" kan preciezer als "コートのすそがひざのところで引っぱられたりします"; niet blokkerend. |
| Kan 4 | 25,152 tegen 23,024 | Blijft staan. Akkoord: het is een eigen gemeten getal (avatar-meting.json) en het staat zo in de winkelbeelden; geen onwaarheid. |
| Kan 5 | KayKit-zin één keer op de site | Alleen nog in de FAQ. Goed. |

Cijfers: niveau van de winkel 8, zelf kopen 8, Thijs trots 8.
