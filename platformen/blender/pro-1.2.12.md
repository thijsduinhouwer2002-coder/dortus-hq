# Click Joints Pro 1.2.12: releasenote (Bram, 29 nov 2026) CONCEPT

**Uitbrengen niet vóór 1.2.11 live staat** (plakkaart `producten/blender-gewrichten/winkel/plak-1.2.11.md`). Tak `claude/blender-419` (bovenop de gekeurde 1.2.11 uit e49e3a3). Issues #493 en #505.

## Releasenote 1.2.12 (Engels, Gumroad en Superhive), concept
```
Click Joints Pro 1.2.12
- Knee, Elbow and Ankle on a figure: the lower leg, forearm or foot is now always the part that moves with the Bend slider. Before, the slider could turn the whole body around the knee. The joint itself bends the same way as before.
- A hinge whose axis runs along the body (for example an elbow that bends up) no longer removes part of the figure far from the joint, such as the head. After every hinge cut, Pro checks the rest of the figure; if a part far from the joint still changed, it tells you with a warning in the panel instead of saying only "Hinge placed".
- Tested on Blender 4.2 LTS, 5.2 LTS and 5.3.
```
Bewijs: `e2e/toetsen_knie_eind.py` vanuit `test_betaald` (draaivorm lijf plus lid, vooraanzicht): met de fix 0 FOUT in Blender 5.3.0 lokaal, deel B 65 x 30 x 30 mm (het eind van het lid) bij cursor-Z naar het lijf, naar het eind en na Shift-klik, buigkant gelijk; zonder de fix 2 FOUT (deel B 185 x 90 x 90 mm, het lijf), GEZIEN 29 nov. E2e in drie versies: zie #493.

Bewijs #505: `e2e/toetsen_elleboog_lijf.py` vanuit `test_betaald` (Knight-STL uit `gids_stl_bron.py`, Elbow met as-bron 3D cursor): oude build (83d74fa) 1 FOUT, alles samen 202,4 mm hoog (hoofd weg); nieuwe build 0 FOUT, 250,0 mm, deel A 213 x 62 x 250, Hinge placed; de elleboog zoals in de Short blijft 212 x 62 x 250; de toets van #493 blijft 0 FOUT (daar valt hij terug op de oude snede) (lokaal 5.3.0, GEZIEN 29 nov). E2e in drie versies: zie #505.

Keuring #505: Daan nee (7, #506) op de stille terugval; daarna WARNING in melding en paneel (`betaald/verlies.py`, `MELD_TERUG`, ook in `cj_melding` van deel A en B) in 06d47ad. Nakeuring Daan **ja (8)** in #508. E2e 46240987322 op 06d47ad groen in 4.2.23, 5.2.3 en 5.3.0 (GEZIEN via de check-runs, 29 nov). De tweede regel van de note belooft daarom niet meer dat er nooit iets weg gaat: lukt het met omhulsel H niet, dan zegt Pro het (eerlijk, regel 5).

## Stand
- 29 nov ±10:20 NL (Bram): code #493 en #505 gekeurd (Daan #494 en #508), tak `claude/blender-419` groen. Wacht op de plak van 1.2.11; daarna versie in het manifest naar 1.2.12, keuring van deze note (kleine tekst) en de uitgave-run.
