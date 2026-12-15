# Keuring eerlijk extra winkelbeeld Pro (grijze uitvoer, hoofd en bovenlijf), di 15 dec 2026, keurder-eerlijk-hoofd
Wat ik keurde: `commercie/plaatsrij/2026-12-16-eerlijk-hoofd.md` en de 5 beelden in `commercie/plaatsrij/eerlijk-hoofd/` (ja 1200x1200, ja 1920x1080, en 1920x1080, en 2400x1200, en 1200x1200), recept `commercie/filmpjes/recept/eerlijk_hoofd.py`, bouwlog `dortus-uitgaven/recept-video/eerlijk-hoofd/bouw-1229.log` en `render*.log`. Elk beeld met Read bekeken, uitsneden van gezicht, nek en schouders en een 72 px-thumbnail gemaakt. Vergeleken met de 5 live BOOTH-beelden van 9296907 (curl 15 dec ±20:45 NL) en de live BOOTH-tekst (blok 正直に).
Akkoord: ja (na nakeuring 15 dec, zie onderaan; eerste keuring was nee op M1)

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Alleen de 10 delen van Pro, één grijs materiaal, `use_smooth` uit en Smooth by Angle weg, geen ogen, geen pose: het recept doet precies wat de kaart zegt. "No paint, flat shading" klopt. | Feit (recept gelezen, render-log noemt 10 delen `Body head` t/m `Body torso`) | hoog | |
| A2 | 9 mm klopt: render-log `[eerlijk] uit elkaar 9.0 mm`; alleen `location` verschoven, de vorm van de delen niet. | Feit | hoog | |
| A3 | 30 cm klopt: bouwlog `hoogte 303.4 mm`, kaart CJ_HOOGTE 300. VRoid-voorbeeldavatar CC0 (AvatarSample_D): DERDEN, VRoid geeft de voorbeeldavatars vrij onder CC0. | Feit / DERDEN | hoog | |
| A4 | Versie 1.2.29: de zip staat in `dortus-uitgaven/click-joints-pro-1.2.29/` en is de nieuwste map, maar de bouwlog zelf noemt de versie niet (alleen `Pro geladen: True`, bestandsnaam bouw-1229). | Feit dat de log het niet noemt; versie zelf waarschijnlijk goed | midden | Volgende bouw: versie uit `bl_info` in de log printen. Geen blokkade. |
| A5 | Het gezicht is zo ruw als de STL: ringen rond de ogen (de VRoid-ogen als lagen, na de voxels), gerafelde haarpunten, gaatjes en deukjes in de kraag die aan het hoofddeel vastzit, een gescheurde strik op de romp. Bouwlog: `Voxel raised to 0.51 mm`, `29 loose bits ... left out (thin hair strands)`. Dit is wat een koper krijgt; niets is mooier gemaakt. | Feit (uitsnede gezicht en nek met Read bekeken) | hoog | |
| A6 | "Head and arms pulled 9 mm out to show the ball joints": bij de schouders zie je kogelsteel en kom goed. Bij de nek zie je alleen een dun steeltje onder de kraag; de kogel zelf zit in het hoofddeel en is niet te zien. | Feit | hoog | Kan: "to show the joints" / 「関節が見えるよう」 (de Japanse tekst zegt al 関節, dus alleen het Engels). |
| A7 | Ellebogen: de scharnieren zijn klein maar zichtbaar (op 1200 px links en rechts, op 16:9 alleen rechts en half). Knieën en heupen buiten beeld; prima voor een hoofdbeeld van hoofd en bovenlijf. | Feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen bewering dat wij printten, geen "not print tested", geen AI in beeld of tekst. "Blender render of the exported parts" en 「書き出したパーツのBlenderレンダー」 zeggen eerlijk wat het is. | Feit | hoog | 5 |
| B2 | Klopt met de live BOOTH-tekst (blok 正直に: 「顔・目・髪の毛先は元のモデルより粗く」, 「約0.5 mmの…ボクセル」, 「STLに色は付きません」). Dit beeld is daar het bewijs bij. | Feit (curl booth.pm/ja/items/9296907) | hoog | 5 |
| B3 | Geen persoonsgegevens; `check.py`: "Controle openbare repo: OK". | Feit | hoog | 2 |
| B4 | Het label zegt "Actual Pro output", maar het hoofd is 9 mm verschoven. Dat staat er eerlijk onder, dus het mag. | Feit | hoog | 5 |

