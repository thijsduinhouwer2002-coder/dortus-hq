# Keuring demo-video Click Joints Pro, 14 dec 2026, aparte keurder
Wat ik keurde: map `commercie/plaatsrij/2026-12-14-demo-pro/` (demo-pro-16x9.mp4, demo-pro-16x9.mov, demo-pro-9x16.mp4, demo-pro-still.jpg, stap1-install.png, stap3-avatar.png, naast-sdh.jpg, contactblad-sdh-en-demo.jpg, contactblad-staand.jpg, README.md), naast `../2026-12-14-quick-start.md`, `dortus-site/click-joints/index.html` en `docs/index.html` (dortus-site commit 412a0f1) en de live pagina's met curl.
Hoe: contactbladen op 2 beelden per seconde (liggend) en 1 per seconde (staand), losse frames op ware grootte op 1; 2,6; 5,5; 9; 21; 24; 27; 33; 36,8 s, en een strook van de knop Exploded view per halve seconde (3 tot 16 s). Alles met Read bekeken. Geen Blender gestart, niets gebouwd.
Akkoord: ja (na nakeuring, zie onderaan; eerste keuring was nee)

Kort: eerlijk en echt, de knie en de STL-lijst zijn sterk. Twee punten zijn op te lossen in de montage, zonder nieuwe opname (Moet 1 en 2); die blokkeren het plaatsen van de film. De Quick Start-beelden stap 1 en stap 3 en de still mogen nu al geplaatst worden.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Vijf delen met titel, zoals de README zegt: VRoid avatar in (0 tot ±3,5 s), One click: Figure from rig (±3,5 tot 7 s), Exploded view (±7 tot 15,5 s), Knee stops at the hinge (±15,5 tot 26 s), Export STL, one file per part (±26 tot 37 s). 1920x1080, 30 fps, 37,03 s, H.264; staand 1080x1920, 37,03 s. De .mov is dezelfde H.264-stroom, 37,03 s. | feit (ffprobe, frames) | hoog | |
| A2 | "processing time cut" staat onder "One click: Figure from rig" van ±3,5 tot ±6 s, leesbaar op 1080p en in de staande versie (frame 4,5 s). Het operatorpaneel "Figure from rig" linksonder bewijst dat de knop echt draaide. | feit | hoog | |
| A3 | De klik op Figure from rig zelf is niet te zien: op 2,6 tot 3,0 s staat de muis op de rok, op 3,5 s is de figuur al gesneden. De titel "One click" is waar (operatorpaneel), maar de kijker ziet de klik niet. | feit | hoog | nieuwe opname met de muis op de knop vlak voor de knip |
| A4 | **Exploded view loopt achterstevoren.** Na Figure from rig staat Exploded view al aan (blauw van 3,5 tot 7,0 s, de figuur staat al uit elkaar). Onder de titel "Exploded view" klikt de muis hem eerst UIT (7,5 s, figuur gaat dicht), dan aan (10,0 s), dan weer uit (13,0 s), en blijft het tot ±15,5 s stil. De kijker ziet bij de titel "Exploded view" de delen juist samenkomen, en 8 seconden bijna niets gebeuren. | feit (knopstrook per 0,5 s) | hoog | knipwerk: alleen 9,0 tot 11,5 s houden (dicht, klik, open) |
| A5 | Knie: "Left knee 0–135°" met de groene boog, Bend gesleept van ±75 naar 134,67, de schenkel draait mee en stopt bij 135. "Stops" is te zien als het einde van de schuif en de boog; rood voorbij de stop wordt niet getoond (niet beloofd in de film). | feit | hoog | |
| A6 | Export: bestandsvenster met 10 STL's (head, torso, 2x upper arm, forearm, thigh, shin), "Today 10:45", in `/home/maker/Documents/VRoid/click_joints/`. Klopt met "one file per part" en met 9 van 9 gewrichten. Het venster is een **Import STL**-venster (knop rechtsonder "Import STL", bestandsnaam avatar.blend): de opname gebruikt het importvenster als bestandsbrowser. Een oplettende kijker ziet "Import" onder een titel "Export". | feit | hoog | nieuwe opname met de map in een ander venster, of de knop wegsnijden |
| A7 | De rok is de echte rok van het model: op 2,6 s staat "Thin clothing (skirt, cape): Add thickness" in het paneel, en na het snijden heeft de grijze figuur dezelfde plooirok. Geen nep-rok. | feit | hoog | |
| A8 | Staand: de schermopname is een band van ±1080x1080 in het midden, bovenin de titel, onderin ±170 px leeg. Het laatste ±0,7 s toont een **leeg 3D-venster met de figuur afgesneden aan de rechterrand** (frame 36,8 s); in de liggende versie staat daar de hele figuur. Op TikTok loopt de clip rond, dus dit lege beeld komt elke keer terug. | feit | hoog | knipwerk: staand eindigen op de STL-lijst of op de figuur |
| A9 | Quick Start-beelden: `stap1-install.png` toont het menu Extension Settings met "Install from Disk...", past bij stap 1. `stap3-avatar.png` toont de avatar na import met "Rig found: Armature" en de knop Figure from rig, past bij stap 3 ("Open"). Stap 2 heeft eerlijk geen beeld. | feit | hoog | |
| A10 | HTML-plekken bestaan: `index.html` regel 268 `<section class="band" id="pro">`, de alinea "Pick your rigged figure..." regel 279, `</div>` regel 281, "Featured in Digital Production" regel 282. De Quick Start staat nog niet live (`curl -s https://dortus.com/click-joints/` geeft 0 keer `quick-start`), dus de tweede plek uit de README geldt. Docs: `<h2 id="figure"` regel 475 en de gidsregel regel 476, precies zoals de README zegt; live ook aanwezig. `media/quickstart/` bestaat nog niet (de kopieerstap maakt hem). | feit | hoog | |
| A11 | utm_source per plek klopt en is uniek: `yt-demo-pro` (YouTube lang), `shorts-demo-pro` (Shorts, via `dortus.com/yt/`, die laadt `utm-door.js` dat utm_source doorgeeft aan Gumroad), `tiktok-demo-pro` (alleen voor bio of vastgepinde reactie; het bijschrift heeft de kale `dortus.com/tt`, die zelf `utm_source=tiktok` zet, en de README zegt dat eerlijk). | feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen bewering over printen of klikken in film of teksten: geen "snap", "click together", "print tested", geen foto die een print lijkt. | feit | hoog | 5 |
| B2 | Niets uit v1.3 genoemd. In beeld staan alleen knoppen van 1.2.25 (Ball, Pin, 90/115/135°, More bones (ankles too), Make figurine, Load sample character, STL/3MF); geen elastiekkanalen, geen dubbele knie, geen voorbeeld van de snede, geen wisselgezichten, geen vrije gradeninvoer. Er wordt niets geclaimd over die knoppen. | feit | hoog | 5, masterplan |
| B3 | Geen AI-beeld, -stem of -muziek. De muis in de film is de echte muis uit de opname (README); in `stap1-install.png` is de muispijl getekend, wat de README eerlijk zegt. Dat beeld heeft geen onderschrift "screen recording", dus geen probleem. | feit | hoog | 5 |
| B4 | AI-vraag op YouTube en TikTok: "Nee". YouTube vraagt naar "altered or synthetic content that seems realistic"; een echte schermopname is dat niet, dus Nee is daar het eerlijke antwoord. Vraagt een platform letterlijk "is AI gebruikt bij het maken", dan geldt regel 5 (eerlijk ja: de opname en montage zijn door een agent gescript). | vermoeden over de exacte vraag per platform | midden | 5 |
| B5 | Docs-onderschrift "on a full figure Figure from rig takes a few minutes": steunt op één meting (201 s lokaal). Niet onwaar, wel een GOK voor andere pc's. | feit | midden | 5 (beloof niet meer dan getest) |
| B6 | TikTok "ready to print as a posable figure" en YouTube "to a printable figure": belofte dat de STL printbaar is. De STL's zijn echt en op maat; dat het poseerbaar print is niet getest. Zelfde lijn als de gekeurde Quick Start ("Print and pose"), dus binnen wat eerder akkoord was, maar het randje. | feit | midden | 5 |
| B7 | Geen persoonsgegevens: pad `/home/maker/...` is de CI-machine; winkellinks zijn openbare winkels. AvatarSample_D is CC0 en de bron staat in de YouTube-beschrijving. | feit | hoog | 2 |
| B8 | Alle cijfers in de README hebben een bron (GEZIEN met ffmpeg/Read, DERDEN met link voor Gumroad-coverformaten). | feit | hoog | 5 |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | De middenmoot is saai: van ±7 tot ±15,5 s staat dezelfde T-pose stil en gaat alleen een knop aan en uit, eerst de verkeerde kant op (A4). Hier haakt een kijker af. | Exploded view inkorten tot 9,0 tot 11,5 s (dicht, klik, open). Film wordt ±31 s, strakker. | klein (montage) |
| C2 | Na het snijden is de figuur grijs met groen, terwijl SDH zijn gekleurde personage de hele film houdt. De droom (jouw avatar) verdwijnt na 3,5 s. | Nieuwe opname met materiaal op de delen, of de gekleurde render `vroid-front.jpg` kort ernaast. | groot (opname) |
| C3 | De figuur is klein: ze vult ±1/3 van de hoogte en staat rechts naast een groot leeg vlak; op een telefoon (staand) wordt dat nog kleiner. | Inzoomen in de opname, of in de montage de figuur dichter bijsnijden in de delen Figure from rig en Exploded view. | midden |
| C4 | Het einde heeft geen afsluiter: geen naam, prijs of adres. SDH heeft er ook geen, maar die staat al op zijn eigen winkelpagina; onze staande versie gaat naar TikTok, waar niemand weet waar het te koop is. | Laatste 1,5 s een kaart "Click Joints Pro, dortus.com" (staand vooral). | klein (montage) |
| C5 | De knieboog met graden is het sterkste moment, en duurt lang genoeg om te lezen. Goed. | | |
| C6 | Geen geluid. Op de site (muted loop) prima; op YouTube lang voelt 37 s stilte kaal. | Rustig nummer uit de YouTube-bibliotheek bij upload. | klein |

