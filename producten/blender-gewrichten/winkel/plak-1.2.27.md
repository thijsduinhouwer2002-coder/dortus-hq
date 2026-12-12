# Plakkaart Click Joints Pro 1.2.27 (kapitein Click Joints, zo 13 dec 2026)

**Pas plakken als de e2e van commit f37f9d1e groen is in 4.2.23, 5.2.3 en 5.3.0 (run 49037079190) én de keuring ja zegt.** Prijzen en andere teksten niet aanraken. Eerst de hoofdchat; niets naar een winkel zonder haar.

**Waarom (geld):** de Studio-koper met de MakeHuman-mens kreeg in Blender 4.2 bij elk gewricht "Too thin" (12 dec). Zijn FBX staat in Blender 17,5 m hoog; Convert to mm maakte er 17,5 mm van in plaats van 175 mm. Elk FBX-figuur uit MakeHuman of een ander programma dat in cm of met schaal 0,1 exporteert, kan daar tegenaan lopen, en dan lijkt de add-on gewoon niet te werken. Daarnaast wilde hij de heup hoger: met de knop Hip met de hand weigerde Click Joints op de hoogte waar Figure from rig wel lukte.

## 1. De zips
| | Pro | Blendkit |
|---|---|---|
| Bestand | `click_joints_pro-1.2.27.zip` | `click_joints_pro-1.2.27-blendkit.zip` |
| Inhoud-hash | **`727429a9fd7796e3d94b9740aea68de4a38b580c0fb58a95a0c0d6090fa008f4`** (66 bestanden) | **`70b4696b0c902fb29a57c5f05f101c243e13b2c32eb6dc76e8c91e76047efed0`** (66 bestanden) |
| Manifest | `id = "click_joints"`, `name = "Click Joints Pro"`, `version = "1.2.27"` | zelfde, `id = "click_joints_pro"` |
| zip-sha256 van de klaargezette zip | `9b34cc622ff77284a4bd20ebbdc17e1285d24e25cb7627d1e53917d5160fe676` | `98674ca764b53318981429cffaff0059ad3941f9228d5e85fa50688126b987f8` |

