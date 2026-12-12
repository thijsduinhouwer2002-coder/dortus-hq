# Keuring plakkaarten gratis tegen Pro in 6 winkels, za 12 dec 2026, aparte keurder (Claude)
Wat ik keurde: commercie/plaatsrij/2026-12-12-gratis-tegen-pro-winkels.md, naast de bron 2026-12-12-gratis-tegen-pro-tijd.md en de keuring daarvan. Alle 6 pagina's gelezen met curl, za 12 dec 2026 rond 12:30, alle HTTP 200.
Akkoord: nee (één moet-punt: de toevoeging tussen haakjes; de plekken kloppen alle zes, na die ene aanpassing ja)

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Superhive Pro: `<h3>Free, Pro or Studio?</h3>` staat er één keer, direct gevolgd door "Free ($0, on Blender Extensions): ball and pin joints, one at a time...". Plek klopt. | feit | hoog | curl sh |
| 2 | itch Pro: `<h3>Free, Pro or Studio?</h3>` één keer, gevolgd door "Free ($0, here on itch.io): ball and pin joints, one at a time...". Plek klopt. | feit | hoog | curl ip |
| 3 | Gumroad Pro: in de beschrijving (JSON van de pagina) staat `<p>Gumroad's 14-day money back guarantee applies.</p><h3>Free, Pro or Studio?</h3><p>Free ($0, on Blender Extensions)...`. Plek klopt precies zoals beschreven. | feit | hoog | curl gp |
| 4 | itch gratis: kop "Want a whole figure that moves?", daaronder "See the difference: free places one joint at a time; Pro does your whole rigged figure in one click (Mixamo, VRoid, Rigify and more). " en dan de link "Click Joints Pro, $19" met `utm_source=itch-free-gif&utm_medium=conversie`. Klopt. De rignamen staan inderdaad in de alinea eronder ("Mixamo, VRoid, Rigify, Auto-Rig Pro and more"). | feit | hoog | curl if |
| 5 | Gumroad gratis: geen koppen (alleen h1 van de pagina). In de beschrijving staat `<figure><img src=".../359nmkk1napmahyfyt97yn0iy16l">` direct vóór "See the difference: ..."; die afbeelding is `image/gif` (curl -I, 3,0 MB). Daarna volgt "Not sure Pro works on your character?". Link met `gumroad-free-gif` staat er één keer. Plek klopt. | feit | hoog | curl gf, curl -I op de gif |
| 6 | BOOTH: `description` is 5942 tekens (python len, LF-regeleinden, 84 stuks), kop "■ 無料版・Pro・Studio のちがい" één keer, direct gevolgd door "・無料版（¥0）：". Plek klopt. "約50回" staat er nu nog niet in, dus de nacontrole werkt. | feit | hoog | curl b.json |
| 7 | **Telfout BOOTH:** de Japanse regel is 54 tekens, niet 53. Met regeleinde wordt het 5997, niet 5996. Nog steeds onder 6000, maar de marge is 3 tekens. Of BOOTH regeleinden als 2 telt (CRLF in het formulier) is onbekend; dan zou de huidige tekst al 6026 zijn en dus niet opgeslagen kunnen zijn, dus waarschijnlijk telt BOOTH 1. | feit (telling), vermoeden (BOOTH-telling) | hoog / midden | opslaan in manage.booth.pm |
| 8 | De zin zelf ("Free: one joint at a time, about 50 clicks for a full figure. Pro: one button for all of them.") is gekeurd en ongewijzigd overgenomen. Goed. | feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | **"(measured on the VRoid sample avatar, 9 joints)" maakt de zin minder waar, niet meer.** (a) "measured" staat achter de hele zin en dekt dus ook "about 50 clicks", maar die klikken zijn een telling op papier (bron: "Telling klikken (GOK...)"; de plakkaart zegt zelf "klikken en minuten GOK"). (b) "9 joints" leest als: gratis deed 9 gewrichten in ±50 klikken. Op dat model plaatste gratis er 8 van 9 (nek geweigerd). Wat wél gemeten is: Pro zette er 9 van 9 met één knop (beeld.log). De toevoeging hoort dus alleen bij Pro te staan. | feit | hoog | eerlijk (regel 5, GEZIEN/GOK) |
| 2 | Waarom de toevoeging nodig is klopt wel: drie Pro-pagina's zeggen "Results differ per model" (bij één koper alleen de twee ellebogen). Zonder iets ernaast is "one button for all of them" te breed. Op de gratis pagina's staat "differ per model" niet, daar is het nog meer nodig. | feit | hoog | beloof niet meer dan getest |
| 3 | "about 50 clicks for a full figure" ondanks 8 van 9: de vorige keurder vond de korte zin eerlijk en ik ook. "about" dekt het, het is de moeite die een gebruiker kwijt is (eerder hoger dan lager, de drie nekpogingen tellen niet mee), en de nekweigering kwam uit een script met de cursor op de botkop, niet uit een handtest. Eerlijk genoeg, zolang er niet "measured" en "9 joints" naast staat (zie 1). | vermoeden (redelijk) | midden | regel 5 |
| 4 | Geen "printed", geen "clicks into place", geen v1.3, geen korting, niet "faster". "clicks" is muisklikken; naast Click Joints niet verwarrend genoeg. | feit | hoog | regel 5, masterplan |
| 5 | Japans "VRoidサンプルで計測。" heeft hetzelfde probleem als B1: 計測 dekt ook 約50回 (GOK). | feit | hoog | regel 5 |
| 6 | Geen persoonsgegevens in de plakkaart (check.py: "Controle openbare repo: OK"). Het mailadres thijs@dortus.com staat al op de pagina's en is een zakelijk adres. Geen gedachtestreepjes in het Nederlands. | feit | hoog | regel 2 en 8 |

