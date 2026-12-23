# D16 · Lange film A "Articulated Action Figure": opname en montage klaar · wo 23 dec 2026 · CONCEPT
**Uitslag:** alles staat klaar voor een film van 4:55 (53 knippen, 33 teksten, 6 hoofdstukken) met de teksten van D15. **Proef 1 (15:14 tot 15:30, GEZIEN):** `start` en `buig` klaar, `bal`, `proin` en `los` gestopt. Alles hersteld, **start en proin nog een keer als proef**, de rest kan vol. **Een tekst is nieuw en moet gekeurd:** `It cuts a ball and a socket. Waiting time cut: / seconds here, longer on bigger models.` (Place joint duurde nu 12,6 s; boven 40 s kiest de montage zelf de oude zin.)
## Bestanden (`ontwerp/winkelset/`)
`lang_figuur_opname.py` (vijf losse opnames) · `lang_figuur.sh` (starten) · `lang_figuur_knippen.json` (knippen, teksten, titel, beschrijving, vaste reactie) · `lang_figuur_montage.py` (dun laagje op `lang_bind_montage.py`)
Leest mee uit `lang_bind_opname.py`, `lang_bind_montage.py`, `bind_opname.py`, `short_a_opname.py` en ouder. Is het opnamedeel daar te veel veranderd, dan stopt het script met een melding.
## Draaien (Git Bash, repomap, geen andere Blender, scherm niet op slot)
```bash
for r in start bal proin buig los; do BEELDEN=6 bash ontwerp/winkelset/lang_figuur.sh $r; done   # proef, samen 15 tot 25 min (GOK)
for r in start bal proin buig los; do bash ontwerp/winkelset/lang_figuur.sh $r; done             # vol, samen 30 tot 50 min (GOK)
MUZIEK=C:/pad/muziek.mp3 bash ontwerp/winkelset/lang_figuur.sh film                              # 15 tot 35 min (GOK)
```
Uitvoer: `dortus-uitgaven/winkelset-2212/langfiguur/proef` en `/vol`. Na elke run een `blad-<run>-*.jpg`, een beeld per knip met tekst. Mislukt een run, dan alleen die opnieuw.
De GOK rust op: run `los` van Bone Heat deed 3,5 min over 421 proefbeelden, Place joint 54 tot 72 s, en 31 s film kostte 219 s terwijl er een andere Blender draaide (alle drie GEZIEN).
## Runs, en waarop ze zelf stoppen
| Run | Beeld | Stopt als |
|---|---|---|
| start (leeg profiel) | Edit-menu, Get Extensions, toets N, Check mesh, gat dicht, 1,7 m naar mm, Dimensions, File-menu | niet gratis 0.1.14; gat niet gemeld of niet gedicht; maat niet van 1,7 m naar 5 tot 500 mm; robot geen 22 cm |
| bal (gratis) | Shift + rechtsklik, Place joint, Good fit, Exploded view, Bend tot rood, volgend deel | klik meer dan 1,5 mm mis; geen 2 delen; geen Good fit; rekentijd boven 100 s; export verschuift; geen rood voorbij de grens |
| proin (leeg profiel) | menu Install from Disk, Pro, rig, twee fit tests, Export STL, oogjes | Pro zet gratis niet uit; geen 6 en 10 delen met getallen; geen 16 STL's; na het verbergen nog een test zichtbaar |
| buig (Pro, `robot.blend`) | 9 gewrichten, dichtbij, elleboog en knie buigen, rood, elk gewricht, Export STL | geen 10 delen of 9 gewrichten; kogels en scharnieren niet op de genoemde plek; geen eindstop; geen rood; geen 10 STL's; samen geen 22 cm in mm |
| los (Pro, `robot-rig.blend`) | robot aanklikken, naar Figure from rig, los gewricht | Knee, Elbow en Shoulder lukken geen van drie (eerst buiten beeld geprobeerd, daarna pas gefilmd) |

