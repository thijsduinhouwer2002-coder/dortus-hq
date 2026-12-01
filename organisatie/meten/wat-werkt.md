# Wat werkt en wat niet (de Meter, elke maandag)

## Welke Short-onderwerpen werken, en waar lekt het tussen gratis en Pro? (issue #697, di 1 dec 09:00 NL)

**Weergaven na ±48 uur per Short sinds 21 nov.** Meting: de scorebordstand op de tweede dag na plaatsen (36 tot 50 uur na plaatsen; zvXOQ5GpgF4 48,7 uur, lpwzHKMwZ-s 45 uur) (GEZIEN, `organisatie/scorebord-data.csv` en de RSS van 1 dec 07:45 UTC). Uitgerekend in Python. Onderwerp naar wat er in beeld komt en de titel.

| Plek | Short | Onderwerp | Na ±48 uur | Nu (1 dec) | Deel van nu al na 48 uur |
|---|---|---|---|---|---|
| 1 | zvXOQ5GpgF4 From rig to poseable figure (28 nov) | sale Pro (laat ook de Pro-functie zien) | 1.282 | 1.300 | 99% |
| 2 | lcUBuWMaJ_A How far can a 3D printed knee bend? (23 nov) | tip met vraag (knie buigen) | 1.260 | 1.315 | 96% |
| 3 | I78weVdhwdw One click: rig to 10 printable parts (22 nov) | Pro-functie (rig naar onderdelen) | 1.115 | 1.169 | 95% |
| 4 | pCyyQ4Qa9Gw Your rigged character as printable parts (23 nov) | Pro-functie | 832 | 858 | 97% |
| 5 | lpwzHKMwZ-s No seam through the face? Draw your own cut (29 nov) | Click Cuts | 674 | 674 | 100% |
| flop 3 | eQsepIbHdgU Make your rigged character poseable (22 nov) | Pro-functie | 625 | 672 | 93% |
| flop 2 | Ij-jc6t4WNo How far can this knee bend? Check it before you print (22 nov) | tip met vraag (knie buigen) | 608 | 623 | 98% |
| flop 1 | awtDyH5hOPI Rigged character to poseable 3D print: one button (23 nov) | Pro-functie | 347 | 416 | 83% |
| niet meegeteld | I_rLY2kwKus, X9A8EW14qXk, fSmzLmRxTYY, GlHu9O-VVag (A/B-proef, ingepland 25 tot 28 nov) | tip en Pro | 0 | 0 | nooit openbaar geworden (oembed 403, niet in de RSS, GEZIEN 1 dec) |

**Per onderwerp, gemiddeld na ±48 uur:**
| Onderwerp | Shorts | Gemiddeld | Samen |
|---|---|---|---|
| sale Pro | 1 | 1.282 | 1.282 |
| tip met vraag (knie buigen) | 2 | 934 | 1.868 |
| Pro-functie (rig naar onderdelen) | 4 | 730 | 2.919 |
| Click Cuts | 1 | 674 | 674 |

- 96% van alle weergaven van deze 8 Shorts kwam in de eerste 48 uur (6.743 van 7.027, GEZIEN, uitgerekend). Een Short leeft twee dagen; daarna groeit hij nog maar enkele weergaven per dag. Elke dag een nieuwe Short is dus de enige manier om de weergaven per dag hoog te houden.
- Zelfde onderwerp, andere titel: de knie-Short met de korte vraag (lcUBuWMaJ_A, 1.260) haalde twee keer zoveel als die met de lange titel (Ij-jc6t4WNo, 608) (GEZIEN). Bij de Pro-functie haalde de concrete belofte "rig to 10 printable parts" (1.115) drie keer zoveel als "one button" (347) (GEZIEN). Of het de titel, het eerste beeld of het tijdstip is, is met 1 Short per kant niet te zeggen (GOK).
- De sale-Short staat bovenaan, maar is er maar één, en hij laat dezelfde rig-naar-figuur-functie zien als plek 3. Dat de sale de weergaven bracht is niet bewezen (GOK).

