# Plakkaart Click Cuts: de laatste meter (issue #300)

Productbouwer, vr 27 nov 2026 ±20:35 NL. **Eén kaart voor alles wat nog geplakt moet worden voor Click Cuts**, op volgorde van geld. Plakken doet de hoofdchat (Chrome van Thijs, inloggen alleen Thijs). Na elk deel één controle met curl: `bash producten/blender-splitser/winkel/controle-laatste-meter.sh <deel>` moet eindigen op `ALLES GOED`. Geeft hij FOUT: dat blok opnieuw plakken en opnieuw draaien. Stopt bij de eerste fout.

Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

**Gekeurd:** Daan ja (8), #310, 27 nov ±22:05: deel 1 mag za 28 nov. K1 (regel New in 1.1.0 onder de kop Draw cut, tak 541ccc1) en K2 (1c: "press Draw cut") verwerkt 27 nov ±22:40.

## Wat al staat (niet opnieuw doen)
| Wat | Stand |
|---|---|
| Click Cuts 1.0.0 op Gumroad, $19 en Supporter $29 | live sinds 27 nov ±15:00 (GEZIEN, `commercie/geplaatst.md`) |
| Gumroad Click Cuts linkt naar de gids dortus.com/click-cuts (kruisverwijzing B1) | geplakt 27 nov ±20:15; curl ziet de link (GEZIEN, 27 nov ±20:25) |
| Upsells Pro naar Click Cuts en Click Cuts naar Pro (#295 deel 1) | live sinds 27 nov ±17:00 (GEZIEN, `commercie/geplaatst.md`) |
| Superhive Click Cuts 1.0.0 | ingediend 27 nov ±15:10, Pending, keuring 3 tot 5 dagen (DERDEN, #188) |

## Wat eruit is (dubbel)
**#295 deel 2 (Verspreider, regel onderaan de Content-tab van Pro en gratis) vervalt.** Kruisverwijzing B2 en B3 zetten dezelfde boodschap in de beschrijving, die ook bezoekers zien die nog niet kochten, en de zinnen "Splitting makes it fit on the bed. Click Joints Pro makes it move." staan al op de Click Cuts-pagina (Daan ja #289). Wel overgenomen uit deel 2: de utm in de link, zodat we zien welke pagina de koper bracht.

---

## Deel 1. Za 28 nov: Click Cuts 1.1.0 op Gumroad (het meeste geld)

**Waarom eerst:** 1.0.0 staat live zonder Draw cut, terwijl alle vier de rechters in de blinde test vroegen om zelf te kiezen waar het snijdt (`organisatie/lat/click-cuts.md` gat 3). De FAQ op Gumroad zegt nu "Partly"; na deel 1 "Yes", met het beeld erbij dat plek 1 haalde. Effect op verkoop: GOK. Kost niets, niet onder de naam van Thijs, geen promotie (besluit 27 nov 16:06 gaat over promoten, niet over het product zelf).

**Superhive niet nu:** daar ligt 1.0.0 in de keuring en kan niets veranderen (hoofdchat 27 nov 15:15, DERDEN artikel 195). Superhive krijgt 1.1.0 in deel 3, na goedkeuring.

### 1a. De zip
| | |
|---|---|
| Bestand | `click_cuts-1.1.0.zip` |
| Waar | **Vastgezet tot ma 28 dec** (za 28 nov ±02:30, Productbouwer): artefact `click-cuts-zip-1.1.0` uit uitgave-run **46093220919** (van e2e 46056960861 op main, commit a3d23511), ingelogd te downloaden via https://github.com/thijsduinhouwer2002-coder/dortus-hq/actions/runs/46093220919 . Zelfde zip als de kandidaat: sha256 hieronder, 72.966 bytes (GEZIEN, zelf gedownload). Geen haast meer voor ma 30 nov; dezelfde zip dient ook voor Superhive (deel 3). De oude kandidaat in e2e-run 46056960861 verloopt ma 30 nov 20:31 NL en is niet meer nodig. |
| Groen in | Blender 4.2.23 en 5.3.0 (beide e2e-jobs `success`, GEZIEN via de API 27 nov ±20:36 NL) |
| sha256 | `bd591759e8c9aae943fad45ed871d8c8126447906b3c04955497e3b0640d3e7a` (GEZIEN: zelf gedownload en nagerekend, gelijk aan `SHA256SUMS.txt` in het artefact) |
| Nagekeken | 72.966 bytes, 26 bestanden; `blender_manifest.toml`: `version = "1.1.0"`, `name = "Click Cuts"`; `lijn.py` (Draw cut) en `hulp.py` (?-knop) zitten erin (GEZIEN) |

Niet uitpakken, niet hernoemen. Na het downloaden: `sha256sum click_cuts-1.1.0.zip` moet de waarde hierboven geven.

### 1b. Gumroad, product Click Cuts, tab Content
https://duinhouwer8.gumroad.com/l/click-cuts (Edit product, Content)
1. Bestand `click_cuts-1.0.0.zip` verwijderen, `click_cuts-1.1.0.zip` uploaden. Geldt voor Standard en Supporter (zelfde Content). Wie al kocht, downloadt de nieuwe zip van dezelfde pagina.
2. Bovenaan de tekst, boven "Getting started", dit blok als kopje met opsomming (de releasenote, gelijk aan `CHANGELOG.md` 1.1.0):
```
What's new in 1.1.0
- New: Draw cut. After Split to fit, click a part, press Draw cut and drag a line where you want it cut, for example under the chin or at the shoulder.
- New: before you cut, the part that comes off lights up white with an arrow that says "comes off". Wrong part? Press Flip side.
- New: the clearance starts at a value for your material until you save a fit test: Resin 0.10, PLA 0.20, PETG and ABS / ASA 0.25, TPU 0.30 mm. The fit test block covers that value.
- Better: after Split to fit, the result box names the clearance the parts were cut with, and tells you to split again when you change it.
- New: a ? in the panel header opens the guide on dortus.com/click-cuts/. Right click any Click Cuts button and choose Online Manual to jump to its part of the guide.
```
3. De rest van de tekst vervangen door het blok "Tekst voor de tab" uit `producten/blender-splitser/winkel/docs.md` (nu de 1.1-versie op main), met dezelfde aanpassing als op 27 nov: de zin "Got a folder instead of a zip? See the FAQ." wordt het antwoord uit de FAQ, want Gumroad heeft geen FAQ-tab. Wat er inhoudelijk verandert: zipnaam 1.1.0, fit test met startspeling per materiaal, en het stuk "Choose where it cuts: Draw cut" in plaats van "Free cut".

### 1c. Gumroad, product Click Cuts, beschrijving (Product, Description)
Drie plekken. De rest blijft woord voor woord.

Regel die begint met **Free cut:** wordt (met "Draw cut:" vet, zoals de andere regels):
```
- **Draw cut:** after Split to fit, click a part, press Draw cut and drag a line where you want it cut, for example under the chin or at the shoulder. The part that comes off lights up white before you cut. Or add a free cut and set it with G, R and S.
```
Regel die begint met **Fit test:** wordt:
```
- **Fit test:** print one small block with your own pin at four clearances, pick the one that fits, and Click Cuts keeps it for that printer and material. Until then it starts at a clearance that suits your material, from 0.10 mm for resin to 0.30 mm for TPU.
```
Onder "Questions", bij de vraag "Can I choose where it cuts, so it does not go through a character's face?": het antwoord dat begint met "Partly." wordt:
```
Yes. Split to fit cuts along the X, Y and Z axes. After splitting, click a part, click Draw cut and drag a line where you want it cut, for example an arm at the shoulder or under the chin. The part that comes off lights up white before you cut, and it gets pins and numbers like the other cuts. Click Cuts does not find those places by itself.
```
Titel, haak, prijs, tags en de regel naar de gids blijven gelijk (titel en haak GESLAAGD; een nieuwe titel vraagt een nieuwe test).

### 1d. Gumroad, product Click Cuts, beelden (Cover)
Beeld toevoegen en naar **plek 2** slepen, direct na het hoofdbeeld (het beantwoordt de grootste twijfel van de koper):
- `ontwerp/cuts-galerij/beelden/tekenen-1920x1080.jpg` (16:9, zoals de vijf covers die er staan, alle 1920 x 1080, GEZIEN met curl 27 nov ±20:30).
- Blinde test GESLAAGD, Gemini 1,0 (`organisatie/blindtest/uitslag/click-cuts-galerij-tekenen-2026-11-27-1355.md`), Daan ja 8 (#278): "mag live, maar alleen samen met de 1.1-update". Daarom pas in dit deel.

Opslaan. Gumroad vraagt kopers te mailen over de wijziging: **niet doen** (gaat onder de naam van Thijs, en hij gaf geen ja op een tekst).

### 1e. dortus.com/click-cuts/ naar 1.1.0 (repo dortus)
Tak `claude/click-cuts-hulp-1.1` (541ccc1, met Daans K1) samenvoegen in main, op hetzelfde moment als 1c. Wat er verandert: zipnaam 1.1.0, startspeling per materiaal bij de fit test, het stuk "Choose where it cuts: Draw cut" met het GESLAAGDE beeld `draw-cut.jpg` (1600 x 900, uit `tekenen-1920x1080.jpg`), FAQ "Yes", en direct onder de kop Draw cut één regel "New in 1.1.0. Bought 1.0.0? Download the new zip from the page where you bought it and install it the same way." Alle zinnen gelijk aan de gekeurde `docs.md` en `faq.md` (`python3 producten/blender-splitser/winkel/controleer_hulppagina.py <index.html van de tak>`: OK, GEZIEN). Bekeken op 390 en 1366 px, geen zijwaartse scroll (`keuring/beelden/2026-11-27-hulppagina-1.1-drawcut-*.jpg`, GEZIEN). Waarom nu: de ?-knop en Online Manual in 1.1 openen deze pagina; Draw cut springt naar `#free-cut`, en daar staat nu nog alleen Free cut.

### Controle deel 1
`bash producten/blender-splitser/winkel/controle-laatste-meter.sh 1`
Kijkt: Gumroad heeft "Draw cut", "Yes. Split to fit cuts", "from 0.10 mm for resin", 6 covers en geen "Partly." meer; dortus.com/click-cuts/ heeft "Choose where it cuts: Draw cut", "click_cuts-1.1.0.zip" en draw-cut.jpg geeft 200. Content (de zip en de Docs-tekst) ziet curl niet: kijk dat met eigen ogen in de bon van een testaankoop of via View content.

Na ALLES GOED: regel in `commercie/geplaatst.md` met het runnummer en de sha256, en een regel onderaan `berichten/productbouwer.md`.

---

## Deel 6. Click Cuts 1.1.15 op Gumroad en dortus.com (doe dit in plaats van deel 4 en 5)
Productbouwer, zo 29 nov 2026 ±08:30 NL, naar 1.1.6 gezet ±11:30 NL, naar 1.1.7 gezet ±12:45 NL, naar 1.1.8 gezet ±16:45 NL, naar 1.1.10 gezet ma 30 nov ±06:00 NL, naar 1.1.11 gezet ma 30 nov ±12:50 NL, naar 1.1.12 gezet ma 30 nov ±23:45 NL, naar 1.1.13 gezet di 1 dec ±05:00 NL, naar 1.1.14 gezet di 1 dec ±10:35 NL, naar 1.1.15 gezet di 1 dec ±14:45 NL. **Staan deel 4 of 5 nog open: sla ze over en doe alleen dit deel.** Was deel 6 al met 1.1.5, 1.1.6 of 1.1.7 geplakt: alleen de zip, het blok "What's new" en 6c opnieuw, met 1.1.15. Was deel 6 al met 1.1.11, 1.1.12, 1.1.13 of 1.1.14 geplakt: ook alleen de zip, het blok "What's new" en 6c. 1.1.15 bevat 1.1.1 tot en met 1.1.14, dus kopers krijgen alles in één keer en Gumroad wordt maar één keer aangeraakt. Staat 1.1.1 of 1.1.2 al live, dan werkt dit deel net zo.

Gekeurd: Daan ja op #400, #409, #421 (1.1.1), #448 (1.1.2), #465 (1.1.3), #473 en nakeuring #485 (1.1.4, #422) en #487 (1.1.5, #456), #507 ja 8 met M1 letterlijk verwerkt (1.1.6, #496: Split to fit in het rechtsklikmenu), #521 ja 8 (1.1.7, #511: nummers als bouwvolgorde, ook de hulppagina-tak `-1.1.7`). Deel 6 met 1.1.5: Daan ja 8 #495; met 1.1.6: Daan ja 8 #520 (K2 verwerkt). Naar 1.1.7: alleen versie, zip en het gekeurde changelogblok 1.1.7. Naar 1.1.8: Daan ja 8 #541 (code en changelogregel, #529: geschaald of gespiegeld model zonder Apply); alleen versie, zip en het changelogblok 1.1.8. Naar 1.1.10: Daan ja #561 (1.1.9, #529 deel 3: tekst of curve aangeklikt zegt het en geeft Convert to mesh), ja 8 #583 (1.1.10, #569: open model eerst gaten vullen, houdt zijn detail) en nakeuring ja 8 #605 (1.1.10, #582: filmknop naar onze Short na Draw cut en Cut piece, changelogregel); alleen versie, zip en de gekeurde changelogblokken 1.1.10 en 1.1.9. Naar 1.1.11: Daan ja 8 #637 (#598: na de 3e export zonder rood stuk vraagt een klein venster om een review op Gumroad; Rate, Later, Don't ask again); alleen versie, zip en het changelogblok 1.1.11. Naar 1.1.12: Daan ja 8 #693 (#692: veld Print size (mm) onder het model, changelogregel; kan-punten K1 en K2 verwerkt, e2e 46516830091 en 46517914268 groen); alleen versie, zip en het changelogblok 1.1.12. Naar 1.1.13: Daan ja 8 #715 (#695: een vlak met ruimte voor 1 pen krijgt een D-pen, D-gat in beide stukken, proefblok met D-pennen; kan-punten 1 tot 3 verwerkt: "spin" in plaats van "turn", FAQ-zin, lengte bij D-pennen in het paneel); alleen versie, zip, het changelogblok 1.1.13 en de FAQ-zin "Which connectors?" op dortus.com. Naar 1.1.14: Daan ja 8 #731 en nakeuring ja 8 #735 (#722: knop Assemble clip, stukken vliegen op hun plek, camera en licht, 9:16, 6 tot 10 s; changelogzin van Daan letterlijk); alleen versie, zip en het changelogblok 1.1.14. Naar 1.1.15: Daan ja 8 #750 (#729: met 3MF één bestand met alle stukken en pennenplaten op de bedden van de printer; moet 1, de zin over de slicer, letterlijk in de changelog; kan 1 "all on one bed" verwerkt); alleen versie, zip, het changelogblok 1.1.15 en de 3MF-zinnen in docs en FAQ (nakeuring #756).

**Waarom nu:** vanaf ma 30 nov 00:00 gaan de outreach-mails met een gratis code voor Click Cuts eruit (`berichten/hoofdchat.md`). Wie die code gebruikt, krijgt nu nog 1.1.0, met onder meer "No pieces came out" bij modellen met ogen in een hoofd in Blender 4.2 (#424, GEZIEN), een Draw cut die ook het been erachter doorsnijdt (#422) en een 6 die ondersteboven een 9 is (#456); wie N niet kent, vindt het paneel nu via rechtsklik (#496), de nummers zijn een bouwvolgorde in plaats van een plek in het rooster (#511), een model dat met S 0.5 geschaald is zonder Apply geeft geen twee lege stukken zonder pennen meer (#529, GEZIEN), een aangeklikte tekst of curve zegt wat er mis is (#529 deel 3), Suzanne blijft scherp in plaats van een voxelkopie (#569) en naast Draw cut staat een filmknop naar onze Short (#582, elke klik is ook een weergave op ons kanaal). Nieuw in 1.1.11: na de 3e goede export vraagt Click Cuts één keer om een review op Gumroad (#598): we hebben 0 ratings (GEZIEN), 3MF Import/Export ging met dezelfde vraag van 7 naar 91 reviews (DERDEN, lat). Kost niets, niet onder de naam van Thijs, geen promotie. Effect op reviews en verkoop: GOK. Nieuw in 1.1.12: wie een model van Printables haalt, typt de maat waarop hij wil printen (bijvoorbeeld 300 mm) in plaats van schaal en eenheid uit te rekenen (#692, BedSplit stap 2 in de lat, DERDEN). Nieuw in 1.1.14: één klik na een split en de stukken vliegen op hun plek, klaar om als Short te renderen (#722, les Papercraft Pro: twee van hun drie reviews gaan over zo'n filmpje, DERDEN). Effect op verkoop: GOK. Nieuw in 1.1.15: met 3MF één bestand met alle stukken op de bedden, in één keer in de slicer (#729, gat uit de lat: Print Prep Smart Pack en 3MF Import/Export zetten alles in één 3MF, GEZIEN). Effect op verkoop: GOK.

### 6a. De zip
| | |
|---|---|
| Bestand | `click_cuts-1.1.15.zip` (de Gumroad-zip; de vraag om een review linkt naar Gumroad) |
| Waar | **Vast zonder deadline sinds vr 4 dec ±06:20 NL (Bram, #827): zelf bouwen.** In een kloon van dortus-hq: `bash producten/blender-splitser/winkel/cuts-zip-vast.sh bouw 9b94fbc0e307a070e6e1467a7cbea32e492c2384 gumroad click_cuts-1.1.15.zip 5eafa35ad0943343e9f84d602b86b18f8362d8cf62c61e9ca94b218ed85ce985` (voor deel 3: `superhive click_cuts_superhive-1.1.15.zip 86a1aa8eabcd2e0a2c4bf4ac6f66720b9b6313a8776c415274f1b48889b45c6d`). Laatste regel moet `GELIJK aan de geteste zip` zijn: zelfde inhoud als de kandidaat hieronder (GEZIEN: kandidaat gedownload en beide opnieuw gebouwd, inhoud-hash gelijk). De sha256 van een nieuwe bouw verschilt door tijdstempels, de inhoud niet; de sha256-regel hieronder geldt alleen voor de kandidaat. Oud: **Nog niet vastgezet** (di 1 dec ±15:05 NL, Productbouwer: het pushen van de tag werd ook in deze run geweigerd, HTTP 403). Kandidaat: artefact `click-cuts-kandidaat` in e2e-run **46657621228** op main (commit 9b94fbc), verloopt vr 4 dec ±14:37 NL. **Hoofdchat: zet hem vast** met tag `click-cuts-uitgave-46657621228` (of de uitgave-workflow met run_id 46657621228); daarna ingelogd te downloaden via https://github.com/thijsduinhouwer2002-coder/dortus-hq/actions . In hetzelfde artefact zit ook `click_cuts_superhive-1.1.15.zip` voor deel 3. De kandidaat van 1.1.14 (46616579460) hoeft dan niet meer vast; tot dat vastzetten blijft de vastgezette 1.1.13 (uitgave-run 46569405701) een goede terugval. |
| Groen in | Blender 4.2.23 en 5.3.0 (e2e 46657621228 op main, commit 9b94fbc, `success`, GEZIEN) |
| sha256 | `2d34794c36f06dff6602541353da2612ef132d5bec66589315e804b900c36f44` (GEZIEN: zelf gedownload uit de kandidaat, gelijk aan `SHA256SUMS.txt`) |
| Nagekeken | 98.067 bytes, 32 bestanden (nieuw: `bedden.py`), geen `winkel.txt`; `blender_manifest.toml`: `version = "1.1.15"`, `name = "Click Cuts"` (GEZIEN) |

Niet uitpakken, niet hernoemen. Na het downloaden: `sha256sum click_cuts-1.1.15.zip` moet de waarde hierboven geven. **Niet voor Superhive:** daar hoort `click_cuts_superhive-1.1.15.zip` uit hetzelfde artefact (deel 3, Daan #637: een Superhive-koper kan op Gumroad niet beoordelen).

### 6b. Gumroad, product Click Cuts, tab Content
https://duinhouwer8.gumroad.com/l/click-cuts (Edit product, Content)
1. Het oude bestand (`click_cuts-1.1.0.zip`, `-1.1.1`, `-1.1.2`, `-1.1.5`, `-1.1.6`, `-1.1.7`, `-1.1.8`, `-1.1.10`, `-1.1.11`, `-1.1.12`, `-1.1.13` of `-1.1.14`) verwijderen, `click_cuts-1.1.15.zip` uploaden (Standard en Supporter, zelfde Content).
2. Het blok "What's new" bovenaan (1.1.0, 1.1.1, 1.1.2, 1.1.5, 1.1.6, 1.1.7, 1.1.8, 1.1.10, 1.1.11, 1.1.12, 1.1.13 of 1.1.14) vervangen door (gelijk aan `CHANGELOG.md` 1.1.15 tot en met 1.1.1; `controleer_update.py` kijkt dat na):
```
What's new in 1.1.15
- New: with 3MF chosen, Export now writes one file with every part and pin plate laid out on the bed of your printer, a few millimeters apart and turned where that saves room. When they do not all fit, a next bed starts beside the first. In your slicer, the parts of the next beds lie beside the first plate: move them to a plate of their own. One file to drag into your slicer instead of one per part. The message after Export says how many beds you need, like "8 parts and 2 pin plates on 2 beds". A part that fits no empty bed is never left out: the message names it and it gets a bed of its own. Want one file per part, as before? Switch off One file, laid out on beds under More settings.

What's new in 1.1.14
- New: an Assemble clip button under Check and export. One click after a split and every part flies in to its place, one after the other in glue order, while a camera with a light moves in on the finished model. The scene is set to 9:16 (1080 x 1920) at 24 fps, 6 to 10 seconds depending on the number of parts: press Space to watch it, Ctrl+F12 to render the video for a Short or a Reel. Your export always uses the real position of the parts, on any frame. Switch Exploded view on and off to take the motion away again; the camera, the light and the 9:16 setting stay, Ctrl+Z right after the click undoes everything.

What's new in 1.1.13
- Better: where a cut face only has room for one pin, like an arm, a neck or a leg, that pin is now a D-pin: round with one flat side, in a hole of the same shape on both parts. It lines up one way only, so the part cannot spin around the pin while the glue sets. Faces with two or more pins keep round pins. The fit test block now has D-holes and D-pins too, so the clearance you pick there is the one your parts get.

What's new in 1.1.12
- New: a Print size (mm) field right under your model shows its longest side in millimeters. Type the size you want to print, like 300, and the model scales evenly to it. No unit settings or scale maths, also for a model that came in 1,000 times too big. If you change the size after a split, the panel says: press Split to fit again.

What's new in 1.1.11
- New: after your third export without a red part, a small window asks if you would like to rate Click Cuts. Rate opens the page in your browser, Later asks again after three more exports, and Don't ask again means it never comes back, also in other files. It never shows up in the middle of your work.

What's new in 1.1.10
- New: a small film button after Draw cut and Cut piece opens a short video that shows how to draw your own cut. It only opens your browser when you click it.
- Better: an open model (like Suzanne with her open eyes) is now closed by filling only its holes, so it keeps all its detail: sharp edges, letters and fingers stay as they were. Only when that is not enough (a broken mesh) does Click Cuts make a voxel copy, as before. The panel says which way it went, like "4 holes closed, the model keeps its detail".

What's new in 1.1.9
- Better: if you click a text, curve or other object that is not a mesh (like a name sign or a logo), the panel now says so, like "This is text, not a mesh", and gives a Convert to mesh button. Before, Split to fit stayed grey and the panel said "Click your model in the viewport" while you had just clicked it.

What's new in 1.1.8
- Fixed: a model you scaled or mirrored in Object Mode (like S 0.5 or S X -1) without applying the scale now splits the same as any other model. Before, an open model scaled this way came out as two almost empty parts without pins, and a mirrored model lost its pins.

What's new in 1.1.7
- Better: the part numbers are now a build order. Glue the parts in number order: each next part fits onto one you already have. Before, a hanging part like an arm or a hook could get a low number while it only touched a part with a higher one.

What's new in 1.1.6
- New: click your model, right-click it and choose Split to fit (Click Cuts), or find it at the bottom of the Object menu. It cuts the same parts as the button in the panel and opens the Click Cuts tab in the sidebar, so you no longer need to know about N. With nothing selected the line is grey and says what to do.

What's new in 1.1.5
- Fixed: a printed piece has no top, and in the engraved numbers a 6 upside down looks like a 9. A number that reads as another one upside down now gets a dot after it, like "6-8.", so you never put piece 6 against piece 9.

What's new in 1.1.4
- Fixed: Draw cut only cuts what your line is on. Draw a line across the front leg of a figure and the leg behind it, in the same piece, is no longer cut too. The lit part shows exactly what comes off, and Flip side measures the other part again.

What's new in 1.1.3
- Better: if a part is still red when you export (too big, not watertight, or too little wall at a hole), the export line now names the part and the reason, like "Piece 3 needs attention: too big. Fix it or print at your own risk". Every file is still written.

What's new in 1.1.2
- Fixed: in Blender 4.2 to 4.4, a closed model with parts that pass through each other (like eyes in a head, common in downloaded models) gave "No pieces came out". Split to fit now splits a watertight copy by itself and says so. If even that gives nothing, the panel says what to do instead of "0 pieces, all fit".

What's new in 1.1.1
- Better: when a model is far too big for your bed (like the 2 m default cube), Split to fit now says how big it is, about how many times your bed, and what to do: scale it down (S) or pick a bigger printer. Before, it only said "No plan".
- Better: a model in the wrong unit (a mm model in a meter scene) now shows its size in plain numbers, like "398,500 mm (about 400 m)", says it looks 1,000 times too big and names the button: Convert to mm. Before, it showed "3.985e+05 mm".
- Better: if your .blend is not saved yet, the panel says so right under Export parts, because the files then go to a temporary folder. The quick start now saves before step 4.

New in 1.1.0: Draw cut. After Split to fit, click a part, press Draw cut and drag a line where you want it cut.
```
3. In de rest van de tekst dezelfde drie stukken als in 4b punt 3 uit `winkel/docs.md` (op main), met zipnaam `click_cuts-1.1.15.zip` in de installzin, de zin bij Open the panel: "Or click your model, then right-click it and choose Split to fit (Click Cuts): it splits and opens the tab for you." en in stap 4 "Glue the parts in number order: each next part fits onto one you already have." Was deel 4, 5 of 6 al gedaan, dan alleen de zipnaam en de zinnen die er nog niet staan (nieuw in 1.1.15: de 3MF-zin in stap 4 van More settings).

Beschrijving, titel, prijs en beelden blijven gelijk. Gumroad vraagt kopers te mailen: **niet doen** (naam van Thijs, geen ja op een tekst).

### 6c. dortus.com/click-cuts/ naar 1.1.15 (repo dortus)
Tak `claude/click-cuts-hulp-1.1.15` (4ec6155, bovenop `claude/click-cuts-hulp-1.1.14`) samenvoegen in main, op hetzelfde moment als 6b. Dat is de tak 1.1.14 hieronder plus zipnaam `click_cuts-1.1.15.zip`, `softwareVersion` 1.1.15 en de 3MF-zinnen uit docs en FAQ (nakeuring #756); verder niets. Tak `-1.1.14` is dan niet meer nodig. Daarvoor: Tak `claude/click-cuts-hulp-1.1.14` (a844132, bovenop dortus main van di 1 dec ±10:40 (deae1d1), waar 1.1.13 al in zit; 0 achter op main) samenvoegen in main, op hetzelfde moment als 6b. Dat is alleen zipnaam `click_cuts-1.1.14.zip` en `softwareVersion` 1.1.14; verder niets (`controleer_hulppagina.py` op de tak: OK, GEZIEN di 1 dec ±10:40). Daarvoor: Tak `claude/click-cuts-hulp-1.1.13` (b847133, bovenop `claude/click-cuts-hulp-1.1.12` en dortus main van di 1 dec ±04:45, 0 achter op main) samenvoegen in main, op hetzelfde moment als 6b. Dat is de tak 1.1.12 hieronder plus zipnaam `click_cuts-1.1.13.zip`, `softwareVersion` 1.1.13 en de FAQ-zin bij "Which connectors?" met de D-pen (Daan #715 kan 2); verder niets (`controleer_hulppagina.py` op de tak: OK, GEZIEN di 1 dec ±04:45). Takken `-1.1.12` en `-zoek` zijn dan niet meer nodig. Die tak 1.1.12 was: Tak `claude/click-cuts-hulp-1.1.12` (b761365, bovenop `claude/click-cuts-hulp-zoek` (d7f3afe, de zoekwoorden van #647, Daan ja #669) en dortus main van 30 nov ±23:40, 0 achter op main) samenvoegen in main, op hetzelfde moment als 6b. Dat is de zoek-tak plus zipnaam `click_cuts-1.1.12.zip` en `softwareVersion` 1.1.12; verder niets (`controleer_hulppagina.py` op de tak: OK, GEZIEN 30 nov ±23:40). De takken `-zoek` en `-1.1.11` zijn dan niet meer nodig. De zoek-tak lag op `claude/click-cuts-hulp-1.1.11` (14465bc, bovenop dortus main van 30 nov ±12:50 en `claude/click-cuts-hulp-1.1.10`, 0 achter op main) samenvoegen in main, op hetzelfde moment als 6b. Dat is `-1.1.10` plus zipnaam `click_cuts-1.1.11.zip` en `softwareVersion` 1.1.11; verder niets (`controleer_hulppagina.py` op de tak: OK, GEZIEN 30 nov ±12:55). Tak `-1.1.10` is dan niet meer nodig. Die tak was `-1.1.8` plus zipnaam `click_cuts-1.1.10.zip` en `softwareVersion` 1.1.10; verder niets (`controleer_hulppagina.py` op de tak: OK, GEZIEN 30 nov ±06:00). Tak `-1.1.8` is dan niet meer nodig. Die tak was `-1.1.7` plus zipnaam `click_cuts-1.1.8.zip` en `softwareVersion` 1.1.8; verder niets (`controleer_hulppagina.py` op de tak: OK, GEZIEN 29 nov ±16:45). Tak `-1.1.7` is dan niet meer nodig. Die tak was `-1.1.6` plus zipnaam `click_cuts-1.1.7.zip`, `softwareVersion` 1.1.7 en de lijmzin in stap 4 en de FAQ (Daan #521 ja; `controleer_hulppagina.py` op de tak: OK, GEZIEN 29 nov ±12:40). Tak `-1.1.6` is dan niet meer nodig. Die tak was `-1.1.5` (hieronder) plus zipnaam `click_cuts-1.1.6.zip`, `softwareVersion` 1.1.6, de rechtsklikzin bij Open the panel en in de FAQ (Daan #507 M1), en bij Draw cut "Updating? Download the newest zip from the page where you bought it and install it the same way." (Daan #495 kan). `controleer_hulppagina.py` op de tak: OK (GEZIEN). Tak `-1.1.5` is dan niet meer nodig. Die tak was de tak van 1.1.2 (5e68a0f) plus zipnaam `click_cuts-1.1.5.zip`, `softwareVersion` 1.1.5, en (#488) de knop "Dortus on Superhive" weg onder Get Click Cuts, met de zin erboven "On Gumroad." in plaats van "On Gumroad and on Superhive.": die knop wees naar de makerspagina, waar Click Cuts nog niet staat (Pending), dus een koper die Superhive verkiest vond niets (kopersreis #478, GEZIEN). De takken `claude/click-cuts-hulp-1.1.1` en `-1.1.2` hoeven dan niet meer. `controleer_hulppagina.py` op de tak: OK (GEZIEN). Blok Get Click Cuts bekeken op 390 en 1366 px: één knop, geen zijwaartse scroll (GEZIEN, 29 nov ±08:45).

### Controle deel 6
`bash producten/blender-splitser/winkel/controle-laatste-meter.sh 6`
Kijkt: dortus.com/click-cuts/ heeft `click_cuts-1.1.15.zip`, softwareVersion 1.1.15, "laid out on the beds of your printer", "a D-pin with one flat side", "right-click it and choose Split to fit", "Glue the parts in number order", "Too big for your bed?" en "Save your .blend (Ctrl+S), then click Export parts" en geen oudere zipnaam en geen link naar de Superhive-makerspagina meer; Gumroad Click Cuts geeft nog 200 met Draw cut. De zip en de Content-tekst ziet curl niet: kijk die met eigen ogen via View content.

Na ALLES GOED: regel in `commercie/geplaatst.md` met het runnummer en de sha256, en een regel onderaan `berichten/productbouwer.md`.

---

## Deel 4. Click Cuts 1.1.1 op Gumroad en dortus.com (kleine update)
**Zo 29 nov: nog niet gedaan? Sla dit deel over en doe deel 6 (1.1.8, bevat 1.1.1).**
Productbouwer, za 28 nov 2026 ±21:00 NL. Gekeurd: Daan ja 8 op #400 (#385), #409 en nakeuring #421 (#386, #387): "1.1.1 mag met #385, #386, #387 als één update naar de hoofdchat".

**Waarom nu:** drie dingen die een nieuwe koper in de eerste minuut raken (kopersreis #383, GEZIEN): de standaardkubus gaf "No plan" zonder uitweg, een mm-model in een meterscene toonde "3.985e+05 mm", en wie niet opsloeg exporteerde zonder het te zien naar een tijdelijke map. Kost niets, niet onder de naam van Thijs, geen promotie. Effect op verkoop: GOK (minder kopers die na een minuut afhaken). Superhive niet nu: daar ligt 1.0.0 nog in de keuring; deel 3 krijgt meteen de 1.1.1-zip.

### 4a. De zip
| | |
|---|---|
| Bestand | `click_cuts-1.1.1.zip` |
| Waar | **Vastgezet tot ma 28 dec 2026** (zo 29 nov ±00:37 NL): artefact `click-cuts-zip-1.1.1` uit uitgave-run 46202417166 (van e2e-run **46181120454**, main, commit 9a70c082), ingelogd te downloaden via https://github.com/thijsduinhouwer2002-coder/dortus-hq/actions/runs/46202417166 . Niets meer vast te zetten. |
| Groen in | Blender 4.2.23 en 5.3.0 (e2e 46181120454 op main, commit 9a70c082, beide jobs `success`, GEZIEN) |
| sha256 | `b7caaad06b360f33a6647b77b5a95e3bafacfd0a56d3df1054d167a38ba60573` (GEZIEN: zelf gedownload en nagerekend, gelijk aan `SHA256SUMS.txt` in het artefact) |
| Nagekeken | 74.534 bytes, 26 bestanden; `blender_manifest.toml`: `version = "1.1.1"`, `name = "Click Cuts"`; de nieuwe meldingen "Too big", "times too big" en "Not saved: files go to temp" zitten erin (GEZIEN) |

Niet uitpakken, niet hernoemen. Na het downloaden: `sha256sum click_cuts-1.1.1.zip` moet de waarde hierboven geven.

### 4b. Gumroad, product Click Cuts, tab Content
https://duinhouwer8.gumroad.com/l/click-cuts (Edit product, Content)
1. Bestand `click_cuts-1.1.0.zip` verwijderen, `click_cuts-1.1.1.zip` uploaden (Standard en Supporter, zelfde Content).
2. Het blok "What's new in 1.1.0" bovenaan vervangen door (gelijk aan `CHANGELOG.md` 1.1.1, gekeurd in #409 en #400):
```
What's new in 1.1.1
- Better: when a model is far too big for your bed (like the 2 m default cube), Split to fit now says how big it is, about how many times your bed, and what to do: scale it down (S) or pick a bigger printer. Before, it only said "No plan".
- Better: a model in the wrong unit (a mm model in a meter scene) now shows its size in plain numbers, like "398,500 mm (about 400 m)", says it looks 1,000 times too big and names the button: Convert to mm. Before, it showed "3.985e+05 mm".
- Better: if your .blend is not saved yet, the panel says so right under Export parts, because the files then go to a temporary folder. The quick start now saves before step 4.

New in 1.1.0: Draw cut. After Split to fit, click a part, press Draw cut and drag a line where you want it cut.
```
3. In de rest van de tekst drie stukken uit `winkel/docs.md` (blok "Tekst voor de tab", op main) overnemen, de rest blijft:
   - de installzin: `click_cuts-1.1.0.zip` wordt `click_cuts-1.1.1.zip`;
   - stap 4 van "Your first split" en de alinea "Where the files go" (opslaan vóór het exporteren);
   - nieuwe alinea "Too big for your bed?" direct onder "Wrong unit?".

Beschrijving, titel, prijs en beelden blijven gelijk. Gumroad vraagt kopers te mailen: **niet doen** (naam van Thijs, geen ja op een tekst).

### 4c. dortus.com/click-cuts/ naar 1.1.1 (repo dortus)
Tak `claude/click-cuts-hulp-1.1.1` (ef39c22, bij met main) samenvoegen in main, op hetzelfde moment als 4b. Wat verandert: zipnaam 1.1.1, stap 4 slaat eerst op, "Not saved yet?" bij Where the files go, en de alinea "Too big for your bed?" met de standaardkubus op 0.2. `controleer_hulppagina.py` op de tak: OK (GEZIEN). Bekeken op 390 en 1366 px, geen zijwaartse scroll (GEZIEN, 28 nov ±20:55).

### Controle deel 4
`bash producten/blender-splitser/winkel/controle-laatste-meter.sh 4`
Kijkt: dortus.com/click-cuts/ heeft `click_cuts-1.1.1.zip`, "Too big for your bed?" en "Save your .blend (Ctrl+S), then click Export parts" en geen `click_cuts-1.1.0.zip` meer; Gumroad Click Cuts geeft nog 200 met Draw cut. De zip en de Content-tekst ziet curl niet: kijk die met eigen ogen via View content.

Na ALLES GOED: regel in `commercie/geplaatst.md` met het runnummer en de sha256, en een regel onderaan `berichten/productbouwer.md`.

---

## Deel 5. Click Cuts 1.1.2 op Gumroad en dortus.com (vervallen: doe deel 6)
**Zo 29 nov: nog niet gedaan? Sla dit deel over en doe deel 6 (1.1.8, bevat 1.1.2).**
Productbouwer, zo 29 nov 2026 ±01:00 NL. Gekeurd: Daan ja 8 op #448 (#426): "Mag na 1.1.1 live." 1.1.2 is 1.1.1 plus één verbetering, dus **staat deel 4 nog open, sla het over en doe alleen dit deel**: dan krijgen kopers 1.1.1 en 1.1.2 in één keer. Staat 1.1.1 al live, dan werkt dit deel net zo.

**Waarom nu:** in Blender 4.2 tot 4.4 gaf een gesloten model met delen die door elkaar steken (zoals ogen in een hoofd, veel modellen van modelsites zijn zo) "No pieces came out" zonder uitweg (kopersreis Iris #424, GEZIEN in 4.2.23). De winkel zegt "Blender 4.2 and newer". Kost niets, niet onder de naam van Thijs, geen promotie. Effect op verkoop: GOK (minder kopers op 4.2 LTS die bij de eerste split afhaken).

### 5a. De zip
| | |
|---|---|
| Bestand | `click_cuts-1.1.2.zip` |
| Waar | **Vastgezet tot ma 28 dec 2026:** artefact `click-cuts-zip-1.1.2` uit uitgave-run **46202276849** (van e2e-run 46201709420, main, commit 1b2f10d2), ingelogd te downloaden via https://github.com/thijsduinhouwer2002-coder/dortus-hq/actions/runs/46202276849 . Geen deadline, niets meer vast te zetten. Dezelfde zip dient ook voor Superhive (deel 3). |
| Groen in | Blender 4.2.23 en 5.3.0 (e2e 46201709420 op main, commit 1b2f10d2, beide jobs `success`, GEZIEN) |
| sha256 | `81aac58473762265d143fdb195fdb5cf65f9e1182a44a870c6e03b0690288889` (GEZIEN: zelf gedownload uit de kandidaat en uit het vastgezette artefact, beide gelijk aan `SHA256SUMS.txt`) |
| Nagekeken | 75.088 bytes, 26 bestanden; `blender_manifest.toml`: `version = "1.1.2"`, `name = "Click Cuts"`; de melding "split a watertight copy" zit erin (GEZIEN) |

Niet uitpakken, niet hernoemen. Na het downloaden: `sha256sum click_cuts-1.1.2.zip` moet de waarde hierboven geven.

### 5b. Gumroad, product Click Cuts, tab Content
https://duinhouwer8.gumroad.com/l/click-cuts (Edit product, Content)
1. Het oude bestand (`click_cuts-1.1.0.zip` of `click_cuts-1.1.1.zip`) verwijderen, `click_cuts-1.1.2.zip` uploaden (Standard en Supporter, zelfde Content).
2. Het blok "What's new" bovenaan (1.1.0 of 1.1.1) vervangen door (gelijk aan `CHANGELOG.md` 1.1.2 en 1.1.1, gekeurd in #448, #409 en #400):
```
What's new in 1.1.2
- Fixed: in Blender 4.2 to 4.4, a closed model with parts that pass through each other (like eyes in a head, common in downloaded models) gave "No pieces came out". Split to fit now splits a watertight copy by itself and says so. If even that gives nothing, the panel says what to do instead of "0 pieces, all fit".

What's new in 1.1.1
- Better: when a model is far too big for your bed (like the 2 m default cube), Split to fit now says how big it is, about how many times your bed, and what to do: scale it down (S) or pick a bigger printer. Before, it only said "No plan".
- Better: a model in the wrong unit (a mm model in a meter scene) now shows its size in plain numbers, like "398,500 mm (about 400 m)", says it looks 1,000 times too big and names the button: Convert to mm. Before, it showed "3.985e+05 mm".
- Better: if your .blend is not saved yet, the panel says so right under Export parts, because the files then go to a temporary folder. The quick start now saves before step 4.

New in 1.1.0: Draw cut. After Split to fit, click a part, press Draw cut and drag a line where you want it cut.
```
3. In de rest van de tekst dezelfde drie stukken als in 4b punt 3 uit `winkel/docs.md` (op main), met zipnaam `click_cuts-1.1.2.zip` in de installzin. Was deel 4 al gedaan, dan alleen de zipnaam in de installzin.

Beschrijving, titel, prijs en beelden blijven gelijk. Gumroad vraagt kopers te mailen: **niet doen** (naam van Thijs, geen ja op een tekst).

### 5c. dortus.com/click-cuts/ naar 1.1.2 (repo dortus)
Tak `claude/click-cuts-hulp-1.1.2` (5e68a0f) samenvoegen in main, op hetzelfde moment als 5b. Dit is de tak van 1.1.1 (ef39c22) plus de zipnaam `click_cuts-1.1.2.zip` en `softwareVersion` 1.1.2 (stond nog op 1.1.0); tak `claude/click-cuts-hulp-1.1.1` hoeft dan niet meer. `controleer_hulppagina.py` op de tak: OK (GEZIEN). Alleen drie getallen veranderd ten opzichte van ef39c22, dus de weergave is gelijk aan die van 1.1.1 (bekeken op 390 en 1366 px, 28 nov).

### Controle deel 5
`bash producten/blender-splitser/winkel/controle-laatste-meter.sh 5`
Kijkt: dortus.com/click-cuts/ heeft `click_cuts-1.1.2.zip`, softwareVersion 1.1.2, "Too big for your bed?" en "Save your .blend (Ctrl+S), then click Export parts" en geen `click_cuts-1.1.1.zip` of `click_cuts-1.1.0.zip` meer; Gumroad Click Cuts geeft nog 200 met Draw cut. De zip en de Content-tekst ziet curl niet: kijk die met eigen ogen via View content.

Na ALLES GOED: regel in `commercie/geplaatst.md` met het runnummer en de sha256, en een regel onderaan `berichten/productbouwer.md`.

---

## Deel 2. Zodra Superhive Click Cuts 1.0.0 goedkeurt: vindbaar maken
Besluit Thijs 27 nov 16:06: Click Cuts pas promoten na de goedkeuring van Superhive, dan alles tegelijk (`organisatie/besluiten.md`). Dit deel is het Click Cuts-stuk daarvan; Reddit en de bundel met Pro zijn van de hoofdchat en de Verspreider.

**2a. dortus.com:** tak `claude/click-cuts-tegel` (repo dortus, 75dc498) samenvoegen: tegel op de voorpagina naast Click Joints, en onder de Pro-knop op dortus.com/click-joints/ het kopje "Also from Dortus" met één zin naar Click Cuts. Gekeurd: Daan ja 8 (#289). Tekst: `winkel/kruisverwijzing.md` deel A.

**2b. Gumroad Click Joints Pro** (https://duinhouwer8.gumroad.com/l/click-joints-pro), nieuwe alinea helemaal onderaan de beschrijving. Tekst B2 uit `winkel/kruisverwijzing.md` (Daan ja 8, #289); alleen de link heeft nu de utm uit #295:
```
**Model too big for your printer bed?** [Click Cuts](https://duinhouwer8.gumroad.com/l/click-cuts?utm_source=gumroad&utm_medium=description&utm_campaign=pro) splits it into parts that fit, with pins or magnet holes and a number on every part, $19 once. Splitting makes it fit on the bed. Click Joints Pro makes it move.
```
**2c. Gumroad Click Joints (gratis)** (https://duinhouwer8.gumroad.com/l/click-joints-free; let op: `kruisverwijzing.md` B3 noemt /l/click-joints, die geeft 404, GEZIEN curl 27 nov ±20:35), zelfde alinea helemaal onderaan, met `utm_campaign=free` in de link.

Let op de prijs: "$19 once" klopt tot en met zo 14 dec (introprijs, besluit Thijs 25 nov 22:03). Daarna "$19" uit B2 en B3 halen of aanpassen.

**2e. dortus.com/click-cuts/ (repo dortus), knop Superhive terug (#488):** in het blok Get Click Cuts, na de knop Gumroad, deze knop terugzetten en de zin erboven weer "On Gumroad and on Superhive. You get the zip to install in Blender, and this guide." maken. De link gaat **recht naar de productpagina**, niet naar de makerspagina:
```
<a class="btn btn-line" href="https://superhivemarket.com/products/click-cuts" data-umami-event="koop-superhive-click-cuts" data-umami-event-pagina="click-cuts">Get it on Superhive</a>
```

**2d. Superhive Click Joints Pro:** zelfde alinea B2 onderaan de beschrijving, met de link https://superhivemarket.com/products/click-cuts (kruisverwijzing deel C: van Superhive naar Superhive, niet naar Gumroad).

### Controle deel 2
`bash producten/blender-splitser/winkel/controle-laatste-meter.sh 2`
Kijkt: Superhive Click Cuts geeft een productpagina (nu nog 403 "Access forbidden", GEZIEN 27 nov ±20:35); voorpagina dortus.com noemt Click Cuts; dortus.com/click-cuts/ linkt naar superhivemarket.com/products/click-cuts; dortus.com/click-joints/ heeft "Also from Dortus"; Gumroad Pro en gratis hebben "Model too big for your printer bed?" en de link naar /l/click-cuts; Superhive Pro linkt naar /products/click-cuts.

---

## Deel 3. Na de goedkeuring van 1.0.0: Superhive naar 1.1.15 (eigen zip)
Pas als Superhive Click Cuts op Approved staat (anders blokkeert een wijziging de keuring). Alles staat al in `winkel/update-1.1.md` (Daan ja #249), met deze aanvullingen:
1. Nieuwe versie uploaden: **`click_cuts_superhive-1.1.15.zip`** uit hetzelfde artefact als 6a (sha256 `0e9168831729049f800d37ccb8895c5204e2f4b0172e30a363cd813f675d1f51`, GEZIEN, 33 bestanden met `winkel.txt`), Blender 4.2 en nieuwer. **Niet** `click_cuts-1.1.15.zip`: die vraagt om een review op Gumroad, en wie op Superhive kocht kan daar niet beoordelen (Daan moet #637). De Superhive-zip is dezelfde zip plus één bestand `winkel.txt`, zodat de vraag naar https://superhivemarket.com/products/click-cuts linkt (e2e toetst dat). Niet hernoemen.
2. Update log bovenaan: eerst het blok uit 6b (zonder de laatste regel "New in 1.1.0"), daaronder blok 3 uit `update-1.1.md`.
3. Beschrijving: de twee regels Draw cut en Fit test uit 1c (gelijk aan `update-1.1.md` punt 4).
4. Docs-tab en FAQ-tab: het hele blok "Tekst voor de tab" uit `winkel/docs.md` en `winkel/faq.md` op main (1.1-versie), met in de installzin de zipnaam `click_cuts_superhive-1.1.15.zip`. De FAQ-tab heeft daarmee ook "Yes" bij zelf kiezen waar het snijdt.
5. Product Images: `ontwerp/cuts-galerij/beelden/tekenen-2400x1200.jpg` (2:1, zoals Superhive vraagt) erbij, op plek 2 na het hoofdbeeld.
6. Titel (nog geen plaktekst): de zoekwoorden uit #647 ("split" of "cut a model into parts", "connector pins") horen ook in de Superhive-titel. Hoofdchat: meld Approved aan de Productbouwer, die de titel maakt en laat keuren. Tot dan de titel niet wijzigen.

### Controle deel 3
`bash producten/blender-splitser/winkel/controle-laatste-meter.sh 3`
Kijkt: Superhive Click Cuts noemt "Draw cut" en "1.1.15"; Docs-tab heeft "click_cuts_superhive-1.1.15.zip"; FAQ-tab heeft "Yes. Split to fit cuts" en geen "Partly." meer.

---

## Waar elke tekst vandaan komt
| Blok | Bron | Keuring |
|---|---|---|
| Releasenote 1.1.0 | `CHANGELOG.md` kop 1.1.0 (`controleer_update.py` kijkt na dat ze gelijk zijn: OK) | Daan #249; regel over ? en Online Manual: Daan #272 |
| Draw cut en Fit test (beschrijving) | `update-1.1.md` punt 4 | Daan #249 |
| FAQ "Yes" | `faq.md` (1.1) | Daan #240 |
| Docs-tab 1.1 | `docs.md` (1.1) | Daan #240, installzin #254 |
| Beeld Draw your own cut | `ontwerp/cuts-galerij/beelden/tekenen-*` | GESLAAGD, Daan #278 |
| B2 en B3, tegel | `kruisverwijzing.md` | Daan #289 |
| What's new in 1.1.1 (deel 4b) | `CHANGELOG.md` kop 1.1.1 (`controleer_update.py` kijkt na dat ze gelijk zijn: OK) | Daan #400, #409, #421 |
| Docs-tab 1.1.1 (stap 4, Where the files go, Too big for your bed?) en hulppagina 1.1.1 | `docs.md` op main, tak `claude/click-cuts-hulp-1.1.1` in dortus | Daan #400, #409, #421 |
| Nieuw op deze kaart, nog niet gekeurd | de regel "New in 1.1.0. Bought 1.0.0? ..." op de hulppagina, het kopje "What's new in 1.1.0" in Content, de utm in B2 en B3, de keuze voor plek 2 | keuring op deze kaart (#300) |
| What's new in 1.1.2 (deel 5b) | `CHANGELOG.md` kop 1.1.2 (`controleer_update.py` kijkt na dat ze gelijk zijn) | Daan #448 |
| Zipnaam 1.1.2 in docs.md, faq.md en hulppagina, deel 5 zelf | zipnaam volgt de versie | keuring op deze kaart (#426) |
| What's new in 1.1.15 tot en met 1.1.1 (deel 6b) | `CHANGELOG.md` koppen 1.1.15 tot en met 1.1.1 (`controleer_update.py` kijkt na dat ze gelijk zijn) | Daan #750, #731, #735, #715, #693, #637, #605, #583, #561, #541, #521, #485, #487, #473, #465, #448, #421 |
| Zipnaam 1.1.15 in docs.md, faq.md en hulppagina, deel 6 zelf | zipnaam volgt de versie | keuring op deze kaart (#422, #456, #496, #511, #529, #582, #598, #692, #695, #722, #729) |
| What's new in 1.1.7 en de lijmzin in stap 4 en de FAQ (6b, 6c) | `CHANGELOG.md` kop 1.1.7, `winkel/docs.md`, `winkel/faq.md`, tak `claude/click-cuts-hulp-1.1.7` | Daan #521 ja 8 |
| Rechtsklikzin bij Open the panel en in de FAQ (6b punt 3, 6c) | `winkel/docs.md` en `winkel/faq.md` op main, `split_joints/menu.py` | Daan #507 M1, letterlijk |
