# Plakkaart Click Joints Pro 1.2.26 (kapitein Click Joints, za 12 dec 2026)

**Klaar om te plakken: e2e van commit 3597aa68 groen in 4.2.23, 5.2.3 en 5.3.0 (run 49022302349, curl GEZIEN 12 dec), nakeuring ja (`keuring/2026-12-12-pro-1226.md`).** Prijzen en andere teksten niet aanraken. Eerst de hoofdchat; niets naar een winkel zonder haar.

**Waarom (geld):** wie zijn avatar twee keer in de scène heeft (bijvoorbeeld een kopie om de kleuren te bewaren, zoals recept-video deed), kreeg met Pro 1.2.25 toch weer een figuur zonder rok: de kopie op dezelfde rig ging mee in Make watertight en de rok kreeg geen dikte (GEZIEN 12 dec, AvatarSample_D: 0 vellen met dikte, 37% van de rokpunten binnen 1,2 mm; zonder kopie 48 vellen en 62%). Reparatie, geen nieuwe functie uit v1.3.

## 1. De zips
| | Pro | Blendkit |
|---|---|---|
| Bestand | `click_joints_pro-1.2.26.zip` | `click_joints_pro-1.2.26-blendkit.zip` |
| Inhoud-hash | **`8275021117919e2d4f7f2e0c10d60827fe24de2fc0e2f08c4a8f02bb12bb568e`** (65 bestanden) | **`0600454faac41ae802551edc1980702fdd1069ce959d156c55df1aed0db78440`** (65 bestanden) |
| Manifest | `id = "click_joints"`, `name = "Click Joints Pro"`, `version = "1.2.26"` | zelfde, `id = "click_joints_pro"` |
| zip-sha256 van de klaargezette zip | `86a64452a7efa32e1dae4e1ecb63cb1054708bea0304c1b6cfb027246900743d` | `1c527e2bcba297e8cd4f91c9e41bfd9e3711f318f508fd1ccdee74cc8883d9ca` |