**Waar lekt het tussen gratis en Pro (per dag sinds 30 nov):**
| Dag | Bezoeken dortus.com | Op /yt | Op /click-joints | Kliks gratis | Kliks naar Pro (menu-pro, koopknoppen) | Verkopen Gumroad | Verkopen Superhive |
|---|---|---|---|---|---|---|---|
| ma 30 nov (hele dag) | 40 | 1 | 29 | 0 | menu-pro 1, koopknop 0 | 0 | 0 (geen melding in de repo) |
| di 1 dec tot 08:41 | 13 | 6 | 3 | gratis-extensions 2 | 0 | 0 | 0 (geen melding in de repo) |

Bronnen: Amami (scorebord-runs 46486822415 en 46600164766), Gumroad /v2/sales en offer_codes (GEZIEN). Sinds 1 dec hebben ook de koopknoppen op /yt en de voorpagina een data-umami-event (GEZIEN, curl 08:55 NL), dus vanaf vandaag is "0 kliks op kopen" echt gemeten. Bezoeken op de Gumroad-pagina zelf en productweergaven op Superhive zitten niet in een API die wij lezen (onbekend).

**Het lek:** van 39 bezoeken op /click-joints en /yt in anderhalve dag klikte 1 keer iemand naar Pro en 0 keer op een koopknop; de klikken die er zijn gaan naar gratis (GEZIEN). Het lek zit dus op dortus.com, vóór Gumroad: kijkers komen, kiezen gratis en zien geen reden voor Pro (GOK; 2 dagen meting).

**Maak meer van X (voor de Regisseur):** maak meer Shorts met een korte vraag over één probleem dat je vóór het printen ziet, in het recept van lcUBuWMaJ_A ("How far can a 3D printed knee bend?"), en laat in het laatste beeld de Pro-functie zien zoals in zvXOQ5GpgF4, want die twee haalden na 48 uur 1.260 en 1.282 tegen gemiddeld 730 voor de vier Shorts die alleen de Pro-functie lieten zien (GEZIEN).

## Wat brengt gratis downloads? (issue #627, ma 30 nov 19:55 NL)

Downloads van gratis Click Joints op extensions.blender.org per dag, naast wat er die dag naar buiten ging. Downloads en YouTube: avondstand min avondstand van de dag ervoor (GEZIEN, scorebord en `stand.md`). YouTube is het totaal in de RSS. Plaatsingen uit `commercie/geplaatst.md`. Uitgerekend in Python.

| Dag | Downloads erbij | YouTube erbij | Wat ging naar buiten |
|---|---|---|---|
| wo 18 tot zo 22 nov | ±21 per dag (GOK: 196 op 17 nov tot 316 op 22 nov, verdeeld) | onbekend per dag | 18 nov BlenderNation (25 bezoeken op dortus.com), 19 nov Short 65JiRlDupNc, 20 nov Short WqgDSDL5twg en lange video, 22 nov 3 Shorts en lange video |
| ma 23 nov | 31 | +2.482 | 3 Shorts (lcUBuWMaJ_A, pCyyQ4Qa9Gw, awtDyH5hOPI), 6 makersmails |
| di 24 nov | 29 | +2.082 | zelfde Shorts lopen door (lcUBuWMaJ_A 184 naar 1.206), mail 80.lv, eerste zin Extensions nieuw |
| wo 25 nov | 17 | +414 | Printables teststrip (avond), tip Digital Production, Ebb-forum |
| do 26 nov | 13 | +118 | 7 makersmails, CG Channel |
| vr 27 nov | 12 | +67 | Reddit r/blender (13:20), Printables gratis Click Joints (18:00), Click Cuts live, sale |
| za 28 nov | 21 | +58 (sale-Short om 19:00, telt vooral op 29 nov) | 30 outreach-mails, Addon Radar, Thingiverse (22:40) |
| zo 29 nov | 23 | +1.347 | sale-Short zvXOQ5GpgF4 (±980 in de nacht), Short lpwzHKMwZ-s, 30 outreach-mails, testblok Click Cuts op 2 plekken |
| ma 30 nov | 37 (26 na 08:43) | +580 | **gratis 0.1.3 live op Extensions (±10:50)**, Pro in zicht op dortus.com/click-joints, IndexNow |