## Deel C: is het goed genoeg?
Naast SDH gelegd (`naast-sdh.jpg`, `contactblad-sdh-en-demo.jpg`, en de frames hierboven). Lat: de hoofdvideo van Simple Deform Helper V2, https://extensions.blender.org/add-ons/simple-deform-helper/ (20 s, schermopname met grote titel per deel).
Blinde test: niet van toepassing op de film zelf; `demo-pro-still.jpg` wordt ook YouTube-thumbnail en BOOTH-galerijbeeld, niet het hoofdbeeld, dus geen blinde test vereist.

| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 7 | Zelfde vorm als SDH (schone Blender-opname, grote witte titel met klein kopje, rustig tempo), en onze titels zijn zelfs beter leesbaar. Maar SDH laat elke seconde beweging zien op een gekleurd personage dat het beeld vult; wij hebben 8 s stilstand die verkeerd om begint (A4), een grijze kleine figuur (C2, C3) en een leeg eindbeeld staand (A8). |
| Zou ik het zelf kopen of bekijken op basis van dit? | 7 | De knie met "Left knee 0–135°" en de lijst van 10 STL's overtuigen: dit doet echt iets. Na het inkorten van Exploded view wordt dit een 8. |
| Zou Thijs er trots op zijn? | 7 | Echt, eerlijk en zonder trucs; maar de middenmoot en het staande einde zien er onaf uit naast SDH. |

