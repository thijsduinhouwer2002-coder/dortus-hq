# Affiliate-mails 8: nog drie winkels met magneten en een eigen stuk over magneten in (grote) prints (Voorrang "affiliates", bord)

Door de Verspreider, di 8 dec 2026 ±18:30 NL. Niets verstuurd. Keuring: Daan, zie het issue "Keur: affiliate-mails H". Versturen: alleen de hoofdchat, vanaf thijs@dortus.com, telt mee in de 20 per dag. Adressen staan niet hier.

Webpagina's lees je met curl in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## Waarom deze vijver
Zelfde vijver als bundel G (magneetwinkels), die als enige vijver vandaag steeds een zakelijk adres opleverde. G1 tot G4 zijn om 18:12 verstuurd. Split Pro zegt hoeveel magneten een geknipt model nodig heeft, dus een winkel die magneten verkoopt heeft er zelf belang bij. (GOK: hoeveel bezoek hun stukken krijgen weet ik niet.)

## Voor de hoofdchat, vóór versturen
- `[CODE]`: een 100%-code voor **Split Pro** (zoals bij A tot en met G). Controle: curl op https://duinhouwer8.gumroad.com/l/split-pro/[CODE] toont $0.
- Affiliate: 30%, https://duinhouwer8.gumroad.com/affiliates (curl 200, di 8 dec ±18:30).
- Niet eerder gemaild: "elektronicavoorjou", "Electronics for you", "yourmagnets", "apexmagnets", "Apex Magnets" komen in commercie/, organisatie/ en berichten/ alleen voor als bron van een printdienst-prijs (20 nov), nooit als mail (git grep, GEZIEN). Gmail Verzonden even checken op de drie domeinen: dat kan ik niet zien.
- H1 is een Nederlandse winkel. De mail is Engels (opdracht); wil de hoofdchat hem in het Nederlands, dan is dat een vertaling (zoals G4), keurder beslist.

