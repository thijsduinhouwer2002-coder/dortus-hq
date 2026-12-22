# Waarom haakt 87,8% af in de Gumroad-kassa? · V1, di 22 dec 2026
Geen kassa geopend. Gumroad-code: [antiwork/gumroad](https://github.com/antiwork/gumroad) (main, 22 dec), dus DERDEN: live kan iets afwijken.

**Antwoord: het cijfer 87,8% is niet te vertrouwen. Een groot deel van de 82 waren waarschijnlijk geen twijfelende kopers, maar links die de kassa meteen openden, bezocht door robots en onze eigen controles (GOK, sterke aanwijzing). Hoeveel precies is niet te bewijzen. De duidelijkste echte verrassing in de kassa is belasting: die staat nergens op onze productpagina.**

## 1. Wie waren die 82?
| Periode (UTC) | Kassa open | Pro afgerond | Gemeten koopkliks op dortus.com |
|---|---|---|---|
| 2 t/m 6 dec | 6 | 1 | niet gemeten |
| 7 t/m 13 dec | 33 | 3 | 3 (alleen 10 t/m 13 dec) |
| 14 t/m 16 dec | **24** | 6 | **1** |
| 17 t/m 21 dec | 15 | 0 | 2 |

GEZIEN: `meters/winkels-2026-12-22.md` en `meters/bronnen.csv` (Amami; wie een blokker gebruikt, telt daar niet mee).
- **Links rechtstreeks de kassa in.** Op dortus.com stonden 5 links met `wanted=true` op 3 dec, 32 op 14 dec en 38 op 11 pagina's op 16 dec. Om 17:59 die dag gingen ze weg (GEZIEN, git). De piek valt samen met die links.
- **Een kassabezoek telt al zonder dat iemand klikt.** De server telt elke opening; een paginaweergave telt pas via een script in de browser. Elk bezoek zonder cookies is een nieuwe bezoeker. De robotfilter is een oude lijst: gewone curl, GPTBot, ClaudeBot en een testbrowser staan er niet in, en `robots.txt` verbiedt de kassa niet (DERDEN: [recorder](https://github.com/antiwork/gumroad/blob/main/app/services/checkout_page_view_recorder.rb), [bots](https://github.com/antiwork/gumroad/blob/main/config/initializers/bots.rb)).
- **Van onszelf, vastgelegd:** testbrowser op telefoon en laptop op 2 dec, en curl op de kassa op 14 en 16 dec (GEZIEN, `onderzoek/kassa-lek-2dec.md` en twee verslagen). Dat zijn er minstens 4 (GOK). Elke linkcontrole met curl op een `wanted`-link kan er een bij zijn; daar is geen telling van.
- **Niet van onszelf:** bezoek terwijl je als Dortus op Gumroad bent ingelogd, telt niet mee (DERDEN, zelfde code). De controle van 22 dec 01:33 is dus waarschijnlijk niet geteld.
- **Afgerond is niet betaald.** Sinds 2 dec: 4 betaalde bestellingen van Pro en 5 van $0 met een code (GEZIEN, `organisatie/meten/verkopen.csv`). Gumroad telt er 10; het verschil van 1 is niet verklaard.

## 2. Wat ziet een koper pas in de kassa?
| Punt | Uitslag |
|---|---|
| **Belasting** | **Ja, verrassing.** Pro van $19 werd met land Nederland $22,99: $3,99 btw (GEZIEN, 2 dec). Ook Japan, het VK en een deel van de Amerikaanse staten (DERDEN). Op onze productpagina staan "VAT" en "tax" 0 keer (GEZIEN, vandaag); in de nieuwe tekst ook niet. |
| Valuta | Geen verrassing: pagina en kassa in dollars. Wel een drempel; Gumroad herkent de euro, maar toont hem bij ons niet (GEZIEN). |
| Verkeerde versie | Nee met `option=` in de link. Zonder moest de koper op 2 dec eerst zelf kiezen (GEZIEN). Dat gebeurt vóór de kassa. |
| Prijs zonder korting | Nee: XMAS30 staat ook aan zonder code in de link (GEZIEN, vandaag). |
| Verplicht account | Nee. Wel e-mail, land, postcode en kaart of PayPal (GEZIEN 2 dec; PayPal sinds 16 dec). |
| Extra aanbod bij betalen | Stond aan tot 14 dec, en opnieuw op 16 dec van 10:35 tot 18:00. Nu uit (GEZIEN). |
| Vertrouwen | 0 beoordelingen (GEZIEN). Dat zien ze al op de pagina. |

## 3. Wat is normaal?
- Gemiddeld haakt 70,22% af, over 50 onderzoeken bij webwinkels (DERDEN, [Baymard](https://baymard.com/lists/cart-abandonment-rate)). Voor digitale producten of Gumroad vond ik geen betrouwbaar cijfer.
- 42% van de Amerikaanse kopers haakte weleens af omdat ze "just browsing" waren. Van de andere redenen: extra kosten 40%, geen vertrouwen met de kaart 19%, totaal niet vooraf te zien 12% (zelfde bron).
- Met 10 op 82 ligt ons echte cijfer tussen 79% en 93% (eigen berekening), als alle 82 mensen waren. Zijn er 40 geen mens, dan is het 76% (rekenvoorbeeld): bijna gewoon.

## 4. Drie wijzigingen, zonder prijswijziging
1. **Belasting noemen, direct onder de kortingsregel** op Gumroad Pro, de landing en de bundel: `Prices exclude tax. Sales tax or VAT is added at checkout where it applies.`
2. **Twijfel weghalen vóór de knop**, onder "Try it free": `Not sure it works on your character? Email us your model first and see it with joints, free. And you have 14 days to get your money back.` Nu staat de demo halverwege en de garantie onderaan.
3. **Elke link naar Pro met Personal voorgekozen (`option=`), nooit met `wanted=true`.** In de nieuwe teksten mist `option=` nog in `gumroad-profiel-klaar.html` (r9) en `gumroad-bundel-klaar.html` (r34).

**Voor Thijs, geen prijswijziging:** "Show buyers their local currency" in [Settings, Payments](https://gumroad.com/settings/payments), als die schakelaar er bij ons staat (niet gezien).

## Zo weten we het wel
- Gumroad Analytics, Checkout funnel, **Download daily CSV**. Vergelijk 2 t/m 16 dec met 17 dec en later. Begin de echte nulmeting op 17 dec: 15 keer open, 0 gekocht. Dat is te weinig voor een conclusie.
- Vanaf nu: geen curl of testbrowser op de kassa. Alleen kijken in Chrome, ingelogd als Dortus.
