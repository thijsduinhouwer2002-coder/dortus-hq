# FREE-HULP-2212: beginners met gratis Click Joints 0.1.14 voorbij het eerste gewricht

Status: A1, A2, A3 en B GEKEURD (`free-hulp-2212-keuring.md`, eerst A1 en B nee, nakeuring ja). B eerst met de muis proberen in Blender voordat hij in een zip gaat. Niets geplaatst, niets gecommit, geen code gewijzigd.

Bronnen: `free-begin-2212.md` (proef van Codex in Blender 5.3.0), `organisatie/codex/van-claude.md` FREE-PLATFORMTEKST-2212, `spar-uur-0607.md`, de code in `producten/blender-gewrichten/click_joints/`, en de live beschrijving op https://extensions.blender.org/add-ons/click-joints/ (GEZIEN met curl, HTTP 200, 22 dec 06:44 NL, versie 0.1.14).

## A. Correctie beschrijving op extensions.blender.org

Alleen deze plekken; de rest blijft letterlijk staan. A1 en A2 zijn de hulp voor beginners. A3 is een botsing met de platformregels die er al stond.

**A1. Eerste alinea, laatste zin**

Oud:
```
No model yet? Load sample character adds a small figure to try it on, and you only need Shift + right click and one button per joint.
```
Nieuw:
```
No model yet? In a new file, click the start cube and press H to hide it. Then click Load sample character and choose View > Frame Selected to zoom in on the small figure. Put the 3D cursor on a knee with Shift + right click and click Place joint. Before the next joint, turn off Exploded view and click the part you want to cut.
```

**A2. Lijst, regel over export**

Oud:
```
- Export as STL or 3MF, one file per part, in millimetres
```
Nieuw:
```
- Export as STL or 3MF, one file per part, in millimetres. Save your .blend file or pick a folder first; otherwise the files go to a temporary folder
```

