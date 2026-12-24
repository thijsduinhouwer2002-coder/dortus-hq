# Helmvideo Click Cuts: titel, beschrijving en script

STATUS: live op YouTube sinds 25 dec 2026 (NL tijd), na ja van Thijs op de keuzekaart: https://youtu.be/J8pO7x3YKdE. Miniatuur.jpg staat erop sinds 25 dec (blinde test: plek 1, Gemini). De tijdsduur valt over "12 PARTS"; miniatuur-2.jpg lost dat op en wacht op de test en een ja van Thijs. BlenderNation nog niet verstuurd.

Versie: de schermbeelden zijn opgenomen met 1.1.21. Dezelfde helm opnieuw geknipt met de winkelzip van 1.1.22 (24 dec): alle delen en pennen gelijk tot op 0,0001 mm (GEZIEN). In 1.1.22 is alleen de zelf getekende snede veranderd, en die zit niet in de film.

## Titel
How to Split a Helmet for 3D Printing in Blender (Small Printer)

## Beschrijving
```
https://dortus.com/click-cuts/?utm_source=youtube-cuts-helm

How to split a helmet for 3D printing when it is too big for your printer. In this video a 36 cm helmet becomes 12 parts for a Bambu Lab A1 mini, or 4 parts for a Bambu Lab A1, in Blender.

Pick your printer, click Split to fit, and Click Cuts plans the cuts. The wall of this helmet is about 4 mm, too thin for a normal pin, so the pin holes go in small round blocks on the inside. Two small joints have no room for a pin: those are glue only, and the panel tells you which ones.

Print the small fit test first: every printer is different.

0:00 Too big for the printer
0:20 Pick your printer and split
0:40 Pins in a thin helmet wall
1:07 Same helmet, bigger printer
1:17 Fit test and export

Click Cuts is our add-on for Blender 4.5 and newer. Recorded in Blender 5.3 with the add-on itself; waiting time cut. The helmet images are renders, not photos of a print. Helmet model: made by Dortus.

#3dprinting #blender #cosplay
```
Bij uploaden in YouTube Studio: "Altered content" op Yes (de stem is een computerstem, regel in marketing/REGELS.md).

## Tekst voor een nieuwssite (BlenderNation, formulier Submit News)
Titel: Split a thin-walled helmet to fit your 3D printer in Blender

```
Click Cuts is a Blender add-on that splits a large model into parts that fit your 3D printer. Pick a printer (or type your bed size), click Split to fit, and it plans the cuts, adds pins and pin holes, and exports one STL per part.

Thin shells such as helmets and masks have too little wall for a pin. Click Cuts adds small round bosses on the inside of the wall, with the pin holes in them, so the outside only shows the seam. In the video, a 36 cm helmet with a wall of about 4 mm becomes 12 parts for a Bambu Lab A1 mini, or 4 parts for a Bambu Lab A1. Where no pin fits, the panel says which joint needs only glue.

The cuts are straight planes. You can also draw your own cut. A small fit test helps you find the right clearance for your printer.

Click Cuts is a paid add-on for Blender 4.5 and newer: https://dortus.com/click-cuts/?utm_source=pers-blendernation-cuts
```
Versturen doet de hoofdchat, pas na een ja van Thijs en met de YouTube-link erbij.

## Script (Engels, letterlijk wat de stem zegt)
1. This helmet is thirty-six centimeters tall. Too big for a small printer in one piece. So let's split it into parts that fit, with pins, in Blender.
2. This box is the print space of a Bambu Lab A1 mini. Eighteen centimeters on every side. The helmet is twice as tall.
3. We're using Click Cuts, our add-on for Blender. Press N, and open its tab.
4. Pick your printer. Not in the list? Then type in the size of your bed.
5. Click the helmet, and then click Split to fit.
6. That's it. Twelve parts, and every one fits the bed. You didn't have to place a single cut.
7. Now look inside. The wall of this helmet is only four millimeters thick. That's too thin for a pin. So Click Cuts adds small round blocks on the inside, with the pin holes in there. The pins line the parts up while you glue. And from the outside, you only see the seam.
8. Two small joints have no room for a pin at all. The panel tells you which ones, so you know where to use only glue.
9. Got a bigger printer? Pick it, and click Split to fit again.
10. On a Bambu Lab A1, the same helmet is only four parts.
11. Every printer is a little different. So print the small fit test first. It shows you how tight your pins should be.
12. Then click Export parts. You get one STL file for every part, plus the pins.
13. So, pick your printer, click once, and print it in parts. Click Cuts works in Blender four point five and newer. The link is below.

## Waar elke bewering vandaan komt
| Bewering | Bewijs |
|---|---|
| 36 cm, 12 delen op een A1 mini, 4 op een A1 | Split to fit in Blender 5.3.0, Click Cuts 1.1.21 (1.1.22 geeft hetzelfde): 365 mm hoog, "12 parts, all fit the bed", "4 parts, all fit the bed" (GEZIEN, in beeld) |
| Geen snede zelf geplaatst | `split_joints/in_een_klik.py` roept zelf het snijplan aan, `plan.py` kiest het rooster met de minste delen (GEZIEN) |
| Wand ongeveer 4 mm, blokjes aan de binnenkant | `helm_model.py` maakt de wand 4,0 mm; de add-on meldt 12 pennen in "inner bosses" (GEZIEN) |
| Twee naden zonder pen | meldingen "Cut 4-8" en "Cut 6-10: Glue this joint" (GEZIEN, in beeld) |
| Eén STL per deel plus de pennen | 4 delen en 2 pennenbestanden geschreven (GEZIEN) |

Niet gezegd, omdat het niet klopt: dat alleen Click Cuts dit kan. BedSplit ($22) kiest ook zelf de sneden na het kiezen van je printer. BedSplit geeft een dunne wand geen pen ("Thin shells ... get no dowel", https://superhivemarket.com/products/bedsplit, GEZIEN 24 dec).

## Opnieuw maken
`helm_model.py` (helm), `splits.py A1` en `splits.py A1MINI` (echte Split to fit), `shots.py` (3D-beelden), `scherm.py` (echt Blender-venster), `stem.py` (stem, Kokoro), `montage.py` (film en ondertitels). Uitleg staat bovenin elk bestand.
