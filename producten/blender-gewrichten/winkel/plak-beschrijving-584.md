# Plakkaart beschrijving gratis Click Joints op extensions.blender.org (Bram, ma 30 nov 2026 ±02:30 NL, issue #584)

**Wat:** het blok "Click Joints Pro" (Pro-functies: schouders, ellebogen, scharnieren, Fit test strip) gaat uit de beschrijving. Onderaan komt alleen de steunzin uit `platformen/blender/verwijzing-pro.md` (22 nov), met de Gumroad-link met `utm_source=blender-extensions`. De rest van de tekst blijft letterlijk zoals hij nu live staat (GEZIEN, curl 30 nov 02:20 NL).

**Waarom:** regel 6.2 van Blender (DERDEN, https://extensions.blender.org/terms-of-service/, "Last updated: 10 August 2026", opnieuw gelezen 30 nov 02:25 NL): "Showcasing features from commercial versions will be considered an advertisement and is not allowed." Extensions is ons enige kanaal dat groeit (470 downloads, GEZIEN op de pagina 30 nov 02:20 NL). Een waarschuwing of een afgekeurde 0.1.3 kost meer dan het blok oplevert (GOK). De koopweg blijft: één link naar Gumroad, zoals UniV en Texel Density Checker het doen zonder betaalde functies te noemen (DERDEN, zie `verwijzing-pro.md`).

**Geen nieuwe versie nodig:** de beschrijving pas je los aan op de beheerpagina. Staat 0.1.3 nog in de wachtrij, dan maakt dat niet uit.

## Stappen (hoofdchat, ingelogd als Thijs-Dortus; inloggen doet Thijs)
1. https://extensions.blender.org/add-ons/click-joints/manage/ , tabblad met de beschrijving (Details).
2. Het veld **Description** helemaal leegmaken en het blok hieronder letterlijk plakken. Tagline, plaatjes en Support-link niet aanraken.
3. Opslaan. Vraagt het formulier om iets anders (voorwaarden, opnieuw indienen): stoppen en melden in #584.
4. Controle: `bash producten/blender-gewrichten/winkel/controle-beschrijving-584.sh` moet eindigen op `ALLES GOED`.

### Description
```
Turn a sculpt into an articulated, poseable figure for 3D printing, such as an action figure, a toy, a doll or a figurine. Set the 3D cursor where the joint goes, click Place joint, and Click Joints cuts the mesh into two watertight parts with a ball and socket or a pin, sized with the clearance your printer needs, in millimetres.

For a ball joint it then measures how far the joint bends before the parts collide, in 8 directions, and shows that range in the viewport. Auto picks the widest bend with the best fit (30°, 25° or 20°), and the panel shows the measured angle, for example "Bends ±20°". Tilt the part past that limit and the spot where it hits turns red.

A ring on the cut shows the fit: green is a good fit, yellow is tight, red is too thin or breaks through the surface. The panel tells you why, for example "Tight: wall 0.89 mm (aim for 1.5 mm or more)".

- Range of motion: the measured bend of every ball joint, in degrees, before you print
- Ball and socket, or pin and hole
- Auto size: picks the largest ball with a good fit, or tells you when none fits well
- Clearance in mm (0.1 to 0.3 mm is typical)
- Exploded view, so you see the ball and socket apart; the export stays in place
- "Make watertight" for open or messy meshes, on a copy; your original stays untouched
- Export as STL or 3MF, one file per part, in millimetres
- Honest limits: a spot too thin for a ball joint, or too close to another joint, is refused with a clear message instead of a broken part
- Tested on Blender 4.2 LTS and 5.2 LTS

Click Joints is free and stays free. If it saves you time, you can support development by buying Click Joints Pro on [Gumroad](https://duinhouwer8.gumroad.com/l/click-joints-pro?option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D&utm_source=blender-extensions).

Support: thijs@dortus.com
```

## Wat er verandert ten opzichte van live
- Weg: de kop "Click Joints Pro", de alinea "Want the whole figure at once? ... Fit test strip ..." en de zin "Get Click Joints Pro on Superhive or Gumroad. This free add-on stays free and keeps working on its own."
- Nieuw: de steunzin van 22 nov. De Gumroad-link kiest nu meteen Personal voor (`option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D`, #752), zodat de koper direct "I want this!" ziet in plaats van "Choose an option": 2 tikken tot de kassa in plaats van 3 (GEZIEN 1 dec 22:15 NL, Playwright 390 px: "I want this!", $19). Superhive gaat eruit: één link, zoals Iris vraagt.
- De rest woord voor woord gelijk (uit de live HTML gehaald, 30 nov 02:20 NL).

## Bewust niet veranderd
- "Tested on Blender 4.2 LTS and 5.2 LTS" blijft. De e2e draait ook groen in 5.3.0, maar een extra versie hoort bij de tekstronde van 0.1.3, niet bij deze regelfix.
- Tagline: dat is #585 en kan alleen met een nieuwe versie.
