# Plakkaart Click Joints Pro 1.2.25 (kapitein Click Joints, za 12 dec 2026)

**Pas plakken als 1.2.24 live staat én de e2e van commit 4566f2f6f groen is in 4.2.23, 5.2.3 en 5.3.0.** Prijzen en andere teksten niet aanraken. Eerst de hoofdchat; niets naar een winkel zonder haar.

**Waarom (geld):** wie een VRoid-figuur met rok door Figure from rig haalde, kreeg STL's zonder rok: de figuur stond in ondergoed (GEZIEN 12 dec, AvatarSample_D, Pro 1.2.24: 92% van de rokpunten verder dan 1 mm van de STL's). Dat verkoopt de droom niet en schaadt het vertrouwen. Reparatie, geen nieuwe functie uit v1.3.

## 1. De zips
| | Pro | Blendkit |
|---|---|---|
| Bestand | `click_joints_pro-1.2.25.zip` | `click_joints_pro-1.2.25-blendkit.zip` |
| Inhoud-hash | **`7f60b5b9823b646ada715caff9a89da8318488308c6890a40a07c38c18d39997`** (64 bestanden) | **`051b77155a95a88f726fe0e8485f3b55d3926f482f15f7fd0aa40c902beb4773`** (64 bestanden) |
| Manifest | `id = "click_joints"`, `name = "Click Joints Pro"`, `version = "1.2.25"` | zelfde, `id = "click_joints_pro"` |
| zip-sha256 van de klaargezette zip | `2feded110068670a4dc1a57f73f29f0edaca71adad49f541d82042ca6de4deba` | `f8822c595f4d84ee1ba8077b2315dd579f864dca0b28e4c493b161e77b15f1a3` |

