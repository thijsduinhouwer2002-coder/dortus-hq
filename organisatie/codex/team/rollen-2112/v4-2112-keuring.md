# Keuring V4 punt 4 (BOOTH gratis 9296940, regel 1), ma 21 dec 2026 21:10 NL, Claude-keurder
Wat ik keurde: `organisatie/codex/team/rollen-2112/v4-2112.md` punt 4 (twee nieuwe Japanse regels in plaats van regel 1 van https://dortus.booth.pm/items/9296940), plus steekproef op de cijfers van punt 1 tot 3.
Akkoord: ja

## Moet
Geen.

## Kan
1. Punt 4 noemt de nieuwe zin "letterlijk" de gekeurde zin van BOOTH Pro, maar de komma valt weg: gekeurd is 「リグを読み取って、ボタンひとつで関節を配置します」, voorgesteld 「…リグを読み取ってボタンひとつで…」. Inhoud gelijk, controle-telling (「ボタンひとつで関節を配置します」) werkt in beide vormen. Wie letterlijk wil: komma terugzetten.
2. 「リグのあるアバターなら、Pro版がリグを読み取って」 zegt twee keer リグ. Iets soepeler: 「リグのあるアバターなら、Pro版がボーンを読み取って、ボタンひとつで関節を配置します。」 Niet nodig, het leest nu ook normaal.
3. De prijs ¥3,000 staat na plaatsen hard in de gratis tekst. Gaat de Pro-prijs op BOOTH ooit om, dan deze regel meenemen (zet het in het plaatsblok als aandachtspunt).
4. Regel 29 (oud, buiten dit voorstel) 「Click Joints Pro（有料）はリグを読み取り、…を配置します。」 heeft geen 「結果はモデルによって違います」. Zelfde soort punt als Kan 3 in `site/booth-pro-a2-keuring.md`: geen A1-zin ("全身" of "ワンクリック" staat er niet), dus niet blokkerend.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Oude regel 1 staat exact zo live: regel 1 van 39 in `description` van `booth.pm/ja/items/9296940.json` (200). | Feit | hoog | curl json, 20:10 UTC |
| 2 | Telling klopt (Python `str.count` op `curl -s -A "dortus-check" https://dortus.booth.pm/items/9296940`, 200, 130945 bytes, zelfde grootte als in V4): 全身の関節をワンクリック 6, ボタンひとつで関節を配置します 0, 結果はモデルによって違います 0, `items/9296907?utm_source=booth-free-cj` 3. De 6 plekken: meta description, twitter:description, og:description, JSON-LD Product, mobiel, desktop. Dus ook het zoekfragment en de deelkaart veranderen mee. | Feit | hoog | curl + str.count |
| 3 | Pro-link staat nu op regel 30 van 39 (klopt met V4). | Feit | hoog | json description |
| 4 | Prijs Pro: `booth.pm/ja/items/9296907.json` geeft `price` "¥ 3,000", 19 hartjes. Gratis blijft "¥ 0", 3 hartjes. | Feit | hoog | curl json |
| 5 | Pro-link uit de nieuwe regel geeft HTTP 200 (`https://dortus.booth.pm/items/9296907?utm_source=booth-free-cj`, geen omleiding). | Feit | hoog | curl -w http_code |
| 6 | Na vervanging staat er geen A1-zin meer: 全身 en ワンクリック komen in de rest van de beschrijving (regel 2 tot 39) niet voor. Nieuwe zin is de toegestane A1-vorm uit de claimlijst ("places the joints in one click. Results vary by model.") en gelijk aan rij 1 van `site/booth-pro-a2.md` (keuring akkoord), op de komma na (Kan 1). | Feit | hoog | claimlijst r11, booth-pro-a2.md |
| 7 | Japans is natuurlijk winkel-Japans (です/ます, korte zinnen). 「無料版は関節を1か所ずつ入れます」 klopt met wat gratis doet. ▶ voor een link is gangbaar op BOOTH (vergelijk ▼ bij Bone & Weight Splitter hieronder). | Feit (taaloordeel) | hoog | lezen |
| 8 | Pro-link komt van regel 30 naar regel 2: op mobiel valt hij in het ingeklapte begin van de beschrijving (`js-expansion-content`) en dus waarschijnlijk zonder "meer lezen" in beeld. Of het meer kliks geeft is niet te meten (BOOTH naar BOOTH). | Vermoeden | midden | BOOTH-beheer toegang per verwijzer, die er niet is |
| 9 | De link heeft dezelfde vorm als regel 30 (`Pro：https://…`), die BOOTH al als link toont (klasse `autolink`), dus hij wordt klikbaar. | Feit | hoog | HTML r30 |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Belooft niets wat niet getest is: geen 全身, geen 9 van 9, geen "klikt" of "we printten", 結果はモデルによって違います direct na de A1-zin. Geen C3- of C5-zinnen. | Feit | hoog | harde regel 5, claimlijst A1, A3, C3, C5 |
| 2 | Pro-link in de gratis versie op onze eigen BOOTH-winkel: mag (regel 6.1/6.3 gaat alleen over extensions.blender.org). | Feit | hoog | CLAUDE.md, plan stap 2 |
| 3 | `booth-free-cj` is een bestaande bron op dezelfde pagina; staat niet in `meters/bronnen.py` (grep leeg), dus niet meetbaar, zoals V4 zelf zegt. | Feit | hoog | meten |
| 4 | Cijfers in V4 hebben labels. Steekproef punt 1: hartjes 19 / 3 / 2 / 5 (9296907, 9296940, 9304014, 9318023) GEZIEN gelijk om 20:10 UTC; itch Pro geen `ratingCount` (0) GEZIEN; itch-zoek 'blender joints' toont click-joints-pro als eerste link GEZIEN. Punt 2: regels r920 tot r924 en r932 van `commercie/geplaatst.md` kloppen met tijd en inhoud. "Meer kliks naar Pro" staat netjes als GOK. | Feit | hoog | harde regel 5 |
| 5 | Geen persoonsgegevens in het voorstel. | Feit | hoog | harde regel 2 |

## Deel C: zou een koper het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Een Japanse VRoid-gebruiker ziet nu in de eerste twee regels: wat het is, wat gratis doet, wat Pro erbij doet, eerlijk voorbehoud, en waar Pro zit met prijs. Dat is precies het patroon van de best verkopende pagina's (hieronder). | niets nodig | |
| 2 | De dubbele Pro-link (regel 2 en regel 30) stoort niet: regel 30 staat onder de uitleg en heeft daarnaast de Gumroad-dollarlink. | niets nodig | |

## Deel C: is het goed genoeg?
Vergeleken met (curl `booth.pm/ja/items/<nr>.json`, 20:12 UTC, BOOTH-zoek Blenderアドオン op hartjes): もちふぃった～ 7657840 (¥2,500, 56129 hartjes): regel 1 wat het doet, regel 2 meteen het eerlijke voorbehoud 「うまく動かなくなってしまう可能性があります」. Bone & Weight Splitter 6762014 (¥1,000, 3277 hartjes): één zin wat het is, daarna meteen ▼-links. Ons nieuwe begin doet beide: één droomzin, eerlijk voorbehoud, link met prijs.
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Op het niveau van de beste in de winkel? | 8 | Zelfde opbouw als もちふぃった～ en Bone & Weight Splitter; eerlijker dan de huidige regel 1. Geen beeldwerk, dus geen blinde test nodig. |
| Zou ik op basis hiervan doorklikken naar Pro? | 8 | Prijs en link staan meteen in beeld; nu moet je 30 regels scrollen. |
| Zou Thijs er trots op zijn? | 8 | De laatste gevonden A1-belofte in een winkel verdwijnt, ook uit het zoekfragment, zonder dat de droomzin weggaat. |
