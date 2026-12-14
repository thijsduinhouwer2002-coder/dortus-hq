# Keuring kerstkaart Click Joints Pro, ma 14 dec 2026 ±15:50 NL, aparte keurder (agent)
Wat ik keurde: `commercie/plaatsrij/2026-12-14-kerst.md` (niet gecommit, stand van 14 dec ±15:45 NL)
Akkoord: nee

Alles gelezen met curl op ma 14 dec 2026 tussen 15:45 en 15:50 NL (14:45 UTC): Gumroad `click-joints-pro` en `yttrsb`, Superhive productpagina, voorpagina en /coupons, itch, BOOTH 9296907, BOOTH-zoeken "クリスマスセール" met tag VRChat, Superhive support artikel 300 en 315. De prijs zelf keur ik niet als besluit; alleen of het voorstel klopt en eerlijk is. Thijs beslist.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | **BOOTH heeft geen Studio voor ¥7,800.** De BOOTH-pagina 9296907 heeft één variant, ¥3,000 (`data-product-price="3000"`, geen 7800 of 7,800 in de pagina). De live tekst zegt nu letterlijk "Studio（$49・商用利用、Gumroadで購入）" en "Studio は Gumroad で購入できます". Toch staat in de prijstabel "¥7,800 Studio → ¥5,850", in de Japanse eerste alinea "Studio（商用利用）¥7,800 → ¥5,850" en in de stappen voor de hoofdchat "BOOTH: prijzen ¥2,250 / ¥5,850". Een BOOTH-koper ziet dan een Studio-prijs die nergens te koop is; op Gumroad betaalt hij $49 (met GIFT25 $36.75). De bron (`plak-brug-gratis-kit.md`) noemde "約¥7,800" als omrekening, geen BOOTH-prijs. | feit | hoog | curl BOOTH 9296907: één variation-item ¥ 3,000 |
| A2 | **Losse kerstregel (punt 0) noemt een code, maar "past bovenaan elke winkeltekst".** Op Superhive (campagne zonder code), itch (ingebouwde sale) en BOOTH (prijs verlaagd) bestaat geen code; "Code GIFT25 at checkout" daar stuurt kopers naar een code die niet werkt. Punt 3 per winkel doet het wel goed (Superhive en itch zonder code). | feit | hoog | tekst punt 0 tegen punt 3 en 4 |
| A3 | Prijzen nu kloppen: Gumroad $19 (`"price":19.0`) en Studio $49 (variant +$30); Superhive `"price":"19.00"` met Personal $19 en Studio $49 als varianten op Superhive zelf; itch `"price":"19.00"`, Studio daar via Gumroad; kitdienst `"price":29.0`. Rekensom 25%: $14.25, $36.75, ¥2,250 klopt. | feit | hoog | curl, zie boven |
| A4 | Kitdienst-blok klopt met de live pagina `yttrsb`: "within 5 days", STL per deel in mm, ±30 cm of meer, Fit test strip, "A picture of your figure pulled apart", "you get your money back", "We don't print or ship anything", bestand wissen na afloop, alleen zelfgemaakte VRoid-avatars. | feit | hoog | curl `yttrsb` |
| A5 | Data kloppen: 14 dec is maandag, dus vr 18 dec, wo 23 dec, do 24 dec, vr 1 jan 2027. 18 dec plus 5 dagen is 23 dec. De pagina zegt "We send your kit within 5 days" na het sturen van het bestand; met "order and send your file by Friday 18 December" sluit dat. Geen uur genoemd (18 dec 23:59 NL of eerder). | feit | hoog | kalender, kittekst |
| A6 | Superhive-voorwaarden kloppen met artikel 315: dashboard > Sale Campaigns > Shop Sale Campaigns > New Sale Campaign; Name, Slug (filterlink `products?sale_campaign=`), Start en End "in Central Daylight Time (CDT)", Percent als getal, Flat Rate in centen, Include All Products, alleen gepubliceerde producten, tot 30 minuten, staat stil tijdens een sitebrede sale, "Seasonal promotions: Align with holidays". Geen inschrijving en geen sluitdatum: klopt. Omrekening 00:00 NL = 17:00 Centrale tijd dag ervoor (CST, UTC min 6) klopt. Artikel 300: "quarterly", "Most sales offer 25%": klopt. | feit | hoog | curl artikel 315 en 300 |
| A7 | Afkijken klopt: /coupons toont samukashvili "Unlimited uses until Dec 25" 50% 12 dagen, movec "Xmas deal" 50% 13 dagen "50 remaining uses", amensalt "Year-End Sale ... 24% OFF ($18.99 Individual / $75.92 Indie Studio)" 18 dagen, moyu_ch "Fleshy Year-End Sale" 40% 19 dagen. BOOTH: 231 uitslagen, 【クリスマスセール半額】じぶんハニーシステム en "クリスマスセール！..." gezien. Voorpagina Superhive: Cleave staat bij "Popular Items On Sale This Week" (min 15%). | feit | hoog | curl /coupons, voorpagina, BOOTH-zoeken |
| A8 | Superhive Cyber Sale 2026 was 35%, niet 25% (`commercie/geplaatst.md` regel 91). De zin "Black Friday gaven we ook 25% (CYBER25)" klopt voor Gumroad, maar wie op Superhive kocht kreeg 35%. Het argument "kerst lager dan Black Friday doet pijn" verandert daardoor niet, wel de feitelijke vergelijking. | feit | midden | geplaatst.md 27 nov |
| A9 | Link `/l/click-joints-pro/GIFT25` staat als GOK, maar CYBER25 werkte al via precies die vorm ("CYBER25 werkt via de salelink (25%, $14,25)", geplaatst.md regel 89). Kan DERDEN of GEZIEN worden. | feit | hoog | geplaatst.md 27 nov |
| A10 | Nakijkregel Superhive `grep '"price":"14.25"'`: of de JSON-LD van Superhive de saleprijs toont is niet bekend; Cleave op de voorpagina toont een bereik met "- 15%". | vermoeden | laag | na de start één curl op een product met een campagne |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Nergens dat wij printten, dat het klikt, of dat de figuur voor de 25ste klaar is. Integendeel: elke winkeltekst zegt dat printen dagen duurt en het misschien na de 25ste wordt; de kitdienst belooft bestanden, niet de figuur. Goed. | feit | hoog | regel 5 |
| B2 | Licentie: Personal zegt live "Please do not sell the STLs, prints or figures you make with it". "A gift for yourself or your fans" botst daar niet mee (geven is geen verkopen), en Gumroad en Superhive zeggen erbij "Selling ... Choose Studio". Bij itch, de dortus-balk, de mail-P.S. en de clips staat die Studio-zin niet; op de itch- en BOOTH-pagina zelf staat de licentie wel. Kitdienst: open vraag voor Thijs eerlijk gemeld, tekst zegt niet "sell". | feit | hoog | regel 5 |
| B3 | "Printing a figure of 30 cm takes your printer days" en "kost dagen" staan in de klanttekst zonder bron; in het werk zelf als GOK gemerkt. Het is een waarschuwing, geen belofte, en past bij wat de lat zegt; ik laat het staan. | vermoeden | midden | regel 5 |
| B4 | Cijfers hebben GEZIEN, DERDEN of GOK. Uitzondering: "Black Friday gaven we ook 25% (CYBER25, CG Channel)" zonder label (zie A8). | feit | hoog | GEZIEN/DERDEN/GOK |
| B5 | Geen gedachtestreepjes in eigen tekst (alleen in het citaat "Xmas deal - 50% off" van movec). `〜` in het Japans is een golfstreep, geen gedachtestreepje. `check.py`: "Controle openbare repo: OK". Geen persoonsgegevens. | feit | hoog | regel 2 en 8 |
| B6 | Geen prijs live voor Thijs' ja: het werk zegt dat duidelijk, en scheidt teksten met en zonder korting. Kitdienst-blok mag zonder prijs-ja: klopt, de prijs blijft $29. | feit | hoog | regel 1 en 4 |
| B7 | Clips: werk zegt zelf dat video stilstaat sinds 12 dec en alleen na ja van Thijs; beelden zonder nep-rok. Goed. | feit | hoog | besluit 12 dec |
| B8 | Losse regel zonder korting met "We make the kit for you ($29)" bovenaan de Superhive-tekst verwijst naar een dienst op Gumroad. Of Superhive verwijzen naar verkoop elders toestaat, weet ik niet. | vermoeden | laag | winkelregels Superhive |