- Klaargezet buiten de repo: `C:\Users\thijs\Projects\dortus-uitgaven\click-joints-pro-1.2.25\` (beide zips).
- Zelf bouwen: `bash producten/blender-gewrichten/winkel/pro-zip-vast.sh bouw 4566f2f6f 1.2.25 click_joints_pro-1.2.25.zip 7f60b5b9823b646ada715caff9a89da8318488308c6890a40a07c38c18d39997` (laatste regel `GELIJK aan de geteste zip`). De zip is gebouwd uit commit 4566f2f6f (de code van 1.2.25; deze kaart staat in een latere commit).
- Niet de uitgave-workflow gebruiken. De zip komt nooit in de repo en niet in een openbare release (besluit Thijs 15 nov).
- De gratis versie verandert niet (Thijs 12 dec: de gratis versie wordt niet slechter; het weghalen van vellen zat alleen in Pro).

## 2. Vervangingen ten opzichte van 1.2.24
- Overal `1.2.24` wordt `1.2.25` in versieregels, bestandsnamen en "is a free update". De datum wordt de dag van plakken.
- **Gumroad:** de kop `What's new in 1.2.24` wordt `What's new in 1.2.25`. Zet bovenaan in dat blok:
```
- Skirts are no longer lost. Make watertight and Figure from rig give clothing without thickness a little thickness (about 0.75 mm on a 300 mm figure), so it stays in your parts. Tested on the VRoid sample avatar: the skirt is in the STL files and all 9 joints are placed. Where the hip joints meet the skirt, the joint cuts two small notches into the front hem.
- On two other VRoid sample avatars with a dress, Make watertight now works and the dress stays in the parts, but 8 of 9 joints are placed: the neck is short there, so place the neck joint by hand.
- New choice above step 1, "Thin clothing": Add thickness (default) or Leave it out. The message at the end of Figure from rig says which one happened.
```
- **Superhive update log:** begin met `1.2.25 (<datum>): skirts are no longer lost: clothing without thickness gets a little thickness and stays in your parts (tested on the VRoid sample avatar, all 9 joints; the hip joints cut two small notches into the front hem; on two sample avatars with a dress the dress stays, the neck joint is placed by hand). New choice "Thin clothing": Add thickness or Leave it out.`
- **Superhive "New in Pro":** de kop wordt `New in Pro 1.2.25`, met als eerste regel: `Skirts stay: clothing without thickness gets a little thickness instead of being lost (tested on the VRoid sample avatar).`
- **itch.io:** `Version 1.2.25. GPL-3.0-or-later. Made by Dortus.`, zip 1.2.25 erbij, 1.2.24 verbergen.
- **BOOTH:** beide versieregels worden `Version 1.2.25` en de zip. Geen nieuwe Japanse tekst (reparatie).
- **Blendkit:** zip `click_joints_pro-1.2.25-blendkit.zip`. Zelfde tekst als Gumroad.
- **Controle na plakken:** curl op Gumroad en BOOTH, `grep -o "Version 1\.2\.25" | wc -l` (evenveel als er eerst `1.2.24` stond), `grep -o "no longer lost" | wc -l` op Gumroad (minstens 1).

## Tests (alles GEZIEN, lokaal Windows, Blender 5.3.0)
- AvatarSample_D (CC0), 300 mm, met haar, Make watertight en Figure from rig met deze code: 9 van 9, 10 delen, 59 vellen kregen 0,75 mm. Na Export STL: de rok (Bottoms, 742 punten) mediaan 0,39 mm van de STL's (1.2.24: 4,2 mm; 92% verder dan 1 mm, nu 42%, vooral waar de heupscharnieren in de rok snijden). Render van de tien STL's zelf bekeken: rok met plooien, geen pieken aan de schoenen.
- Met `bmesh.ops.solidify` in plaats van de eigen schil hingen er pieken van 100 mm onder beide schoenen (render zelf bekeken); vandaar `dun.dik_maken`.
- Dikte 1,2 mm in plaats van 0,75 mm: 7 van 9 (beide heupen vallen af). Daarom 0,75 mm.
- `e2e/toetsen_vroid_haar.py` (CI-toets op D) op de zip hierboven: 0 FOUT, 9 gewrichten, niets overgeslagen, 59 vellen 0,76 mm; eist nu dat de rok blijft en gemeld wordt, en dat de snippermelding dan geen rok noemt.
- Nieuwe toets `e2e/toetsen_dun.py` (zonder VRM, in de e2e-workflow): 0 FOUT op de zip hierboven.
- Mixamo-testfiguur zonder kleren (eigen, 170 cm naar 300 mm): geen vellen, dus de nieuwe code doet daar niets; 7 van 9 (beide heupen "too close to another joint"), precies als 1.2.24 op dezelfde figuur (7 van 9, zelfde twee heupen, zelf gedraaid).
- Geen stop met melding gebouwd (opdracht: alleen als dikte niet goed lukt): op D lukt dikte wel (9 van 9, rok in de STL's). Valt er toch een gewricht af terwijl er kleding dikte kreeg, dan zegt de eindmelding van Figure from rig: zet Thin clothing op Leave it out en probeer opnieuw.
- Keuring `keuring/2026-12-12-pro-1225.md`: eerst nee (M1 regeleinden, M2 tegenstrijdige melding, M3 cape niet getest); verwerkt, nakeuring daar onderaan.
- Paneel zelf bekeken (schermbeeld Blender 5.3.0): vak "Thin clothing (skirt, cape):" met Add thickness / Leave it out, past in de smalle zijbalk.
- CI-run 48974493866 viel om op 5.2.3 en 5.3.0 (gidstoets, D in meters): nek overgeslagen, "only a tiny ball fits here". Oorzaak: het haar dat de remesh achter tegen de nek smelt telt mee in de breedte; of de kogel 7 of 8,5 mm werd hing af van een voxelverschil van 0,0001 mm, met en zonder rokdikte gelijk bij dezelfde voxel. Fix in 4566f2f6f: nekdrempel 0,35 in plaats van 0,4 (`rig.KOGEL_MIN_DEEL_NEK`), en vellen kleiner dan ±9 mm gaan weg in plaats van dikte te krijgen. Op de zip hierboven: gidstoets 9 van 9 (nek ±20°), `toetsen_vroid_haar` 9 van 9, `toetsen_dun` 0 FOUT.
- Na de fix opnieuw D gemeten en gerenderd: 10 delen, rok (Bottoms) mediaan 0,40 mm, 60% binnen 1,2 mm; render `dortus-uitgaven/click-joints-pro-1.2.25/stl-render-D.png` (uniform grijs, voor en schuin achter) zelf bekeken: plooirok rondom, nek erin, geen pieken, twee happen in de voorzoom bij de heupen.
- AvatarSample_E en F (CC0, met jurk): in 1.2.24 mislukte Make watertight ("much smaller"); nu lukt het. Figure from rig 8 van 9 (nek: "no clean spot for a neck ball", korte nek in het hoofd), jurk (Onepice) 94% en 92% binnen 1,2 mm, mediaan 0,06 mm. Niet beweren dat E en F 9 van 9 halen.
- **Pas plakken als de e2e-run van 4566f2f6f groen is in alle drie.**

## Waar de zinnen vandaan komen
| Zin | Bron (GEZIEN) |
|---|---|
| Skirts no longer lost, skirt in the STL files | export en meting hierboven; `betaald/dun.py` |
| about 0.75 mm on a 300 mm figure | `dun.VEL_DIK` 0,25% van de langste zijde, minstens 1,5 voxel; op D 0,76 mm in de laatste toets |
| All 9 joints on the VRoid sample avatar | Figure from rig hierboven en `toetsen_vroid_haar.py` |
| Choice Add thickness / Leave it out, message at the end | `dun.teken`, `dun.tekst`, `toetsen_dun.py` (c) en (d) |

**Niet beweren:** capes (niet getest), dat elke rok of cape nu goed printbaar is (0,75 mm is dun voor FDM; niet geprint), dat de rok heel blijft bij de heupen (staat nu eerlijk in de changelog; de heupscharnieren snijden er twee happen uit), dat het voor elke VRoid werkt (getest op één avatar), "print tested", "we printed", AI. Klanten niet mailen.
