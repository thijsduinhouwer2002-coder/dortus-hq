# Waarom 30 van 33 afhaken in de Gumroad-checkout van Click Joints Pro (14 dec 2026, 00:15)

Alleen curl en openbare bronnen; niets gekocht, niets ingevuld, geen browser op Gumroad. Aanleiding: 33 keer checkout geopend, 3 keer betaald, drop-off 90,9% (GEZIEN, `meters/winkels-2026-12-13.md`). Een deel van de 33 kan van onszelf zijn (localhost 20 views, GEZIEN, zelfde bestand). Wat al in `commercie/concurrentie/2026-12-12-mail-betaling.md` staat (kosten, PPP aanzetten, Workflows, reviews vragen) doe ik niet over.

Bron "Gumroad-broncode": Gumroad is open source, https://github.com/antiwork/gumroad (commit b2753418, 13 dec 2026). Dat is DERDEN: wat live draait kan iets afwijken.

## Top 5 oorzaken, waarschijnlijkste eerst

### 1. De grote knoppen op dortus.com slaan de productpagina over en openen meteen de kassa
- dortus.com linkt met `wanted=true` rechtstreeks naar de Gumroad-checkout: 4 knoppen op de home (hero "Get Click Joints Pro, $19", twee prijsknoppen, onderaan), 4 op /click-joints/, 2 op /click-joints/docs/, 1 op /yt/ (GEZIEN, curl van alle 51 adressen uit de sitemap, 14 dec 00:10).
- Wie op de hero klikt, ziet dus geen beelden, geen FAQ, geen terugbetaalbelofte, maar meteen een kaartformulier. Een nieuwsgierige klik telt dan als "checkout geopend" (GOK: dat Gumroad een `wanted=true`-bezoek als checkout telt, volgt uit hoe de trechter werkt, niet nagekeken in de cijfers).
- Gevolg: de 90,9% meet voor een deel nieuwsgierigheid, niet twijfel aan de kassa. De echte drop-off van mensen die de productpagina zagen is onbekend.
- **Verandering zonder geld:** haal `wanted=true` weg bij de hero-knop en de knop onderaan (laat hem bij de twee prijsknoppen, waar iemand al koos). Dan landt de bezoeker op de productpagina met beelden en FAQ. Meet een week via de umami-events `koop-gumroad-pro` tegen Gumroad-checkouts. Kleine sitewijziging, door de maker van dortus.com.
- **Ja van Thijs:** niet nodig.

