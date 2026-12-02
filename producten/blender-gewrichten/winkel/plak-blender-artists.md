# Plakkaart Blender Artists: eigen draad voor gratis Click Joints 0.1.4 (Bram, 2 dec 2026, issue #774)

**Voor:** hoofdchat, op het Blender Artists-account van Thijs (bestaat al, `commercie/verspreiden/2026-11-28-plekken-afkijker.md` plek A). Geen nieuw account, geen geld.
**Status:** **klaar om te plaatsen** (2 dec 12:10). Daan akkoord ja, tekst 8, beeld 8, geen moet (#775). Zijn kan (de kop "Limits, so nobody is surprised:" was letterlijk die van Bed Fit Splitter) is verwerkt: nu "What it does not do (yet):". Plaatsen vanaf do 3 dec, ná de hulpreactie onder t/1656400 (zie Volgorde).

**Waarom (geld):** concurrent SlicerJoint Pro heeft hier twee draden (t/1649572, 323 weergaven; t/1651012, 252 weergaven; GEZIEN, curl 2 dec), wij nul. Bed Fit Splitter (t/1653313) laat zien wat werkt: eerlijk, "I am the developer", beperkingen vooraf, een vraag aan de lezers. De gratis versie heeft 554 downloads en 0 reviews op extensions.blender.org (GEZIEN, curl 2 dec). Een draad brengt printers naar de gratis add-on, en via dortus.com (proefstrip en Pro) naar Pro. Verwachting: 50 tot 300 weergaven, 0 tot 1 Pro-verkoop (GOK, op basis van de weergaven hierboven).

## Wat Blender Artists eist (gelezen met curl, 2 dec, GEZIEN)
- **Categorie:** Resources > Released Add-ons and Extensions (id 50, slug `released-scripts-and-themes`; de oude naam "Released Scripts and Themes"). Beschrijving: "Must be tagged free or commercial", minstens 1 tag verplicht (`/c/50/show.json`).
- **Zelfpromotie: hooguit één post per week, gemiddeld over 30 dagen.** Een topic in deze categorie over je eigen add-on telt, en **reacties in je eigen draad tellen ook** (ze duwen het topic omhoog). Teveel wordt verwijderd (DERDEN, https://blenderartists.org/t/1416473, bijgewerkt 29 jul 2026).
- **Commerciële posts: één per maand**, en je moet ook "give back" als gewone forumgebruiker. Release-updates en antwoorden op support mogen "as needed", maar geen dagelijkse truc (DERDEN, https://blenderartists.org/t/1131607, bijgewerkt 10 jan 2025).
- **Nieuw account (trust level 0):** Discourse geeft dan weinig links en beelden per bericht (GOK, standaard van Discourse; `site.json` toont de grenzen niet). Daarom: **1 beeld en 2 links**.

## Volgorde met de andere Blender Artists-teksten (belangrijk)
1. **Eerst** (vanaf do 3 dec): de hulpreactie zonder link onder t/1656400 (Afkijker, Daan ja in #749). Telt niet als zelfpromotie; is de "give back".
2. **Dan deze draad** (do 3 of vr 4 dec, na die hulpreactie). Dit is onze zelfpromotie van week 49. Tag `free`, dus geen commerciële post.
3. **Pro-draad** (`commercie/verspreiden/2026-11-26-blenderartists-pro.md`, Daan ja): de commerciële post van december, **niet vóór wo 9 dec** (één zelfpromotie per week). Haal er vóór plaatsen de zin met CYBER25 uit (de kaart zegt al hoe).
4. In deze draad zelf: alleen antwoorden op vragen van anderen (support mag). Geen eigen "bump" of update binnen een week.

## Velden
- **Titel:**
```
Click Joints (free): click where your figure should bend, get a printable ball joint and see how far it bends
```
- **Categorie:** Released Add-ons and Extensions
- **Tags:** `free`, `add-ons`, `3d-printing`, `modeling` (bestaan alle vier, GEZIEN in de topiclijst van categorie 50 en t/1651012)
- **Beeld (1):** `ontwerp/gratis-extensions/beelden/gratis-preview-2-bends-r2-1920x1080.jpg` ("See how far it bends", been op 20° met de gradenboog, label FREE). Blinde test GESLAAGD, gemiddelde plek 1,0 bij Gemini tegen Easy-Print, MoldForge en 3D Print Toolbox (`organisatie/blindtest/uitslag/click-joints-gratis-previews-2026-11-30-1904.md`, GEZIEN). Raw: https://raw.githubusercontent.com/thijsduinhouwer2002-coder/dortus-hq/main/ontwerp/gratis-extensions/beelden/gratis-preview-2-bends-r2-1920x1080.jpg
  Uploaden via de knop in de editor (slepen), waar `[BEELD]` staat. Lukt uploaden niet op trust level 0: zonder beeld plaatsen.

## Tekst (Engels, Markdown, letterlijk plakken)
```
Getting joints right for a 3D print is fiddly: a ball that is too big for the limb, or a knee that hits the shin long before it looks bent. So we made a free add-on that cuts the joint and tells you how far it bends before you print.

Put the 3D cursor in a knee, elbow or shoulder (Shift + right click) and click **Place joint**. You get a ball and socket (or a pin and hole) in two watertight parts, a fit ring on the cut, and the bend range in degrees. Drag the **Bend** slider to try it: past the limit the parts turn red and it shows how far you went.

[BEELD]

What it does:
- Ball and socket, or pin and hole, cut into two watertight parts
- Measured bend range of every ball joint, in degrees
- Fit ring on the cut: green good, yellow tight, red too thin
- Auto size: the largest ball with a good fit, or a clear message when none fits
- Clearance in mm (0.1 to 0.3 mm is typical), exploded view, Make watertight for messy meshes (on a copy)
- Export as STL or 3MF, one file per part, in millimetres

What it does not do (yet):
- One joint per click. It does not read a rig, and there are no hinges with end stops in the free version.
- Thin limbs: if the wall around the socket would be too thin, it says so instead of cutting. Works best on figures about 200 mm tall or more, with separate arms and legs.
- Every printer is different, so print a small test joint first. There is a free fit test strip (five joints, 0.10 to 0.30 mm) on the page below.
- Blender 4.2 LTS and newer. GPL-3.0-or-later.

Free on Blender Extensions (or search "Click Joints" under Get Extensions in Blender): https://extensions.blender.org/add-ons/click-joints/

Fit test strip, and a paid Pro version that does the whole figure from your rig: https://dortus.com/click-joints/?van=ba-free (Disclosure: we're Dortus and we make it.)

A question for those of you who print figures: where do your joints usually go wrong, the fit or how far they bend? And if it chokes on one of your models, post it here and we'll look at it.
```

## Feiten en bron (wat de tekst belooft, en waar het staat)
- Place joint, ball and socket of pin and hole, twee waterdichte delen, fit ring groen/geel/rood, Auto size, clearance 0.1 tot 0.3 mm, exploded view, Make watertight op een kopie, export STL of 3MF per deel in mm, rood voorbij de grens met hoeveel: de gekeurde Blendkit-tekst van gratis 0.1.4 (`winkel/plak-blendkit.md`, Daan ja 8, #765).
- "Too thin here" in plaats van snijden, "Works best ... about 200 mm tall or more, with separate arms and legs": zelfde bron.
- Geen rig, geen scharnier met eindstop in gratis: zelfde bron (blok 11, "Pro adds the rig button, hinges with end stops").
- Blender 4.2 LTS and newer, versie 0.1.4, 554 downloads: extensions.blender.org/add-ons/click-joints/ (GEZIEN, curl 2 dec).
- Proefstrip gratis te downloaden ("Download the fit test strip (STL, 3 MB)"), vijf joints 0.10 tot 0.30 mm, en de Pro-knop: dortus.com/click-joints/ (GEZIEN, curl 2 dec; `?van=ba-free` geeft 200).
- Stem: "we" (Dortus), zoals in het gekeurde Pro-draadje. Geen verzonnen ik-verhaal over zelf printen (regel 5). Nergens "printed", "print tested" of AI; wel eerlijk "Disclosure: we're Dortus and we make it", zoals Bed Fit Splitter "I am the developer" schrijft.
- Bewust weggelaten: de Gumroad-link en de prijs (de draad is `free`; Pro alleen als tweede stap via dortus.com, zodat het geen commerciële post wordt), "Make watertight takes the whole character" (staat in de CHANGELOG onder Next, nog niet uitgebracht).

## Na plaatsen (hoofdchat)
1. Regel in `commercie/geplaatst.md` met de link van de draad, en een reactie in #774.
2. Meten: weergaven en reacties via `curl -s https://blenderartists.org/t/<id>.json` (velden `views`, `posts_count`), bezoeken met `?van=ba-free` op dortus.com, downloads op Extensions.
3. Antwoorden op vragen in de draad mag (support); meld ze aan Bram via `berichten/bram.md`.

Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.