Samenhang (GEZIEN, uitgerekend): downloads per dag en YouTube-weergaven per dag gaan sterk samen op 23 tot 29 nov (correlatie 0,92 over 7 dagen); met 30 nov erbij 0,61, omdat die dag de nieuwe versie de groei gaf en niet YouTube. Mails (60 op 28 en 29 nov), Reddit, Printables en Thingiverse gaven geen zichtbare sprong: die dagen lagen op 12 tot 23, rond het gemiddelde (GEZIEN). Of de kijkers zelf downloaden of dat YouTube en Extensions dezelfde zoekers bereiken, is niet te zien: Extensions geeft geen verwijzer (GOK).

**In 3 zinnen:** de meeste extra downloads kwamen op 23 en 24 nov (31 en 29, tegen 12 tot 17 in de dagen erna) toen de Shorts over de gratis add-on ("How far can a 3D printed knee bend?", "Your rigged character as printable parts") samen 4.500 weergaven haalden; de tweede piek is vandaag (37) op de dag dat versie 0.1.3 live ging. Mails, Reddit en modelsites gingen niet samen met extra downloads. De hoofdchat moet deze week dus vaker een Short plaatsen die de gratis add-on laat zien in het recept van lcUBuWMaJ_A en pCyyQ4Qa9Gw (vraag in de titel, één handeling in beeld), en elke week een kleine gratis versie op Extensions uitbrengen, want een update zet ons bovenaan "nieuw bijgewerkt" (GOK, dat volgt uit één dag).

## Week 48: ma 23 tot zo 29 nov 2026, met het saleweekend (vr 27 tot zo 29)

Gemaakt ma 30 nov 08:50 NL. Getallen uitgerekend in Python uit `organisatie/scorebord-data.csv`, `organisatie/meten/dag.csv`, `organisatie/meten/verkopen*.csv` en het scorebord van run 46375592723. "Vorige week" is ma 16 tot zo 22 nov. Het scorebord meet 's ochtends, dus "erbij in de week" is de meting van 30 nov min die van 23 nov.

**Verkopen deze week per bron** (Click Joints Pro, Click Cuts, upsells):
| Bron | Verkopen | Opbrengst | Gezien |
|---|---|---|---|
| Superhive-affiliate (do 26 nov 17:05) | 1 | $7,22 | GEZIEN, melding Superhive via hoofdchat |
| Gumroad, gratis makerscopie (do 26 nov, 100%-code) | 1 | $0 | GEZIEN, Gumroad /v2/sales |
| Sale (CYBER25, salelink, utm, Superhive-sale), vr tot zo | 0 | $0 | GEZIEN, offer_codes; geen Superhive-melding in de repo |
| Outreach-codes (30 mails za en zo) | 0 | $0 | GEZIEN, offer_codes |
| Click Cuts Gumroad | 0 | $0 | GEZIEN |
| **Totaal betaald** | **1** | **$7,22** | vorige week 1 verkoop, $19 (Gumroad, direct) |

Sinds de start: 2 betaalde verkopen, $26,22 bruto (GEZIEN).

