STATUS: VOORSTEL (nog niet gekeurd)

# Afrekenlek Click Joints Pro: 49 van 58 haken af (wo 16 dec 2026, 17:55 NL)

Aanleiding (GEZIEN door de hoofdchat in Gumroad Analytics, 16 nov tot 16 dec): 58 keer afrekenscherm geopend, 9 keer gekocht, 84,5% afhaken; 508 van 674 weergaven uit de VS.
Alles gelezen met curl, wo 16 dec 17:00 tot 17:50 NL. Niets gekocht, niets ingevuld, geen browser, niets op een winkel veranderd.
Bouwt voort op `commercie/onderzoek/2026-12-14-gumroad-checkout.md` (14 dec) en `commercie/vindbaar/2026-12-15-winkelpagina-afkijken.md` (15 dec). Wat daar al staat, doe ik niet over; hieronder staat wat er sinds 14 dec veranderd is en wat nog openstaat.

## Hoe erg is 84,5%?

- Normaal is ongeveer 70%. Baymard: "Across the 50 studies we've collected, documented rates range from 55% to 84%, averaging 70.22%" (DERDEN, https://baymard.com/lists/cart-abandonment-rate). Bij Gumroad is "I want this" meteen de kassa, er is geen apart winkelmandje; de kassa-opening is dus te vergelijken met een gevuld mandje (GOK).
- 9 van 58 is een kleine steekproef. Met 95% zekerheid ligt ons echte afhaken tussen 73% en 92% (Wilson-interval, eigen rekensom). We zitten dus waarschijnlijk boven het gemiddelde, maar niet ver.
- Baymard: 42% van de Amerikaanse kopers die afhaken "were just browsing". Van de rest: extra kosten te hoog (40%), de site niet vertrouwen met de kaart (19%), de totaalprijs niet vooraf zien (12%), te weinig betaalmethoden (9%) (DERDEN, zelfde link).
- Een deel van de 58 is van onszelf of nep-nieuwsgierigheid: dortus.com stuurt nog steeds knoppen met `wanted=true` rechtstreeks de kassa in (zie punt 5), en in december waren er testaankopen met codes (`meters/winkels-2026-12-13.md`). Hoeveel: onbekend.

Conclusie: de grootste winst zit niet in één kapotte knop, maar in (a) de mensen die toch afhaken terughalen, en (b) twijfel weghalen op het moment van betalen.

## Wat sinds 14 dec al opgelost is (niet meer doen)

| Punt uit 14 dec | Stand nu | Bron |
|---|---|---|
| PayPal ontbrak | Staat aan: `supports_paypal: "native"`; de verkoop van 16 dec ging via PayPal | GEZIEN, curl gumroad.com/checkout?product=cswvkr; geplaatst.md 16 dec 10:17 |
| Click Cuts in de kassa | Gepauzeerd op 14 dec | geplaatst.md 14 dec 00:17 |
| 0 beoordelingen | Nog steeds 0 (`ratings.count: 0`), maar reviewmails lopen sinds 16 dec en Gumroads herinneringsmail staat aan | GEZIEN curl; geplaatst.md 16 dec 09:22 en 10:18 |
| PPP | Besloten door Thijs 13 dec | besluiten.md |

## Wat ik zelf zag

**Onze Pro-pagina en kassa** (GEZIEN, curl op duinhouwer8.gumroad.com/l/click-joints-pro en gumroad.com/checkout?product=cswvkr):
- Prijsopties: Personal $19 (standaard, eerste), "Studio (commercial licence, up to 5 people)" +$30 = $49, Supporter +$5 uitverkocht en verborgen.
- Tekst bij Personal: "Personal licence: one person, your own projects. Selling what you make? Please choose Studio." Dat je later voor $30 naar Studio kunt, staat alleen diep in de beschrijving ("Have Pro? Email ... your order number to upgrade for $30"), niet bij de keuze zelf.
- Prijs alleen in dollars (`display_mode: "default"`), ook voor een bezoeker die Gumroad als EUR herkent.
- Knoptekst standaard (`custom_button_text_option: null`); terugbetaalbelofte "14-day money back guarantee" staat er.
- **Nieuw sinds 16 dec 10:35:** een aanbod in de kassa, "Raise the arm bone and nothing moves? Add Click Bind for $8 (instead of $14.99)" (`cross_sells`, korting $6,99). Volgens de Gumroad-broncode verschijnt zo'n aanbod als venster nadat de koper op betalen drukt (DERDEN, uitgezocht op 14 dec, https://github.com/antiwork/gumroad/blob/main/app/javascript/components/Checkout/CrossSellModal.tsx). Dat is precies het soort tussenvenster dat we op 14 dec bij Click Cuts weghaalden.
- Fooi 0, 10 of 20% staat aan (standaard 0); geen eigen velden.

**Zeven andere Gumroad-pagina's** (GEZIEN, curl op de pagina en op hun kassa, 16 dec):

| Pagina | Prijsopties | Beoordelingen | PayPal | Tussenvenster in kassa | Wat opvalt |
|---|---|---|---|---|---|
| CatPin, add-on ([link](https://alexsokol.gumroad.com/l/catpin)) | 3: Basic $30, + Thanks +$15, ProMax +$70 | 91, gem. 4,7 | ja | nee | "Limitations: these are the real limitations ... so you can decide before buying" |
| Cleave, add-on ([link](https://v4ss3ur.gumroad.com/l/cleave)) | 2: Standard $20, Support the developer +$5 | 8, gem. 4,5 | nee | nee | "All sales are final, no refunds. If Cleave will not cut your model, message me ... first" |
| Hard Ops 26, add-on ([link](https://masterxeon1001.gumroad.com/l/hardops)) | betaal wat je wilt vanaf $19, voorstel $20; 5 licenties tot +$525 | 925, gem. 5,0 | ja (14 dec) | nee | knop "I want this!", "Free Updates" bovenaan |
| Vegeta (cgcool), add-on ([link](https://cgcool.gumroad.com/l/wwxpyf)) | $0+ met optie $10 | 1016, gem. 4,9 | ja | ja, bundel "$100 value for $15" | gratis instap, prijs in lokale munt |
| ZIPGUY 1.0, printbestand ([link](https://3dzipguy.gumroad.com/l/3dzipguy)) | 1: $20 vast | 55, gem. 4,9 | (niet te lezen) | (niet te lezen) | knop "I want this!", prijs in lokale munt, "Download Now!" |
| Sentinel, printbestand ([link](https://arkevzstudios.gumroad.com/l/bpttqh)) | 1, betaal wat je wilt | 38, gem. 4,9 | ja | nee | velden: STL resin, STL filament, renders, 3MF; lokale munt |
| Articulated Figure (cgproasmr), printbestand ([link](https://cgproasmr.gumroad.com/l/XEVKqk)) | 1: $5 | 24, gem. 4,7 | nee | nee | korte tekst, 18 cm, slicer-instellingen erbij |

Wat ik daaruit haal:
- Alle zeven hebben beoordelingen; wij als enige 0. Dat is de grootste twijfelbron naast de prijs, maar daar wordt sinds vandaag al aan gewerkt.
- Hooguit 3 prijsopties, en altijd een goedkope standaard eerst. Niemand zet "please do not sell" bij de goedkope keuze; Hard Ops en CatPin noemen alleen wat je extra krijgt.
- 5 van de 6 kassa's die ik kon lezen tonen geen tussenvenster. De enige die het wel doet (Vegeta) begint bij $0.
- 3 van de 7 tonen de prijs in de munt van de koper.
- Verlaten-winkelwagenmails: dat zie je niet van buiten; geen van de pagina's zegt er iets over. Gumroad biedt ze wel: een vaste mail 24 uur na het afhaken, onderwerp en tekst aan te passen (DERDEN, https://gumroad.com/help/article/131-using-workflows-to-send-automated-updates). **Maar:** "You cannot send emails until you've earned $100 after fees and received a payout" (zelfde link). Ons saldo was $97,24 op 16 dec 16:50 (GEZIEN, geplaatst.md). Verkopen via PayPal Connect tellen niet mee in dat saldo (geplaatst.md 16 dec 10:17).

## Het voorstel: 5 veranderingen, op volgorde van verwacht effect

### 1. Verlaten-winkelwagenmail klaarzetten, en aanzetten zodra Gumroad mailen toestaat
- **Wat:** in Gumroad een workflow van het soort "Abandoned cart" voor Click Joints Pro, nu al als concept opslaan (zoals de Click Bind-workflow van 16 dec). Onderwerp en tekst eigen maken: geen korting, wel de twijfel weghalen. Voorstel voor de inhoud (nog schrijven en keuren): "Not sure it works on your character? Send me your model and I'll show you your figure first, free" plus "14 days money back" plus de link naar de gratis versie. Publiceren zodra het saldo boven $100 na kosten is en de eerste uitbetaling binnen is.
- **Waarom:** het enige middel dat de 49 afhakers zelf nog bereikt. Klaviyo (110.000 winkels): verlaten-winkelwagenmails halen gemiddeld 6% kliks en $6,77 omzet per ontvanger, het hoogste van alle automatische mails (DERDEN, https://www.klaviyo.com/marketing-resources/abandoned-cart-benchmarks). Gumroad mailt alleen wie zijn e-mail al in de kassa intikte (GOK, volgt uit hoe de kassa werkt). Bij ongeveer 25 bereikbare afhakers per maand en $6,77 per ontvanger is dat rond $170 per maand (GOK, met hun gemiddelde; bij ons eerder 1 tot 3 extra verkopen).
- **Let op:** het saldo groeit alleen met kaart- en Apple/Google Pay-verkopen, niet met PayPal Connect. Nog één zo'n Pro-verkoop is genoeg (GOK: $19 min ongeveer $2,40 kosten).
- **Meten:** Gumroad toont per workflow verstuurd, geopend en geklikt; verkopen met datum binnen 48 uur na een afhaakmail tellen.
- **Soort:** instelling (hoofdchat) plus klanttekst onder de naam van Thijs: **keuren** voor plaatsen.

### 2. Het Click Bind-aanbod uit de kassa halen en naar na de koop verplaatsen
- **Wat:** upsell "Click Bind for Pro buyers" in Gumroad op pauze (omkeerbaar met Resume, zoals Click Cuts op 14 dec). Het aanbod blijft bestaan via de bundel ($27) op de Pro-pagina en kan in de bedankmail na de koop.
- **Waarom:** het venster komt pas na de klik op betalen, op het moment dat de koper al twijfelt (DERDEN, broncode, zie boven). We hebben het op 14 dec om precies die reden bij Click Cuts weggehaald, en het staat sinds 16 dec 10:35 weer in een andere vorm. 5 van de 6 kassa's die ik las hebben geen tussenvenster (GEZIEN). Baymard: 17% haakt af om een "too long / complicated checkout process" (DERDEN). Of dit venster bij ons kopers kost: GOK, de 58 vallen bijna allemaal vóór 16 dec.
- **Meten:** Gumroad toont per upsell hoe vaak hij is aangenomen. Is dat na een week 0, dan blijft hij uit. Daarnaast kassa-geopend tegen gekocht per week, voor en na.
- **Soort:** instelling. Geen keuring nodig. Wel eerst de hoofdchat: die zette de upsell vandaag live.

### 3. Bij de keuze Personal zeggen dat je later naar Studio kunt
- **Wat:** de tekst van de optie Personal wordt bijvoorbeeld: "For one person, your own figures. Want to sell prints later? Upgrade to Studio anytime for the $30 difference." En de naam van Studio korter: "Studio (commercial licence)", met "up to 5 people" in de uitleg.
- **Waarom:** nu zegt de goedkope keuze "Please choose Studio" als je wilt verkopen. Wie misschien ooit een print wil verkopen, ziet dan $49 of het risico van de verkeerde keuze, en stopt (GOK). De upgrade voor $30 bestaat al, maar staat onderaan de beschrijving (GEZIEN). Hard Ops en CatPin zeggen bij hun opties alleen wat je extra krijgt (GEZIEN). Kit Ops zegt "If I start with Free, do I lose anything when I upgrade? No" (GEZIEN 12 dec, `commercie/concurrentie/2026-12-12-mail-betaling.md`).
- **Meten:** aandeel kassa-geopend naar gekocht per week, en hoeveel Studio-verkopen en upgrades per maand.
- **Soort:** klanttekst in de winkel: **keuren** (Daan of Lotte, het raakt de prijskeuze).

### 4. Het eerste echte bewijs naast de prijs zetten zodra het er is
- **Wat:** niets nieuws bouwen: de reviewmails van vandaag laten lopen. Zodra de eerste beoordeling binnen is, toont Gumroad de sterren zelf naast de prijs. Dan een korte zin uit die beoordeling (met naam, winkel en datum, met toestemming) bovenaan de pagina, waar nu het citaat van Digital Production staat.
- **Waarom:** 7 van de 7 bekeken pagina's hebben beoordelingen, van 8 tot 1016; wij 0 (GEZIEN). Baymard: 19% haakt af omdat ze de site niet vertrouwen met hun kaart (DERDEN). Dit staat hier vierde omdat het al loopt; het effect is waarschijnlijk het grootste van alles (GOK).
- **Meten:** aantal beoordelingen op Gumroad (`ratings.count`) en de afhaakmaat in de week erna.
- **Soort:** het citaat is klanttekst: **keuren**.

### 5. De knoppen op dortus.com eerst naar de productpagina laten gaan, en zo zuiverder meten
- **Wat:** `wanted=true` weghalen bij de hero en de onderste knop op de home en bij de hero op /click-joints/ (laten staan bij de prijsknoppen, waar iemand al koos). Dit was punt 1 op 14 dec en staat er nog: home hero, pricing en bottom, /click-joints/ hero, pro, compare en quickstart, /click-joints/docs/, en /yt/ "kassa" (GEZIEN, curl 16 dec).
- **Waarom:** wie op de hero klikt, krijgt meteen het kaartformulier zonder beelden, FAQ of terugbetaalbelofte, en telt dan als "kassa geopend". Het gaat om weinig mensen: umami telde in december 1 klik per dag of minder op koop-gumroad-pro (GEZIEN, `meters/bronnen.md`). Daarom staat dit laatst. Maar het maakt de 84,5% eerlijker, zodat we bij 1 tot 4 echt zien wat werkt.
- **Meten:** umami-event koop-gumroad-pro per plek tegen Gumroad-kassa's per bron.
- **Soort:** kleine wijziging op dortus.com (link, geen nieuwe tekst): de maker van de site, geen keuring.

## Bewust niet voorgesteld
- **Prijs omlaag of betaal-wat-je-wilt.** Hard Ops werkt met "vanaf $19" en Vegeta met $0+, maar prijs veranderen is een besluit voor Thijs en Daan of Lotte. Kan later als proef.
- **Btw-zin en lokale munt (14 dec, punt 3).** 508 van 674 weergaven komen uit de VS, waar geen btw bovenop komt; of Gumroad daar sales tax rekent, heb ik niet nagekeken (GOK). Lager effect, blijft op de lijst van 14 dec.
- **Knoptekst "I want this!".** Drie van de zeven gebruiken het (GEZIEN); effect klein en niet te meten bij 58 kassa's.
