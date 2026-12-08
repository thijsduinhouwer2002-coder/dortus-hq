# Partnermails gratis knip-webtool (#1059)

Door de Verspreider, di 8 dec 2026 ±14:45 NL. Niets verstuurd. Keuring: Daan (Keur-issue). Versturen: alleen de hoofdchat, vanaf thijs@dortus.com, telt mee in de 20 per dag. Adressen staan niet hier.

Webpagina's lees je met curl in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## Voor de hoofdchat, vóór versturen
- `[CODE]`: een 100%-code voor **Click Cuts** ("Outreach Click Cuts"), zoals het sjabloon. Op de pagina heet de versie Standard (curl, GEZIEN).
- Formulieren: alleen invullen als er geen captcha is. Met captcha: overslaan en melden.
- Niet eerder gemaild: de zes namen staan in de repo alleen als onderzoek (echte-print-2026-11-20.md over JLC3DP-prijzen, "te groot" in bundel-2026-11-28-twintig.md over Galactic Armory, een verwijzing naar dit issue), niet in commercie/geplaatst.md (git grep, GEZIEN). Gmail verzonden toch even checken.
- Lucky 13 bewust niet (issue: eerst Thijs).
- P3 en P5 (printdiensten) krijgen geen Click Cuts-code: een licentie zegt een dienst weinig; daar is de vraag de link in hun gids en één gesponsorde print, zonder geld (toevoeging hoofdchat 7 dec 16:15).

## Wat de gratis knipper doet (live, curl di 8 dec ±14:30 NL, GEZIEN op https://dortus.com/tools/split/)
- STL, 3MF of OBJ erin, printer en speling kiezen, Split. "It cuts straight across the longest side until every part fits your bed (2 mm margin on every side)".
- "5 mm pin holes (4 or 3 mm on small faces) with your clearance, 6.3 mm deep on both sides", en in de beschrijving: "pin holes on both sides of each cut that has room for one". "A face with room for one pin gets a D-pin (one flat side)". Te dun: geen pen, de pagina zegt het, dan plat lijmen.
- Pennen als eigen STL in de zip; delen genummerd in bouwvolgorde; README.txt.
- "Runs in your browser, nothing is uploaded." Gratis ("price":"0").
- Passing: "print one pin and two small parts first and check the fit".

Click Cuts (Gumroad, curl, GEZIEN): "Click Cuts plans every cut for you, so each part fits your bed, with pins, pin holes and an engraved part number on the cut faces. Each part turns green when it fits, is watertight and has enough wall around its holes, or orange or red with the reason." Magneetgaten (5x2 tot 10x3 mm). "Print the small fit test block first".