### Wat werkt
1. **Blender Extensions (gratis Click Joints): 126 downloads deze week**, vorige week 176 (min 28%), totaal 473 (GEZIEN). Nog steeds onze grootste bron van nieuwe gebruikers, maar zonder link naar Pro in de add-on (regel van Extensions) weten we niet hoeveel er doorstromen.
   Advies: niets nieuws bouwen; de tagline met "articulated, poseable" (#585, 0.1.3) moet het zoekvak doen. Volgende maandag kijk ik of de daling stopt.
2. **Superhive bracht de enige betaalde verkoop van de week**, via een affiliate van Superhive zelf, niet via iets van ons (GEZIEN). Eén verkoop is te weinig om op te bouwen (GOK), maar Superhive verkoopt zonder dat wij verkeer sturen, Gumroad niet (0 verkopen zonder ons verkeer).
   Advies: de nieuwe galerijbeelden en de heldenfilm (klaar om te plakken, 29 nov) eerst op Superhive zetten, daar zit de koper die zelf zoekt.
3. **YouTube groeit: 4.313 weergaven deze week** (5.133 naar 9.446 in de RSS; GEZIEN). De sale-Short haalde 1.057 in 36 uur, waarvan ±970 in de eerste nacht, en doofde daarna uit (+27 in 13 uur).
   Advies: blijven plaatsen, maar zie punt 1 hieronder: weergaven worden geen bezoek.

### Wat niet werkt
1. **Van kijken naar de site: 0,26%.** 4.313 YouTube-weergaven gaven 11 bezoeken op dortus.com/yt (GEZIEN, RSS en Amami). Onder een Short is de link niet aanklikbaar (GOK).
   Advies (Regisseur en hoofdchat): elke Short een gerelateerde lange video geven met de link bovenaan de beschrijving, en in beeld het korte adres dortus.com/yt laten staan.
2. **De saleweek leverde 0 verkopen**: 3 dagen, 25% korting op Gumroad en 35% op Superhive, ±1.050 Short-kijkers, 0 keer CYBER25 (GEZIEN). Korting alleen trekt geen koper die het product nog niet kent (GOK).
   Advies: geen nieuwe sale voor half december; eerst de weg naar de kassa meten (zie onbekend 1).
3. **Gratis codes per mail: 0 van 30 gebruikt** (en eerder 0 van 55 volgens Iris, #528) (GEZIEN, offer_codes). 1 van de 14 maker-codes is ooit gebruikt (7%).
   Advies (hoofdchat, Iris): de mails stoppen tot iemand weet waarom niemand de code verzilvert; 20 mails per dag aan 0% kost alleen tijd.
4. **dortus.com: 79 bezoeken deze week tegen 118 vorige week (min 33%)**, verwijzers bijna alleen bing.com en van blendernation.com nog 5 (vorige week 40) (GEZIEN, Amami). Op /click-joints 0 kliks op welke knop dan ook, ook niet op gratis.
   Advies: de bezoekers uit de VS op een laptop zonder verwijzer lijken op onze eigen controles (GOK); echte bezoekers zijn er hooguit een paar per dag.
5. **Stil:** TikTok 1.309 weergaven, 7 dagen geen groei (TikTok staat stil, besluit); Kit 0 abonnees; Gumroad gratis Click Joints 0; Discord 2; Garmin gelijk (GEZIEN).
   Advies: niet meer elke dag naar kijken; alleen melden als er iets beweegt.

### Wat nog onbekend is
1. **Kliks op de koopknoppen van /yt en de voorpagina.** Die knoppen hebben geen `data-umami-event` (GEZIEN, curl 30 nov 08:45). "0 kliks" op /yt was dus niet gemeten. Issue #624 (Bram).
2. **Bezoekers van de Gumroad- en Superhive-pagina's**: niet in de API van Gumroad, Superhive toont geen cijfers (GEZIEN, scorebord).
3. **Waar de nieuwe Bison & Flex- en Rollwright-downloads vandaan komen**: winkels geven geen bron (24 en 7 erbij, GEZIEN).
4. **Klikken op links in YouTube-beschrijvingen**: vraagt de YouTube Data API of Studio (sleutel ontbreekt, toegang.md).
5. **Downloads van het gratis testblok Click Cuts op Printables** (live sinds 29 nov): nog niet in het scorebord.

### Eén ding voor deze week
Meet de laatste meter voordat er meer verkeer komt: met #615 (utm) en #624 (kliks) zien we volgende maandag per bezoeker op /yt of hij klikte en of hij kocht. Dan weten we of het lek op de site of op Gumroad zit.
