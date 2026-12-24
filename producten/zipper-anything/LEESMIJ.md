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
4. `hardware.py` maakt tandjes, schuiver en kleuren. `place.py` kiest de plek, `filling.py` maakt de vulling, `make.py` zet alles in elkaar.

Het origineel blijft verborgen in het bestand staan. Remove Zipper haalt het terug.

## Wat het niet goed kan
- Hele dunne delen, zoals een lampenvoet of stok: de rits wordt heel klein (er komt een melding).
- Modellen van veel losse of platte stukjes: het werkt, maar ziet er rommeliger uit.
- Delen die elkaar alleen raken: soms gaat maar één deel open en zie je scherven. Teken de lijn op één deel, of zet er eerst een Remesh modifier op (Voxel, kleine Voxel Size).
- Plotselinge overgangen, zoals een smalle flessenhals. Losse delen op een skelet.
- Zelf de goede plek kiezen: met één klik slaagden 5 en 4 van de 10 onbekende modellen (versie 1.2.0 en 1.3.0, blinde keuring, grens was 7). De rits kwam op een oor, een voetstuk of een schaduwplaat. Zie `proef/UITSLAG.md`.
- Doekberekening en shape keys staan stil zoals ze waren toen de rits erop ging.
- Rechtstreeks naar GLB of FBX: zonder tandjes. Eerst Copy as Plain Mesh, en dat is één stilstaande houding.
- Zware scans: een model van 473.000 vlakjes duurde 22 seconden (4 kernen, Blender 5.3).
- Versie 1.3.0 is alleen in Blender 5.3 zonder venster getoetst; de vensterproef in 4.2, 4.5, 5.0 en 5.3 moet nog. Alleen op Linux getest. Windows en Mac nog niet.
