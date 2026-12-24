# Helmvideo Click Cuts: titel, beschrijving en script

STATUS: OP PAUZE sinds 24 dec 2026 (eigen filmpjes brachten geen aantoonbare verkoop). Niets geplaatst, niet gekeurd, er is nog geen film.

Klaar: helm, script, stem, schermbeelden uit het echte Blender, montagescript, miniatuur en de 3D-shots `haak` en `bed`.
Nog te doen: 3D-shots `vier`, `eind`, `blokje` en `buiten` renderen (GOK: 45 minuten op 4 kernen), dan `montage.py`, zelf kijken en keuren.
Tussenwerk staat in de projectmap: `/mnt/project-files/cuts-helm/tussenwerk.tar` (uitpakken in een werkmap, `shots.py` slaat bestaande beelden over).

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

Click Cuts is our add-on for Blender 4.2 and newer. Recorded in Blender 5.3 with the add-on itself; waiting time cut. The helmet images are renders, not photos of a print. Helmet model: made by Dortus.

#3dprinting #blender #cosplay
```
Bij uploaden in YouTube Studio: "Altered content" op Yes (de stem is een computerstem, regel in marketing/REGELS.md).

## Script (Engels, letterlijk wat de stem zegt)
1. This helmet is thirty-six centimeters tall. Too big for a small printer in one piece. So let's split it into parts that fit, with pins, in Blender.
2. This box is the print space of a Bambu Lab A1 mini. Eighteen centimeters on every side. The helmet sticks out all around.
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
13. So, pick your printer, click once, and print it in parts. Click Cuts works in Blender four point two and newer. The link is below.

## Waar elke bewering vandaan komt
| Bewering | Bewijs |
|---|---|
| 36 cm, 12 delen op een A1 mini, 4 op een A1 | Split to fit in Blender 5.3.0, Click Cuts 1.1.21 uit deze repo: 365 mm hoog, "12 parts, all fit the bed", "4 parts, all fit the bed" (GEZIEN, in beeld) |
| Geen snede zelf geplaatst | `split_joints/in_een_klik.py` roept zelf het snijplan aan, `plan.py` kiest het rooster met de minste delen (GEZIEN) |
| Wand ongeveer 4 mm, blokjes aan de binnenkant | `helm_model.py` maakt de wand 4,0 mm; de add-on meldt 12 pennen in "inner bosses" (GEZIEN) |
| Twee naden zonder pen | meldingen "Cut 4-8" en "Cut 6-10: Glue this joint" (GEZIEN, in beeld) |
| Eén STL per deel plus de pennen | 4 delen en 2 pennenbestanden geschreven (GEZIEN) |

Niet gezegd, omdat het niet klopt: dat alleen Click Cuts dit kan. BedSplit ($22) kiest ook zelf de sneden na het kiezen van je printer. BedSplit geeft een dunne wand geen pen ("Thin shells ... get no dowel", https://superhivemarket.com/products/bedsplit, GEZIEN 24 dec).

## Opnieuw maken
`helm_model.py` (helm), `splits.py A1` en `splits.py A1MINI` (echte Split to fit), `shots.py` (3D-beelden), `scherm.py` (echt Blender-venster), `stem.py` (stem, Kokoro), `montage.py` (film en ondertitels). Uitleg staat bovenin elk bestand.
