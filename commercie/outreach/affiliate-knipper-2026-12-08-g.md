# Affiliate-mails 7: magneetwinkels met een gids "magneten in je print" (Voorrang "affiliates", bord)

Door de Verspreider, di 8 dec 2026 ±16:45 NL. Niets verstuurd. Keuring: Daan, #1226. Versturen: alleen de hoofdchat, vanaf thijs@dortus.com, telt mee in de 20 per dag. Adressen staan niet hier.

Webpagina's lees je met curl in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## Waarom deze vijver
Vorige vijvers (YouTube-makers) liepen vast op adressen: bijna alleen formulieren. Winkels die magneten verkopen en een eigen gids schreven over magneten in 3D-prints hebben wel een zakelijk adres, en ze hebben er zelf belang bij: Split Pro zet magneetgaten op elke snede en zegt hoeveel magneten je nodig hebt. Elke klant van ons koopt dus magneten. Een vermelding in hun gids levert ons bezoek op dat al magneten wil. (GOK: hoeveel bezoek die gidsen krijgen weet ik niet.)

## Voor de hoofdchat, vóór versturen
- `[CODE]`: een 100%-code voor **Split Pro** (zoals bij A tot en met F). Controle: curl op https://duinhouwer8.gumroad.com/l/split-pro/[CODE] toont $0.
- Affiliate: 30%, https://duinhouwer8.gumroad.com/affiliates (curl 200).
- Niet eerder gemaild: "totalelement", "Total Element", "magnetstore", "Magnet Store", "ozfdm", "magnetenspecialist" komen niet voor in commercie/, organisatie/ of berichten/ (git grep, GEZIEN). Gmail Verzonden toch even checken op de vier domeinen.
- G4 is een Nederlandse winkel. Opdracht zegt Engels; de mail is Engels. Wil de hoofdchat hem in het Nederlands, dan is dat een vertaling, geen nieuwe inhoud (keurder beslist).

## Wat de producten doen (live, curl di 8 dec ±16:40 NL, GEZIEN)
- Gratis knipper https://dortus.com/tools/split/ (200): "Split to fit", STL, 3MF of OBJ, "Your STL is not uploaded anywhere".
- Split Pro $19 (Gumroad, 200): "Holes for disc magnets instead of pins. Pick your magnet size; the tool puts matching holes on both sides of every cut, two per cut where they fit so parts cannot turn, and tells you how many magnets you need." en "Every printer is different: print two small parts first and check that a magnet fits."
- Op de knipper: magneetdiameter 2 tot 20 mm, hoogte 0,5 tot 10 mm, standaard 6 x 2 (invoervelden `magd`, `magh`, GEZIEN).
- In de code (knip.js, GEZIEN, niet geprint): gat = magneetdiameter plus de gekozen speling rondom, diepte = magneethoogte plus 0,2 mm. De mails noemen dat als instelling, niet als belofte dat het past.

