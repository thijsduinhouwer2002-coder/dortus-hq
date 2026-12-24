# Keuring antwoord Gin (Hamill's House of 3D Prints, Studio gratis), 17 dec 2026, aparte keurder
Wat ik keurde: commercie/antwoorden/2026-12-17-gin-hamill-ja.md (tekst onder "---"), ongecommit
Gelegd naast: 2026-12-15-litlee-ja.md met keuring, en ronde 9 mail 2 (commercie/plaatsrij/2026-12-17-outreach-ronde9-affiliates.md, "### 2.")
Akkoord: ja, mits moet 1 (code eerst aanmaken en met curl controleren)

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Variant "Studio (commercial licence, up to 5 people)" staat letterlijk op https://duinhouwer8.gumroad.com/l/click-joints-pro (price_difference_cents 3000) | feit (curl 17 dec) | hoog | |
| 2 | Omschrijving op de pagina: "Commercial licence: sell the figures, prints and articulated STLs you make, also on commission. Up to 5 people. Same download as Personal." De mail volgt dit trouw | feit (curl 17 dec) | hoog | |
| 3 | "latest 1.2.30, 15 Dec" staat op de pagina; "The newest version is 1.2.30" klopt | feit (curl 17 dec) | hoog | |
| 4 | custom_button_text_option null, dus de knop heet "I want this!" | feit | hoog | |
| 5 | CJH[code staat bij Thijs] bestaat nog niet: /l/click-joints-pro/CJH[code staat bij Thijs] geeft discount_code {"valid":false,"error_code":"invalid_offer"}. Verstuurd zonder code ziet Gin geen $0 maar de volle Studio-prijs | feit (curl 17 dec) | hoog | curl na aanmaken: valid true, 100 procent, alleen Studio |
| 6 | Docs https://dortus.com/click-joints/docs/ geeft 200; id="first-figure" bestaat | feit (curl 17 dec) | hoog | |
| 7 | Docs: "No rig? Put the 3D cursor on a joint and click Shoulder, Elbow, Hip, Knee, Ankle or Neck." De mail zegt hetzelfde | feit (curl 17 dec) | hoog | |
| 8 | "places the ball joints and hinges" klopt met de docs (ballen bij schouders, nek, heupen; scharnieren bij ellebogen en knieën) | feit | hoog | |
| 9 | "two arms and two legs, from about 25 cm (10 in)" staat niet in de docs (die zeggen ongeveer 30 cm), maar is gelijk aan de eerste mail aan Gin en aan het gekeurde litlee-antwoord. Geen tegenspraak | feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen bewering dat het klikt of past, niet dat wij printten; "if a print works out" laat het open | feit | hoog | 5 |
| 2 | Geen v1.3, geen voorwaarden aan content, geen verkooppraat | feit | hoog | opdracht |
| 3 | Geen gedachtestreepjes (grep: 0) | feit | hoog | 8 |
| 4 | check.py: "Controle openbare repo: OK" | feit | hoog | 2 |
| 5 | utm_source=outreach-hh3dp op beide links; past bij utm_content=hh3dp uit de eerste mail | feit | hoog | meten |
| 6 | Beantwoordt beide vragen: toegang (link, stappen, $0) en de commerciële licentie (wat mag, tot 5 personen) | feit | hoog | opdracht |

## Deel C: zou zij het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Zij schreef dat ze eerst met eigen modellen willen experimenteren voor ze over content praten. De mail zegt daar niets over; een zin dat dat precies goed is haalt druk weg | zie kan 1 | klein |
| 2 | "for up to 5 people" achter "also on commission" leest alsof je aan hooguit 5 mensen mag verkopen | zie kan 2 | klein |
| 3 | "license" en "licence" door elkaar; Gumroad gebruikt "licence" | zie kan 3 | klein |
| 4 | Toon warm en kort, volgorde goed: dank, link, ophalen, licentie, wat Pro doet voor haar man, eerlijke grens, wens om foto | | |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit? | 8 | Even helder als het gekeurde litlee-antwoord, elke bewering klopt met pagina en docs |
| Zou ik het zelf gebruiken op basis hiervan? | 8 | Weet wat te klikken en wat de licentie dekt; de handroute past bij iemand die al zelf gewrichten maakt |
| Zou Thijs er trots op zijn? | 8 | Warm, eerlijk, geen druk |

## Moet
1. CJH[code staat bij Thijs] aanmaken vóór verzenden (100 procent, alleen variant Studio, 1 gebruik, geen einddatum), daarna `curl -s https://duinhouwer8.gumroad.com/l/click-joints-pro/CJH[code staat bij Thijs]` en zien dat discount_code valid true geeft. Nu: invalid_offer.

## Kan
1. Haar wens erkennen (deel C 1). Na "That's great to hear, thank you!" toevoegen:
   "Trying it on your own characters first is exactly the right way, no need to plan any content."
2. Licentiezin duidelijker (deel C 2). Vervang "The commercial licence in short: you may sell the figures, prints and articulated STLs you make with it, also on commission, for up to 5 people." door:
   "The commercial licence in short: you may sell the figures, prints and articulated STLs you make with it, also on commission. It covers up to 5 people, so you and your husband are both covered."
3. Eén spelling (deel C 3): "free Studio license" wordt "free Studio licence".
