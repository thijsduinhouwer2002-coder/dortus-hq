# Gratis testblok Click Cuts op Printables, Thingiverse en Cults3D (Productbouwer, za 28 nov 2026, issue #395)

**Status (30 nov, #607):** links hieronder hebben nu `option=` voor Standard; de hoofdchat vervangt ze in de twee live modellen. **Eerder:** GEPLAATST zo 29 nov ±10:40 tot 11:05 door de hoofdchat: Printables https://www.printables.com/model/1934261 en Thingiverse https://www.thingiverse.com/thing:7442497. Was: Daan ja (#436). Zo 29 nov ±02:40 (#449, kopersreis Iris #442): naam heeft nu "Tolerance" zoals alle pen-tests op Printables, en de link zegt "(paid add-on)". Nakeuring van die twee regels bij Daan. Niets geplaatst.

**Waarom:** de gratis teststrip van Click Joints is onze meest gelinkte plek naar Pro. Click Cuts heeft zoiets nog niet. Een pen-testblok is een eigen soort op Printables met grote aantallen (Clearance Tolerance Test 7.250 likes, FDM Tolerance Test 5 mm Pin; DERDEN, api.printables.com, set van de Beeldmaker in `ontwerp/cuts-testblok/LEESMIJ.md`). Wie split-prints met pennen maakt, zoekt precies dit, en dat is de koper van Click Cuts. Effect op verkoop: GOK. Drie nieuwe plekken voor het dagquotum.

**Plaatsen doet de hoofdchat** met de accounts van Dortus (Printables bestaat sinds 25 nov, Thingiverse sinds 28 nov). **Cults3D:** Thijs noemt het als een van zijn plekken (besluiten 27 nov 22:11), maar in `commercie/geplaatst.md` en `organisatie/toegang.md` staat geen account (grep, GEZIEN). Is er geen: een account aanmaken en hun voorwaarden accepteren is aan Thijs; tot dan alleen Printables en Thingiverse.

## Bestanden (alle vier uploaden, STL en 3MF)
| Bestand | Wat | Maat |
|---|---|---|
| `producten/blender-splitser/testblok/fit_test_block.stl` en `.3mf` | het blok met vier gaten en de gegraveerde speling ervoor | 68 x 17,1 x 8,3 mm |
| `producten/blender-splitser/testblok/fit_test_pins.stl` en `.3mf` | vier pennen, 5 mm, 12 mm lang, rechtop | 14 x 14 x 12 mm |

Gemaakt met de knop **Make fit test** en **Export fit test** van Click Cuts 1.1.1 (zip van e2e 46181120454, sha256 b7caaad0...), Blender 5.3.0, standaardinstelling PLA, pen 5 mm, speling 0,20 mm (GEZIEN, log: "Fit test made: 5 mm pin, clearances 0.15, 0.20, 0.25, 0.30 mm"). Gaten zijn de pen plus de speling aan elke kant: diameter 5,30 / 5,40 / 5,50 / 5,60 mm, 6,3 mm diep (`passing.py` maten: halve pen plus 0,3 mm).

**Controle** (`python3 producten/blender-splitser/testblok/controleer_testblok.py`, trimesh, GEZIEN 28 nov): alle vier bestanden waterdicht, blok 1 deel, pennen 4 delen, laagste punt z = 0, plat contact 1.163 mm² (blok) en 55 mm² (pennen), 0 mm² overhang boven 45 graden, STL en 3MF even groot. Geen supports nodig.

## Beelden (in deze volgorde)
1. **Hoofdbeeld:** `ontwerp/cuts-testblok/beelden/testblok-cover-r1-1600x1200.jpg` (Beeldmaker, #423). Blinde test GESLAAGD, Gemini 2,0 (`organisatie/blindtest/uitslag/click-cuts-testblok-cover-2026-11-28-1855.md`), Daan ja 8 (#430) voor precies dit model: 4 spelingen 0.15 tot 0.30, pen 5 mm. Dat klopt met de bestanden hierboven.
2. `producten/blender-splitser/testblok/beelden/testblok-schuin-1600x1200.jpg`: render van deze bestanden, één pen half in het gat van 0.20, drie ernaast.
3. `producten/blender-splitser/testblok/beelden/testblok-boven-1600x1200.jpg`: recht van boven, de vier spelingen leesbaar, een pen onder elk gat.

Beide renders: Cycles in Blender 5.3.0 uit precies deze STL's, zonder bewerking achteraf (`render_testblok.py`). Geen foto van een print, geen AI-beeld. Printables-regel: "Preview images must accurately depict what users will download and print" (DERDEN, https://help.prusa3d.com/article/printables-ai-tag-rules-guidelines_1306155).

## Categorie, tags, licentie
- **Printables:** categorie Test Models (daar staan de pen-tolerantietests). Tags: tolerance, tolerancetest, clearance, calibration, pin, dowel, fit test, split, blender, addon. Licentie Creative Commons Attribution (zoals de strip). AI-vraag: dezelfde keuze als bij de strip en de gratis Click Joints (hoofdchat, `commercie/geplaatst.md`); in de tekst staat niets over AI.
- **Thingiverse:** categorie 3D Printing > 3D Printer Accessories (Thingiverse heeft geen aparte testcategorie; GOK, kijk wat de strip thing:7441890 kreeg en kies hetzelfde). Zelfde tags en licentie.
- **Cults3D (na een account):** categorie Tools, prijs gratis, zelfde tags en licentie.

## Tekst (Engels, plakken)

**Name:**
```
Pin Tolerance Test Block, 5 mm Pin, 0.15 to 0.30 mm Clearance
```

**Summary (onder 120 tekens, Printables):**
```
Four holes for a 5 mm pin, 0.15 to 0.30 mm clearance per side, engraved. Find the fit before you print a split model.
```

**Description:**
```
A small block with four holes for a 5 mm pin, each with its clearance engraved in front of it: 0.15, 0.20, 0.25 and 0.30 mm. Plus four pins. Print it before you print a big model that is split into parts with pins, and you know which clearance your printer needs.

How to use
- Print the block and the pins with the material and settings you plan to use for the big print. Print them as they are in the file: the block lies flat, the pins stand up. No supports.
- Push a pin into each hole. Use the tightest hole where the pin goes in by hand and does not wobble.

Files
- fit_test_block.stl / .3mf: the block, 68 x 17.1 x 8.3 mm. The clearance is per side, so the holes are 5.30, 5.40, 5.50 and 5.60 mm across and 6.3 mm deep.
- fit_test_pins.stl / .3mf: four pins, 5 mm across and 12 mm long, standing up.

Every printer is different. If you print it, please post a make with your printer, material and the clearance that fit.

How it was made
This block comes from the Make fit test button of Click Cuts, a Blender add-on that cuts a model into parts that fit your printer bed, with pins and holes at the clearance you pick here. Made in Blender 5.3 with the default setting for PLA. The images are renders of these exact files in Blender.

Using a different material? Click Cuts starts at a clearance per material (resin 0.10 mm, PETG 0.25 mm, TPU 0.30 mm) and makes the block around it.

Click Cuts for Blender (paid add-on): LINK
```

Waar LINK staat, per site (met `option=` voor Standard, #607: de knop zegt meteen "I want this!" en één tik geeft de kassa met Standard US$19, in plaats van eerst "Choose an option" en kiezen):
| Site | LINK |
|---|---|
| Printables | `https://duinhouwer8.gumroad.com/l/click-cuts?option=9PE0po3PU8LOic8gCAvr7w%3D%3D&utm_source=printables&utm_medium=testblok` |
| Thingiverse | `https://duinhouwer8.gumroad.com/l/click-cuts?option=9PE0po3PU8LOic8gCAvr7w%3D%3D&utm_source=thingiverse&utm_medium=testblok` |
| Cults3D | `https://duinhouwer8.gumroad.com/l/click-cuts?option=9PE0po3PU8LOic8gCAvr7w%3D%3D&utm_source=cults3d&utm_medium=testblok` |
| Thangs | `https://duinhouwer8.gumroad.com/l/click-cuts?option=9PE0po3PU8LOic8gCAvr7w%3D%3D&utm_source=thangs&utm_medium=testblok` |

Alle vier: curl 200 (GEZIEN ma 30 nov ±14:27 NL). Het id `9PE0po3PU8LOic8gCAvr7w==` is de versie "Standard" in de pagina zelf (GEZIEN, curl). In Chromium op 390 px zegt de knop met deze link "I want this!", zonder "Choose an option" (GEZIEN, Playwright). Verandert het id ooit (versie opnieuw aangemaakt op Gumroad): de link werkt dan nog, alleen weer met "Choose an option". Superhive staat nog in de keuring. Geen prijs en geen korting in de tekst, zodat hij na 14 dec nog klopt.

## Bewust zo
- **Vier spelingen, niet zes:** het blok is precies wat de knop maakt, zodat het hoofdbeeld (GESLAAGD, Daan "het getal 4 holes moet kloppen met de STL") en de tekst kloppen, en zodat wie later Click Cuts koopt hetzelfde blok terugziet. Gemini vroeg twee keer om meer stappen; dat is een vraag voor de add-on (eigen issue als het blok in Click Cuts breder moet), niet voor dit model.
- **Geen zin over printen door ons:** geen "we printed", geen "not print tested" (CLAUDE.md regel 5). Wel om een make vragen, zonder beloning (Printables verbiedt kunstmatig opdrijven, `commercie/verspreiden/2026-11-23-printables.md`).
- **Geen dubbele upload:** op elke site één keer. De Click Joints-strip is een ander model (kogelgewrichten), dus geen dubbel.
- **"How it was made"** noemt de software, zoals Printables aanraadt.

## Meten
Printables-API: `print(id: <id>){ downloadCount likesCount makesCount }` (zie `2026-11-23-printables.md`); Gumroad-verwijzers met `utm_medium=testblok` per `utm_source`. Stopregel (GOK): na 14 dagen onder 30 downloads op Printables en 0 verwijzingen: niets meer aan doen.

Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.
