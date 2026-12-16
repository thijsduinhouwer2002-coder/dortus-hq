# Kerstkorting Click Joints Pro: 30% van 22 tot en met 26 dec (kaart voor de hoofdchat)

**Vandaag al in te stellen, met begindatum:** de Superhive-campagne (stap S1 tot S4) en de Gumroad-kortingscode met geldigheidsperiode (stap G1). Beide gaan vanzelf aan en uit. Het vinkje "Automatically apply discount code" op Gumroad (stap G2) mag ook vandaag, met een controle op 17 dec (zie G2).

Besluit: Thijs 16 dec 21:56, "ja zeker mag die korting" (onderste regel `organisatie/besluiten.md`). Alleen Superhive en Gumroad, zonder code die de klant moet typen. BOOTH staat hieronder alleen als voorstel. Gemaakt 16 dec ±22:00 (date -u plus 1 uur), door een agent; niets is ingesteld.

## Venster en prijzen

Eén venster voor alle winkels, zo gekozen dat in Europa en Amerika elke dag van 22 tot en met 26 dec volledig in de korting valt:
- **Begin:** di 22 dec 00:00 Amsterdam (= ma 21 dec 17:00 Central Time).
- **Eind:** zo 27 dec 06:59 Amsterdam (= za 26 dec 23:59 Central Time).

| Wat | Nu (GEZIEN 16 dec met curl) | Tijdens de korting (-30%) |
|---|---|---|
| Pro Personal, Gumroad | $19 (`price_cents` 1900) | **$13.30** |
| Pro Studio, Gumroad | $49 (variant +$30) | **$34.30** |
| Pro Supporter, Gumroad | $24 (variant +$5, `quantity_left` 0, dus uitverkocht en niet te koop) | $16.80, niet zichtbaar |
| Pro, Superhive | $19, licentie tot $49 (`min_price` 1900, `max_price` 4900, `on_sale` false) | **$13.30**; Studio **$34.30** (GOK dat de 30% ook op de licentie werkt, controle S5) |
| Pro, BOOTH (voorstel) | ¥3,000 (item 9296907, één variant) | **¥2,100** |
| Pose & Print Bundle (Pro + Click Bind), Gumroad | $27 | blijft $27, niet in het besluit. Pro $13.30 plus Bind $14.99 is $28.29, dus de bundel blijft de goedkoopste route; niets aan doen. |

Bronnen: https://duinhouwer8.gumroad.com/l/click-joints-pro , https://superhivemarket.com/products/click-joints-pro , https://booth.pm/ja/items/9296907.json (alle GEZIEN 16 dec).

## 1. Superhive (eigen sale-campagne)

