# Papercraft Pro (gratis Blender-add-on: model uitvouwen tot een print- en snijklaar bouwplaat)

Afkijker, di 1 dec 2026 ±04:40 NL, issue #20. Waarom deze: Papercraft Pro kwam 16 dagen na Click Joints op Extensions, doet hetzelfde soort werk als Click Cuts (een model in stukken die je print en in elkaar zet) en heeft al ruim vier keer zoveel downloads en 3 reviews. Code gelezen uit de zip van Extensions (versie 0.18.0, alleen gelezen, niets uitgevoerd). De repo op GitHub kon ik niet openen (buiten de toegang van deze taak).

## Feiten (curl, GEZIEN 1 dec ±04:30 NL)
- https://extensions.blender.org/add-ons/papercraft-pro/ : versie 0.18.0, gepubliceerd 24 okt 2026, **2.112 downloads, 3 reviews (gemiddeld 5,0)**, 116 KB, Blender 4.2 en nieuwer, tags Import-Export en Mesh. Licentie **GPL-3.0-or-later** (`blender_manifest.toml`). Maker: Kim Lang (Liatach). Gratis, met een Ko-fi-link op de pagina.
- Zustertool Pop-Up Pro (zelfde maker, pop-up-kaarten): 441 downloads sinds 1 nov, 1 review (GEZIEN).
- Ter vergelijking, zelfde moment: **Click Joints 512 downloads, 0 reviews**, gepubliceerd 8 nov (GEZIEN).
- Per dag (gerekend): Papercraft Pro ±55, Click Joints ±22.

## Wat ze slim doen (bestand en regels)
1. **Het product maakt zijn eigen reclamefilmpje.** Het paneel Fold Animation heeft een knop Build Fold Rig en daarna Keyframe Fold Animation: de platte bouwplaat vouwt zich op en schuift op het model (`ops.py` r. 184 tot 211: standaard 72 beelden vouwen en 48 beelden in elkaar schuiven; `build.py` r. 710 tot 720 zet twee schuiven "fold" en "assemble" op keyframes). Met "One at a Time" vouwt het stuk voor stuk, van de punten naar het midden (`props.py` r. 299).
2. **Licht en camera met één knop.** Set Up Scene zet licht, schaduwen van een zon, vouwlijnen, een camera op het model en een "render look" (Clean, Showcase, Dawn, Studio, Your Own; `scene_setup.py` r. 39 tot 50 en r. 385). Frame Camera richt de camera op het model, de rig of alles (r. 487 tot 505). Knoppen staan in het paneel (`ui.py` r. 357 tot 363). Wie de add-on gebruikt, heeft dus in een paar klikken een net filmpje van zijn eigen bouwplaat.
3. **De reviews gaan over precies dat filmpje.** "Automatic papercraft assembly animations! ARE YOU KIDDIN ME!!!! EPIC!!!!!" (James-Fritzler, v0.12.1) en "It is a beautiful job ... Pop-up pro too" (FabioMaximo, v0.18.0), GEZIEN op de pagina.
4. **Tot aan de machine.** Export schrijft per pagina een SVG met alleen snijlijnen, alleen rillijnen of beide, met uitleg voor een Cricut: zet gestippelde vouwen uit, rillijnen op Score (`core/svg.py` r. 2, paginatekst). Het werk stopt niet in Blender maar bij het apparaat van de koper.
5. **Wijs een snee aan op twee plekken tegelijk.** Wie met de muis over een rand gaat, ziet hem oplichten op het model én op de bouwplaat; klikken knipt of plakt (`editor.py` modal r. 546, paginatekst "Edit Cuts, Pepakura style").
6. **Antwoorden op elke review, ook op een klacht.** Op de klacht van fjunk ("confusing"; het gemiddelde blijft 5,0, dus de sterren waren hoog, GOK per review) antwoordt de maker binnen een week met uitleg en de knop die het oplost; op de lof verwijst hij naar de zustertool (GEZIEN). Andere add-ons van hem staan bovenaan de pagina ("Sister addon Pop-Up Pro is live").

## Wat gebruikers zeggen
- Lof: het filmpje dat zichzelf vouwt (zie punt 3).
- Klacht (fjunk, v0.16.0): bij een L-vorm van 4 kubussen legde de automatische snede de naden anders dan hij verwachtte; "Instead it was confusing." De maker wees op Edit Cuts. Les voor ons: de eerste automatische uitkomst moet kloppen met wat de gebruiker verwacht, anders schrijft hij dat in een review.

## Wat dit betekent voor ons (het gat)
**Click Cuts heeft een uit-elkaar-weergave, maar die beweegt niet: er is geen filmpje van stukken die in elkaar schuiven.**
- `producten/blender-splitser/split_joints/uit_elkaar.py` r. 10 tot 25: één vinkje zet elk stuk 25 procent van zijn afstand tot het midden naar buiten (delta_location), aan of uit; geen keyframes, geen camera, geen licht (GEZIEN in de code; vinkje in `paneel.py` r. 181).
- Click Joints heeft ook geen bewegend filmpje van het buigen (geen keyframes in `click_joints/`, GEZIEN met grep).
- Thijs 30 nov 22:41: "Shorts met een sterke hook zijn regel 1, 2 en 3", en downloads gaan samen met YouTube-weergaven (bord, Meter). Een knop die elk stuk vanuit uit-elkaar in elkaar laat schuiven, met camera en licht, geeft ons in een minuut nieuw materiaal voor Shorts, en geeft elke koper een filmpje dat hij wil delen (dat is wat Papercraft Pro zijn reviews oplevert). De mechaniek is klein: de delta_location van uit_elkaar.py op keyframes zetten (bijvoorbeeld 0,6 naar 0 in 48 beelden, stuk voor stuk na elkaar), plus een camera die alles in beeld heeft.
- **Overnemen:** punt 1 en 2 (Assemble clip met camera en licht in één knop). **Later:** punt 6 (op elke review antwoorden zodra er reviews zijn; nu 0). **Niet nodig:** Cricut-export (wij printen in 3D).

Gezet als issue #722 bij de Productbouwer.
