# Keuring N5 gratis-beelden itch en BOOTH (Pro-regel volgens A1), ma 21 dec 2026, aparte keurder (Claude)
Wat ik keurde: `n5-proef/beelden/itch-free-cover-2026-12-21-630x500.jpg`, `n5-proef/beelden/booth-free-vierkant-ja-2026-12-21-1200x1200.jpg`, de oud-nieuw-vergelijkingen en `n5-proef/beelden/maak.py` (werkmap, niet gecommit)
Akkoord: ja, voor het beeld zelf. Live pas als de blinde tests (`organisatie/blindtest/sets/click-joints-gratis-itch-n5-a1-2026-12-21.json` en `click-joints-gratis-booth-n5-a1-2026-12-21.json`) GESLAAGD geven; zonder die uitslag geldt de regel uit het formulier: niet live.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Alleen de Pro-regel is veranderd. Pixelverschil oud tegen nieuw (drempel 40) zit op itch alleen in x 12 tot 360, y 256 tot 323 en op BOOTH alleen in x 35 tot 622, y 764 tot 887: precies het tekstblok. Figuur, beker, mat, toetsenbord, kop, merkblok en badges zijn gelijk. | feit (PIL-diff op de oud-nieuw-bestanden) | hoog | n.v.t. |
| 2 | Nieuwe tekst staat in dezelfde letter, grootte en geel met donkere rand als de oude regel (maak.py r29 en r31: zelfde `F(SBF, 62)` / `F(JF, 50)`, `GEEL`, rand 7), op twee regels. | feit (maak.py gelezen, beeld bekeken) | hoog | n.v.t. |
| 3 | itch 630x500: "Pro: joints from your rig" / "in one click" is scherp en goed leesbaar op ware grootte en ook op halve grootte (315x250). | feit (uitsnede 3x vergroot en verkleinde versie bekeken) | hoog | n.v.t. |
| 4 | BOOTH 1200x1200: 「Pro：リグから関節を」 / 「ワンクリックで配置」 is goed leesbaar op 1200 en nog leesbaar op 300x300 (zoekresultaat-formaat). | feit | hoog | n.v.t. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Engels: "Pro: joints from your rig in one click" is letterlijk de toegestane A1-formulering ("Figure from rig: joints from your rig in one click"). Geen "whole figure", geen "all/every joint". | feit | hoog | A1 |
| 2 | Japans: 「リグから関節をワンクリックで配置」 = "zet joints vanuit de rig met één klik". Geen 全身 / 全部 / すべて, dus geen A1 of A3. Klopt met de live BOOTH-tekst (curl 21 dec: 「Pro版がリグを読み取って、ボタンひとつで関節を配置します。結果はモデルによって違います。」). | feit | hoog | A1, A3 |
| 3 | Geen "printed", "clicks", "snap", "holds a pose", "not print tested" of Japanse varianten (カチッと, 印刷済み). | feit | hoog | C3 |
| 4 | Geen AI-beeld: het is dezelfde Blender-render als het origineel (label "Render" / 「レンダー」 blijft), alleen tekst is anders. | feit (diff, punt A1) | hoog | harde regel 5 |
| 5 | Geen persoonsgegevens in beeld of maak.py. | feit | hoog | harde regel 2 |
| 6 | Badge "Made with Pro" / 「Pro版で作成」 is ongewijzigd en niet door deze ronde gekeurd. | feit | hoog | buiten deze opdracht |

## Deel C: zou een koper het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Japans is natuurlijk en kort; de afbreking na 「を」 valt op een gewone zinsgrens, beide regels lezen als één zin. 「リグから」 is iets technischer dan de winkeltekst 「リグを読み取って」, maar voor deze doelgroep (VRoid-gebruikers kennen リグ) duidelijk. | eventueel later 「リグを読み取り」 als het past; niet nodig | klein |
| 2 | itch: "your rig" raakt rechts net de rand van de beker (rond x 290 tot 360, y 267 tot 287). Door de donkere rand blijft het leesbaar; de oude regel "the whole figure" raakte de beker op dezelfde plek ook al bijna. | blok een paar pixels naar links of de beker iets meer vrijlaten | klein |
| 3 | BOOTH: de tweede regel ligt nu over de voet van de beker en de rand van de snijmat; de beker is grotendeels achter tekst verdwenen. Leesbaarheid lijdt er niet onder, het beeld oogt wel iets voller links. | niets nodig; bij een volgende versie het tekstblok iets hoger of kleiner | klein |
| 4 | Op itch is de belofte voor een koper nu iets minder groots ("joints from your rig" in plaats van "the whole figure"), maar "in one click" staat er nu wel expliciet bij, wat de oude itch-regel niet had. Het verschil gratis tegen Pro blijft in één oogopslag duidelijk. | n.v.t. | n.v.t. |

## Deel C: is het goed genoeg?
Blinde test nog niet gedraaid (staat klaar, draait na de push). Cijfers hieronder gaan alleen over het beeld zelf, vergeleken met het origineel ernaast (oud-nieuw-bestanden).
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Zelfde render en opmaak als het origineel; tweede regel netjes uitgelijnd en in stijl. Iets voller tekstblok dan oud. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Gratis tegen Pro blijft direct duidelijk; "in one click" / 「ワンクリック」 blijft de haak. |
| Zou Thijs er trots op zijn? | 8 | Even sterk als het origineel, nu zonder verboden claim. |

## Moet (blokkeert akkoord)
- Geen voor het beeld zelf.
- Niet live zetten voordat beide blinde tests GESLAAGD zijn (formulierregel hoofdbeeld).

## Kan (mag later)
- itch: tekstblok een paar pixels naar links of omhoog zodat "rig" de beker niet raakt.
- BOOTH: bij een volgende versie het tekstblok iets hoger, zodat de beker weer zichtbaar is.
- Japans eventueel gelijktrekken met de winkeltekst: 「リグを読み取り」 in plaats van 「リグから」, alleen als het zonder kleinere letter past.
