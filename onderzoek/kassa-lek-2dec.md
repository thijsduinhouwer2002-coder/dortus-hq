# Kassa-lek Click Joints Pro: 11 kliks, 0 verkopen (wo 2 dec 2026 ±21:40 NL)

Vraag: di 1 dec 11 kliks op `koop-gumroad-pro` (11 bezoeken op /yt, 36 op de site) en 0 verkopen (GEZIEN, `organisatie/meten/stand.md`). Gelopen met curl en Playwright (iPhone 390x844 en laptop), tot de knop Pay, niets gekocht, niets gewijzigd. Al bekend en hier niet herhaald: #616 (Subscribe-blok, oude oranje omslag in de kassa), #680 (oude zinnen), #752 (geen voorkeuze vanaf Extensions en Gumroad gratis), #679. Schermbeelden staan alleen tijdelijk in deze sessie.

## Wat een koper ziet, stap voor stap (telefoon, GEZIEN)
1. **dortus.com/yt** (1,4 s): kop, uitleg, knop "Get Click Joints Pro, $19" in het eerste scherm, direct eronder "Try the free version first". Link: `.../l/click-joints-pro?option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D&utm_source=youtube&utm_medium=short`, event `koop-gumroad-pro`, pagina=yt. /click-joints heeft dezelfde link met `utm_source=dortus&utm_medium=click-joints&utm_campaign=pro`.
2. **Gumroad-pagina** (tekst pas na JavaScript, ±1,5 s): px 0 tot 220 Subscribe-blok met mailveld en reCAPTCHA-tekst; 255 tot 455 omslag; 480 tot 653 titel van 5 regels; 702 Personal $19 (voorgekozen dankzij `option`); vaste balk onderin "$19 / I want this!". Daaronder Studio $59 en Supporter $24, "1 file, ZIP, 184.6 KB", de film pas op 1.452 px (1,7 scherm), beschrijving 1.120 woorden, onderaan "More from Dortus" met Click Cuts $19 en Click Joints (free). Geen pay-what-you-want, valuta USD, 0 ratings (blok verborgen), geen refundbeleid (`refund_policy: null`), verkopen verborgen, verkoper niet geverifieerd (paginadata). Zonder `option`: "Choose an option" (#752).
3. **Kassa** (gumroad.com/checkout): Version Personal US$19, "Give as a gift?", blok "Add a tip?" (0/15/20/25%/eigen bedrag), Total US$19, valuta "US Dollars, detected" (de lijst heeft geen euro), mail, naam, land, postcode, kaart (plus Link). Geen account of wachtwoord nodig. Onder Pay: "More from this creator" met **Click Joints (free) $0+**. Met land Nederland: **VAT US$3,99, Total US$22,99**.
Tikken: /yt naar kassa 2 (knop, I want this). Met `&wanted=true` erachter landt dezelfde link meteen in de kassa, Personal, US$19: 1 tik (GEZIEN).

## Wat de concurrenten in het eerste scherm doen (telefoon, GEZIEN)
| | Cleave (Gumroad) | CatPin (Gumroad) | Split 3D Print (Gumroad) | Wij |
|---|---|---|---|---|
| Soort pagina | eigen landingspagina (Gumroad "custom landing page"), knop naar `/l/cruqvuo?wanted=true` | eigen landingspagina, knop naar `/l/prckz?wanted=true` | gewone productpagina zonder winkelkop | productpagina in winkelopmaak (`Products/Profile/Show`), Subscribe bovenaan |
| Eerste scherm | "Too big to print? Split it.", één zin wat het doet, knop "Watch the 20-minute walkthrough", "One-time purchase, free updates forever", prijs "€20 ≈ $22" | kop "Slice. Connect. Print.", tutorialbeeld | omslag, titel "Split 3D Print" (1 regel), Free $0 bovenaan, $28 doorgestreept $22 | mailveld, omslag, titel 5 regels |
| Ratings | 4,7 uit 6 | 4,8 uit 89 | 4,9 uit 24, "No refunds allowed" | 0, geen beleid |
Superhive: Cleave opent met "Too big to print? Split it." en twee tutorials; wij met de titel, de Cyber Sale-regel (Superhive-sale loopt tot vandaag) en twee video's.

## De 5 waarschijnlijkste oorzaken, op volgorde

**1. Een groot deel van de 11 kliks is van onszelf.**
Bewijs: om 08:41 stonden er 0 kliks (GEZIEN, `dag.csv`); om ±13:11 klikte de kopersreis van Iris (#725) de koopknop op dortus.com/yt en /click-joints, op telefoon en laptop: 4 kliks, plus 4 op een lokale kopie met hetzelfde Umami-id (GEZIEN, `producten/blender-gewrichten/kopersreis-2dec/uitslag-di1dec-1311.json`). Het Umami-script telt elke hostnaam zolang `data-domains` ontbreekt, en dat ontbreekt op dortus.com (GEZIEN, `analytics.amami.dev/script.js` en de scripttag). Of Umami de laptopruns (headless) als bot weggooit: GOK. Echte kliks dus waarschijnlijk 3 tot 9 (GOK); dan is 0 verkopen niet vreemd.
Verbetering (Meter en Bram, binnen een uur): de 11 in Amami splitsen op hostnaam, uur en eventdata `pagina`; `data-domains="dortus.com"` op de Umami-scripttag van elke pagina; in elk Playwright-script `localStorage.setItem("umami.disabled","1")` of `analytics.amami.dev` blokkeren.

**2. Wie van een Short komt, zit op een telefoon en kan nu niet installeren.**
Bewijs: /yt is de landingsplek van de Shorts (GEZIEN, stand.md); Pro installeer je in Blender op een computer (GEZIEN, "After you buy" op Gumroad). Bij Baymard heeft 42% van de afhakers "just browsing / not ready to buy" als reden (DERDEN, https://baymard.com/lists/cart-abandonment-rate). Dat dit bij ons de hoofdreden is: GOK.
Verbetering (Bram, keuring Daan): op /yt onder de koopknop een tweede, rustige knop "On your phone? Email yourself the link", een `mailto:` met onderwerp "Click Joints Pro" en de Gumroad-link in de tekst, met eigen event `stuur-link`. Zo zie je ook hoeveel bezoekers later willen kopen.

**3. Na de knop eerst nog een hele Gumroad-pagina, met afleiding.**
Bewijs: na /yt (die het product al uitlegt) toont Gumroad eerst Subscribe, titel van 5 regels, drie licenties, en onderaan de gratis versie (GEZIEN). Cleave en CatPin sturen hun knop rechtstreeks naar de kassa met `?wanted=true` (GEZIEN); Gumroad noemt dat "send customers directly to your payment form" (DERDEN, https://gumroad.com/help/article/144-send-customers-directly-to-your-payment-form). Onze link met `&wanted=true` geeft de kassa met Personal, US$19, in 1 tik (GEZIEN).
Verbetering (Bram, keuring Daan, hoofdchat zet online): op /yt `&wanted=true` aan de twee Gumroad-links toevoegen; event en utm blijven gelijk. Op /click-joints de onderste koopknop ook, de knop bij de uitleg niet (daar wil een koper soms eerst de licenties zien).

**4. Btw-schok voor kopers uit de EU en het VK.**
Bewijs: overal "$19", in de kassa met land Nederland "VAT US$3,99, Total US$22,99" (GEZIEN). Gumroad kan btw niet in de prijs opnemen: "Or make it inclusive? No." (DERDEN, https://gumroad.com/help/article/10-dealing-with-vat). Bij Baymard is "extra costs too high (shipping, tax, fees)" de grootste te verhelpen reden (40%), "couldn't see total order cost up-front" 12% (DERDEN, link bij 2). Cleave toont euro's in het eerste scherm (GEZIEN); onze kassa biedt geen euro aan (GEZIEN). Hoeveel van onze bezoekers uit de EU komen: GOK (Meter kan het land in Amami zien).
Verbetering (Bram, kleine tekst, één keuring): naast de prijs op /yt en /click-joints "$19 once. EU and UK: VAT is added at checkout." Geen prijsverlaging.

**5. Weinig vertrouwen op een pagina met 0 reviews.**
Bewijs: 0 ratings, geen refundbeleid, verkopen verborgen (GEZIEN); concurrenten 6 tot 89 ratings (GEZIEN, tabel). De beschrijving opent na "Try it free first" met "What's new in 1.2.12" vol oude fouten: "the slider could turn the whole body around the knee", "removes part of the figure ... such as the head", "cut the whole figure into a front and back half" (GEZIEN). Baymard: 19% vertrouwde de site niet, 13% vond het retourbeleid niet goed (DERDEN, link bij 2).
Verbetering (Bram schrijft, Daan keurt, hoofdchat plakt in Gumroad): het blok "What's new in 1.2.12" naar onderen, onder "Versions"; "What you get" en "Good to know" direct na de eerste alinea. Een refundbelofte is een nieuwe voorwaarde en dus aan Thijs (regel 4): de hoofdchat legt "30 dagen geld terug als het niet werkt op je figuur?" bij hem neer (Gumroad: https://gumroad.com/help/article/335-custom-refund-policy).

## Kleiner, wel gezien
- Fooiblok in de kassa staat standaard aan (DERDEN, https://gumroad.com/help/article/345-tipping); Cleave, CatPin en SlicerJoint hebben het ook (GEZIEN), dus geen verschil met de concurrent.
- PayPal zag ik in de kassa niet, maar ook niet bij Cleave (headless browser, GEZIEN); Gumroad: PayPal "if enabled by the creator" (DERDEN, https://gumroad.com/help/article/266-why-are-my-customers-purchases-failing). Thijs kan in zijn dashboard nakijken of het aanstaat.
- Grotere stap, niet binnen een uur: een eigen Gumroad-landingspagina zoals Cleave en CatPin (DERDEN, https://gumroad.com/help/article/353-custom-product-landing-pages).