### 2. Geen PayPal in onze checkout, wel bij de concurrenten
- Onze checkout biedt kaart en Stripe Link (`payment_method_types: ["card","link"]`), plus Apple Pay en Google Pay (`payment_element_wallets: true`). PayPal staat uit: `supports_paypal: null` (GEZIEN, curl gumroad.com/checkout?product=cswvkr, 14 dec 00:05).
- Hard Ops en Buildify: `supports_paypal: "native"` (GEZIEN, zelfde curl op hun checkout).
- Volgens de Gumroad-broncode is PayPal er alleen als de verkoper een PayPal-account koppelt of "pay with PayPal" aan heeft (DERDEN, https://github.com/antiwork/gumroad/blob/main/app/presenters/checkout_presenter.rb, functie `supports_paypal`).
- Wie geen creditcard heeft of die niet online wil gebruiken (jonge VRChat- en VTuber-kopers, veel EU-kopers), komt in de kassa en kan niet betalen. Hoeveel van de 30 dat zijn: GOK.
- **Verandering zonder geld:** in Gumroad, Settings > Payments, PayPal koppelen of aanzetten. Kost niets extra per verkoop bovenop de Gumroad-kosten (GOK, niet nagekeken).
- **Ja van Thijs:** ja, het is zijn Gumroad- en PayPal-account (inloggen, eventueel een zakelijk PayPal-account). Directe link: https://gumroad.com/settings/payments

### 3. De prijs springt aan de kassa omhoog voor EU- en Japanse kopers, en staat in dollars
- Btw komt er in de EU en het VK bovenop en kan niet inclusief: "Can I choose not to charge VAT on my digital products? Or make it inclusive? No." (DERDEN, https://gumroad.com/help/article/10-dealing-with-vat).
- Japan staat in de broncode bij de landen waar Gumroad belasting heft op alle producten (DERDEN, https://github.com/antiwork/gumroad/blob/main/lib/utilities/compliance/countries.rb, `COUNTRIES_THAT_COLLECT_TAX_ON_ALL_PRODUCTS`).
- Rekensom (GOK, met de gewone tarieven): Nederland 21% maakt $19 tot $22,99 en Studio $49 tot $59,29; Duitsland 19% $22,61; Japan 10% $20,90. Onze pagina zegt "Pro: $19, one payment" (GEZIEN, beschrijving).
- Valuta: Gumroad ziet ons als EU-bezoeker (`detected_buyer_currency: "eur"`) maar toont dollars (`display_mode: "default"`, GEZIEN). Buildify toont dezelfde bezoeker euro's (`buyer_currency_shown: "eur"`, `display_mode: "buyer_local"`, GEZIEN). Accept-Language nl of ja verandert niets aan de prijs, alleen `locale` (GEZIEN); Gumroad kiest de valuta op IP-adres (DERDEN, broncode `currency_helper.rb`, `buyer_currency_for_ip`).
- In de broncode is dit een schakelaar "Show buyers their local currency on product pages" in Settings > Payments, kop "Product pages"; hij verschijnt alleen als Gumroad de functie voor het account aan heeft gezet (DERDEN, https://github.com/antiwork/gumroad/blob/main/app/javascript/pages/Settings/Payments/Show.tsx).
- **Verandering zonder geld:** (a) kijk of die schakelaar bij ons staat en zet hem aan; (b) tekst op de pagina eerlijk maken: "Pro: $19, one payment (plus VAT in the EU, UK and Japan)". Dan is de sprong geen verrassing meer.
- **Ja van Thijs:** voor (a) inloggen bij Gumroad (zelfde link als punt 2). Voor (b) niet, wel keuren, het is winkeltekst. Een prijs die inclusief btw rond uitkomt (bijvoorbeeld $16 zodat het in NL rond $19 wordt) is een prijswijziging: ja van Thijs en keuring door Daan of Lotte.

### 4. Op het moment van betalen springt er een aanbod voor Click Cuts ($19) tussen
- Click Joints Pro heeft een cross-sell: "Figure too big for your printer bed? Add Click Cuts", prijs $19 (GEZIEN, `cross_sells` in de checkout-data).
- In de broncode verschijnt dat aanbod als venster nadat de koper op betalen drukt (status `offering`), met de knoppen "Continue without adding" en "Add to cart" (DERDEN, https://github.com/antiwork/gumroad/blob/main/app/javascript/pages/Checkout/Show.tsx en `components/Checkout/CrossSellModal.tsx`).
- Dat is de slechtste plek voor een extra vraag: de koper twijfelt al, en ziet nu ineens $38 en een tweede product. Bovendien staat Click Cuts sinds 9 dec in de vriezer ("niets meer promoten", CLAUDE.md).
- Hard Ops en Buildify hebben geen cross-sells en geen upsell (GEZIEN, `cross_sells` leeg).
- **Verandering zonder geld:** de cross-sell weghalen in Gumroad, Checkout > Upsells. Eén instelling.
- **Ja van Thijs:** alleen inloggen; past al bij zijn vriezerbesluit van 9 dec.

### 5. Geen enkel bewijs van andere kopers op de pagina, en de pagina noemt eerst wat mislukte
- Pro: 0 beoordelingen (`ratings.count: 0`), verkoper niet geverifieerd (GEZIEN). Hard Ops: 925 beoordelingen, gemiddeld 5,0, verkoper geverifieerd; Buildify: 3161 beoordelingen, gemiddeld 4,9 (GEZIEN, curl op hun productpagina's).
- Onze FAQ zegt eerlijk "on one buyer's own Mixamo model only the two elbows" en "not yet on an avatar bought from BOOTH", en bij installeren de foutmelding "acquire(): cookie doesn't exist!" (GEZIEN, beschrijving). Dat is goed volgens regel 5, maar zonder één tevreden koper ernaast weegt het zwaar (GOK).
- **Verandering zonder geld:** de 3 betalende kopers persoonlijk vragen om een beoordeling op Gumroad (Gumroad laat de maker daarom vragen, DERDEN, https://gumroad.com/help/article/222-product-ratings-on-gumroad). En de installatie-foutmelding van de productpagina naar de docs verplaatsen: wie nog niet kocht, hoeft die niet te lezen. De eerlijke zinnen over wat Pro wel en niet plaatst blijven staan.
- **Ja van Thijs:** niet nodig voor de tekst (wel keuren). De mails aan kopers gaan onder zijn naam: hoofdchat beslist, na keuring.

## Wat ik verder zag (kleiner of niet te bewijzen)

| Punt | Wat | Label |
|---|---|---|
| Prijs per variant | Personal $19, Studio +$30 = $49, Supporter +$5 maar uitverkocht en verborgen (`quantity_left 0`, `hide_sold_out_variants true`) | GEZIEN |
| Valuta product | USD | GEZIEN |
| Pay what you want | Nee (`pwyw: null`), geen minimumprijs boven $19 | GEZIEN |
| Termijnen | Mag wel (`eligible_for_installment_plans: true`), staat uit | GEZIEN |
| Terugbetalen | "14-day money back guarantee", geen kleine lettertjes | GEZIEN |
| Verplichte velden | Geen eigen velden (`custom_fields: []`), geen verzending; Gumroad vraagt zelf e-mail, betaalgegevens, land en bij VS of Filipijnen een ZIP, en een optioneel btw-nummer voor bedrijven | GEZIEN (velden leeg), DERDEN (broncode `PaymentForm.tsx`) |
| Fooi | Fooikeuze 0, 10 of 20%, standaard 0 (`has_tipping_enabled: true`). Hard Ops en Buildify hebben dat ook | GEZIEN |
| Kortingsveld | Geen (`has_offer_codes: false`) | GEZIEN |
| PPP | Vanaf een Nederlands IP is `ppp_details` leeg. Dat hoort zo: Gumroad geeft alleen details als de factor onder 1 ligt (broncode `link.rb`, `ppp_details`). Of PPP voor India of Brazilië werkt, kon ik met curl vanaf hier niet zien | GEZIEN (leeg), DERDEN (broncode) |
| PPP-controle | Wie niet door de land-check van kaart en IP komt, betaalt toch de volle prijs; die check kan uit | DERDEN, https://gumroad.com/help/article/327-purchasing-power-parity |
| iDEAL, Bancontact | Staan in de broncode, maar per verkoper achter een aparte live-vlag. Bij ons niet aangeboden (`payment_method_types` zonder ideal) | GEZIEN, DERDEN (broncode `buyer_currency_eligibility.rb`) |
| Japanse methoden | Konbini of PayPay biedt Gumroad niet aan; BOOTH wel (zie mail-betaling 12 dec) | GEZIEN in onze checkout-data, DERDEN in BOOTH-bestand |
| Oude kortingslink | `/l/click-joints-pro/CYBER25` geeft nu "Sorry, the discount code you wish to use is inactive" (`error_code: inactive`, GEZIEN). dortus.com/yt linkt er niet meer naar (GEZIEN); oude YouTube-beschrijvingen en mails nog wel mogelijk (GOK). FREE2PRO werkt nog, 25%, tot 18 dec 07:59 UTC (GEZIEN) | |

## Vergelijking met 2 concurrenten op Gumroad (GEZIEN, curl 14 dec 00:00)

| | Click Joints Pro | Hard Ops 26 | Buildify 1.0 |
|---|---|---|---|
| Prijs | $19 vast | $19 minimum, pay what you want, voorstel $20 | $0+, pay what you want, voorstel $5 |
| Licenties | Personal, Studio | Standard, Studio 2-9 (+$120), 10-19, 20-50, University | geen |
| Beoordelingen | 0 | 925, gemiddeld 5,0 | 3161, gemiddeld 4,9 |
| PayPal | nee | ja | ja |
| Lokale valuta | nee (USD) | nee (USD) | ja (EUR) |
| Cross-sell in kassa | ja, Click Cuts $19 | nee | nee |
| Terugbetaalbelofte | 14 dagen | geen | geen |
| Knoptekst | standaard | "I want this!" | "I want this!" |

Les: de grote Blender-makers op Gumroad hebben PayPal aan en geen tussenvenster in de kassa. Een terugbetaalbelofte hebben ze niet nodig, omdat hun beoordelingen het werk doen. Wij hebben die beoordelingen nog niet.

## Volgorde voor de hoofdchat
1. Zonder Thijs, vandaag: `wanted=true` weg bij hero en onderste knop op dortus.com (punt 1), btw-zin op de pagina laten keuren (punt 3b), foutmelding naar de docs (punt 5).
2. Eén keer inloggen door Thijs, samen hooguit 5 minuten: PayPal aan (punt 2), cross-sell Click Cuts weg (punt 4), schakelaar lokale valuta als hij er is (punt 3a). Link: https://gumroad.com/settings/payments
3. Daarna een week meten: checkouts geopend tegen betaald, en umami-kliks `koop-gumroad-pro`.