- Klaargezet buiten de repo: `C:\Users\thijs\Projects\dortus-uitgaven\click-joints-pro-1.2.26\` (beide zips).
- Zelf bouwen: `bash producten/blender-gewrichten/winkel/pro-zip-vast.sh bouw 3597aa68 1.2.26 click_joints_pro-1.2.26.zip 8275021117919e2d4f7f2e0c10d60827fe24de2fc0e2f08c4a8f02bb12bb568e` (laatste regel `GELIJK aan de geteste zip`). De zip is gebouwd uit commit 3597aa68; deze kaart staat in een latere commit.
- Niet de uitgave-workflow gebruiken. De zip komt nooit in de repo en niet in een openbare release (besluit Thijs 15 nov).
- De gratis versie verandert niet.

## 2. Vervangingen ten opzichte van 1.2.25
- Overal `1.2.25` wordt `1.2.26` in versieregels, bestandsnamen en "is a free update". De datum wordt de dag van plakken.
- **Gumroad:** de kop `What's new in 1.2.25` wordt `What's new in 1.2.26`. Zet bovenaan in dat blok (de regels van 1.2.25 blijven eronder):
```
- Skirt missing because your avatar was in the scene twice? Make watertight now skips an exact copy that sits in the same spot and pose, so the skirt keeps its thickness. The message names the copy it skipped.
```
- **Superhive update log:** begin met `1.2.26 (<datum>): skirt missing because your avatar was in the scene twice? Make watertight now skips an exact copy in the same spot and pose, so the skirt keeps its thickness, and names the copy it skipped.`
- **Superhive "New in Pro":** de kop wordt `New in Pro 1.2.26`; de regels van 1.2.25 blijven staan.
- **itch.io:** `Version 1.2.26. GPL-3.0-or-later. Made by Dortus.`, zip 1.2.26 erbij, 1.2.25 verbergen.
- **BOOTH:** beide versieregels worden `Version 1.2.26` en de zip. Geen nieuwe Japanse tekst (reparatie).
- **Blendkit:** zip `click_joints_pro-1.2.26-blendkit.zip`. Zelfde tekst als Gumroad.
- **Controle na plakken:** curl op Gumroad en BOOTH, `grep -o "Version 1\.2\.26" | wc -l` (evenveel als er eerst `1.2.25` stond), `grep -o "skips an exact copy" | wc -l` op Gumroad (minstens 1).

## Tests (alles GEZIEN, lokaal Windows, Blender 5.3.0)
- AvatarSample_D (CC0), 300 mm, met drie zichtbare kopieën (Body, Face, Hair) op dezelfde rig, alleen Make watertight. Pro 1.2.25: "from Body + 5 parts", 0 vellen met dikte, 374 snippers weg, rok 37% binnen 1,2 mm (mediaan 1,72 mm). Met deze code: 3 kopieën overgeslagen (`cj_dubbel`), 48 vellen met dikte, rok 62% binnen 1,2 mm (mediaan 0,37 mm), 384666 vlakken (op de definitieve zip 384668: de remesh verschilt per run een paar vlakken), net als zonder kopie (384666). 
- `e2e/toetsen_dun.py` met nieuwe eis (f), zonder VRM: op deze code 0 FOUT; op de 1.2.25-zip 3 FOUT (kopie niet overgeslagen, melding "rokfiguur + 1 part", geen regel over de kopie). Let op: in die kleine toets houdt ook 1.2.25 de rok; het wegvallen zelf is alleen op D gezien.
- `e2e/toetsen_reis_vroid.py` (gids, D in meters) op deze code: 9 van 9, 0 FOUT. `e2e/toetsen_vroid_haar.py`: 9 van 9, 0 FOUT.
- Meldingen: Make watertight zegt "... from Body + 2 parts, 3 duplicate meshes skipped (namen)"; het Pro-paneel op de kopie "Skipped 3 duplicate meshes".
- Hoe "dubbel" wordt bepaald: zelfde aantal punten, zelfde doos en zelfde zwaartepunt in de wereld (afgerond op 0,001% van de grootte), na modifiers en pose. Een kopie die verschoven of anders gepost is, telt niet als dubbel en gaat mee zoals vroeger.
- Keuring `keuring/2026-12-12-pro-1226.md`: eerst nee (M1: tekst beloofde de naam van de kopie terwijl Make watertight alleen een aantal gaf, en zei niet "zelfde plek"; M2: de melding kon een oude stand van een vorige run tonen). Verwerkt in 3597aa68: code naar `betaald/dubbel.py`, namen in de Make watertight-melding, namen alleen van dit moment en daarna gewist, Figure from rig rekent de tekst na het samenvoegen; toets (f) eist geen oude stand. Klanttekst zonder "rig", met "exact copy in the same spot and pose".
- Na de keuring opnieuw, op de definitieve code (GEZIEN): `toetsen_dun` 0 FOUT; D met kopieën, Make watertight: "Watertight copy Body_gesloten made (384666 faces) from Body + 2 parts, 3 duplicate meshes skipped (ORIG_Face, ORIG_Body, ORIG_Hair001)", rok 62% binnen 1,2 mm; Figure from rig direct op D met kopieën: "one mesh from Body + 2 parts, 3 duplicate meshes skipped (...)", 48 vellen met dikte, de namen één keer. Gids en vroid_haar 9 van 9.
- Bekend en niet nieuw (R11): Figure from rig direct op D zonder eerst Make watertight geeft 8 van 9 (nek), ook in 1.2.25 en ook zonder kopie. Niet beweren dat dat pad 9 van 9 haalt.
- **Pas plakken als de e2e-run van 3597aa68 groen is in alle drie.**

## Waar de zinnen vandaan komen
| Zin | Bron (GEZIEN) |
|---|---|
| Make watertight skips the copy, the skirt keeps its thickness | meting op D hierboven; `dubbel.dubbel_weg` |
| The message names the copy it skipped | `dubbel.delen_tekst`, `toetsen_dun.py` (f), melding op D hierboven |
| exact copy in the same spot and pose | `dubbel.vorm_sleutel`: aantal punten, doos en zwaartepunt na modifiers en pose |

**Niet beweren:** dat een verschoven of geposeerde kopie wordt overgeslagen (alleen precies dezelfde vorm op dezelfde plek), dat elke rok nu goed printbaar is, "print tested", "we printed", AI. Klanten niet mailen.