**A3. Blok "Click Joints Pro" weghalen (kop en twee alinea's)**

Oud:
```
## Click Joints Pro

Want the whole figure at once, straight from a VRoid avatar, a VRChat avatar or a Mixamo character? Click Joints Pro takes your rigged figure and, with one button, cuts it into printable parts with joints at the shoulders, elbows, hips and knees. Knees and elbows get hinges that stop where your rig stops. It also makes a Fit test strip, so you can find the clearance your printer needs.

Get Click Joints Pro on [Superhive](https://superhivemarket.com/products/click-joints-pro) or [Gumroad](https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=blender-extensions). This free add-on stays free and keeps working on its own.
```
Nieuw: niets. "Support: thijs@dortus.com" blijft als laatste regel. Laat er een lege regel boven staan, anders trekt Markdown hem bij het laatste lijstpunt.

Waarom A3:
- Regel 6.2 van het platform: "The description and images on the platform should only showcase features that are available in the version that is available on the platform. Showcasing features from commercial versions will be considered an advertisement and is not allowed." (https://extensions.blender.org/terms-of-service/, "Last updated: 10 August 2026", GEZIEN met curl 22 dec). Het blok beschrijft Figure from rig, scharnieren met eindstop en de Fit test strip; die zitten alleen in Pro.
- Regel 6.1 noemt voor de beschrijving alleen links naar "external funding platforms"; een winkellink wordt niet genoemd. Regel 6.2 is de harde reden.
- Ons eigen besluit van 11 dec 17:58 (`organisatie/besluiten.md` r103) zegt al: Pro-alinea weg. Op 12 dec 10:23 is de tekst toch mét Pro-alinea geplaatst (`commercie/geplaatst.md` r609).
- "with joints at the shoulders, elbows, hips and knees" is ook A1 uit de claimlijst: niet elk gewricht wordt geplaatst.
- De drie beelden en de film met zijn startbeeld op de pagina tonen alleen gratis functies (beelden bekeken, van de film 8 frames). Het veld Website naar dortus.com/click-joints/ is een gewoon veld van het platform.

## B. Meegeleverde hulptekst (Engels, 12 regels met de kop)

```
Click Joints: from a new Blender file to three STL files
1. Choose File > New > General. Click the grey start cube and press H to hide it.
2. Choose File > Save As and save the file in a new folder. Your STL files will go into a folder click_joints next to it.
3. With the mouse over the 3D view, press N. Open the Click Joints tab and click Load sample character.
4. In the menu above the 3D view, choose View > Frame Selected, then View > Viewpoint > Front.
5. Hold Shift and right click on a knee, about a quarter of the way up the figure. Click Place joint.
6. Turn off Exploded view, so both parts are back in place.
7. Click the body to select it. Click Joints cuts the part you click.
8. Hold Shift and right click on the other knee. Click Place joint again.
9. Scroll down in the Click Joints tab and click Export STL. The folder click_joints now has three files: two lower legs and the rest of the figure.
Too close to another joint? Do steps 6, 7 and 8 again. Too thin here at the second knee? Do steps 7 and 8 again.
Cut in the wrong place? Press Ctrl + Z, then set the 3D cursor again.
```

## C. Voorstel voor tips in het paneel (Codex beslist en bouwt)

Alles in het paneel zelf, geen link, geen Pro. Regels hooguit rond 35 tekens, zoals de rest van de zijbalk.

**C1. Na het eerste gewricht.** Plek: `click_joints/paneel.py`, in `draw`, na het bestaande tipblok "Next: Shift + right click on a knee," (r94 tot 97). Dat blok verdwijnt na het eerste gewricht; dit neemt het over.
- Voorwaarde: het actieve object heeft `cj_deel`, en er zijn precies twee zichtbare delen (`exporteer.delen(context)`). Zo ziet een gevorderde gebruiker, of een Pro-koper na Figure from rig, de tip niet. `paneel.py` zit ook in Pro.
- Exploded view aan (`inst.uit_elkaar`):
```
Next joint: turn off Exploded view,
then click the part you want to cut
```
- Exploded view uit:
```
Next joint: click the part
you want to cut
```

**C2. Startkubus over het voorbeeldfiguur.** Plek: `click_joints/voorbeeld.py`, `CLICK_JOINTS_OT_voorbeeld.execute`, na `maak_figuur(context)`, en hetzelfde als regel in het tipblok in `paneel.py`.
- Voorwaarde: een ander zichtbaar mesh-object waarvan de omhullende doos (in wereldmaat) die van het figuur helemaal omsluit. Niet op de naam "Cube" zoeken: die is in een vertaalde Blender anders.
- Melding (WARNING in plaats van INFO), met de echte naam van het object:
```
Sample character is inside Cube. Click Cube and press H to hide it
```
- Paneel, zolang het figuur ingesloten is, in plaats van "Next: Shift + right click on a knee,":
```
Hidden inside Cube:
click Cube and press H
```
- Daarna is het figuur niet meer geselecteerd. De bestaande tip kijkt naar het actieve object, dus de gebruiker moet het figuur eenmaal aanklikken voor hij verder kan. Zelf de kubus verbergen raden we af: volgens de toelichting in `voorbeeld.py` (r8 en 9) verandert de knop verder niets aan de scène.

**C3. Tijdelijke map.** Het paneel meldt al "Saves to a temporary folder", en de exportmelding ook. Geen extra tip nodig.

**Plek voor B:** een tekstbestand in de zip ziet bijna niemand (GOK). B wordt pas gelezen als er iets in Blender naar wijst, bijvoorbeeld een knop die de tekst in de Text Editor opent. Ook dat is aan Codex.

## D. Zelfde fout elders (alleen gemeld, 22 dec, live gelezen met curl tenzij er repo staat)

| Plek | Regel | Wat er mist of botst |
|---|---|---|
| dortus.com/click-joints/docs/ | r181 "Free: Shift + right click on the joint ... Do this for each joint." | Exploded view uit en het juiste deel aanklikken voor het volgende gewricht |
| dortus.com/click-joints/vroid/ | r172, zelfde zin | zelfde |
| dortus.com/click-joints/gids/ball-joint-3d-print-blender/ | stap 5 en 6 van "Step by step" | gaat over een gewricht en klopt daarvoor; niets over het tweede gewricht of over eerst opslaan |
| itch gratis, "How to use" | "Shift + right click where it should bend", "Click Place joint", "Click Export" | niets over het tweede gewricht, niets over opslaan of een map |
| Gumroad gratis (click-joints-free) | geen stappen; "Set the 3D cursor where the joint goes, click Place joint" | klopt voor een gewricht; tweede gewricht en map ontbreken |
| BOOTH gratis (repo: `meters/winkeltekst/booth-click-joints.txt` r24 tot 27) | zelfde stappen als itch, in het Japans | zelfde als itch |
| BlendKit gratis (repo: `producten/blender-gewrichten/winkel/plak-blendkit.md` r69 tot 72) | zelfde stappen als itch | zelfde als itch |
| GitHub-README click-joints | geen stappen voor gratis | geen fout op dit punt. Wel verouderd: de sleeplink installeert 0.1.4, en "the list says why" / "the list tells you which" is A2 uit de claimlijst |

De letterlijke zin "you only need Shift + right click and one button per joint" staat alleen op extensions.blender.org. `/ja/click-joints/docs/` r162 doet het al goed: Exploded view uit, Bend op 0, dan het volgende deel aanklikken.