**Hoe het werkt** (DERDEN, https://support.superhivemarket.com/article/315-creator-sale-campaigns , gelezen 16 dec met curl):
- Een maker zet zelf een campagne met begin- en eindtijd. De prijs gaat vanzelf omlaag en vanzelf terug. Je mag hem weken vooruit aanmaken.
- Tijden staan in Central Time (de help zegt CDT; in december is het CST, UTC-6; GOK welke Superhive echt rekent, het scheelt hooguit een uur).
- Na de begintijd kan het tot 30 minuten duren voor de korting zichtbaar is (herindexering).
- Percentage of vast bedrag. Geen minimale korting, geen maximale duur en geen grens aan hoe vaak genoemd in de help (GEZIEN: staat er niet; dus GOK dat er geen grens is). Enige ondergrens: onder $1 wordt $1.
- **Valkuil:** een eigen campagne werkt niet zolang er een sitebrede Superhive-sale loopt, ook niet als je product daar niet aan meedoet. De help raadt aan een dag afstand te houden. Superhive doet zulke sales per kwartaal (DERDEN, artikel 300); op de voorpagina en in /posts staat op 16 dec geen wintersale (GEZIEN, wel een "Christmas Gifts"-bundel van een maker en een cadeaukaartenbericht).
- **Lijst "On sale":** https://superhivemarket.com/products?on_sale=true (GEZIEN, de link "SALE" in het menu). Producten met een lopende korting staan erin met de oude prijs doorgestreept (GEZIEN 16 dec: Explodify $28 doorgestreept, `"on_sale":true` in de paginadata). Hoe de lijst sorteert is niet te zien (GOK: op verkopen of op recentheid).
- **Cleave in de Google-index:** links naar Cleave met `src=on_sale&num=1` en `num=2`, dus tijdens zijn Black Friday-korting (27 nov tot 2 dec, -35%, zonder code) stond hij op plek 1 en 2 van "On sale" (DERDEN, Google-index, zie `commercie/vindbaar/2026-12-16-cleave-groei.md` sectie 2). Een nieuwe WebSearch van 16 dec gaf die links niet terug (GEZIEN, de zoekmachine vindt ze nu niet), dus dit rust op het bestand van 16 dec.

**Stappen voor de hoofdchat (makerdashboard Superhive):**
- **S1.** Kijk eerst bij Sale Campaigns, Sitewide Sale Settings (https://superhivemarket.com/creator/sitewide_settings) of er van 21 tot 27 dec een sitebrede sale gepland staat. Staat er een: stop en meld het, want dan gaat onze campagne niet aan.
- **S2.** Sale Campaigns, Shop Sale Campaigns, knop **New Sale Campaign**. Vul in:
  - Name: `Christmas 2026 Pro 30` (alleen voor ons zichtbaar)
  - Slug: `christmas-2026` (filterlink wordt https://superhivemarket.com/products?sale_campaign=christmas-2026)
  - Start Time: `2026-12-21 17:00`
  - End Time: `2026-12-26 23:59`
  - Discount Type: percentage
  - Discount Percent: `30` (zonder %-teken)
  - "Include All Products": **uit**
- **S3.** Add Product, zoek `Click Joints Pro`, kies alleen dat product (niet Click Bind, niet Click Cuts).
- **S4.** Oranje knop **Create Sale campaign**. Controleer dat de campagne in de lijst staat met de juiste data.
- **S5.** Op **ma 21 dec** S1 nog eens (Superhive kan nog een wintersale aankondigen). Op **di 22 dec ±00:45** (na de herindexering): `curl -sL https://superhivemarket.com/products/click-joints-pro | grep -o '"price":[0-9]*\|"on_sale":[a-z]*'` moet `"on_sale":true` en `"price":1330` geven, en de Studio-licentie $34.30 tonen. Zo niet: campagnestatus in het dashboard nakijken (rood kruisje = sitebrede sale actief). Gaat de campagne niet aan, dan in banner en Shorts "on Superhive" weghalen, zodat niets belooft wat er niet is.
- Productbeschrijving op Superhive: **niet aanpassen.** De doorgestreepte prijs toont Superhive zelf.

## 2. Gumroad (code die vanzelf wordt toegepast)

**Hoe het werkt** (DERDEN, https://gumroad.com/help/article/128-discount-codes , gelezen 16 dec met curl):
- Een kortingscode kan vooraf worden gemaakt met een **geldigheidsperiode** (begin en eind).
- In de producteditor bij de prijs: **Automatically apply discount code**. Dan krijgt elke klant de korting zonder iets te typen of een speciale link; de productpagina toont de oude prijs doorgestreept met de nieuwe ernaast.
- Loopt de geldigheid af, dan betaalt de klant gewoon weer de volle prijs. Er blijft dus geen korting per ongeluk hangen.
- Een procentcode werkt op de hele prijs van de gekozen variant, dus Personal en Studio tegelijk (GOK op basis van de help: "percentage off of your full price"; controleer het op 22 dec met curl, zie G4).
- Komt iemand binnen met een andere code (link of `?offer_code=`), dan geldt de grootste korting; kortingen stapelen niet. Hetzelfde voor koopkrachtkorting (PPP): de grootste wint.
- Alternatieven bekeken: een link `/l/click-joints-pro/CODE` of `?offer_code=CODE` werkt alleen voor wie via die link komt; wie via Discover, het profiel of een oude link komt, mist de korting. De prijs met de hand verlagen kan ook, maar dan is er geen doorgestreepte prijs, en terugzetten moet met de hand (foutgevoelig, twee prijzen). **De automatische code met einddatum is het minst foutgevoelig.**

**Stappen voor de hoofdchat (Gumroad, ingelogd):**
- **G1.** Checkout, tab Discounts, **New discount**:
  - Code: `XMAS30` (alleen letters en cijfers)
  - Products: alleen **Click Joints Pro: your VRoid character as a poseable 3D print** (niet "All products", niet de bundel)
  - Type: percentage, `30`
  - Limit quantity: leeg (onbeperkt)
  - Limit the validity period: aan. Begin `2026-12-22 00:00`, eind **`2026-12-27 06:59`**, als het formulier in Amsterdamse tijd staat. Staat er een andere tijdzone bij (kijk naast het veld of in Settings van het account), reken dan naar dezelfde momenten: begin 21 dec 23:00 UTC, eind 27 dec 05:59 UTC.
  - Ziet het formulier ook een optie "Apply automatically on product pages": **uit laten**; het vinkje in de producteditor (G2) regelt het, één van de twee is genoeg.
  - Minimum amount, minimum quantity, Limit to new/existing customers: allemaal **uit** ("Limit to new customers" kan niet samen met automatisch toepassen).
  - Opslaan.
- **G2.** Producteditor van Click Joints Pro, sectie prijs: **Automatically apply discount code** aan, kies `XMAS30`, opslaan. De help zegt alleen dat de code niet verlopen mag zijn; dat een code met een begindatum in de toekomst gekozen kan worden is GOK. Twee gevallen:
  - Gumroad weigert het, of de pagina toont direct al een doorgestreepte prijs: zet het vinkje uit en zet het pas op **ma 21 dec ±23:30** aan.
  - Gumroad neemt het en de pagina toont gewoon $19: laten staan.
  - Controle **direct na het opslaan** in een privévenster (vóór 22 dec mag er geen doorgestreepte prijs staan, anders ziet een klant $13.30 en betaalt hij $19), en nog eens op 17 dec: `curl -sL https://duinhouwer8.gumroad.com/l/click-joints-pro | sed 's/&quot;/"/g' | grep -o '"discount_code":[^,]*'` en de getoonde prijs.
- **G3.** Productbeschrijving op Gumroad: **niet aanpassen.** De doorgestreepte prijs komt vanzelf, en een kortingszin in de beschrijving moet je weer weghalen.
- **G4.** Controle **di 22 dec ±00:30** (en nog eens 08:00): dezelfde curl moet een code tonen, en in een privévenster moet de pagina $19 doorgestreept met $13.30 laten zien, en bij Studio $49 doorgestreept met $34.30. Klopt het niet: vinkje G2 uit, code G1 nakijken.

## 3. Wat verder de korting noemt

**Links:** alle bestaande links blijven werken, want de korting zit op het product, niet in de link. Geen nieuwe links nodig. Nieuwe links in Shorts en posts krijgen zoals altijd een eigen `utm_source` (bijvoorbeeld `utm_source=yt-short&utm_campaign=xmas30`).

**dortus.com:** 32 pagina's noemen "$19" (GEZIEN, `grep` in `dortus-site`, zonder Split Pro en Click Cuts), met in de knoppen teksten als "Get Click Joints Pro, $19". Die allemaal omzetten en weer terugzetten is foutgevoelig. Voorstel: **knoppen en prijzen laten staan** (de klant betaalt dan minder dan de knop zegt, nooit meer) en **één regel bovenaan** op deze 5 pagina's: `/`, `/click-joints/`, `/click-joints/vroid/`, `/avatar/vroid-figure/`, `/click-joints/merch/`. De regel toont zichzelf alleen binnen het venster, zodat er niets blijft hangen als het terugzetten op 27 dec vergeten wordt. Bouwen en live zetten doet de maker van de site (CLAUDE.md, gekeurde pagina zet de maker zelf live, met curl controleren). Voorbeeld:

```html
<p class="kerst-sale" hidden data-van="2026-12-21T23:00:00Z" data-tot="2026-12-27T05:59:00Z">Christmas sale: turn your character into a poseable figure for 30% less. Click Joints Pro is 30% off from Dec 22 to Dec 26. Personal $13.30 (normally $19), Studio $34.30 (normally $49). Applied automatically on Gumroad and Superhive, no code needed.</p>
<script>document.querySelectorAll('.kerst-sale').forEach(function(e){var n=Date.now();if(n>=Date.parse(e.dataset.van)&&n<Date.parse(e.dataset.tot))e.hidden=false;});</script>
```

De gestructureerde data (`"price": "19"` in JSON-LD) blijft staan: vijf dagen, en de volle prijs is daarna weer waar.

**De Japanse pagina's** (`/ja/...`) verwijzen naar BOOTH. Zonder ja op het BOOTH-voorstel daar **niets** over korting zetten, anders belooft de pagina iets wat BOOTH niet geeft.

**Shorts en posts** (Roep plaatst, aankondigen mag vanaf vandaag, want het is waar dat de korting op 22 dec begint):
- Titelregel: `Your VRoid as a poseable figure: 30% off for Christmas, Dec 22 to 26`
- Beschrijvingsregel: `Click Joints Pro is 30% off from Dec 22 to Dec 26: Personal $13.30, Studio $34.30 with a commercial licence. Applied automatically on Gumroad and Superhive, no code needed.`
- Op de laatste dag (26 dec) mag: `Last day of the Christmas sale: Click Joints Pro 30% off until midnight US Central time.` Pas op die dag, niet eerder.

**Niet doen:** geen aftelklok, geen "only X left", geen "last chance" vóór 26 dec, geen "biggest sale ever". Niets noemen uit v1.3.

## 4. BOOTH (voorstel, niet besloten)

- BOOTH heeft geen ingebouwde sale met begin- en einddatum (GOK, sterk: de itemdata van BOOTH heeft geen veld voor een oude prijs of een sale, GEZIEN in `booth.pm/ja/items/9296907.json`; de hulpsite van BOOTH geeft met curl een 403, dus niet in de help nagelezen). Makers doen het met de hand: prijs omlaag en セール in de titel of de beschrijving (DERDEN, bijvoorbeeld https://booth.pm/ja/items/7693896 met "80%SALE" in de naam).
- Voorstel, als Thijs ja zegt: op **di 22 dec 00:00 Japanse tijd (ma 21 dec 16:00 Amsterdam)** de prijs van Click Joints Pro (9296907) met de hand van ¥3,000 naar **¥2,100**, en bovenaan de beschrijving één regel. Op **zo 27 dec 00:00 Japanse tijd (za 26 dec 16:00 Amsterdam)** terug naar ¥3,000 en de regel weg.
- De naam niet aanpassen: de zoekkaart toont maar 25 tekens en het zoekwoord moet vooraan blijven (les uit Ruflo, 15 dec).
- Tekstregel (Japans), bovenaan de beschrijving:
  `【クリスマスセール】12月22日〜12月26日（日本時間）は30%OFF（¥3,000 → ¥2,100）。クーポン不要、この価格でそのまま購入できます。`
- Daarna ook op de Japanse pagina's van dortus.com dezelfde regel, met dezelfde datumcontrole als hierboven (venster in JST: `2026-12-21T15:00:00Z` tot `2026-12-26T15:00:00Z`).
- Risico: met de hand aan en uit, dus twee momenten waarop het mis kan gaan. Daarom alleen met een ja van Thijs.

## 5. Terugzetplan zondag 27 december

| Winkel | Wat gebeurt vanzelf | Wat de hoofdchat doet (27 dec ±08:00 Amsterdam) |
|---|---|---|
| Superhive | Prijs terug naar $19 / $49 na 26 dec 23:59 CT | `curl -sL https://superhivemarket.com/products/click-joints-pro \| grep -o '"on_sale":[a-z]*'` moet `false` geven en `"price":1900`. Zo niet: campagne in het dashboard op inactief of eindtijd nakijken. |
| Gumroad | Code `XMAS30` verloopt, klant betaalt weer $19 / $49 | In de producteditor "Automatically apply discount code" **uit** (opruimen, zodat er niets blijft hangen). Daarna de curl uit G2: `"discount_code":null`, en in een privévenster geen doorgestreepte prijs. De code zelf laten staan (cijfers blijven bewaard). |
| dortus.com | De regel verbergt zich vanzelf | De maker haalt de regel en het scriptje weg in de eerstvolgende run en controleert met curl dat "Christmas sale" niet meer in de pagina's staat. |
| Shorts en posts | blijven staan | Geen nieuwe kerstkorting-posts meer na 26 dec. Oude Shorts laten staan (ze noemen een datum). |
| BOOTH (alleen bij ja) | niets | Al op 26 dec 16:00 Amsterdam: prijs terug naar ¥3,000, regel weg; `booth.pm/ja/items/9296907.json` moet `"price":"¥ 3,000"` geven. |

## 6. Meten

- Verkopen Click Joints Pro per winkel van 22 tot en met 26 dec, tegen 17 tot en met 21 dec (Gumroad per klant met datum en bedrag, Superhive-teller en dashboard). In `meters/stand.md`.
- Plek in https://superhivemarket.com/products?on_sale=true op 22 dec en 24 dec (GEZIEN met curl, positie van `/products/click-joints-pro` in de lijst).
- Kliks per `utm_source` uit de Shorts.

## Keuring

Gekeurd door keurder-kerstkorting, 16 dec 22:10: `commercie/plaatsrij/keuring-2026-12-16-kerstkorting-pro.md`. Akkoord nee met drie moet-punten (weekdag 27 dec, controle Superhive bij de start, Gumroad-controle direct na G2); alle drie verwerkt, plus de kan-punten A11, A12 en C1 tot C4.
