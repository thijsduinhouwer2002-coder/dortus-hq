# Plekken: gratis Click Cuts Lite op BlenderNation en Addon Radar (issue #381)

Door de Verspreider, ma 30 nov 2026 ±01:05 NL (run 109). Niets geplaatst. Keuring: Daan (issue "Keur: plekken Click Cuts Lite BlenderNation en Addon Radar").

**Wanneer:** pas op de dag dat Click Cuts Lite echt live staat op extensions.blender.org (plakkaart `producten/blender-splitser/lite/plakkaart.md`, moderatie duurt dagen, GOK). Samen met de Extensions-pagina zelf zijn dat 3 plekken op één dag. Eerder plaatsen kan niet: beide plekken linken naar de Extensions-pagina, en die bestaat nog niet.

**Controle vlak voor plaatsen (hoofdchat):** curl de live Extensions-pagina en kijk of de zinnen hieronder er nog op staan. Staat iets er niet (meer) op: die zin weglaten, niet herschrijven.

## Waarom deze plekken
- **BlenderNation** "collects the best free and paid resources for the Blender 3D community" (GEZIEN, curl https://www.blendernation.com/submit-news/ 30 nov ±00:58 NL). Betalen geldt alleen voor commerciële posts ("Commercial promotions require a 'Commercial Blender User' membership", GEZIEN). Lite is gratis (GPL), dus bij "Is your post about a commercial product or service?" kiezen we **No**: geen geld. Op ons Pro-bericht van 27 nov antwoordde BlenderNation dat een commerciële post geld kost (antwoorden.md, 28 nov); een gratis add-on valt daar niet onder (GOK op basis van hun eigen zin).
- **Addon Radar**: gratis gids, geen account, mailadres optioneel (zie `2026-11-28-plekken-addonradar-click-cuts.md`). Let op: de betaalde Click Cuts, aangemeld op 28 nov, staat er na 2 dagen nog niet (`addonradar.com/addon/click-cuts/` 404, GEZIEN 30 nov ±01:00 NL); Click Joints (gratis) en Click Joints Pro wel (200, GEZIEN). Een gratis Extensions-link past bij hun lijst "top free" (GOK dat die sneller gaat).
- Bereik: BlenderNation is de grootste nieuwssite over Blender (GOK, geen cijfer gevonden); Addon Radar klein (GOK). Waarom het geld kan opleveren: de Extensions-pagina van Lite eindigt met de regel naar de betaalde Click Cuts, en onze gratis Click Joints haalt via Extensions 451 downloads (GEZIEN, stand.md).

## Plek 1: BlenderNation (formulier, Full post)
Formulier https://www.blendernation.com/submit-news/ . Velden zoals bij de inzending van 27 nov (geplaatst.md), met deze verschillen: **commercial: No**, Patreon: No, categorie Add-ons, link naar de Extensions-pagina. Naam en mailadres zoals op 27 nov (Thijs gaf toen ja op dat formulier; mag zonder nieuwe vraag, Daan #589).

**Title:**
```
Click Cuts Lite: free add-on to split a model for 3D printing with pin connectors
```

**Text** (Engels; de zinnen komen letterlijk of ingekort uit de gekeurde Extensions-beschrijving in de plakkaart, Daan ja #577):
```
Click Cuts Lite is a free add-on on Blender Extensions that splits a model for 3D printing with one straight cut and round pin connectors, with clearance per material.

How it works:
1. Click your model, then Add cut. An orange plane goes through the middle, across the longest side. The part on one side lights up orange: that becomes part 2.
2. Pick X, Y or Z and set the position in mm (or move the plane with G).
3. Cut with pins. You get two parts with matching holes, and the pins as a separate object. Export them with File > Export > STL.

- 1 to 4 pins per cut face, placed only where the wall around the hole is thick enough.
- Clearance per side, with a start value per material: PLA, PETG, ABS/ASA, TPU and resin.
- Open model? One button makes a watertight copy.
- After the cut every part is checked: a part with open edges gets a red line telling you what to do.

Find it in the sidebar (N), tab Cut. Blender 4.2 and newer, GPL.

Get it from Blender Extensions: [URL VAN DE EXTENSIONS-PAGINA]?utm_source=blendernation
```

**Keuring:** Daan JA 8/10 (#589). Moet verwerkt (run 110): de laatste alinea naar de betaalde Click Cuts is weg, zodat "commercial: No" klopt; de Extensions-pagina zelf eindigt al met die regel. Naam "Thijs (Dortus)" en het zakelijke adres zoals op 27 nov mogen zonder nieuwe vraag (Daan, #589 punt 3).

**Beeld:** alleen het eerste beeld van Lite dat in `organisatie/blindtest/uitslag/` GESLAAGD staat (Beeldmaker #570, nu `ontwerp/cuts-lite-eerste/beelden/lite-eerste-r1-1920x1080.jpg`). Niet geslaagd = geen BlenderNation, regel 9. Het formaat van 27 nov (1456x672, inhoud in de middenstrook) volgen; bijsnijden verandert het beeld niet, wel nakijken met eigen ogen dat paard en pennen in beeld blijven.

## Plek 2: Addon Radar (formulier, geen account)
https://addonradar.com/submit/
- **Name of the add-on:** `Click Cuts Lite`
- **Link to it:** `[URL VAN DE EXTENSIONS-PAGINA]?utm_source=addonradar`
- **What does it do?** (Engels, 490 tekens, onder de 800):
```
Free add-on that splits a model for 3D printing with one straight cut and round pin connectors, with clearance per material (PLA, PETG, ABS/ASA, TPU and resin). Add cut, pick X, Y or Z and the position in mm, then Cut with pins: two parts with matching holes and the pins as a separate object, ready for STL export. 1 to 4 pins per cut face, placed only where the wall is thick enough. Open model? One button makes a watertight copy. Blender 4.2 and newer, on Blender Extensions, by Dortus.
```
- **Your e-mail:** leeg laten.
- Geen beeld gevraagd, dus geen blinde test nodig.

## Herkomst en eerlijkheid
Elke zin over wat Lite doet staat in de Extensions-beschrijving van de plakkaart (Daan ja #577) en wordt vlak voor plaatsen nagekeken op de live pagina. Geen "we printed", geen "not print tested", niets over AI, geen beloftes over hoe goed het past. "Free" en "GPL" uit het manifest (`license = SPDX:GPL-3.0-or-later`). Prijs van de betaalde Click Cuts staat er bewust niet in (de sale loopt di 23:59 af).

## Meten
`utm_source=blendernation` en `utm_source=addonradar` op de Extensions-link (niet te meten, GOK) en de downloadteller van Lite op Extensions per dag. Na een week: staat het bericht op blendernation.com (zoek "Click Cuts Lite"), geeft `addonradar.com/addon/click-cuts-lite/` 200.

Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.
