# Voorleestekst lange video Click Cuts (#909, was #332), voor ElevenLabs "Max"

Regisseur, versie 2, za 5 dec 2026 (Click Cuts 1.1.17 op main). Hoofdchat: lees deze 24 zinnen in deze volgorde voor, één opname, gewone pauze tussen de zinnen (±0,4 s), en zet hem als `commercie/filmpjes/regisseur-32/cuts-lang-elevenlabs.mp3`. Dan draait workflow regisseur-32 vanzelf (opname op de stem, montage, controles). Rustig en duidelijk, uitleggend, geen reclamestem: dit is een zoekvideo. Geschatte lengte 2:00 tot 2:15 (GOK, ±150 woorden per minuut plus pauzes).

Versie 2 tegenover versie 1: zin 1 is een vraag die de zoekvraag noemt, zin 2, 20, 22, 23 en 24 iets langer (lengte boven 2 min, alles waar op de live pagina, curl 5 dec), zin 17 is de vaste fit test-zin voor Click Cuts. Nummers en volgorde gelijk, want de opname klikt op zin 4, 7, 11, 12, 13, 15, 18, 21 en 22.

## Zinnen (Engels, letterlijk zo voorlezen)

**0:00 The short answer**
1. How do you split a model for 3D printing in Blender?
2. Here's the short answer: cut it into parts that fit your printer bed, and put pins in every cut so the parts line up again. That's how big models like busts, props and statues get printed.
3. I'll show you with Click Cuts, an add-on for Blender.

**Pick your printer and split**
4. Press N and open the Click Cuts tab.
5. Pick your printer. Not in the list? Type your own bed size.
6. Click your model. The panel shows its name and how many faces it has.
7. Now click Split to fit.
8. It plans the cuts, cuts the model into parts that fit your bed, adds pins and pin holes, and engraves a part number on the cut faces.
9. The result box tells you how many parts you got, and how many pins.

**Draw your own cut**
10. Want a cut somewhere else, like through the neck?
11. Click the part, click Draw cut, and drag a line across it.
12. The part that comes off lights up white. Wrong side? Click Flip side.
13. Click Cut piece, and it gets pins and numbers, just like the other cuts.

**Pins that fit your printer**
14. Pins only work if the holes fit your printer.
15. So open More settings and click Make fit test.
16. You get a small block with four holes, each with its clearance engraved in front of it, plus four pins.
17. Print the small fit test block first: every printer is different.
18. Push a pin into every hole, and click the one that goes in by hand and doesn't wobble.
19. Click Cuts remembers that clearance for this printer and material.

**Check and export**
20. Step four lists every part. Green means it fits the bed, it's watertight, and it has enough wall around its holes. Orange or red tells you the reason.
21. Exploded view pulls the parts apart, so you can look at every cut.
22. Then click Export parts: one STL file per part, in millimeters, and each part is laid flat on a cut face if it fits. Prefer 3MF? Switch the format and you get one file with every part laid out on your bed.

**Where to get it**
23. Click Cuts works in Blender 4.2 and newer, and it's tested in 4.2 and 5.3 on every change.
24. The link is in the description, together with a step-by-step guide.

## Bron per zin
| Zin | Bron |
|---|---|
| 2, 8 | docs.md "Your first split" stap 3: plans the cuts, parts that fit your bed, adds pins and pin holes, engraves a part number on the cut faces |
| 4 | docs.md "Open the panel: in the 3D viewport press N and open the Click Cuts tab" |
| 5 | docs.md stap 1, Custom size met bed size in mm |
| 6 | docs.md stap 2 ("Statue: 500 faces") |
| 9 | docs.md stap 3, resultaatvak "8 parts, all fit the bed", "12 pins, 0.20 mm clearance" |
| 10 tot 13 | docs.md "Choose where it cuts: Draw cut" stap 1 tot 4 |
| 15, 16 | docs.md "Print the fit test first" stap 1 en 2 (Make fit test zit in More settings, stap 3) |
| 17 | vaste zin uit issue #909 voor Click Cuts |
| 18, 19 | docs.md stap 4 en "Click Cuts remembers that clearance for this printer and material" |
| 20 | docs.md "4 Check and export": green: fits the bed, watertight, enough wall around its holes |
| 21 | eigenschappen.py "Exploded view": "Show the pieces a little apart, only in the viewport" |
| 22 | docs.md stap 4 (one file per part, millimeters) en "Lay parts flat" (on by default, a cut face on the bed if it still fits) |
| 23 | blender_manifest.toml `blender_version_min = "4.2.0"`; live pagina "Tested in Blender 4.2 and 5.3 on every change" |
| 2 (slot) | live pagina "Made for busts, cosplay props, terrain and statues that are too big for one print" |
| 20 (slot) | live pagina "green ..., orange or red, with the reason" |
| 22 (slot) | eigenschappen.py Format 3MF "one file with every piece laid out on beds"; live pagina Export |
| 24 | live pagina "Step-by-step guide: dortus.com/click-cuts" |

Bewust niet: geen "it clicks", niets over printen door ons, geen prijs, geen AI.