Elk cijfer onder 8, dus **Akkoord: nee**. Met Moet 1 en 2 verwerkt verwacht ik 8/8/8 (nakeuring alleen op die twee punten).

## Moet (blokkeert akkoord)
1. **Exploded view inkorten en de goede kant op (montage, geen nieuwe opname).** Alleen 9,0 tot 11,5 s van de opname houden: dicht, klik, de delen gaan uit elkaar. 7,0 tot 9,0 s en 11,5 tot ±15,5 s eruit. Blokkeert plaatsen van beide films.
2. **Staand einde (montage).** De laatste ±0,7 s van `demo-pro-9x16.mp4` toont een leeg 3D-venster met de figuur afgesneden; eindigen op de STL-lijst of op de hele figuur. Blokkeert plaatsen van de staande film (TikTok, Shorts), niet de liggende.
3. **Genoteerd, alleen met nieuwe opname, blokkeert plaatsen niet:** (a) de klik op Figure from rig is niet te zien (A3); (b) het STL-venster is een Import STL-venster onder de titel Export (A6); (c) de figuur is grijs en klein na het snijden (C2, C3). Voor de volgende opname.

Mag nu al geplaatst worden: `stap1-install.png` en `stap3-avatar.png` in de Quick Start, en `demo-pro-still.jpg` in de BOOTH-galerij en itch-screenshots.

