# Keuring Pro demo op Superhive en BOOTH, 2026-12-11, aparte keurder (agent)
Wat ik keurde: `commercie/plaatsrij/2026-12-11-pro-demo-winkels.md`, naast de live pagina's (curl 11 dec: Superhive click-joints-pro HTTP 200 met `-A "Mozilla/5.0"`, BOOTH `9296907.json` HTTP 200) en het gekeurde blok in `keuring-2026-12-11-pro-demo.md`.
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Superhive: de regel "Want to see the result first? Free print kit of a VRoid sample figure (CC0, 10 parts, 9 joints): ..." staat er precies zo, gevolgd door de Gumroad-link en daarna "From rig to a figure that moves." Plek klopt en past (eerst zien, dan kopen). Nog geen "Pro demo" op de pagina (0 keer). | feit | hoog | curl |
| A2 | BOOTH nu 5988 tekens (python len op `description`, GEZIEN). Beide te schrappen regels bestaan elk precies één keer: 1.2.19 is 210 tekens, 1.2.18 is 147, samen met twee regeleinden 359. Klopt met de kaart. | feit | hoog | eigen telling |
| A3 | Na schrappen en het blok (251 tekens) met lege regel ervoor `■ 実際の3Dプリンター向けの設計` invoegen: 5882 tekens, 118 over. Eigen telling, gelijk aan de kaart. Het anker komt één keer voor; ervoor staat al een lege regel, dus de opmaak blijft gelijk aan de andere ■-blokken. | feit | hoog | eigen telling |
| A4 | Wat weg gaat is te missen: Make figurine staat nog onder ■ 実際の3Dプリンター向けの設計 en ■ できること; de 1.2.19-fix is een oude reparatie. Versie 1.2.21 en de regel onderaan ("Version 1.2.21。GPL...") blijven. De zin "Version 1.2.18 から..." in テストした結果 blijft gewoon kloppen. | feit | hoog | tekst |
| A5 | Telling met LF als 1 teken. Zou BOOTH regeleinden als CRLF (2) tellen, dan was de huidige 5988 al boven 6000 geweest; dus de telling met len() is de juiste maat. | vermoeden | midden | bij plaatsen: BOOTH weigert of niet |
| A6 | Engels (Superhive) zegt hetzelfde als het gekeurde blok: formaten FBX, GLB, .blend, VRM; beelden terug uit Blender; "Not every model gets every joint automatically; we show you that too"; model alleen voor de demo; gratis. Geen print, geen "klikt", geen v1.3, geen korting, geen tijdbelofte. | feit | hoog | gekeurd blok |
| A7 | Japans: terugvertaling op de kaart klopt met de tekst. "パーツに分けて関節を入れたフィギュアの画像（レンダー）" maakt duidelijk dat het een render is, geen foto van een print: eerlijker dan het Engelse "pictures". "すべての関節が自動で入るとは限りません。入らなかった関節も、そのままお見せします。" is eerlijk en niet mooier gemaakt. "返信は英語になります。" zegt eerlijk dat we in het Engels antwoorden en sluit aan bij "（英語で対応します）" verderop. | feit | hoog | tekst |
| A8 | Toon Japans: beleefd です/ます, past bij de pagina. Twee plekken klinken iets vertaald of iets minder beleefd dan de rest van de pagina (die "お選びください", "ご連絡ください" gebruikt): "送ってください" (pagina-stijl zou "お送りください" zijn) en "Blender の Pro を使い" (natuurlijker: "Blender で Pro を使い"). "あなたのキャラクター" is wat direct; Japanse winkeltekst laat あなた vaak weg ("お手持ちのキャラクター"), maar de openingszin van de pagina gebruikt ook "自分のキャラクター", dus niet storend. Geen fout, alleen fijnslijpen. | vermoeden (taalgevoel, geen moedertaalspreker) | midden | Japanse lezer |
| A9 | Meten via onderwerp "Pro demo": werkbaar, want één Gmail-zoekopdracht vangt alles en er is geen link nodig. Zwak punt: de bron (site, itch, Superhive, BOOTH) is niet te zien; de kaart vangt dat op door het in het antwoord te vragen. Een Japanse koper kan ook een Japans onderwerp typen; dan valt hij buiten de zoekopdracht. | feit | hoog | kaart |
| A10 | Superhive verbergt het mailadres in de html (`email-protection`), maar het Cloudflare-script `email-decode` staat op de pagina (2 keer), dus in de browser is het adres zichtbaar. Het GOK op de kaart is daarmee waarschijnlijk juist. | feit (script), vermoeden (weergave) | midden | bij plaatsen in de browser kijken |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Alleen thijs@dortus.com, het zakelijke adres dat al op beide pagina's staat. Geen persoonsgegevens. `check.py` op de kaart: OK. | feit | hoog | regel 2 |
| B2 | Cijfers op de kaart gemarkeerd (GEZIEN, GOK). | feit | hoog | regel 5 |
| B3 | Geen AI in titels; geen AI-beeld. Pro-aanbod op Superhive en BOOTH mag (eigen winkels, niet extensions.blender.org). | feit | hoog | regel 5, 6.1/6.3 |
| B4 | "Free" en "無料デモ": het is een gratis dienst, geen gratis Pro. De Japanse kop maakt dat duidelijk (デモ, あなたのキャラクターで試します). Geen korting beloofd. | feit | hoog | regel 5 |
| B5 | De belofte "モデルはこのデモにだけ使います" / "We only use your model for your demo" rust op de wisregel in `2026-12-11-pro-demo.md` (gekeurd). Goed. | feit | hoog | regel 2, 5 |
| B6 | Plaatsen doet de hoofdchat (winkels), zoals hoort. | feit | hoog | werken |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Haalt de grootste twijfel weg ("werkt het op mijn personage?") op de plek waar men twijfelt, vlak voor de koopknop. | niets | klein |
| C2 | Op BOOTH staat het blok midden in een lange pagina; wie alleen bovenaan leest, ziet het niet. | Later eventueel één korte regel bovenaan ("無料デモあり：下の■を見てください"); nu geen ruimte nodig, 118 tekens over. | klein |
| C3 | Bron niet te zien in de mail. | Kan-punt 3. | klein |