Gratis printset (voor de sponsorvraag, curl, GEZIEN op https://dortus.com/avatar/free-kit/): poseerbaar figuur van AvatarSample_D (CC0), 30 cm, 10 delen, 9 gewrichten, ZIP 15 MB, PrusaSlicer-schatting ±7,5 uur en 134 g PLA, "we did not print this figure ourselves".

## Bron en adres per partner (GEZIEN, curl, di 8 dec ±14:25 tot 14:40 NL)
| # | Partner | Wat zij zelf schrijven | Adres |
|---|---|---|---|
| P1 | Galactic Armory (helmen, Star Wars, Halo, Helldivers) | FAQ "Will your files fit on my printer?": elke file past op elke printer als je hem in stukken snijdt; mikt op 256x256x256; nieuwere modellen komen voorgesneden, oude nog niet bijgewerkt (https://galacticarmory.net/pages/faq.json, de gewone pagina geeft 403 aan curl). | adres op https://galacticarmory.net/pages/contact-us (support-adres in de tekst). **Let op keurder:** die pagina zegt "Please keep questions to specific order concerns". Dit is geen vraag om printadvies, maar wel een niet-bestelling. Vind je dat te opdringerig: P1 nee. |
| P2 | The STL Smith (game-wapens en harnas op ware grootte) | Hulppagina: levert niets in delen, splitsen kan tegen betaling, raadt aan het zelf te leren met PrusaSlicer, Bambu Studio of Orca (automatische pen/gat), vindt Meshmixer niets, wil voor props gaten aan beide kanten voor deuvels (https://thestlsmith.helpsite.com/articles/76192-splitting-models-into-multiple-pieces). Linkt een Blender-video. | formulier op https://thestlsmith.com/contact/ (geen actieve captcha: reCAPTCHA site_key leeg, GEZIEN) |
| P3 | JLC3DP (printdienst) | Gids "How to Split Large 3D Prints" doet het stap voor stap met Meshmixer, Plane Cut, per snede (https://jlc3dp.com/blog/how-to-split-large-3d-prints-for-better-quality-and-asembly). | support-adres op https://jlc3dp.com/help/contact ("Email Us"); daar ook een formulier |
| P4 | Fab Foundation (fablabs, scholen) | Contactformulier met vinkjes "Educational programs and methods"; maakt lesplannen digitale fabricage (https://fabfoundation.org/contact). | formulier op https://fabfoundation.org/contact (gaat naar hun info-adres; geen captcha gezien) |
| P5 | PCBWay (printdienst, ook 3D-print) | Eigen sponsorprogramma voor projecten (https://www.pcbway.com/sponsor.html); 3D-printdienst FDM, SLA, MJF, SLS (https://www.pcbway.com/rapid-prototyping/3D-Printing/). | adres op https://www.pcbway.com/contact.html, regel "CNC/3D" (afdelingsadres). Daar staat ook een regel "Cooperations", maar dat is een adres met een persoonsnaam: liever CNC/3D. |
| P6 | Punished Props Academy | Contactpagina: zakelijke vragen via het formulier, sponsoring van video's via een apart formulier (betaald, dus niet). Beantwoordt geen technische vragen per mail. | formulier "business inquiry" op https://www.punishedprops.com/contact-us/ (laadt met JavaScript; captcha kon ik met curl niet zien, de pagina kent hCaptcha en Turnstile als veldsoort: GOK dat er een captcha is). **Hoofdchat:** captcha, dan overslaan. |

---

### Mail P1: Galactic Armory

Onderwerp: `Your FAQ "Will your files fit on my printer?": a free splitter for the older files`
```
Hi,

Your FAQ answer to "Will your files fit on my printer?" says it well: any file fits any printer if you cut it into smaller pieces first. Your newer helmets come pre-cut, and you mention the older ones don't yet.

For that gap I made a free browser tool: drop in an STL, 3MF or OBJ, pick the printer, press Split, and it cuts straight across until every part fits the bed, with 5 mm pin holes on both sides of each cut that has room for one and the pins as a separate STL. Nothing is uploaded. https://dortus.com/tools/split/?utm_source=mail-galacticarmory

If you think it helps your buyers, a link in that FAQ answer would be great. No obligation.

If you work in Blender, here is also a free license for Click Cuts, our add-on that plans the cuts, numbers the parts and checks each one: https://duinhouwer8.gumroad.com/l/click-cuts/[CODE]
On that page, pick Standard: the price drops to $0.

Every printer is different, so print one pin and two small parts first.

Thijs
Dortus, dortus.com
```

### Mail P2: The STL Smith

Onderwerp: `Your "Splitting Models Into Multiple Pieces?" page: one more free option for your buyers`
```
Hi,

I read your help page "Splitting Models Into Multiple Pieces?". I like that you teach buyers to split themselves, and that for props you want holes on both sides of a cut rather than a pin on one side.

That is how my free browser splitter works: drop in an STL, pick the printer, press Split, and it cuts straight across until every part fits the bed, with pin holes on both sides of each cut that has room for one. One honest difference with your method: the holes are sized for its own printed 5 mm pins (4 or 3 mm on small faces), not for wooden dowels. Nothing is uploaded. https://dortus.com/tools/split/?utm_source=mail-thestlsmith

If it fits, it could sit next to the slicers on that page. No obligation.

Since you link a Blender video there: here is a free license for Click Cuts, our Blender add-on that plans every cut, numbers the parts and checks each one: https://duinhouwer8.gumroad.com/l/click-cuts/[CODE]
On that page, pick Standard: the price drops to $0.

Thijs
Dortus, dortus.com
```

### Mail P3: JLC3DP

Onderwerp: `Your "How to Split Large 3D Prints" guide: a free browser tool for that step`
```
Hello JLC3DP team,

Your guide "How to Split Large 3D Prints for Better Quality and Assembly" walks your customers through Meshmixer, one Plane Cut at a time.

I made a free browser tool for that step: open the page, drop in an STL, 3MF or OBJ, set the printer size and press Split. It cuts straight across until every part fits, with pin holes on both sides of each cut that has room for one, and the pins as a separate STL. Nothing is uploaded. https://dortus.com/tools/split/?utm_source=mail-jlc3dp
If you think it helps, you are welcome to add it to the guide as a tip.

A second question: we have a free, poseable print kit of a CC0 sample figure (30 cm, 10 parts, 9 joints): https://dortus.com/avatar/free-kit/?utm_source=mail-jlc3dp
Would you print one sponsored copy? In return we would share honest photos of it, with your name. We have not printed it ourselves yet, so it would be a real first test.

Thijs
Dortus, dortus.com
```

### Mail P4: Fab Foundation

Onderwerp: `A free splitter for oversized prints, for Fab Lab classes`
```
Hello Fab Foundation team,

In a Fab Lab class the model a student wants is often bigger than the printer. I made a free browser tool for exactly that moment, and thought it might be useful in your educational programs.

Open the page, drop in an STL, 3MF or OBJ, enter the printer size and press Split. It cuts straight across until every part fits the bed, with pin holes on both sides of each cut that has room for one, the pins as a separate STL, and the parts numbered in build order. Nothing to install, and nothing is uploaded, which helps on school computers. https://dortus.com/tools/split/?utm_source=mail-fabfoundation

It is free with no account. If you think labs would like it, a mention in a lesson plan or newsletter would be great. And if a lab teaches Blender, here is a free license for Click Cuts, our add-on that does the same inside Blender with a fit check per part: https://duinhouwer8.gumroad.com/l/click-cuts/[CODE]

Thijs
Dortus, dortus.com
```

### Mail P5: PCBWay

Onderwerp: `Sponsored print request: a free poseable figure kit (CC0)`
```
Hello PCBWay 3D printing team,

I saw your sponsorship program for maker projects. We make free tools for 3D printing, and have one request and one tip.

The request: we have a free, poseable print kit of a CC0 sample figure, 30 cm tall, 10 parts, 9 joints: https://dortus.com/avatar/free-kit/?utm_source=mail-pcbway
Would you print one sponsored copy? In return we would share honest photos of it, with your name. We have not printed it ourselves yet, so it would be a real first test of the joints.

The tip, for your customers whose model is bigger than the build volume: a free browser splitter that cuts a model into parts that fit, with pin holes on both sides of each cut that has room for one. Nothing is uploaded. https://dortus.com/tools/split/?utm_source=mail-pcbway

Thanks for reading.

Thijs
Dortus, dortus.com
```

### Mail P6: Punished Props Academy (formulier "business inquiry", alleen zonder captcha)

Onderwerp: `A free splitter for printed props, and a free Click Cuts license`
```
Hi Bill and Britt,

Not a sponsorship request, just a free tool you might like. Printed helmets and armor are almost always bigger than the bed, so I made a free browser splitter: drop in an STL, 3MF or OBJ, pick the printer, press Split, and it cuts straight across until every part fits, with pin holes on both sides of each cut that has room for one and the pins as a separate STL. Nothing is uploaded. https://dortus.com/tools/split/?utm_source=mail-punishedprops

If you work in Blender, here is a free license for Click Cuts, our add-on that plans the cuts, numbers the parts and checks each one: https://duinhouwer8.gumroad.com/l/click-cuts/[CODE]
On that page, pick Standard: the price drops to $0.

No obligation. If you ever show it, please say you got it for free. Every printer is different, so print one pin and two small parts first.

Thijs
Dortus, dortus.com
```