## Deel C: zou een koper het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | **Het grootste risico.** Een koper die net de gekleurde figuur op het bureau zag, ziet hier ringen om de ogen, gaatjes in de kraag en een gescheurde strik, zonder uitleg in beeld. Het label zegt "actual output", dus hij denkt: "het programma maakt kapotte delen". De oorzaak staat alleen in de BOOTH-tekst, niet op Gumroad- of Superhive-beelden, en niemand leest die tekst naast het beeld. | Eén regel in de uitleg: EN "Face, eyes and hair tips come out rougher: Make watertight rebuilds the model from ~0.5 mm blocks." / JA 「顔・目・髪の毛先は粗くなります（約0.5 mmのブロックで形を作り直すため）。」 Dezelfde woorden als het blok 正直に, dus niets nieuws beloven. Dan is het een uitgelegde keuze in plaats van een fout. | klein |
| C2 | 72 px-thumbnail: een grijze figuur met armen uit en een lichte balk; het label is daar niet te lezen (dat hoeft niet). Wel te herkennen als "de grijze versie", en dat is genoeg. Op 1024 px (BOOTH) is de kleine tekst ±20 px hoog, nog leesbaar. | | |
| C3 | Op 16:9 (ja en en 1920x1080) en 2400x1200 loopt de rechterarm het beeld uit en zit de figuur tegen de rechterrand; links is veel lege ruimte. Geen overlap van tekst en figuur, de linkerhand stopt vóór de tekst. Leest als een uitsnede, niet als fout. | Camera iets naar links (SHIFT_X kleiner) zodat de rechterelleboog nog in beeld is. | klein |
| C4 | Op 1200x1200 dekt de donkere band de borst af; hoofd, nek en beide schouderkogels blijven vrij. Goede keuze. | | |
| C5 | Japans natuurlijk: 「Proの実際の出力（色なし）」, 「関節が見えるよう、頭と腕を9 mm離しています。」, 「色はフィラメントや塗装で付けます。」 Correct en gewoon. | | |
| C6 | Licht en opmaak zijn rustig en net (AgX, drie lampen, donkere achtergrond, zelfde lettertype als de andere winkelbeelden). Het voelt als een eerlijke "zo ziet de STL eruit"-plaat, niet als goedkoop. | | |

### Plek per winkel (advies)
- **BOOTH: derde, direct na beeld 2** (de paarse voor/na "VRoid アバター → Pro が作るフィギュア"), niet tweede. Beeld 2 toont ook een gekleurde figuur als "wat Pro maakt"; daar meteen de grijze uitvoer achter zetten is de eerlijke correctie op precies die belofte, en de volgorde droom, wat het doet, wat je echt krijgt leest logisch. Derde zit nog binnen de 2 tot 3 beelden die BOOTH-kopers bekijken. Gebruik de 1200x1200 (zelfde maat als beeld 1 en 2, past in het raster).
- **Gumroad: tweede** is goed (er is daar geen voor/na-beeld vooraan dat dezelfde rol heeft; als dat er wel is: direct erachter, zelfde reden).
- **Superhive: achteraan** is goed; Blender-kopers kennen grijze voxelmeshes. Wel met de uitlegregel uit C1, want juist zij zoomen in op de gaatjes.
- Hoofdbeeld nergens vervangen: eens.

## Deel C: is het goed genoeg?
Lat: een eerlijk "actual output"-beeld, vergeleken met wat concurrenten op BOOTH doen. Merge Armatures Tool (6551022, 2.718 スキ) laat een kaal Blender-scherm voor/na zien en schrijft eerlijk wat niet getest is; Bone & Weight Splitter (6762014) idem een kaal Blender-voor/na. Dit beeld is netter belicht en beter opgemaakt dan die twee, en eerlijker over de ruwheid.

| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Netter dan de kale Blender-schermen van Merge Armatures (booth.pm/ja/items/6551022) en Bone & Weight Splitter (booth.pm/ja/items/6762014); rustig licht, duidelijk label. De rand-uitsnede op 16:9 (C3) kost niets wezenlijks. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 7 | De ringen om de ogen en de gaatjes in de kraag zien eruit als een fout van het programma zolang er in beeld niet staat waarom (C1). Merge Armatures zegt in gewone woorden wat de grens is; dit beeld toont de grens maar noemt hem niet. Lost op met moet-punt M1. |
| Zou Thijs er trots op zijn? | 8 | Het haalt de leugen uit de winkel (regel 5) zonder de droom weg te halen, en klopt met bouwlog en BOOTH-tekst. |

## Moet (blokkeert akkoord)
- **M1** (C1): voeg in alle 5 beelden één uitlegregel toe over de ruwheid, met de woorden van het BOOTH-blok 正直に, bijv. EN "Face, eyes and hair tips come out rougher: Make watertight rebuilds the model from ~0.5 mm blocks." / JA 「顔・目・髪の毛先は粗くなります（約0.5 mmのブロックで形を作り直すため）。」 Controleer daarna op 1024 px dat de tekst leesbaar blijft en niet over de figuur valt.

## Kan (mag later)
- K1 (A6): Engels "to show the ball joints" wordt "to show the joints" (de nekkogel is niet te zien).
- K2 (C3): op de 16:9- en 2:1-beelden de camera iets naar links, zodat de rechterelleboog in beeld blijft.
- K3 (A4): bij een volgende bouw de Pro-versie in de bouwlog printen.
- K4: plaats op BOOTH als derde (na de voor/na), zie advies hierboven.

Na M1 nakeuren alleen op M1 (tekst klopt met BOOTH, leesbaar op 1024 px, geen overlap).

## Nakeuring (15 dec 2026, keurder-eerlijk-hoofd, alleen M1 plus K1 en K2)
Bekeken met Read: de 5 versies op 1024 px (`dortus-uitgaven/recept-video/eerlijk-hoofd/k1024-*.jpg`). De beelden in `commercie/plaatsrij/eerlijk-hoofd/` zijn opnieuw opgeslagen, want de bestanden zijn groter dan bij de eerste keuring.
Akkoord: ja

| # | Punt | Uitslag |
|---|---|---|
| M1 | Uitlegregel over de ruwheid in alle 5 beelden | Opgelost. EN "Face, eyes and hair tips come out rougher: / Make watertight rebuilds the model from ~0.5 mm blocks." en JA 「顔・目・髪の毛先は粗くなります／（約0.5 mmのブロックで形を作り直すため）。」 zeggen hetzelfde als het BOOTH-blok 正直に (0,5 mm, voxelblokken, gezicht, ogen en haarpunten). Niets nieuws beloofd. Op 1024 px leesbaar; het Japans op 16:9 is het kleinst (±13 px), maar nog te lezen. Geen overlap: op de vierkante beelden staat de tekst in de donkere band, op de brede beelden links onder de linkerhand. |
| K1 | "to show the joints" | Opgelost in alle 3 Engelse beelden. |
| K2 | Rechterelleboog in beeld op 16:9 en 2:1 | Opgelost. Het scharnier van de rechterelleboog en de onderarm staan nu in beeld; alleen de rechterhand valt op de rand. De figuur staat meer in het midden. |

| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Zoals bij de eerste keuring; door de nieuwe uitsnede zijn de brede beelden beter in balans. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | De ruwheid staat nu in beeld uitgelegd als gevolg van Make watertight, dus het leest als eerlijke uitvoer en niet als fout (zoals Merge Armatures zijn grens noemt). |
| Zou Thijs er trots op zijn? | 8 | Eerlijk, klopt met bouwlog en BOOTH-tekst, en de droom blijft voorop. |

Kan (blijft staan): gebruik op BOOTH de 1200x1200. Daar is het Japans groter dan op 16:9. Zet het beeld als derde, na het voor/na-beeld (staat al op de kaart).
