# Concurrentie: mail, gratis naar betaald, betaling (12 dec 2026)

Openbare bronnen, curl en headless Chrome; nergens ingeschreven of gekocht. Screenshots bij Thijs in `dortus-uitgaven/concurrentie/2026-12-12/mail-betaling/`. payhip.com (Cloudflare) en sequenzy.com (429) blokkeerden: gestopt, alleen DERDEN. Uitgangspunt: 920 downloads, 6 verkopen (opgave hoofdchat), 0,65%.

## (a) Bevindingen

**Gratis naar betaald.**
- Kit Ops, Splatlight en MatricX op Superhive zetten Free en Pro als twee keuzes op **dezelfde** productpagina; Free staat aangevinkt, Pro staat er met prijs direct onder (GEZIEN, screenshots superhive-kitops-faq en superhive-splatlight). Kit Ops: 2700+ sales, 3300+ downloads, 63 ratings (GEZIEN).
- Kit Ops heeft een FAQ "If I start with Free, do I lose anything when I upgrade? No. PRO installs over Free in place" en "Is PRO a subscription? No" (GEZIEN). Die twee drempels noemen wij nergens.
- Superhive: op het gratis verkopersplan staat "Publish Free Products" doorgestreept (GEZIEN, superhive-pricing). Daarom verkopen wij daar Lite voor $3 (GEZIEN, ons-superhive-pro). Gratis aanbieden kan pas met het Pro-plan van $49 per maand.
- Upgradecodes per mail: Zen UV mailt Gumroad-kopers automatisch een eigen code (DERDEN, https://zenmastersteam.github.io/Zen-UV/latest/zenuv3_to_zenuv4/); K-Cycles geeft oude kopers 25% met een vaste code (DERDEN, https://superhivemarket.com/products/k-cycles).
- Onze eigen pagina's (GEZIEN, ons-itch-gratis, ons-gumroad-gratis): beeld gratis tegenover Pro, de Pro-link, het aanbod "stuur je model, wij laten Pro zien" en een vraag om een rating staan er al. Het gat zit dus niet op de pagina maar **na de download**: daarna horen ze niets meer van ons, behalve één bedankmail.

**Mailreeksen (openbaar te zien, geen Blender-maker deelt de eigen reeks openbaar).**
1. PostHog: reeks op gedrag in plaats van vaste dagen, persoonlijke tips aan wie vastloopt, later een mail met uitleg over de prijs. Open 41 tot 56%, doel: 50% open, 6% klik, 5% conversie (DERDEN, https://posthog.com/blog/how-we-built-email-onboarding).
2. Freemius: 2 mails, dag 1 en dag 3, uitleg en dan de upgrade (DERDEN, https://www.sequenzy.com/email-examples/brands/freemius).
3. Creative Market: welkom met korting op de eerste koop, bestsellers, wekelijkse gratis downloads (DERDEN, https://www.sequenzy.com/email-examples/brands/creative-market/sequences/onboarding).
4. Gumroad-voorbeeld op Indie Hackers: 4 mails na de koop, op dag 0, 1, 3 en 5 (DERDEN, https://www.indiehackers.com/post/how-to-create-a-welcome-email-sequence-on-gumroad-a4193260cb).
5. Freemium zonder einddatum werkt beter met een eigen deadline in de mail; 1 tot 2% gratis naar betaald is gewoon (DERDEN, https://freemius.com/blog/increase-freemium-upgrades-wordpress-plugin-theme/).

Belangrijk: Gumroad heeft zelf **Workflows**, automatische mails na een koop (ook van een gratis product), met een wachttijd in dagen (DERDEN, https://gumroad.com/help/article/131-using-workflows-to-send-automated-updates). Kost niets. In `commercie/geplaatst.md` staat geen workflow voor Click Joints, alleen de bedankmail van 27 nov.

**Reviews.** Gumroad laat kopers 1 tot 5 sterren geven en de maker kan om een nieuwe beoordeling vragen; een automatische mail daarvoor heeft Gumroad niet (DERDEN, https://gumroad.com/help/article/222-product-ratings-on-gumroad). Kit Ops haalt 63 ratings op 2700+ sales, ongeveer 2% (GEZIEN). Printables en MakerWorld belonen in wedstrijden de meeste "makes" met foto (DERDEN, https://blog.prusa3d.com/contest-core-one-skins_135515/, https://makerworld.com/contests/rules).

## (b) Voorstel mailreeksen (Gumroad Workflows, teksten later keuren)

**Na gratis download (click-joints-free):**
| Dag | Onderwerp | Doel |
|---|---|---|
| 0 | bestaande bedankmail, plus "reply: what do you want to print?" | antwoord, gesprek |
| 1 | Your first joint in 5 minutes (fit test strip eerst) | eerste gelukte joint |
| 3 | Your whole figure in one click (gif Pro, aanbod "send your model") | klik naar Pro |
| 6 | Printed something? Show us (foto, rating) | review en printfoto |
| 9 | 25% for 3 days, your figure, not one joint | verkoop |

**Na koop (Pro en Studio):**
| Dag | Onderwerp | Doel |
|---|---|---|
| 0 | install, fit test, reply voor hulp | geen vastlopers |
| 2 | Did Figure from rig work on your character? (bestaat als handmail van 3 dec) | hulp, geen terugbetaling |
| 7 | Your print on dortus.com? (foto, rating) | review en galerij |
| 14 | Earn 40% sharing Click Joints | affiliate |
| 14 | alleen Personal: selling your prints? Studio | upgrade |

## (c) Betaling, op een Pro-verkoop van $19

| Platform | Kosten | Netto per $19 | Btw | Betaalmethoden | Prijs per land |
|---|---|---|---|---|---|
| Gumroad direct | 10% + $0,50 (GEZIEN) plus kaartkosten (DERDEN, https://checkoutpage.com/blog/gumroad-fees) | ongeveer $15,70 tot $16,60 (GOK) | Gumroad is merchant of record sinds 1 jan 2025 (GEZIEN) | kaart, Apple Pay, Google Pay, PayPal deels (DERDEN) | PPP ingebouwd, 20 tot 60% (DERDEN, https://gumroad.com/help/article/327-purchasing-power-parity) |
| Gumroad Discover | 30% (GEZIEN) | $13,30 | idem | idem | idem |
| Superhive gratis plan | 70% commissie, 5,5% + $0,49 (GEZIEN) | ongeveer $12 tot $13 (GOK, volgorde aftrek onbekend) | door Superhive (GOK) | kaart, PayPal (GOK) | nee |
| Paddle | 5% + $0,50 alles in (GEZIEN) | $17,55 | merchant of record | iDEAL, PayPal, Apple Pay (DERDEN, https://developer.paddle.com/concepts/payment-methods) | ja (GOK) |
| Lemon Squeezy | 5% + $0,50 (GEZIEN) | n.v.t. | | | |
| Payhip gratis | 5% plus Stripe of PayPal (DERDEN, https://sellfy.com/blog/payhip-pricing/) | ongeveer $17,20 (GOK) | EU-btw geregeld (DERDEN) | kaart, PayPal | nee (GOK) |
| BOOTH | 5,6% + 45 yen sinds 28 okt 2025 (DERDEN, https://stockcrew.co.jp/insights/booth-fee-shipping) | | | pixiv coban, PayPal, kaart met JCB, Rakuten Pay, PayPay, atone, bank, konbini (GEZIEN, booth-payment) | |

Lemon Squeezy neemt geen nieuwe verkopers meer aan en stopt op 31 maart 2027 (GEZIEN, lemonsqueezy-pricing). Valt af.

**Advies:** blijf op Gumroad als hoofdkassa. Het verschil met Paddle is ongeveer $1 tot $2 per verkoop; bij 6 verkopen is dat samen hooguit $12 (GOK), minder dan het werk van een eigen kassa op dortus.com. Paddle pas bekijken boven ongeveer 50 verkopen per maand (GOK). Zet Gumroad PPP aan (kost niets, maximum op 40%). BOOTH houden voor Japan: konbini en PayPay heeft geen ander platform. Superhive Pro-plan ($49 per maand, 80%) loont pas boven ongeveer $490 omzet per maand daar (GOK), maar is ook de enige manier om er gratis aan te bieden; zie punt 7.

## (d) Top 7, gesorteerd op verwacht effect op verkoop

1. **Gumroad Workflow na gratis download** (5 mails uit tabel b). Kost $0. Van 0,65% naar 1 tot 2% van de Gumroad-downloaders (GOK, op basis van DERDEN freemium 1 tot 2%).
2. **Korting met eigen deadline in de reeks** (dag 9, 25%, 3 dagen) in plaats van losse codes zoals FREE2PRO. Een deadline per persoon is wat freemium mist (DERDEN, Freemius). Effect GOK.
3. **Upgrade-FAQ en vergelijkingstabel op alle pagina's** ("Do I lose anything when I upgrade? No", "Not a subscription"), naar Kit Ops (GEZIEN). Kost een uur.
4. **Reeks na koop** (dag 2 check, dag 7 foto en rating, dag 14 affiliate en Studio). Meer reviews en minder terugbetalingen (GOK).
5. **Printfoto-galerij op dortus.com plus een maandprijs**: beste print van de maand krijgt een gratis Studio-upgrade. Naar het voorbeeld van de Printables-wedstrijden (DERDEN). Kost $0 aan geld.
6. **Gumroad PPP aan**, maximaal 40%. Eén maker zag 14% van de verkopen via PPP (DERDEN, https://www.indiehackers.com/post/purchasing-power-parity-ppp-discount-code-generator-gumroad-3b7fd34d03).
7. **Voorstel aan Thijs: Superhive Pro-plan een maand testen** ($49), zodat Free en Pro als twee keuzes op één pagina staan zoals bij Kit Ops, met daar de e-mail van elke downloader. Effect GOK; Thijs beslist.

Bijvangst: de YouTube-insluiting op onze Superhive-pagina toont een label "AI" (GEZIEN), waarschijnlijk om de stem (GOK).
