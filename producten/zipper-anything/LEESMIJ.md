# Zipper Anything

Blender-extensie: een model kiezen, op Add Zipper klikken, en het gaat open met een werkende rits. Ook gewone ritsen op jassen en tassen. Er staat nog niets te koop; dat beslist Thijs.

| Wat | Waar |
|---|---|
| De extensie | `zipper_anything/` |
| Zip maken | `bash maak_zip.sh` (komt in `dist/`) |
| Toetsen zonder venster | `python controle.py`, met bpy 4.2 en 5.3 (`python controle.py t_dicht` draait er één) |
| Toetsen in een echt venster | `venster.py`, draait bij elke push in GitHub Actions in Blender 4.2, 4.5, 5.0 en 5.3 |
| Schermfoto's voor de winkel | `winkelfoto.py`, zelfde workflow |
| Eigen modellen en demofilm | `voorbeeld/` |
| Winkeltekst (concept) | `winkel-tekst.md` |

## Hoe het werkt
1. `route.py` zoekt de lijn over het model en beschrijft elk punt ten opzichte van die lijn.
2. `shell.py` maakt het gaas fijner bij de lijn, knipt het open en schrijft op elk punt hoe het beweegt.
3. `nodes.py` maakt één node-groep die al die punten met één schuif opent. Daarom speelt het bestand ook zonder de extensie.
4. `hardware.py` maakt tandjes, schuiver en kleuren. `make.py` zet alles in elkaar en vult de binnenkant.

Het origineel blijft verborgen in het bestand staan. Remove Zipper haalt het terug.

## Wat het niet goed kan
- Hele dunne delen, zoals een lampenvoet of stok: de rits wordt heel klein (er komt een melding).
- Modellen van veel losse of platte stukjes: het werkt, maar ziet er rommeliger uit.
- Delen die elkaar alleen raken: soms gaat maar één deel open en zie je scherven. Teken de lijn op één deel, of zet er eerst een Remesh modifier op (Voxel, kleine Voxel Size).
- Plotselinge overgangen, zoals een smalle flessenhals. Losse delen op een skelet.
- Van 91 geprobeerde modellen in Blender 5.3 waren er 53 goed en 38 matig, 0 fout, 0 vastlopers (oordeel met het oog, versie 0.9.8, twee ervan met 0.9.7).
- Doekberekening en shape keys staan stil zoals ze waren toen de rits erop ging.
- Rechtstreeks naar GLB of FBX: zonder tandjes. Eerst Copy as Plain Mesh, en dat is één stilstaande houding.
- Zware scans: ongeveer 10 tot 20 seconden bij 100.000 vlakjes, een minuut bij 500.000.
- Alleen op Linux getest. Windows en Mac nog niet.