## Bron per winkel (GEZIEN, curl, di 8 dec ±16:25 tot 16:40 NL)
| # | Winkel | Hun gids | Waarom past | Adres |
|---|---|---|---|---|
| G1 | Total Element (Denver, VS) | "How to Embed Magnets in 3D Prints: Sizes and Tolerances", https://totalelement.com/blogs/magnet-projects/how-to-embed-magnets-in-3d-prints (gepubliceerd 4 okt 2026): pocket 0,1 tot 0,3 mm wijder, testcoupon, populair 6 x 2, 6 x 3, 10 x 2. | Hun gids gaat over één gat tegelijk; bij een groot model in delen moet dat op elke snede, in paren, en moet je tellen hoeveel magneten je koopt. | algemeen adres op https://totalelement.com/pages/contact |
| G2 | Magnet Store (VK) | Pagina "Magnets for 3D Printing", https://magnetstore.co.uk/industry/3d-printing/ , plus hun eigen gratis "3D Print Magnet Designer" (maat van één gat). | Zelfde stap verder: hun tool maakt één gat, Split Pro zet ze op elke snede van een geknipt model en telt de magneten. Zij hebben al een gratis tool, dus een gratis knipper erbij past in hun stijl. | info-adres op https://magnetstore.co.uk/contact/ |
| G3 | OzFDM (Australië, filament en magneten) | "Embedding Magnets in 3D Prints: Hole Tolerances, Press-Fit and Pause-at-Height", Logan F., 28 sep 2026, https://ozfdm.com.au/blogs/knowledge-base/embedding-magnets-in-3d-prints | Ze verkopen filament én magneten: een groot model in delen kost beide. Gids noemt Bambu Studio, OrcaSlicer en PrusaSlicer, dus lezers met een printer. | sales-adres op https://ozfdm.com.au/pages/contact-ozfdm |
| G4 | Magnetenspecialist (Nederland) | "Magnets for 3D-printed applications", Team Magnetenspecialist, 15 jun 2026, https://magnetenspecialist.nl/en/blogs/applications/magnets-for-3d-printed-applications ; heeft een "3D print range" in de winkel. | Gids raadt Ø6 x 2, Ø8 x 3, Ø10 x 3 aan en een testprint met varianten; Split Pro neemt elke maat en zegt hoeveel je er nodig hebt. | info-adres op https://magnetenspecialist.nl/en/pages/contact |

Afgevallen: OreKo (orefly.com, goede gids over magneetsluitingen in cosplay-harnas, maar geen adres of contactpagina gevonden), Djangobee Prints (muziekdocent, magneet in één onderdeel, niets met knippen), The Beardy Geek (hobbyblog 2024, geen contact), Maker by Mistake / DPHacks (gids over verborgen magneten, alleen formulier), Keo Prints (enige adres is voor sollicitaties), DraftID (al afgevallen 5 dec), Neo Magnets en Nbaem (fabrikanten, geen gids voor makers), Magnet Maker 3D (eigen magneettool, geen adres).

---

### Mail G1: Total Element

Onderwerp: `Your magnets-in-3D-prints guide, and a free tool for models that are split into parts`
```
Hi Total Element team,

I read your guide "How to Embed Magnets in 3D Prints: Sizes and Tolerances" (https://totalelement.com/blogs/magnet-projects/how-to-embed-magnets-in-3d-prints). The part about sizing the pocket a little over the magnet and printing a test coupon first is exactly the advice people need.

One case your readers will run into: a model that is too big for the printer. Then it is not one magnet pocket but a pair on every cut, and you have to work out how many magnets to buy. I made a tool for that.

The free part runs in the browser: drop in an STL, 3MF or OBJ, pick the printer, press Split to fit, and it cuts the model into parts that fit the bed. Nothing is uploaded. https://dortus.com/tools/split/?utm_source=mail-totalelement

The paid upgrade, Split Pro ($19), puts holes for disc magnets on both sides of every cut instead of pins, two per cut where they fit so the parts cannot turn, and tells you how many magnets you need. You enter the magnet size (6 x 2 by default, anything from 2 to 20 mm across), and the hole is that size plus the clearance you choose. Here is a free license if you want to try it: https://duinhouwer8.gumroad.com/l/split-pro/[CODE]

If it fits your guide, a link would send people who are about to buy magnets your way and ours. Our affiliate program also pays 30% per sale: https://duinhouwer8.gumroad.com/affiliates

No obligation, and honest criticism is welcome. Every printer is different, so a small test print first is still the way to go, just like your guide says.

Thijs
Dortus, dortus.com
```

### Mail G2: Magnet Store