- Klaargezet buiten de repo: `C:\Users\thijs\Projects\dortus-uitgaven\click-joints-pro-1.2.27\` (beide zips).
- Zelf bouwen: `bash producten/blender-gewrichten/winkel/pro-zip-vast.sh bouw f37f9d1e 1.2.27 click_joints_pro-1.2.27.zip 727429a9fd7796e3d94b9740aea68de4a38b580c0fb58a95a0c0d6090fa008f4`. De zip is gebouwd uit commit f37f9d1e (fixes uit 914d4e25 en f37f9d1e; die laatste heette in de commit nog "1.2.28", hij gaat mee in deze versie); deze kaart staat in een latere commit.
- Niet de uitgave-workflow gebruiken. De zip komt nooit in de repo en niet in een openbare release (besluit Thijs 15 nov).
- De gratis versie verandert niet (zelfde fout in de gratis Convert to mm: taak R12, eigen versie 0.1.10 met eigen keuring).

## 2. Vervangingen ten opzichte van 1.2.26
- Overal `1.2.26` wordt `1.2.27` in versieregels, bestandsnamen en "is a free update". De datum wordt de dag van plakken.
- **Gumroad:** de kop `What's new in 1.2.26` wordt `What's new in 1.2.27`. Zet bovenaan in dat blok (de regels van 1.2.26 blijven eronder):
```
- Every joint "Too thin" on an FBX character? Some exports come into Blender about 17 m tall, and Convert to mm made them about 17 mm. Convert to mm now picks the bigger size for a character on a rig, so that export becomes 175 mm instead of 17 mm. And if Figure from rig places nothing on a character under 50 mm, it now tells you the size and how to fix it.
- Hip and Shoulder buttons with Axis set to 3D cursor now move the ball to the middle of the limb first, the same way Figure from rig does.
```
- **Superhive update log:** begin met `1.2.27 (<datum>): every joint "Too thin" on an FBX character that comes into Blender about 17 m tall? Convert to mm now makes such a character on a rig 175 mm instead of 17 mm, and if Figure from rig places nothing on a character under 50 mm, it tells you the size and how to fix it. Hip and Shoulder with Axis set to 3D cursor move the ball to the middle of the limb first.`
- **Superhive "New in Pro":** de kop wordt `New in Pro 1.2.27`; de regels van 1.2.26 blijven staan.
- **itch.io:** `Version 1.2.27. GPL-3.0-or-later. Made by Dortus.`, zip 1.2.27 erbij, 1.2.26 verbergen.
- **BOOTH:** beide versieregels worden `Version 1.2.27` en de zip. Geen nieuwe Japanse tekst (reparatie).
- **Blendkit:** zip `click_joints_pro-1.2.27-blendkit.zip`. Zelfde tekst als Gumroad.
- **Controle na plakken:** curl op Gumroad en BOOTH, `grep -o "Version 1\.2\.27" | wc -l` (evenveel als er eerst `1.2.26` stond), `grep -o "picks the bigger size" | wc -l` op Gumroad (minstens 1).

## Tests (GEZIEN, lokaal Windows)
- Zijn BasicMale.fbx (MakeHuman, staat bij Thijs), zonder schalen, Convert to mm, Figure from rig, met de definitieve zip (scratchpad `v127/`): 5.3.0 "Unit scale 0.01: the mesh now measures 174.8 mm (was 17,481 mm)", 8 gewrichten (alleen de nek overgeslagen), 58 s; 4.2.23 zelfde omzetting, 6 gewrichten, 112 s. Geschaald naar 300 mm (stappen uit de mail): 5.3.0 8 gewrichten, gelijk aan 1.2.26.
- Met 1.2.26 op hetzelfde pad (4.2.23): "Unit scale 0.001: the mesh now measures 17.5 mm", "No joints placed", ellebogen en knieën "Too thin here for a hinge". Met de eenheid die 1.2.27 kiest (0,01, 174,8 mm): 6 gewrichten in 4.2.23.
- `e2e/toetsen_schaal_rig.py`: figuur 17,48 m aan een rig (ouder of Armature-modifier) wordt 174,8 mm, mens 1,65 m 165 mm, STL 32 mm en cm-model 16,5 zonder rig blijven mm. 0 FOUT op 4.2.23 en 5.3.0.
- `e2e/toetsen_rig.py` (nieuw stuk): figuur van 9 mm: "No joints placed. The whole mesh is only 9.2 mm: if it should be bigger, set Unit Scale in Scene properties > Units (0.1 makes a 1.65 m figure 165 mm)". Gewone maat: melding ongewijzigd. 0 FOUT op 4.2.23 en 5.3.0.
- `e2e/toetsen_kogel_midden.py`: Hip en Shoulder met de cursor 12 mm uit het midden van een staaf: geplaatst, snijpunt in het midden, uitleg "Ball moved 12.0 mm to the middle of the limb"; Place joint blijft bij de cursor. `toetsen_kogel_huid.py` ongewijzigd groen. 0 FOUT op 4.2.23 en 5.3.0.
- BasicMale 300 mm, 5.3.0: knop Hip met de cursor op 18% van het dijbot eerst "Too thin" (1.2.26), nu Good fit ±30 (punt 3,1 mm hoger dan Figure from rig); Shoulder op 25% Good fit ±20. Gemeten op een tussenbouw (`z128/`), door de keurder nagedraaid met de definitieve zip: Hip 18% "Good fit ... Ball moved 5.5 mm to the middle of the limb", Shoulder 25% Good fit, Hip 12% nog Too thin (keuring A4).

## Waar de zinnen vandaan komen
| Zin | Bron (GEZIEN) |
|---|---|
| Some exports come into Blender about 17 m tall | BasicMale.fbx in 4.2.23: rig schaal 0,1, mesh 17,481 hoog |
| Convert to mm made them about 17 mm | 1.2.26-log "Unit scale 0.001: the mesh now measures 17.5 mm" |
| picks the bigger size for a character on a rig, 175 mm instead of 17 mm | `betaald/schaal_rig.py`, `toetsen_schaal_rig.py` (174,8 mm, afgerond) |
| if Figure from rig places nothing on a character under 50 mm, it tells you the size and how to fix it | `rig.met_maat`, `toetsen_rig.py` (alleen bij nul gewrichten en een figuur onder 50 mm) |
| Hip and Shoulder with Axis set to 3D cursor ... middle of the limb first | `kogel_huid._naar_midden`, `toetsen_kogel_midden.py` |

**Niet beweren:** dat elk FBX-figuur nu goed gaat, dat Convert to mm altijd de goede maat kiest (bij een figuur aan een rig wint de grootste maat tussen 5 en 500 mm; een geriggede mini van 32 eenheden in een meterscene wordt 320 mm, de melding noemt de maat, keuring B8), dat de heup of schouder nu hoger zit bij Figure from rig (dat is niet veranderd; R13 deel 2), dat de gratis versie dit ook heeft, "print tested", "we printed", AI. Klanten niet mailen (de koper weet het al uit onze mail).
