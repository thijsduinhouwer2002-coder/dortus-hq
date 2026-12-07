# Plakkaart MakerWorld: Figure Joint Generator (Bram, ma 7 dec 2026, #1009)

**Waarom (geld):** generatoren halen op MakerWorld veel downloads (Hinge Generator 11.535, GEZIEN in `onderzoek/overal/0-advies.md`), voor figuurgewrichten bestaat bijna niets. Gratis model met knop Customize, één regel naar Click Joints Pro. Effect op verkoop: GOK.

**Pas plaatsen na Daan ja** (issue "Keur: MakerWorld-generator"). Plaatsen doet de hoofdchat, op het MakerWorld-account van Dortus/Thijs (staat bij Thijs). Vraagt MakerWorld of AI is gebruikt: eerlijk invullen (de code is met hulp van Claude geschreven, dus ja; besluit 3 dec 15:48).

## Volgorde
1. MakerWorld > Upload > **Parametric Model Maker** (OpenSCAD). Plak de inhoud van `producten/blender-gewrichten/makerworld/figure_joint_generator.scad`, klik Generate met de standaardwaarden: er moet een kogel en een kom verschijnen.
2. Zet `part` op "Fit test strip hinges" en klik Generate. Duurt het langer dan MakerWorld toestaat (time-out), stop en meld het Bram via een issue; niet zelf in de code knippen.
3. Titel, tekst, tags, licentie en beelden hieronder. Categorie: Toys & Games > Action Figures & Statues (of het dichtste dat er is).
4. Na plaatsen: één regel in `commercie/geplaatst.md` met de modellink.

## Titel
```
Figure Joint Generator: ball joints and hinges with end stop + fit test strip
```

## Tekst (Engels)
```
Make the joints for your own printed figure: a ball joint or a hinge with a hard end stop, sized to your printer.

Print the test strip first: every printer is different. It has five ball joints or five hinges, each with its clearance engraved (0.10 to 0.30 mm). Pick the one that turns without wobble and use that clearance for your figure.

What you can set:
- Ball joint: ball diameter 6 to 20 mm, swing 20, 25 or 30 degrees. The socket opening is 0.85 times the ball diameter, so the ball is pressed in.
- Hinge: end stop at 90 to 150 degrees, bar size 8 to 20 mm, bar length 20 to 60 mm. Two small bumps on the hinge tongue sit in dimples in the cheeks; a thin slot lets the cheeks flex when you press the parts together.
- Clearance: 0.10 to 0.40 mm.

All parts are laid out standing upright, designed to need no supports (hinge part B stands upside down, joint on top).

The joint shapes follow the same rules as Click Joints Pro, our Blender add-on that cuts these joints straight into your own model, including VRoid and VRChat avatars: https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=makerworld&utm_medium=generator&utm_campaign=joint-generator
```

## Tags
```
ball joint, hinge, joint generator, articulated, poseable, action figure, figure joints, print in parts, clearance test, tolerance test, customizable, parametric, openscad
```

## Licentie
CC BY 4.0 (Creative Commons Attribution). Iedereen mag het gebruiken en aanpassen met naamsvermelding; dat is goed voor bereik.

## Beelden (in deze volgorde, renders uit OpenSCAD, geen foto's)
1. `producten/blender-gewrichten/makerworld/beelden/scharnier-90.png` (scharnier op de stop van 90 graden)
2. `beelden/kogel-25.png` (kogelgewricht 25 graden gekanteld)
3. `beelden/strip-scharnier.png` (teststrip scharnieren, vijf spelingen)
4. `beelden/strip-kogel.png` (teststrip kogels)
5. `beelden/scharnier-recht.png` (scharnier recht, zijkant met het getal)
6. `beelden/kogel-print.png` (kogel en kom zoals ze op het bed staan)

Het eerste beeld gaat door de blinde test (`organisatie/blindtest/LEESMIJ.md`) voor het online gaat.

## Niet in de tekst
Geen print- of klikbelofte, niet "tested", niets over AI in titel of tekst, geen verkoopcijfers.
