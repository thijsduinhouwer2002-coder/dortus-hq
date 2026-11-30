# Wat werkt en wat niet (de Meter, elke maandag)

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