## Deel C: is het goed genoeg?
Geen hoofdbeeld, geen blinde test nodig.
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Kort, eerlijk, zelfde ■-opmaak als de rest van de BOOTH-pagina; Engels gelijk aan het gekeurde blok op dortus.com. Een persoonlijke demo is meer dan de meeste add-ons op Superhive en BOOTH bieden. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Ja, het neemt de twijfel weg voor de prijs. |
| Zou Thijs er trots op zijn? | 8 | Eerlijk over wat niet automatisch lukt en over Engels antwoorden. |

## Moet (blokkeert akkoord)
Geen.

## Kan (mag later, of meteen bij plaatsen)
1. Japans fijnslijpen voor gelijke beleefdheid met de rest van de pagina: "送ってください" wordt "お送りください", en "こちらで Blender の Pro を使い" wordt "こちらで Blender で Pro を使い" of korter "こちらで Pro を使い". Beide kosten 0 tot 1 teken extra; ruimte genoeg.
2. Eventueel "あなたのキャラクター" in de kop en eerste zin vervangen door "お手持ちのキャラクター" (natuurlijker in Japanse winkeltekst). Smaak, geen fout.
3. Bron zichtbaar maken zonder de meting te breken: per winkel een onderwerp dat "Pro demo" bevat, bijv. "Pro demo (Superhive)" en 「Pro demo (BOOTH)」. Gmail-zoeken op "Pro demo" vangt dan nog steeds alles. Kies dit alleen als de hoofdchat dat op alle plekken gelijk wil trekken; anders volstaat de vraag in het antwoord.
4. Bij plaatsen op Superhive in de browser kijken of het mailadres zichtbaar is (A10); op BOOTH na opslaan met curl op `9296907.json` nakijken dat de lengte 5882 is (of 5883 met Kan 1) en het blok erin staat.
5. In de hoofdchat ook zoeken op "デモ" naast "Pro demo", voor een Japanse koper die een eigen onderwerp typt (A9).
