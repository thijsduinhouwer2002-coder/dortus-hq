# Plakkaart gratis Click Joints 0.1.10 (kapitein Click Joints, zo 13 dec 2026)

**Gekeurd: akkoord ja, geen moet (`keuring/2026-12-13-gratis-0110.md`). Pas plakken als de e2e van commit 97547855 groen is in 4.2.23, 5.2.3 en 5.3.0.** Prijzen en andere teksten niet aanraken. Eerst de hoofdchat; niets naar een winkel zonder haar.

**Waarom (geld):** een gratis gebruiker met een FBX uit MakeHuman (of een ander programma dat zijn figuur in Blender ongeveer 17 m hoog neerzet) drukt op Convert to mm en krijgt een figuur van 17,5 mm; daarna zegt elk gewricht "Too thin" en lijkt de add-on niet te werken. Dat is de eerste indruk van iemand die later Pro had kunnen kopen. Zelfde fout als in Pro 1.2.27 (R12), daar al hersteld.

## 1. De zips
| | Extensions-zip | Direct-zip |
|---|---|---|
| Bestand | `click_joints-0.1.10.zip` | `click_joints_direct-0.1.10.zip` |
| Klaargezet (buiten de repo) | `C:\Users\thijs\Projects\dortus-uitgaven\click-joints-0.1.10\` | zelfde map |
| Bestanden | 21 | 22 |
| Inhoud-hash (sha256 over gesorteerde regels "pad sha256", zelfde manier als 0.1.9) | `6cc9b3f9f27d0452ae0a7d26d6eb01ce4d1ab423132ae6cd47706821fc44f89b` | `86a0372892aefa955332d1c5f852305871ab71790020f7c0887ad2fd65706b9c` |
| zip-sha256 | `d46b3db672c77e9a4767cc8695a9bc2a9b67fe3713e9516a14008fb99954e387` | `561b7bf0ac72ea9b2830182d89adc52792e028deefc9dca5730e68af7e3331b3` |
| Waar naartoe | extensions.blender.org (tag-route) en Superhive Lite (als die er nog is) | dortus.com, Gumroad gratis, itch gratis, BOOTH gratis, Printables, Superhive Free |
| Pro-knoppen | geen (regels 6.1 en 6.3) | drie op slot plus "Get Pro", zoals 0.1.9 |

Gebouwd uit commit `97547855` met `e2e/maak_zip.sh gratis` en `direct` (git-inhoud met LF); beide `blender --command extension validate` geslaagd (GEZIEN, 4.2.23). De uitgave-workflow bouwt zelf opnieuw uit de tag; de inhoud-hash van de extensions-zip moet dan gelijk zijn.

**Wat er anders is dan de 0.1.9-zips** (bestand voor bestand vergeleken, GEZIEN):
- `schaal.py`: de fix (Convert to mm, mesh aan een rig: grootste maat).
- `blender_manifest.toml`: versie 0.1.10.
- `exporteer.py`, `gewricht.py`, `een_lid.py`: wijzigingen van 11 dec die al op main stonden en gekeurd zijn (`keuring/2026-12-11-kopersreis.md`, toets_zips-notitie 11 dec), maar nog niet in een gratis versie zaten. Gedrag in de gratis versie: alleen de exportmelding zegt nu "(temporary folder: save your .blend and export again to get them next to it)" als de .blend nog niet bewaard is en er geen exportmap is. De vlaggen STIL en HEEL_VLAK staan in de gratis versie nooit aan.

## 2. extensions.blender.org
Via de tag `click-joints-v0.1.10` (skill `uitbrengen`, workflow `click-joints-uitgave.yml`). De notes komen uit de sectie 0.1.10 van `CHANGELOG.md` (één regel, onder 1024 tekens):
```
Every joint "Too thin" on an FBX character? Some exports come into Blender about 17 m tall, and Convert to mm made them about 17 mm. Convert to mm now picks the bigger size for a character on a rig, so that export becomes 175 mm instead of 17 mm.
```

## 3. De andere plekken (direct-zip, naam van het bestand daar houden)
- dortus.com: `click-joints/click-joints-free.zip` in repo `dortus` vervangen.
- Gumroad gratis (https://duinhouwer8.gumroad.com/l/click-joints-free): Content, oude zip vervangen, kopers niet mailen.
- itch gratis en BOOTH gratis: de gratis zip vervangen, versieregel `0.1.10`.
- Printables: bij Other files de oude direct-zip vervangen.
- Superhive Free-variant van Click Joints Pro: direct-zip. Lite-variant (als die er nog is): extensions-zip.
- Waar een "What's new" of versieregel staat: dezelfde zin als de CHANGELOG hierboven. Geen andere tekst aanraken.
- Controle na plakken: curl op Gumroad gratis en itch, `grep -o "0\.1\.10" | wc -l` (minstens 1 waar eerst 0.1.9 stond).

## Tests (GEZIEN, lokaal Windows)
- `e2e/toetsen_schaal.py` op deze gratis zip: figuur van 17,48 m aan een rig wordt 174,8 mm (eenheidschaal 0,01), mens 1,65 m aan een rig 165 mm, ook met een Armature-modifier in plaats van een ouder (keuring kan 3, toets in een latere commit); zonder rig ongewijzigd: STL 80 mm, 32 mm en cm-model 16,5 blijven mm, 0,08 in een mm-scene wordt 80 mm. FOUTEN [] op 4.2.23 en 5.3.0.
- Zijn BasicMale.fbx (MakeHuman, staat bij Thijs) met deze gratis zip in 5.3.0, Convert to mm: "Unit scale 0.01: the mesh now measures 174.8 mm (was 1.748e+04 mm)". Met 0.1.9 (zelfde schaal.py als Pro 1.2.26): 17,5 mm.
- `e2e/toets_zips.py` met de nieuwe sha-lijst: 0 FOUT (gratis zip uit de git-inhoud, Pro 1.2.27-zip).

## Waar de zinnen vandaan komen
| Zin | Bron (GEZIEN) |
|---|---|
| Some exports come into Blender about 17 m tall | BasicMale.fbx: rig schaal 0,1, mesh 17,481 hoog |
| Convert to mm made them about 17 mm | Pro 1.2.26 en gratis 0.1.9 (zelfde schaal.py): "Unit scale 0.001: the mesh now measures 17.5 mm" |
| picks the bigger size for a character on a rig, 175 mm instead of 17 mm | `schaal.beste_keuze` met `met_rig`, `toetsen_schaal.py` (174,8 mm) |

**Niet beweren:** dat elk FBX-figuur nu goed gaat, dat Convert to mm altijd de goede maat kiest (bij een mesh aan een rig wint de grootste maat tussen 5 en 500 mm; een geriggede mini van 32 eenheden in een meterscene wordt 320 mm, de melding noemt de maat), "print tested", AI. Gebruikers niet mailen.