## Kan (mag later)
1. Eindkaart van 1,5 s "Click Joints Pro, dortus.com", vooral in de staande versie (C4).
2. Docs-onderschrift: "took about 3 minutes on our test PC" in plaats van "takes a few minutes" (B5).
3. TikTok-bijschrift: "export your VRoid avatar as a posable figure for your printer" is iets veiliger dan "ready to print" (B6).
4. Rustig nummer uit de YouTube-bibliotheek bij de lange upload (C6).
5. Bij de volgende opname: Bend één keer kort voorbij de stop slepen zodat het rood te zien is; dat maakt "stops" zichtbaar in plaats van alleen het einde van de schuif.

## Nakeuring
Wat ik keurde: nieuwe `demo-pro-16x9.mp4` (30,23 s), `demo-pro-16x9.mov` (30,23 s, zelfde film, 1,9 MB), `demo-pro-9x16.mp4` (29,50 s), en README.md. Alleen Moet 1 en 2, één keer. Frames bekeken met ffmpeg en Read: contactblad 2,5 tot 14,5 s per kwart seconde, de knop Exploded view per kwart seconde van 6 tot 10,5 s, elk frame rond de tweede knip (9,2 tot 9,8 s), en de laatste 2 tot 2,5 s van beide films.
Akkoord: ja

| Punt | Uitslag | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| Moet 1, Exploded view | Opgelost. Het deel duurt nu ±2,7 s (±6,8 tot ±9,5 s). Bij de titelwissel staat de figuur dicht (knop grijs, muis er al op), op ±7,75 s klikt de muis en gaan de delen uit elkaar, blauw tot de knip. Na de knip (9,4 s) meteen de knie, zonder dat de kijker de figuur weer dicht ziet gaan. Kleine sprong bij de eerste knip (van uit elkaar onder "One click" naar dicht onder "Exploded view"), valt samen met de titelwissel en leest als "dit is hem dicht, klik, open". Geen stilstand meer. | feit | hoog |
| Moet 2, staand einde | Opgelost. De laatste 2,5 s van `demo-pro-9x16.mp4` tonen de lijst met STL's onder de titel; geen leeg 3D-venster meer. Liggend eindigt op de hele figuur met het paneel, ook goed. | feit | hoog |
| "processing time cut" | Staat er nog, liggend en staand, onder "One click: Figure from rig" (±3,4 tot ±6,5 s). | feit | hoog |
| README | TikTok-bijschrift "cut into parts with joints for a posable figure" en docs-onderschrift "took about 3 minutes on our test PC" verwerkt; YouTube-titel zegt nu "(30 s demo)", tabel noemt 30,2 s en 29,5 s, en de knip staat eerlijk beschreven. Kan-punten 2 en 3 dus ook weg. | feit | hoog |

| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Nu net zo strak als de Simple Deform Helper-video: elke titel heeft een zichtbare handeling, geen dode seconden. Blijft onder SDH op kleur en grootte van de figuur (opnamepunt, genoteerd). |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | In 30 s: avatar in, snijden, uit elkaar, knie tot 135°, 10 STL's. Precies wat een koper wil zien. |
| Zou Thijs er trots op zijn? | 8 | Echt, eerlijk en nu zonder onaf moment. |

Resterende moet-punten: geen die plaatsen blokkeren. Genoteerd voor de volgende opname (blokkeert niet): klik op Figure from rig niet zichtbaar, Import STL-venster onder titel Export, figuur grijs en klein. Kan 1 (eindkaart), 4 (muziek bij YouTube lang) en 5 (rood voorbij de stop) staan nog open.
