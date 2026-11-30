# Short Click Cuts: Too big for your bed? Split it to fit (zonder stem, met eindbeeld en prijs)

- status: ingepland (YouTube Studio, zo 6 dec 12:00, https://youtube.com/shorts/V4acsu2wQq8 (Related video lpwzHKMwZ-s nog zetten vóór 6 dec, hoofdchat-ronde); hoofdchat 30 nov ±21:00). Was: klaar om te plaatsen (Daan ja 8 #578; blinde test eerste beeld GESLAAGD Gemini 2,0, `organisatie/blindtest/uitslag/click-cuts-short-bed-2026-11-29-2243.md`); ronde 2 met C1 en C2 van Daan, alleen tekst in beeld anders
- kanaal: yt-short
- soort: video
- product: click-cuts
- issue: #571
- bestand: `marketing/wachtrij/2026-12-03-yt-short-cuts-bed-stil.mp4` (1080x1920, 30/1, 581 beelden, 19,37 s, GEZIEN met ffprobe)
- plaatsen: datum in de bestandsnaam is een voorstel, de hoofdchat kiest. **Alleen tot en met zo 14 dec**: het eindbeeld noemt $19, de introprijs van Standard loopt t/m 14 dec (KAART Click Cuts). Daarna eerst het eindbeeld aanpassen (`montage39.py`, `PRIJS`).
- Related video: de lange Click Cuts-video (`marketing/wachtrij/2026-12-01-yt-lang-cuts-split-stil.mp4`) zodra die geplaatst is, anders lpwzHKMwZ-s. Zonder gerelateerde video niet plaatsen (het eindbeeld zegt "Link in related video").
- eerste beeld: beeld 1 van de echte opname met de hook, `commercie/filmpjes/regisseur-39/eerste-beeld-r1.jpg`
- beeld: echte schermopname van Blender 5.3.0 met interface onder Xvfb 1080x1920, Click Cuts 1.1.8 van main, Horse Statue 01 van Poly Haven (CC0). Werkwijze als v8b: beeld voor beeld op een klok van 1/30 s, echte X-muis, echte kliks (XTest), scherm met mss (`commercie/filmpjes/regisseur-39/split39.py`). In beeld: paard 520 mm hoog boven het rode kader van het bed (256 mm), klik op het paard, Split to fit, uitslag in het echte paneel "12 parts, all fit the bed / 48 pins, 0.20 mm clearance", lijst met 12 vinkjes en maten per stuk, klik op stuk 2, lokale weergave, snijvlak met nummer "2-5." en pengaten, terug naar alle genummerde stukken. Uitkomst in de opname (GEZIEN, film.json): 12 stukken, 12 groen, 48 pennen; vangnet leeg (elke klik raakte echt)
- Eerlijk over de opname: het rode kader is een object dat de gebruiker in zijn scène zet (12 buisjes), geen functie van Click Cuts. De printer stond vooraf op Bambu Lab A1. Uitzoomen na Split to fit (0,45 s) en de draai naar het snijvlak (1,3 s) zet het script, zoals in v8b. De muiswijzer is op de echte plek getekend. Nergens staat dat wij printten of dat iets past of klikt
- tekst in beeld (geen stem; onderin op een donkere band, Poppins ExtraBold): "Too big for your bed?" met in rood "520 mm tall. Bed: 256 mm" (0,0 s) / "One click: Split to fit" (2,5 s, 1,4 s lang) / "12 numbered parts, all fit the bed" (4,0 s) / "48 pins, 0.20 mm clearance" (6,5 s) / "Pin holes and part numbers on the cut faces" (10,3 s) / "Glue them in number order" (13,4 s)
- eindbeeld (laatste 2,0 s, 0,2 s overvloei): "Click Cuts" groot, "for Blender", "$19" in geel, gele knop "Link in related video" met pijl naar linksonder (vorm van regisseur-36, Daan ja #518). Achtergrond: vervaagd laatste beeld van de eigen opname
- muziek: "Deep Urban", Eugenio Mininni (Mixkit, https://assets.mixkit.co/music/623/623.mp3), vanaf 175,9 s, zoals v8b. Licentie: Mixkit Stock Music Free License (DERDEN, https://mixkit.co/license/#musicFree): YouTube en social, ook commercieel, geen naamsvermelding nodig
- gemaakt_door: Regisseur (29 nov 2026)

## Titel
Too big for your bed? Split it to fit | Blender

## Tekst
```
Model too big for your printer bed? Click Cuts for Blender splits it into numbered parts that fit, with pins to join them.
Print the fit test first: every printer is different.

Click Cuts for Blender: https://dortus.com/click-cuts/

Model: Horse Statue 01 by Poly Haven (CC0).
Music: "Deep Urban" by Eugenio Mininni (Mixkit)

#blender #3dprinting #b3d #blenderaddon
```
Bron per bewering: "numbered parts that fit" en "pins" uit het paneel in de opname ("12 parts, all fit the bed / 48 pins", GEZIEN); "Glue them in number order" uit `producten/blender-splitser/CHANGELOG.md` kop 1.1.7; "Pin holes and part numbers on the cut faces" uit CHANGELOG 1.0.0 en het snijvlak in beeld (GEZIEN); $19 uit KAART Click Cuts (Standard $19, intro t/m 14 dec, curl 27 nov price_cents 1900, GEZIEN door hoofdchat).

## Controle (Regisseur, GEZIEN, zo 29 nov)
- Ronde 2 (23:45): opnieuw opgenomen, zelfde uitkomst, 19,37 s, 30/1, 581 beelden, 0 tijdstempels buiten 1/30 s, geluid_check GOED, vangnet leeg, nieuwe strook bekeken. "48 pins, 0.20 mm clearance" komt uit het paneel in de opname.
- ffprobe: 1080x1920, 30/1, 581 beelden, 19,37 s; 0 tijdstempels buiten 1/30 s. mpdecimate laat 95 bijna gelijke beelden vallen (het stilstaande eindbeeld, 54 beelden, en korte rustmomenten).
- geluid_check GOED (gemiddeld -13,4 dB, piek -2,1 dB). Geen stem, dus geen synchroon-controle. Vangnet leeg.
- 20 beelden zelf bekeken (`commercie/filmpjes/regisseur-39/strook.jpg`, 1 per seconde) en 6 groot: eerste beeld, uitslag na Split to fit, lijst met vinkjes, close-up snijvlak (nummer en gaten midden in beeld), eindbeeld.