## Deel C: zou een koper het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | De droom staat voorop en de kop "Your avatar as a figure: a gift for yourself or your fans" is sterk en kort. | | |
| C2 | Gumroad-blok noemt de nieuwe prijs niet; amensalt zet "$18.99 Individual / $75.92 Indie Studio" in de kop, en dat werkt beter voor wie twijfelt. | "Holiday sale: Pro $14.25 (was $19), Studio $36.75 (was $49) until 1 January, code GIFT25." | klein |
| C3 | De eerlijke zin over printtijd staat op regel 3 van 5, op de plek die de droom moet dragen. Hij is goed, maar lang. | Korter: "Big prints take days: start now, or make it your holiday-break project." | klein |
| C4 | Kitdienst: "Want the files before Christmas?" is een goede, echte deadline. Geen grens op aantal: komen er op 18 dec tien bestellingen, dan haalt de ploeg 23 dec misschien niet. | Uur erbij ("by Friday 18 December, 23:59 CET") en zelf een maximum houden (bijv. eerste 10 kits). | klein |
| C5 | "Turn your VRoid, VRChat or VTuber avatar into ..." zonder licentiezin, terwijl de kitdienst bewust gekochte avatars weigert. Een koper met een gekochte BOOTH-avatar weet niet dat hij misschien niet mag printen. | Half zinnetje "(if its licence allows printing)" of bij VRoid houden. | klein |
| C6 | Japans: natuurlijk en juist. 「あなたのアバターを、手に取れるフィギュアに。自分へのごほうびにも、ファンへのプレゼントにも。」 leest als echte BOOTH-tekst; 「25日に間に合わないこともあるので、年末年始の楽しみにどうぞ。」 is vriendelijk en eerlijk. De titelprefix 【クリスマスセール25%OFF・1/1まで】 past bij wat BOOTH-makers doen. Alleen de Studio-regel klopt niet (A1); 「ファンに販売する場合は Studio（商用利用）」 moet "Gumroad で" erbij. | zie Moet 1 | klein |

