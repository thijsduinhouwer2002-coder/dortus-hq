# Keuring pagina dortus.com/avatar/free-kit/ (en /ja/) plus linkvoorstel, zo 6 dec 2026, Daan
Wat ik keurde: https://dortus.com/avatar/free-kit/ en https://dortus.com/ja/avatar/free-kit/ (live, met curl en Playwright op 390 en 1280 px), de zip uit release printkit-d-30cm, en de twee linkvoorstellen in #989.
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Tekst EN gelijk aan de gekeurde Printables-tekst (plak-gratis-avatarkit.md, #987), met de Gumroad-zin "If you print it, we'd love to see a photo". | feit | hoog | naast elkaar gelezen |
| 2 | Tekst JA gelijk aan de gekeurde BOOTH-tekst. | feit | hoog | naast elkaar gelezen |
| 3 | Downloadknop werkt: GET geeft 200, 14.562.513 bytes (GEZIEN), knop zegt 15 MB (afgerond, klopt). Zip: 10 delen, 20 fit-STL's, exploded.jpg, README met bron en CC0 bovenaan. | feit | hoog | curl + unzip -l |
| 4 | Beeld op de pagina is byte voor byte kit-d-1920x1080.jpg (md5 gelijk), dat Daan ja kreeg in #988 met blinde test GESLAAGD (uitslag 1441). | feit | hoog | md5sum |
| 5 | Geen horizontale scroll op 390 en 1280 px, beide talen (scrollWidth = breedte, GEZIEN). | feit | hoog | Playwright |
| 6 | noindex staat erop, canonical klopt. | feit | hoog | bron |

## Deel B: regels
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | "We did not print this figure ourselves", geen "klikt", geen AI, geen "not print tested". | feit | hoog | eerlijk |
| 2 | Bron opengameart (early VRoid Studio alpha), niet "the sample from VRoid Studio". | feit | hoog | #891 punt 2 |
| 3 | Geen persoonsgegevens. | feit | hoog | openbaar |

## Deel C: fijn voor de klant
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | EN-pagina heeft geen directe Gumroad-link naar Click Joints Pro met eigen utm, de plakkaarten wel. Via /avatar/ gaat de utm verloren (plakkaart, Meten). Voor de geldmaat telt een verkoop vanaf deze pagina dan niet als eigen bron. | Regel "Click Joints Pro on Gumroad" met utm_source=dortus-free-kit&utm_medium=avatar, zoals op Printables. Op JA idem naar BOOTH. | klein |
| 2 | JA-kop breekt op 390 px midden in een woord ("アバ / ター"). | `word-break: keep-all` of `<wbr>` na サンプル. | klein |
| 3 | JA og:title en og:description zijn Engels; een gedeelde link in Japan toont Engelse tekst. | Japanse titel en zin uit de BOOTH-tekst. | klein |
| 4 | Op 390 px is de tekst in het beeld onleesbaar klein; de pagina zelf zegt het wel, dus geen ramp. | Op mobiel het vierkante kit-d-1200x1200 tonen (picture/srcset). | klein |
| 5 | Op /ja/avatar/ staat al "まず試したい方は、無料版 Click Joints…". Twee keer "まず試したい" op één pagina naar twee verschillende dingen. | Nieuwe regel bijv. 「無料サンプルで試したい方へ：…」. | klein |

## Deel C: goed genoeg?
| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Top, op niveau van de beste? | 8 | Rustiger en eerlijker dan de pagina van JointLab (https://superhivemarket.com/products/jointlab-): grote knop, beeld meteen eronder, gewrichten met graden, fit test uitgelegd. Cleave heeft een film; dit is een gratis kit, beeld volstaat. |
| Zou ik het downloaden? | 8 | Ja: gratis, CC0, duidelijk wat je krijgt, één klik. |
| Trots, Thijs? | 8 | Net, snel, eerlijk, en leidt naar de betaalde dienst. |

## Linkvoorstellen
- EN, onder de kit-regel op /avatar/: ja, tekst klopt (10 delen, 9 gewrichten, CC0).
- JA op /ja/avatar/: ja; kan-punt 5 hierboven.
Na plaatsen noindex weghalen: akkoord.

## Moet
Geen.
## Kan
Deel C 1 tot 5. Punt 1 (directe Pro-link met utm) het eerst, dat raakt de geldmaat.