De montage kijkt 17 metingen nog eens na, ook de versies van de add-on.
**Hergebruikt, niet opnieuw opnemen:** `renders/6-ruw-vol` (de echte klik van 600 s, scheelt 10 min rekenen), `figuren/robot.blend` (al gesneden), `renders/4-clip`, `4b-clip` en `1.png` (begin en eind, met label "3D render"). F3 kon niet: die beelden zijn 1260 breed.
**Lessen van Bone Heat, verwerkt:** Regio's (hud, paneel) alleen in een venstercontext · Outliner 400 px hoog, toont alleen collecties, rijen vlak voor gebruik gezocht · knoppen worden gezocht door het hele paneel heen en zo gescrold dat ze boven de tekst staan. Apply Scale en Assign komen in deze film niet voor.
## Anders dan de opdracht of dan wat je zou denken
1. **Scharnier zit niet in gratis 0.1.14** (alleen Ball en Pin, GEZIEN in `eigenschappen.py`). De film laat gratis dus een kogel zien en het scharnier bij Pro, zoals de tekst van D15.
2. **Installeren is niet echt gefilmd.** Zoeken in Get Extensions haalt extensions.blender.org op, en dat mag een agent niet (regel 19). In beeld: het menu, het zoekveld, en daarna de lijst met de geinstalleerde versie. Het script zet de zip erin, Blender staat op `--offline-mode`. Er is geen nagemaakte klik op Install.
3. **Preferences staat in het grote vak**, niet in een los venster. Een schermafdruk pakt maar een venster.
4. **Door het script:** camera, het tabblad na N, de zoektekst, installeren, de twee testkopieen (gat, 1,7 m), Bend bij Pro. Echt: alle andere klikken, sneden, metingen en STL's. **Voorstel voor de beschrijving, nog keuren:** `How this was recorded: a script moved the mouse and camera and filled in a few settings. Blender really made every cut, bend check and STL you see.`
5. De statusbalk is leeg, want daar zet Export het hele pad neer.
## Uit proef 1, hersteld
1. `proin`: Pro meldt in een venstertje dat gratis uit is, en dat ving muis en wiel af. Nu eerst Escape. Oorzaak afgeleid uit het beeld.
2. `los`: Knee staat in de rechterkolom, het script zocht links. Knee lukt op de robot (49 s). Mislukt een knop toch, dan zegt de log welke er wel stonden.
3. `start` en `proin`: rode melding over extensions.blender.org en een lege lijst. Die bibliotheek staat nu vooraf op lokaal. Dimensions en Convert to mm waren slecht te zien.
4. `buig`: map kleurde rood (bestaat nu vooraf, leeg), robot was oranje, muis stond niet op Bend, gewrichten te ver weg, lijst van 9 zat achter de tekst.
**Proef 2 (16:00 tot 16:18, GEZIEN):** `bal`, `proin`, `buig` en `los` klaar, 0 noodgrepen. `start` stopte bij Dimensions: Blender geeft die velden geen naam. Nu berekend vanaf Scale, dat er vlak boven staat. Uit de beelden ook hersteld: getallen op de fit tests zaten achter bogen en de robot; exportmap bleef rood; tekst zat voor de knoppen Hip en Ankle.
**Exportmap:** `C:\Users\Public\Robot STL`, alleen tijdens de opname; het script haalt hem daarna weg. **Voor het product:** `//map/` kleurt in 5.3 rood, ook als de map bestaat (oorzaak niet uitgezocht).
**Getest:** Syntax met de Python van Blender 5.3; de hele scriptketen geladen met een nagemaakte bpy, voor alle vijf runs, geen onbekende namen (dat vond wel een echte fout, hersteld); plan; controle, blad, tekst en miniatuur op nepbeelden; een echte mp4 van 31 s (930 beelden, 1920x1080, bt709). De montage weigert bij 8 gewrichten, bij een verkeerde versie en bij een noodgreep. **Niet getest:** de film op volle lengte.
**Hoofdchat:** Vijf proeven draaien na Bone Heat, bladen bekijken, dan vol. `yt-lang-figuur` staat nog niet in `meters/bronnen.py`. Miniatuur: robot in delen met "MAKE IT POSEABLE" (`film` maakt hem vanzelf). Film, beschrijving en miniatuur apart laten keuren.