## Wat de producten doen (live, curl di 8 dec ±18:30 NL, GEZIEN)
- Gratis knipper https://dortus.com/tools/split/ (200).
- Split Pro $19 (Gumroad, 200): "Holes for disc magnets instead of pins. Pick your magnet size; the tool puts matching holes on both sides of every cut, two per cut where they fit so parts cannot turn, and tells you how many magnets you need." en "Every printer is different: print two small parts first and check that a magnet fits."
- Invoer op de knipper (GEZIEN): magneetdiameter `magd` 2 tot 20 mm in stappen van 0,5 (standaard 6); hoogte `magh` 0,5 tot 10 mm in stappen van 0,5 (standaard 2); speling per kant `clear` 0 tot 1 mm in stappen van 0,05 (standaard 0,20).
- Uit knip.js regel 248 (GEZIEN door Daan in #1228, niet geprint): gat = magneet plus twee keer de speling (6 mm magneet, standaard 0,2 per kant: gat 6,4 mm). Diepte = magneethoogte plus 0,2 mm.

## Bron per winkel (GEZIEN, curl, di 8 dec ±18:25 tot 18:35 NL)
| # | Winkel | Hun stuk | Waarom past | Adres |
|---|---|---|---|---|
| H1 | Electronics for you / Elektronica voor jou (Nederland; verkoopt magneten, Bambu Lab-printers en heeft een printdienst) | "Magnets in 3D Prints: Tips, Materials and Design Rules", 4 jun 2025, https://elektronicavoorjou.nl/en/blog/magnets-in-3d-prints : magneten voor "connections between prints", cirkel in Fusion met "a 0.2 offset in each direction". | Hun 0,2 per kant is precies de standaard van Split Pro (6 mm magneet, gat 6,4 mm). Ze verkopen de A1 Mini (klein bed), dus hun klanten lopen tegen te grote modellen aan. | algemeen info-adres op https://elektronicavoorjou.nl/en/contact |
| H2 | yourmagnets.net (webwinkel magneten, Duitstalige site met Engelse blog) | "Embedding Neodymium Magnets in 3D Prints – Smart DIY Applications", 26 jul 2025, https://yourmagnets.net/2025/07/26/embedding-neodymium-magnets-in-3d-prints-smart-diy-applications : 6 x 2, 8 x 3, 10 x 2, 5 x 1, "snap-fit parts with magnetic alignment", gat met persfit of ruimte voor lijm. | Hun stuk noemt geen getal voor de gatmaat; Split Pro laat je de speling per kant kiezen. Een groot model in delen = paren magneten op elke snede, dus een bestelling. | info-adres op https://yourmagnets.net/impressum |
| H3 | Apex Magnets (VS) | "Miniature Magic: How Magnets Make Tabletop Gaming More Epic", 16 jun 2025, https://www.apexmagnets.com/news-how-tos/miniature-magic-how-magnets-make-tabletop-gaming-more-epic/ : interview met een maker van Warhammer, 3D-geprinte kits en terrein; "Working with large resin or 3D-printed models? You'll need stronger magnets. Think ¾" by 1/16" disc magnets". | Grote geprinte modellen zijn vaak te groot voor het bed; Split Pro zet de magneten op de sneden. ¾" (19,05 mm) kun je invullen als 19 mm (stappen van 0,5), 1/16" (1,59 mm) als 1,5 mm: diepte wordt dan 1,7 mm. | service-adres op https://www.apexmagnets.com/contact-us/ |

Afgevallen: Printago (eigen magneetfunctie in hun slicer, concurrent), First4Magnets (geen stuk over 3D-printen; propsstuk gaat over een gefreesde helm), Supermagnete (klantproject uit 2013, niets met printen), Indigo Instruments (Stormtrooper-magneten voor vacuümgevormd ABS, niet geprint), The Magnet Baron en K&J Magnetics (403 met curl, niet te lezen), Kingroon, Sovol, Qidi, Siraya (printermerken met eigen blog), artikelen uit commercie/vermeldingen/artikelen-stl-splitter.md (zijn van Vindbaar).

---

### Mail H1: Electronics for you

Onderwerp: `Your magnets-in-3D-prints guide, and a free tool for models too big for the A1 Mini`
```
Hi Electronics for you team,

I read your guide "Magnets in 3D Prints: Tips, Materials and Design Rules" (https://elektronicavoorjou.nl/en/blog/magnets-in-3d-prints). The step where you give the magnet hole a 0.2 offset in each direction is the detail most people get wrong, and you put it right in the middle of the tutorial.

Your guide mentions magnets for connections between prints. That is exactly what happens with a model that is too big for the printer, for example on the A1 Mini you sell: it has to be cut into parts, and every cut needs a pair of magnets. I made a tool for that.

The free part runs in the browser: drop in an STL, 3MF or OBJ, pick the printer, press Split to fit, and it cuts the model into parts that fit the bed. Nothing is uploaded. https://dortus.com/tools/split/?utm_source=mail-elektronicavoorjou

The paid upgrade, Split Pro ($19), puts holes for disc magnets on both sides of every cut instead of pins, two per cut where they fit so the parts cannot turn, and tells you how many magnets you need. You enter the magnet size and the clearance on each side, in steps of 0.05 mm. The default is 0.2 per side, the same as your guide, so a 6 mm magnet gets a 6.4 mm hole. Here is a free license if you want to try it: https://duinhouwer8.gumroad.com/l/split-pro/[CODE]

If it fits your guide, a link would send people who are about to buy magnets your way and ours. Our affiliate program also pays 30% per sale: https://duinhouwer8.gumroad.com/affiliates

No obligation, and honest criticism is welcome. Every printer is different, so print two small parts first and check that a magnet fits.

Thijs
Dortus, dortus.com
```

### Mail H2: yourmagnets.net

Onderwerp: `Your post on magnets in 3D prints, and a free splitter that puts magnet holes on every cut`
```
Hi yourmagnets team,

I came across your post "Embedding Neodymium Magnets in 3D Prints" (https://yourmagnets.net/2025/07/26/embedding-neodymium-magnets-in-3d-prints-smart-diy-applications). Snap-fit parts with magnetic alignment is one of the uses you list, and your size picks (6 x 2 for general use, 8 x 3 for more hold) are what most makers end up buying.

One case where people need a lot of those magnets at once: a model that is too big for the printer. It has to be cut into parts, and every cut needs a pair. I made a tool for that.

The free part runs in the browser: drop in an STL, 3MF or OBJ, pick the printer, press Split to fit, and it cuts the model into parts that fit the bed. Nothing is uploaded. https://dortus.com/tools/split/?utm_source=mail-yourmagnets

The paid upgrade, Split Pro ($19), puts holes for disc magnets on both sides of every cut instead of pins, two per cut where they fit so the parts cannot turn, and tells you how many magnets the whole model needs. You enter the magnet size (6 x 2 by default, anything from 2 to 20 mm across) and the clearance on each side in steps of 0.05 mm, so you choose between a press fit and room for glue, the two options your post mentions. The default 0.2 per side gives a 6.4 mm hole for a 6 mm magnet. Here is a free license if you want to try it: https://duinhouwer8.gumroad.com/l/split-pro/[CODE]

Since it ends by telling people how many magnets to buy, a link from your post could be useful for both of us. Our affiliate program also pays 30% per sale: https://duinhouwer8.gumroad.com/affiliates

No obligation, and honest criticism is welcome. Every printer is different, so print two small parts first and check that a magnet fits.

Thijs
Dortus, dortus.com
```

### Mail H3: Apex Magnets

Onderwerp: `Your tabletop magnets article, and a free tool for big 3D-printed models in parts`
```
Hi Apex Magnets team,

I read your article "Miniature Magic: How Magnets Make Tabletop Gaming More Epic" (https://www.apexmagnets.com/news-how-tos/miniature-magic-how-magnets-make-tabletop-gaming-more-epic/). The line about large resin or 3D-printed models needing stronger magnets, like 3/4" by 1/16" discs, stood out to me.

Those large printed models are often too big for the printer, so they get cut into parts, and every cut needs a pair of magnets. I made a tool for that.

The free part runs in the browser: drop in an STL, 3MF or OBJ, pick the printer, press Split to fit, and it cuts the model into parts that fit the bed. Nothing is uploaded. https://dortus.com/tools/split/?utm_source=mail-apexmagnets

The paid upgrade, Split Pro ($19), puts holes for disc magnets on both sides of every cut instead of pins, two per cut where they fit so the parts cannot turn, and tells you how many magnets you need. The tool works in millimeters, in steps of 0.5 mm: the 3/4" by 1/16" disc from your article goes in as 19 x 1.5 mm, and the clearance on each side (0.2 mm by default, adjustable in steps of 0.05 mm) covers the small difference. Here is a free license if you want to try it: https://duinhouwer8.gumroad.com/l/split-pro/[CODE]

If it fits your how-to section, a link would send people who are about to buy magnets your way and ours. Our affiliate program also pays 30% per sale: https://duinhouwer8.gumroad.com/affiliates

No obligation, and honest criticism is welcome. Every printer is different, so print two small parts first and check that a magnet fits.

Thijs
Dortus, dortus.com
```