Onderwerp: `Your 3D Print Magnet Designer, and a free splitter that puts magnet holes on every cut`
```
Hi Magnet Store team,

I came across your "Magnets for 3D Printing" page (https://magnetstore.co.uk/industry/3d-printing/) and your free 3D Print Magnet Designer. Sizing the hole for the magnet is the step most people get wrong, so a tool for it is a good idea.

I made something that picks up where that stops: for a model that is too big for the printer. The free part runs in the browser: drop in an STL, 3MF or OBJ, pick the printer, press Split to fit, and it cuts the model into parts that fit the bed. Nothing is uploaded. https://dortus.com/tools/split/?utm_source=mail-magnetstore

The paid upgrade, Split Pro ($19), puts holes for disc magnets on both sides of every cut instead of pins, two per cut where they fit so the parts cannot turn, and tells you how many magnets the whole model needs. You enter the magnet size (6 x 2 by default, anything from 2 to 20 mm across), and the hole is that size plus the clearance you choose. Here is a free license if you want to try it: https://duinhouwer8.gumroad.com/l/split-pro/[CODE]

Since it ends by telling people how many magnets to buy, a mention next to your Magnet Designer could be useful for both of us. Our affiliate program also pays 30% per sale: https://duinhouwer8.gumroad.com/affiliates

No obligation, and honest criticism is welcome. Every printer is different, so print two small parts first and check that a magnet fits.

Thijs
Dortus, dortus.com
```

### Mail G3: OzFDM

Onderwerp: `Your magnet hole tolerance guide, and a free tool for big prints in parts`
```
Hi Logan and the OzFDM team,

I read your guide "Embedding Magnets in 3D Prints: Hole Tolerances, Press-Fit and Pause-at-Height" (https://ozfdm.com.au/blogs/knowledge-base/embedding-magnets-in-3d-prints). The starting hole sizes for every magnet you sell, with the reminder that printed holes come out small, is very practical.

There is one situation where your customers need both your filament and a lot of your magnets: a model that is too big for the printer and has to be printed in parts. I made a tool for that.

The free part runs in the browser: drop in an STL, 3MF or OBJ, pick the printer, press Split to fit, and it cuts the model into parts that fit the bed. Nothing is uploaded. https://dortus.com/tools/split/?utm_source=mail-ozfdm

The paid upgrade, Split Pro ($19), puts holes for disc magnets on both sides of every cut instead of pins, two per cut where they fit so the parts cannot turn, and tells you how many magnets you need. You enter the magnet size, for example the 6 x 3 from your guide, and the hole is that size plus the clearance you choose. Here is a free license if you want to try it: https://duinhouwer8.gumroad.com/l/split-pro/[CODE]

If you think it helps your readers, a link in the guide would be great. Our affiliate program also pays 30% per sale: https://duinhouwer8.gumroad.com/affiliates

No obligation, and honest criticism is welcome. Every printer is different, so a test print first is still the way to go, as your guide says.

Thijs
Dortus, dortus.com
```

### Mail G4: Magnetenspecialist

Onderwerp: `Your magnets for 3D printing guide, and a free tool that counts the magnets for a split model`
```
Hi Magnetenspecialist team,

I read your article "Magnets for 3D-printed applications" (https://magnetenspecialist.nl/en/blogs/applications/magnets-for-3d-printed-applications). The short answer at the top, with the recess size, the wall thickness and the three popular disc sizes, is a very clear summary.

I made a tool for one case it does not cover yet: a model that is too big for the printer and has to be printed in parts. The free part runs in the browser: drop in an STL, 3MF or OBJ, pick the printer, press Split to fit, and it cuts the model into parts that fit the bed. Nothing is uploaded. https://dortus.com/tools/split/?utm_source=mail-magnetenspecialist

The paid upgrade, Split Pro ($19), puts holes for disc magnets on both sides of every cut instead of pins, two per cut where they fit so the parts cannot turn, and tells you how many magnets you need. You enter the magnet size, for example Ø6 x 2 or Ø8 x 3, and the hole is that size plus the clearance you choose. Here is a free license if you want to try it: https://duinhouwer8.gumroad.com/l/split-pro/[CODE]

It fits next to your 3D print range: people who split a model end up with a shopping list of magnets. If you want to mention it, our affiliate program also pays 30% per sale: https://duinhouwer8.gumroad.com/affiliates

No obligation, and honest criticism is welcome. Every printer is different, so print a test piece first, just as your article advises.

Thijs
Dortus, dortus.com
```
