# Keuring Japanse gids "VRoidフィギュアの作り方（pixivFACTORY終了後）", za 12 dec 2026, aparte keurder
Wat ik keurde: dortus-site, nieuw bestand `ja/avatar/gids/vroid-figure-after-pixivfactory/index.html` (nog niet live), plus de diff in `ja/avatar/index.html` (1 regel) en `sitemap.xml` (1 regel). Schermafdrukken lokaal-ja-pixivfactory.png en -mobiel.png bekeken, plus eigen mobiele opname via headless Chrome.
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | pixivFACTORY-bewering klopt. Headless Chrome --dump-dom van factory.pixiv.net/archive/vroid toont twee keer 「※ このサービスは終了しました」; de dienst was: FVP uit VRoid Studio exporteren, uploaden, bestellen, 10/12/15 cm, kleur (UV-inkjet hars), vanaf ¥9,900. De zin op onze pagina ("VRoid Studioから3Dプリント用のデータを書き出して注文できた…") beschrijft dat juist. Bronlink staat erbij met datum. | Feit | hoog | |
| A2 | Eerlijk over wat wij zijn: 「私たちは印刷サービスではありません…代わりにはなりません」 staat meteen onder de pixivFACTORY-alinea. Geen belofte dat wij printten of dat het klikt; bijschrift zegt 「プリントした写真ではありません」. | Feit | hoog | |
| A3 | Volgorde volgens opdracht: droom (lede), gratis kit BOOTH 9318023 bovenaan in een kader, dan de weg VRM, Blender, Click Joints Pro, STL, zelf printen of printdienst; Pro BOOTH 9296907 ¥3,000 en Gumroad $19 onderaan. | Feit | hoog | |
| A4 | Kitgegevens kloppen met BOOTH 9318023.json: CC0, 30 cm, 10 parts, 9 gewrichten, STL, ¥0, rok korter dan het origineel. | Feit | hoog | |
| A5 | Stappen 2 t/m 6 komen bijna woordelijk overeen met de Pro-tekst op BOOTH 9296907 (glb-truc, Bone Dir Temperance, S-toets naar ~30 cm en Dimensions Z, Check mesh/Make watertight, Figure from rig met lijst, Export STL/3MF mm). Bijschrift is gelijk aan de gekeurde gids vroid-figure-3d-print (1.2.21, 0 tot 135, 0 tot 60, ±20). "Stopper-hinge en Figure from rig alleen Pro" klopt met BOOTH. | Feit | hoog | |
| A6 | Beelden: alleen media/results/vroid-{front,exploded,joints}.jpg; in de nep-rok-check staan die als "nee". Zelf bekeken (exploded): echte delen met de korte rok die ook in de tekst genoemd wordt, geen donkere band. Geen AI-beeld. | Feit | hoog | |
| A7 | Geen v1.3-functies genoemd. Fit test strip en Make watertight bestaan in 1.2.24 (BOOTH). | Feit | hoog | |
| A8 | Alle links naar buiten hebben utm_source=ja-vroid-gids (BOOTH kit x2, BOOTH Pro x2, Gumroad, extensions). Alleen de bronlink naar pixiv heeft er geen; dat is juist goed (bron, nofollow). | Feit | hoog | |
| A9 | Sitemap is geldige XML en bevat de nieuwe URL; /ja/avatar/ linkt ernaar. | Feit | hoog | |
| A10 | Mobiel (390): zowel jullie opname als de mijne zijn rechts afgesneden, maar de al gekeurde gids vroid-figure-3d-print wordt op precies dezelfde manier afgesneden. Waarschijnlijk de minimale vensterbreedte van headless Chrome op Windows, geen fout van deze pagina. | Vermoeden | midden | Eén keer op een echte telefoon of met DevTools-apparaatmodus bekijken na live zetten |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen persoonsgegevens (geen mailadres op de pagina). | Feit | hoog | 2 |
| B2 | Merkrecht: pixivFACTORY alleen beschrijvend genoemd (wat er gebeurd is), geen logo, geen schijn van samenwerking; voettekst noemt pixivFACTORY als merk van pixiv en zegt dat Dortus er niets mee te maken heeft; pagina zegt zelf dat wij geen vervanging zijn. Risico laag. | Feit | hoog | 5 |
| B3 | Geen AI in titels of beelden; geen "wij printten"; "not print tested" komt niet voor. | Feit | hoog | 5 |
| B4 | Kannibalisatie met vroid-figure-3d-print: beide gaan over VRoid naar figuur, maar de oude mikt op "VRoid 3Dプリント 方法" (statisch en beweegbaar, Blender-voorbereiding), de nieuwe op "pixivFACTORY 代わり / 終了" en een korte route met de kit. De nieuwe linkt naar de oude; canonical op beide naar zichzelf. Acceptabel; zie Kan 3. | Vermoeden | midden | Search Console na 2 tot 4 weken: welke van de twee krijgt de query 「VRoid フィギュア 作り方」 |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Iemand die net ontdekt dat pixivFACTORY stopte, heeft meestal geen printer. De pagina zegt "STLを受け付ける3Dプリントサービス" maar noemt er geen. | Eén of twee bestaande Japanse diensten noemen die STL aannemen (eerst met curl nagaan of ze nog werken), met de eerlijke zin dat het dan geen kleur heeft en dat de prijs per dienst verschilt. | klein |
| C2 | pixivFACTORY maakte een vaste pose-figuur van 10 tot 15 cm in kleur. Deze pagina biedt alleen de beweegbare weg van ~30 cm. | Een zin: wil je een vaste pose, dan kan dat ook (link naar #statue in de oude gids, of Make figurine in Pro, bestaat in 1.2.24). En noem het maatverschil: daar 10 tot 15 cm, hier ~30 cm omdat ellebogen ruimte nodig hebben. | klein |
| C3 | Boven de vouw geen beeld; de droom staat er alleen in tekst. | Eén van de drie renders (of de kitfoto van BOOTH) naast of onder het kitkader. | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Zelfde sjabloon en beelden als de gekeurde gids vroid-figure-3d-print; schoon, leesbaar Japans, duidelijk kitkader. Vergeleken met de archiefpagina van pixivFACTORY zelf (foto's van echte figuren) mist een sterk beeld bovenaan (C3). |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Ik zou de gratis kit pakken: eerlijk, concreet, stappen kloppen met de winkel. |
| Zou Thijs er trots op zijn? | 8 | Eerlijk over pixivFACTORY en over wat wij niet zijn, droom eerst, geen overdrijving. |

Japans: natuurlijk en beleefd (です/ます), de lede in gewone vorm is een bewuste droomstijl die ook in de gekeurde BOOTH-tekst staat. Geen vertaalgevoel gevonden in koppen of stappen. Kleine stijlpunten hieronder bij Kan.

## Moet (blokkeert akkoord)
Geen.

## Kan (mag later)
1. C1: een of twee STL-printdiensten noemen (na curl-check), met utm.
2. C2: vaste pose als optie en het maatverschil met pixivFACTORY (10 tot 15 cm tegen ~30 cm) noemen.
3. Terug-link vanuit de oude gids vroid-figure-3d-print naar deze pagina (één regel, bv. in de lede: 「pixivFACTORYのサービス終了後に探している方は…」), zodat Google de twee als verschillende onderwerpen ziet.
4. Preciezer benoemen: kop en de regel op /ja/avatar/ zeggen 「pixivFACTORYのVRoidフィギュア」; de dienst heette op de bron 「pixivFACTORY 3Dプリントサービス」 (VRoid Studio). Bv. 「pixivFACTORYのVRoid向け3Dプリントサービスは終了しています」. Is al bijna zo in de meta description.
5. Lede: 「それが机の上に立っていて」 leest iets stijf; 「その子が机の上に立っていて」 sluit beter aan op 「その子らしいポーズ」 verderop.
6. 「関節の形はデータに入っています」 noemt stopper-hinges; die zijn Pro-only. Bv. 「（Pro の場合）」 toevoegen of de zin algemener maken.
7. C3: een beeld boven de vouw.
8. Zodra Pro 1.2.25 (rok blijft, Thin clothing) in de winkels staat: de zin 「スカートのような薄い服は…失われることがあります」 bijwerken (dan klopt hij nog, maar is hij te somber).
9. A10: mobiel na live zetten één keer echt bekijken.

## Na de keuring (bouwer, 14:01)
Verwerkt: Kan 2 (maat 10 tot 15 cm en Make figurine als vaste pose), 3 (terug-link in de oude gids), 4 (naam dienst), 5 (lede), 6 (stopper-hinge is Pro). Niet: Kan 1 (geen printdienst genoemd, niet nagegaan), 7 (geen beeld boven de vouw). Live: dortus-site 41a5949, curl 200.