## Deel C: is het goed genoeg?
Geen hoofdbeeld, dus geen blinde test nodig. Vergeleken met amensalt "Year-End Sale: 24% OFF BLayers PRO ($18.99 Individual / $75.92 Indie Studio)" en samukashvili "50% off ... Unlimited uses until Dec 25" op https://superhivemarket.com/coupons, en 【クリスマスセール半額】じぶんハニーシステム op BOOTH.
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 7 | Kop en Japans zijn op niveau; Gumroad-blok mist de nieuwe prijs die amensalt wel toont (C2), en de BOOTH-Studio-prijs is fout (A1). |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Droom plus eerlijke deadline plus kitdienst voor wie geen Blender wil: duidelijk aanbod. |
| Zou Thijs er trots op zijn? | 8 | Eerlijk over printtijd en licentie, goed afgekeken, Superhive-uitleg juist. Met A1 erin zou hij zich schamen tegenover een BOOTH-koper. |

## Moet (blokkeert akkoord)
1. **BOOTH Studio-prijs weg.** Er is op BOOTH geen Studio van ¥7,800; Studio is $49 op Gumroad. Pas aan in de prijstabel, de Japanse eerste alinea en stap 3 voor de hoofdchat. Bijvoorbeeld: 「Pro（個人利用）¥3,000 → ¥2,250、Studio（商用利用・Gumroad）$49 → $36.75（コード GIFT25）」 en 「ファンに販売する場合は Gumroad の Studio（商用利用）を選んでください。」 BOOTH-stap: alleen ¥3,000 → ¥2,250.
2. **Losse kerstregel met code (punt 0) alleen waar een code werkt** (Gumroad en dortus.com), of een tweede versie zonder "Code <CODE> at checkout" voor Superhive, itch en BOOTH. Nu staat er "past bovenaan elke winkeltekst".

## Kan (mag later)
- C2: nieuwe prijzen in de kop van het Gumroad-blok, zoals amensalt.
- C3: printtijd-zin korter.
- C4: uur bij de kitdeadline (18 dec 23:59 CET) en zelf een maximum aantal kits voor kerst.
- C5: licentiezin bij "VRChat avatar".
- A8 en B4: "Black Friday" zin labelen (GEZIEN, geplaatst.md) en melden dat Superhive Cyber Sale 35% was.
- A9: Gumroad-link met `/GIFT25` is al bewezen vorm (CYBER25, 27 nov); GOK mag DERDEN of GEZIEN worden.
- A10: Superhive-nakijkregel niet alleen op `"price":"14.25"` laten leunen; ook op het "- 25%"-label op de pagina letten.
- B2: Studio-zin ("Selling them? Choose Studio.") ook achter de itch-regel en de mail-P.S. als er ruimte is.
- B8: nagaan of Superhive een verwijzing naar de Gumroad-kitdienst in de producttekst toestaat; zo niet, de zin zonder korting op Superhive zonder kitdienst plaatsen.

## Nakeuring (ma 14 dec 2026, zelfde keurder, alleen de 2 moet-punten)
- Moet 1 opgelost: prijstabel BOOTH noemt alleen ¥3,000 (één variant) en Studio via Gumroad; Japanse alinea 「Pro（個人利用）¥3,000 → ¥2,250、Studio（商用利用・Gumroad）$49 → $36.75（コード GIFT25）」 en 「ファンに販売する場合は Gumroad の Studio（商用利用）を選んでください。」; stap 3 alleen ¥2,250. Geen ¥7,800 of ¥5,850 meer in het bestand.
- Moet 2 opgelost: punt 0 heeft nu een versie met code alleen voor Gumroad en dortus.com, en een versie zonder code voor Superhive, itch en BOOTH.
- Gumroad-kop toont nu "Pro $19 → $14.25, Studio $49 → $36.75 with code GIFT25", zoals amensalt. Geen gedachtestreepjes, check.py OK.
- Kan blijft open: printtijd-zin korter, uur en maximum bij de kitdeadline, Superhive en verwijzing naar de Gumroad-kitdienst.

Nakeuring: Akkoord ja. Cijfers 8 / 8 / 8.
