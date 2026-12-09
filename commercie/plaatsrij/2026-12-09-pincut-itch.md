# Plakklaar: Pin Cut als gratis instap op itch.io

**Status: GEPLAATST 9 dec ±01:45 (hoofdchat), https://thijs-dortus.itch.io/pin-cut, No payments, geen platforms, AI-vraag ja (tekst en code). Was: GEKEURD door Daan** (tekst en omslag; blinde test omslag GESLAAGD, Gemini 1,5; keuring `commercie/plaatsrij/keuring-2026-12-09-clickcuts-vindbaar-daan.md` deel 2). Plaatsen: eerst Draft, kijken, dan Public.

Werker van kapitein Click Cuts, wo 9 dec 2026 ±01:00 NL. Plaatsen doet de hoofdchat, niets is geplaatst.

**Waarom** (GEZIEN 9 dec, curl itch.io/search "split model for 3d printing"): plek 1 BedSplit Lite (gratis, name your own price, https://mendbox.itch.io/bedsplit-lite), plek 2 BedSplit ($22), plek 3 onze Click Cuts ($19, https://thijs-dortus.itch.io/click-cuts). Wij hebben op itch geen gratis instap. Pin Cut (GPL, op Extensions Awaiting Review) is die instap; op itch mag een gratis add-on naar de betaalde versie verwijzen.

Ga naar https://itch.io/game/new (ingelogd als thijs-dortus) en vul in. Plak alleen wat tussen de backticks staat.

## Velden

**Title**
```
Pin Cut: Split Model for 3D Printing with Pins and STL Export (Free Blender Add-on)
```

**Project URL:** `pin-cut` (wordt https://thijs-dortus.itch.io/pin-cut)

**Short description or tagline**
```
Free Blender add-on: split a model for 3D printing with round pins, a fit test and one STL file per part
```

**Classification:** Tools

**Kind of project:** Downloadable

**Release status:** Released

**Pricing:** No payments.
Waarom niet "$0 or donate": dan zet itch na de klik op Download eerst een venster met een donatievraag tussen de bezoeker en het bestand. Pin Cut moet zonder drempel binnenkomen; het geld komt van Click Cuts ($19), waar de laatste regel van de beschrijving naar wijst. Beide vallen onder het filter "Free" in de itch-zoek (GOK dat het geen verschil maakt voor de plek). BedSplit Lite kiest wel name your own price ("$0 is fine", GEZIEN); kunnen we later testen.

**Uploads:** upload `producten/blender-splitser/lite/uitgave/click_cuts_lite-1.1.0.zip` (28.827 bytes, sha256 `0b9564397200c231403967e259ca9c2932d047f35bb65b76c9396e97513d97fb`, GEZIEN). Niet uitpakken, niet hernoemen (Blender installeert de zip zoals hij is).
- Display name bij het bestand:
```
Pin Cut 1.1.0 for Blender 4.2 or newer (zip, install from disk)
```
- **Geen enkel platform aanvinken** (geen Windows, macOS, Linux, Android). itch: "If you're uploading a rom, project file, save state, mod, html file, or other non-executable software, don't select all platforms" (DERDEN, https://itch.io/docs/creators/quality-guidelines; zie bovenaan `commercie/vindbaar/plaatsen-2026-12-09.md`). Let op: BedSplit Lite en BedSplit hebben wel alle drie aan (GEZIEN), dat doen wij niet.
- "This file will be played in the browser": uit.

**Description** (Engels, zo plakken; de stappen en punten komen woordelijk uit de gekeurde beschrijving in `producten/blender-splitser/lite/plakkaart.md`; nieuw zijn alleen de installatieregels, de licentieregel en de laatste regel naar Click Cuts)
```
Cut a model for 3D printing, with round pin connectors, clearance per material, a fit test and STL export.

1. Click your model, then Add cut. An orange plane goes through the middle, across the longest side. The part on one side lights up orange: that becomes part 2.
2. Pick X, Y or Z and set the position in mm (or move the plane with G).
3. Cut with pins. You get two parts with matching holes, and the pins as a separate object.
4. Export STL files. Every part and the pins get their own STL file in mm, each part lying flat on its cut face.

- Make fit test: a small block cut in two with your pin size and clearance. Print it first to check the fit before you print the big parts.
- 1 to 4 pins per cut face, placed only where the wall around the hole is thick enough. Smaller pins (down to 3 mm) where the part is thin; a single pin gets a flat side so the parts cannot turn.
- Clearance per side, with a start value per material: PLA, PETG, ABS/ASA, TPU and resin.
- Open model? One button makes a watertight copy. Unapplied scale? One button applies it.
- Need more pieces? Click a part and cut again.
- After the cut every part is checked: a part with open edges gets a red line telling you what to do, never a tick.

Find it in the sidebar (N), tab Cut.

Install: Blender 4.2 or newer. Edit > Preferences > Get Extensions, open the menu at the top right, Install from Disk, and pick the zip. Do not unzip it.

Free and open source (GPL-3.0-or-later).

Need many cuts that all fit your printer bed, with part numbers and thin-wall pins? Click Cuts: https://thijs-dortus.itch.io/click-cuts
```
Nagekeken: installeren via Install from Disk met de zip is de gewone weg voor een extensie (Blender 4.2+, blender_version_min "4.2.0" in het manifest, GEZIEN). Licentie GPL-3.0-or-later staat in het manifest (GEZIEN). Wat in de laatste regel over Click Cuts staat (veel sneden die op je bed passen, onderdeelnummers, pennen voor dunne wanden) komt uit de live itch-pagina van Click Cuts ("Split an STL or mesh in Blender into parts that fit your bed, with pins and part numbers", GEZIEN curl 9 dec); "thin-wall pins" is de zin uit de opdracht van de kapitein: pennen in binnennaven bij dunne wanden zitten in Click Cuts sinds 1.1.21 (`producten/blender-splitser/e2e/toetsen_naven.py`, "Thin walls get pins in inner bosses (1.1.20)"); de itch-pagina van Click Cuts noemt "Version 1.1.21" (GEZIEN curl 9 dec), dus de functie zit in de versie die daar te koop is (GOK dat de zip daar 1.1.21 is; keurder even nakijken).

**Genre:** leeg laten (No genre), net als BedSplit Lite, BedSplit en Click Cuts (GEZIEN).

**Tags** (10, het maximum)
```
3d-printing, blender, blender-addon, stl, split, tool, free, cosplay, miniatures, props
```
Vergelijking (GEZIEN curl 9 dec, tabel "Tags" op de pagina):
| Pagina | Tags |
|---|---|
| BedSplit Lite | 3d-printing, Blender, blender-addon, cosplay, free, miniatures, Props, stl, tool (9) |
| BedSplit | 3d-printing, Blender, blender-addon, cosplay, miniatures, Props, stl, tool (8) |
| Click Cuts | 3d-printing, Blender, blender-addon, cosplay, mesh, miniatures, Props, split, stl, tool (10) |
| PrintForge Split & Pin | geen tags zichtbaar |
| **Pin Cut** | alle 9 van BedSplit Lite plus `split` (die BedSplit Lite mist en in de zoekterm staat); `mesh` van Click Cuts valt af voor `free` |

**AI disclosure** (vraagt itch bij nieuwe projecten): eerlijk invullen. Beelden zijn renders en echte schermafbeeldingen, geen AI-beelden. Code en tekst zijn met hulp van AI (Claude) gemaakt: daar "yes" aanvinken als itch dat vraagt (CLAUDE.md regel 5).

**Cover image** (630x500): `ontwerp/cuts-lite-eerste/beelden/pincut-itch-cover-630x500.png` (nieuw, zie onder). Pas uploaden als de blinde test GESLAAGD is en Daan ja zegt.

**Screenshots** (in deze volgorde)
1. `ontwerp/cuts-lite-eerste/beelden/pincut-eerste-r1-1920x1080.jpg` (paard in twee delen met pennen, echt paneel 1.1.0)
2. `producten/blender-splitser/lite/winkel/lite-start.png`
3. `producten/blender-splitser/lite/winkel/lite-snede.png`
4. `producten/blender-splitser/lite/winkel/lite-na.png` (met Make fit test en Export STL files)

Alle vier 1920x1080 (GEZIEN), geen AI-beeld. Het paard is een render van Horse Statue 01 (Poly Haven, CC0), geen foto van een print.

**Community:** Comments aan (vragen en reacties zijn bewijs). **Visibility:** eerst Draft, kijken, dan Public.

## Na het plaatsen
- Regel in `commercie/geplaatst.md`.
- Op de pagina van Click Cuts (itch) onderaan één regel terug: "Want to try first? Pin Cut is free: https://thijs-dortus.itch.io/pin-cut" (kleine wijziging, hoofdchat beslist).
- Na 2 dagen: curl itch.io/search?q=split+model+for+3d+printing en plek van Pin Cut en Click Cuts noteren (GEZIEN).

## Omslag
Gemaakt met PIL uit `pincut-eerste-r1-1920x1080.jpg` (uitsnede van beide paarddelen en de uitvergroting van de pen, opnieuw gezet op 1260x1000 en verkleind naar 630x500). Titel "Pin Cut" in Poppins ExtraBold, regel "Split a model for 3D print, with pins" in Montserrat, geel label "FREE" met "Blender add-on". Geen AI, geen nieuwe render. Bekeken met de Read-tool op 630x500 en op 315x250: titel, FREE, paard met pen en het label "5 mm pin, half in its hole" leesbaar; de onderregel is op 315x250 klein maar leesbaar. Het label FREE mag op itch (op Extensions niet, daar staat het niet).

## Uitslag blinde test
Set: `organisatie/blindtest/sets/pin-cut-itch-cover.json` (ons = raw-url op main, HTTP 200 GEZIEN; concurrenten = og:image van BedSplit Lite, BedSplit, PrintForge Split & Pin, alle drie HTTP 200 GEZIEN).

Bestand: `organisatie/blindtest/uitslag/pin-cut-itch-cover-2026-12-09-0056.md`. Letterlijk:

> # Blinde test: Pin Cut op itch.io: omslag 630x500 (gratis Blender-add-on, split for 3D print)
>
> Rol voor de rechters: You use Blender and own a home 3D printer. Your models (statues, cosplay props, miniatures) are often too big for your print bed. You search itch.io for a free or cheap Blender add-on to split a model for 3D printing, and in the search results you only see the small cover image of each project. Based on this image alone, which one would you click first and most likely download?
>
> Concurrenten: [BedSplit Lite, Mendbox, gratis (name your own price), plek 1 op itch voor 'split model for 3d printing' (GEZIEN curl og:image 9 dec, HTTP 200)](https://img.itch.zone/aW1nLzMyODU5ODMzLmpwZw==/original/V0N%2FYM.jpg), [BedSplit, Mendbox, $22, plek 2 (GEZIEN curl og:image 9 dec, HTTP 200)](https://img.itch.zone/aW1nLzMyNzA1MzE2LmpwZw==/original/SsO5xz.jpg), [PrintForge Split & Pin, HAMON Works (GEZIEN curl og:image 9 dec, HTTP 200)](https://img.itch.zone/aW1nLzMyOTcyNTIzLnBuZw==/original/vSnYQB.png)
>
> Geslaagd = bij elke rechter die antwoordde gemiddeld plek 2 of beter (van 4), over 2 rondes met een andere volgorde.
>
> ## Pin Cut: titel, FREE Blender add-on, paard in twee delen met pen en uitvergroting: GESLAAGD
>
> Kandidaat: https://raw.githubusercontent.com/thijsduinhouwer2002-coder/dortus-hq/main/ontwerp/cuts-lite-eerste/beelden/pincut-itch-cover-630x500.png
>
> Gemiddelde plek: Gemini 1.5
>
> - Ronde 1, Gemini: wij plek 1, eerste keus Pin Cut: titel, FREE Blender add-on, paard in twee delen met pen en uitvergroting. Over ons: It explicitly targets organic statue models with clear alignment pins, clearly states 'Blender add-on', and features a prominent 'FREE' badge. Beter maken: Show the pieces arranged inside a transparent 3D printer build plate volume to reinforce bed-fitting.
> - Ronde 2, Gemini: wij plek 2, eerste keus BedSplit, Mendbox, $22, plek 2 (GEZIEN curl og:image 9 dec, HTTP 200). Over ons: The graphic clearly demonstrates pin alignment on a figurine and prominently displays that it is free. Beter maken: Mention additional features like mesh repair or file export options alongside the pin cutting callout.
>
> LET OP: Mistral deed niet mee: Mistral gaf geen bruikbaar antwoord: mistral-small-latest: HTTP 402: {"object":"error","message":"You need a subscription to access this API.","type":"billing_no_api_budget_configured","param":null,"code":"2314","raw_status_code":402} | ministral-14b-latest: HTTP 402: {"object":"error","message":"You need a subscription to access this API.","type" | pixtral-12b-latest: HTTP 402: {"object":"error","message":"You need a subscription to access this API.","type"
> Modellen: Gemini = gemini-3.5-flash
> Alles is GEZIEN: letterlijke antwoorden van de modellen, ingekort tot één zin per punt.

Kort: GESLAAGD bij Gemini (gemiddeld plek 1,5 van 4). Mistral deed niet mee (geen tegoed, HTTP 402). Daan keurt na (regel blinde test).

## Verslag
- Commit: `3b14b7d9dbb6997dde045ed128415ef22475fb3c` (omslag en set, staat op origin main, GEZIEN met git ls-remote).
- Wat ontbreekt: keuring van de tekst door Daan of Lotte (nieuw product in een winkel); ja van Daan op de omslag na de blinde test; plaatsen door de hoofdchat. De zin "thin-wall pins" over Click Cuts nog tegen de functies van Click Cuts houden. Dit bestand zelf is nog niet gecommit (opdracht: alleen omslag en set).
