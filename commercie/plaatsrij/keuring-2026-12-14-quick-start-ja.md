# Keuring Quick Start BOOTH (Japans), 14 dec 2026, aparte keurder (Japans)
Wat ik keurde: `commercie/plaatsrij/2026-12-14-quick-start.md`, blok "## 4. BOOTH" (tekst, plek, wat weg kan, utm_source), naast de Engelse brontekst bovenaan dezelfde kaart en de live pagina https://booth.pm/ja/items/9296907 (curl 14 dec, HTML omgezet naar tekst).
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Alle 7 stappen zeggen hetzelfde als de Engelse bron: installatie, proefstrook eerst, import (VRoid glTF met Bone Dir Temperance, FBX), schalen tot ±30 cm, Check mesh / Make watertight / Figure from rig, gewrichten per plek, rok met dikte, graden en Bend met rood voorbij de stop, overgeslagen met reden, Export STL per deel in mm of 3MF, printen en poseren. Slotregel "9か所すべて" en "結果はモデルによって違います" klopt met "9 of 9, results differ per model". | feit | hoog | naast elkaar gelezen |
| A2 | "まずFit test stripをプリントしてください" staat erin (stap 2). | feit | hoog | tekst |
| A3 | Knopnamen blijven Engels zoals in het paneel: Fit test: ball, Export STL, Clearance, Check mesh, Make watertight, Figure from rig, Bend; ook "Fit test" (collectie) en de Blender-menu's. | feit | hoog | tekst |
| A4 | Twee kleine toevoegingen t.o.v. het Engels: "zipを指定します" in stap 1 en de zin over VRM 1.0 in stap 3 (overgenomen uit het live blok dat weggaat). Beide beloven niets extra; de VRM 1.0-zin is juist een voorbehoud. Akkoord. | feit | hoog | tekst |
| A5 | Plek bestaat: de Engelse alinea "English: your VRoid or VRChat avatar, standing on your desk. ..." staat live direct boven "■ 2026年11月19日から、無料アップデート15回". | feit | hoog | curl, regel 21 en 22 van de tekst |
| A6 | Te schrappen blokken bestaan live: "■ 手順（VRMからSTLまで）" (5 stappen) en "■ インストール". De zin "手順はこのページの下にあります。" bestaat ook (alinea "腕2本・脚2本の3Dキャラクターと...") en kan dus vervangen worden. | feit | hoog | curl |
| A7 | Bij het schrappen van "■ 手順" gaat de hulp "（N キー、Item タブの Dimensions Z）" verloren; de Quick Start zegt niet hoe je de hoogte afleest. Klein verlies, het Engels laat het ook weg. | feit | hoog | live stap 2 |
| A8 | Link https://dortus.com/ja/avatar/ geeft 200 OK, ook met `?utm_source=booth-quickstart&utm_medium=winkel&utm_campaign=pro`. utm_source is `booth-quickstart`, eigen bron. | feit | hoog | curl -I |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Nergens dat wij printten, dat het klikt of "snaps"; "ガタつかずに回る" is een instructie aan de koper, zoals live. | feit | hoog | regel 5 eerlijk |
| B2 | Niets uit v1.3 (geen pin-standaard, dubbele knie, graden invullen, snede-voorbeeld, elastiek, wisselgezichten). | feit | hoog | masterplan |
| B3 | Geen gedachtestreepjes in het blok; geen persoonsgegevens; geen AI in de tekst. | feit | hoog | regel 2, 8 |
| B4 | Woorden gelijk aan de live pagina: クリアランス, ガタつかずに回る, ストッパー (stap 4), スキップ, ■-kop, "スカートには少し厚みが付き、パーツに残ります" (zelfde als changelog live), "3MF は Bambu Studio、PrusaSlicer、Cura で開けます". Afwijkingen staan bij Kan. | feit | hoog | lat |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Een Japanse koper ziet nu in één blok wat hij moet doen, in de volgorde waarin hij het doet; het oude blok miste de proefstrook en de installatie stond helemaal onderaan. Duidelijke winst. | | |
| C2 | Stap 7 "あなたのキャラクターが、机の上に、あなたの手の中に。" leest als vertaald (twee komma's achter elkaar met に). | zie Kan 4 | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Leest als een gewone BOOTH-uitleg van een Blender-tool (です/ます, korte stappen, Engelse knopnamen tussen 「」), zoals bij goed verkochte BOOTH-add-ons; een paar zinnen iets stijf (Kan 1 tot 4). Alleen tekst, geen beeld, dus geen blinde test nodig. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Maakt "Blenderの経験は不要" geloofwaardig: elke klik staat er. |
| Zou Thijs er trots op zijn? | 8 | Eerlijk, kort, past bij de rest van de pagina. |

## Moet (blokkeert akkoord)
Geen.

## Kan (mag later, of meteen mee bij het plaatsen)
1. Stap 1: "3DビューでNキーを押し" → "3DビューポートでNキーを押し" (zo staat het live in ■ インストール).
2. Stap 2: "合うすき間はプリンターごとに違います。" is wat onhandig. Voorstel: "最適なクリアランスはプリンターごとに違います。" (zelfde woord als live).
3. Stap 5: "限界を超えたところで、ぶつかる部分が赤くなります。" Voorstel, met het woord van de live pagina: "ストッパーを超えると、ぶつかる部分が赤くなります。"
4. Stap 7: "あなたのキャラクターが、机の上に、あなたの手の中に。" Voorstel: "あなたのキャラクターが、机の上に。あなたの手の中に。" (sluit aan bij de openingszin live "あなたのキャラクターが、机の上に立つ。").
5. Stap 3: na "高さ約30 cmにします" eventueel "（Nキー、Itemタブの Dimensions Z で確認）" toevoegen, zodat de hulp uit het geschrapte blok niet verdwijnt.
6. Stap 4: "ワンクリックで、数分待つだけ。" mag blijven; iets natuurlijker: "ワンクリックで、あとは数分待つだけ。"