## Deel C: zou een koper het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Op de drie Pro-pagina's staat de nieuwe regel direct boven "Free (...): ball and pin joints, one at a time". "one at a time" twee regels na elkaar. Het leest wel als samenvatting met getal erboven, dus geen blokkade. | eventueel in de Free-alinea "one at a time" laten staan en de nieuwe regel als vette openingsregel (zoals een lead) zetten | klein |
| 2 | Op de gratis pagina's vervangt de nieuwe zin een vagere ("whole rigged figure in one click"). Beter: een getal tegen een getal. Op Gumroad gratis verdwijnen "Mixamo, VRoid, Rigify" uit die alinea; de alinea erboven noemt alleen VRoid. Een Mixamo-gebruiker ziet daar niet meer dat Pro zijn rig leest. | op Gumroad gratis "(Mixamo, VRoid, Rigify and more)" achter "one button for all of them" laten staan, of in de alinea erboven | klein |
| 3 | Droom eerst: deze regel is techniek/gemak, maar hij staat op alle zes plekken onder de droomtekst, op de plek waar de koper kiest. Goede plek. | | |
| 4 | Japans: betekenis klopt, beleefd genoeg voor een korte samenvattingsregel. "全部" is wat spreektalig naast de rest van de pagina, die "すべて" gebruikt; "VRoidサンプル" is korter dan het elders gebruikte "VRoidのサンプルアバター" maar duidelijk. | "すべて" in plaats van "全部" | klein |

## Deel C: is het goed genoeg? (tekstregel, met moet 1 verwerkt)
| Vraag | Cijfer | Waarom |
|---|---|---|
| Op het niveau van de beste in de winkel? | 8 | Getal tegen getal in één regel, op de plek waar men kiest. Zelden zo concreet bij add-ons op Superhive. |
| Zou ik kopen op basis van dit? | 8 | "50 klikken tegen één knop" is het sterkste argument voor $19. |
| Zou Thijs er trots op zijn? | 8 | Ja, na de aanpassing; met "measured ... 9 joints" niet, want een koper die de gratis versie probeert ziet de nek weigeren. |

## Moet (blokkeert akkoord)
1. Zet de toevoeging alleen achter Pro en haal "measured" weg. Voorstel EN (alle vijf Engelse plekken):
   `Free: one joint at a time, about 50 clicks for a full figure. Pro: one button for all of them (all 9 joints on the VRoid sample avatar).`
   Op itch gratis en Gumroad gratis dezelfde zin met "See the difference. " ervoor.
   Japans, met dezelfde aanpassing (55 tekens, totaal 5998 van 6000):
   `無料版は関節を1か所ずつ（全身でクリック約50回）、Proはボタンひとつで9か所すべて（VRoidサンプル）。`
   Weigert BOOTH: laat "（VRoidサンプル）" weg (47 tekens). Zet de juiste telling in de plakkaart (54 werd 55, niet 53).

## Kan (mag later)
1. Gumroad gratis: "(Mixamo, VRoid, Rigify and more)" ergens laten staan (C2).
2. Pro-pagina's: "one at a time" niet twee keer na elkaar (C1).
3. JA: "すべて" in plaats van "全部" als de oude regel blijft (C4).
4. Na plaatsen: per pagina curl en zoeken op "50 clicks" / "約50回", en kijken dat de utm-links op de gratis pagina's er nog staan.

## Nakeuring, za 12 dec 2026, zelfde keurder
Akkoord: ja
- Moet 1 verwerkt: de EN-zin staat op alle vijf Engelse plekken met "(all 9 joints on the VRoid sample avatar)", zonder "measured". De toevoeging staat nu alleen achter Pro. Klopt.
- JA: `無料版は関節を1か所ずつ（全身でクリック約50回）、Proはボタンひとつで9か所すべて（VRoidサンプル）。` is 55 tekens (python len), met regeleinde 5998 van 6000. Klopt. Terugval zonder "（VRoidサンプル）" is 44 tekens, klopt ook. Terugvertaling klopt.
- Kan 1 verwerkt: Gumroad gratis krijgt "It reads Mixamo, VRoid, Rigify and more." Waar (Pro-pagina's noemen dezelfde rignamen). Klein Kan: "It" volgt direct op het Pro-deel en leest goed; "Pro reads ..." zou nog net duidelijker zijn, geen blokkade.
- check.py: "Controle openbare repo: OK". Geen gedachtestreepjes in het Nederlands.
