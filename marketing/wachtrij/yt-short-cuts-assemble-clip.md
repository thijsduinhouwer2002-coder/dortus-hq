# Short Click Cuts: Assemble clip (zonder stem, eindbeeld met link, geen prijs)

- status: r2 (Daan #759 moet 1: scrollen weggeknipt, ingezoomd op Assemble clip), wacht op nakeuring Daan. Eerste beeld GESLAAGD (Gemini plek 1, 1 dec 18:43; eerste beeld van r2 wijkt 0,07 % van de pixels af, dus de uitslag geldt). Daarna: klaar om te plaatsen (hoofdchat, YouTube Studio), ma 7 dec 12:00
- kanaal: yt-short
- soort: video
- product: click-cuts
- issue: #747
- bestand: `marketing/wachtrij/yt-short-cuts-assemble-clip.mp4` (r2: 1080x1920, 30/1, 618 beelden, 20,60 s, 0 tijdstempels buiten 1/30 s, GEZIEN met ffprobe; geluid_check GOED, gemiddeld -13,4 dB, piek -2,1 dB)
- plaatsen: voorstel **ma 7 dec 12:00**. Let op: zo 6 dec 12:00 staat in YouTube Studio al V4acsu2wQq8 (Click Cuts paard, "Too big for your bed?", wachtrij-md 2026-12-03). De hoofdchat kiest; liever niet twee Click Cuts-paarden op één dag.
- voorwaarde: pas plaatsen als Click Cuts 1.1.14 of nieuwer op Gumroad staat (nu klaar om te plakken: 1.1.15, hoofdchat.md 15:05). Zonder die versie heeft een koper de knop Assemble clip niet.
- eerste beeld: beeld 1 van de echte opname met de hook, `commercie/filmpjes/regisseur-45/eerste-beeld.jpg` (blinde test `organisatie/blindtest/sets/yt-short-cuts-assemble-clip.json`)
- beeld: echte schermopname van Blender 5.3.0 met interface onder Xvfb 1080x1920, Click Cuts 1.1.15 van main (bevat 1.1.14), Horse Statue 01 van Poly Haven (CC0). Beeld voor beeld op een klok van 1/30 s, echte X-muis, echte kliks en toetsen (XTest), scherm met mss (`commercie/filmpjes/regisseur-45/split45.py`). In beeld: paard 520 mm boven het rode kader van het bed (256 mm), draai, klik op het paard, Split to fit, uitslag "12 parts, all fit the bed / 51 pins", klik op More settings, harde knip (het scrollen met het wiel naar stap 4, 1,77 s, valt weg; montage, `montage45b.py`), ingezoomd (1,9x op de opname met muis) de klik op Assemble clip met een gele ring op de echte klik, weer uitzoomen, dan de echte toetsen N (zijbalk dicht), numpad 0 (door de camera), Home en spatie: de 12 stukken vliegen in lijmvolgorde op hun plek en de camera schuift in. Uitkomst (GEZIEN, film.json): 12 stukken, 12 groen, 51 pennen, clip 229 beelden op 24 bps, 1080 x 1920; vangnet leeg (elke klik en toets raakte echt)
- Eerlijk over de opname: het rode kader is een object in de scène, geen functie van Click Cuts. De printer stond vooraf op Bambu Lab A1. Uitzoomen na Split to fit (0,45 s) zet het script. Na de spatie loopt de clip beeld voor beeld op de filmklok (Blender zou op deze trage virtuele pc beelden overslaan); het is wat de knop maakt, niets bijgetekend. De muiswijzer is op de echte plek getekend. De gele stipjes rechtsonder zijn de penplaatjes van de add-on. Nergens staat dat wij printten of dat iets past of klikt
- tekst in beeld (geen stem; onderin op een donkere band, Poppins ExtraBold): "Model too big for your printer?" met in rood "520 mm tall. Bed: 256 mm" (0,0 s) / "One click: Split to fit" (2,5 s) / "12 numbered parts, all fit the bed" (4,0 s) / "Then one more click: Assemble clip" (5,4 s) / "Every part flies in in glue order" (8,4 s) / "Ctrl+F12: a 9:16 video of your build" (12,9 s)
- eindbeeld (laatste 2,0 s, 0,2 s overvloei): "Click Cuts" groot, "add-on for Blender", gele knop "dortus.com/click-cuts". Geen prijs, geen sale
- muziek: "Deep Urban", Eugenio Mininni (Mixkit, https://assets.mixkit.co/music/623/623.mp3), vanaf 175,9 s, zoals de gekeurde paard-Short. Licentie: Mixkit Stock Music Free License (DERDEN, https://mixkit.co/license/#musicFree)
- bron per bewering: "Split to fit", "12 parts, all fit the bed" uit het paneel in de opname (GEZIEN); "glue order", "9:16", "Ctrl+F12" uit `producten/blender-splitser/CHANGELOG.md` kop 1.1.14 en `split_joints/clip.py`
- gemaakt_door: Regisseur (1 dec 2026)

## Titel
Model too big for your printer? Split it, then watch it build | Blender

## Tekst
```
Model too big for your printer bed? Click Cuts for Blender splits it into numbered parts that fit, with pins to join them. Then Assemble clip: every part flies in to its place in glue order, 9:16, ready to render for your own Short.
Print the fit test first: every printer is different.

Click Cuts for Blender: https://dortus.com/click-cuts/

Model: Horse Statue 01 by Poly Haven (CC0).
Music: "Deep Urban" by Eugenio Mininni (Mixkit)
```
