# Plakkaart Click Joints Pro 1.2.10 (Bram, 28 nov 2026, issues #410, #411, #412)

**VERVANGEN door `plak-1.2.11.md` (29 nov, #455): niet meer los plakken.** 1.2.10 en 1.2.11 gaan samen in één keer.

**Uiterlijk di 1 dec 20:00 NL plakken.** Daarna verloopt de zip (di 1 dec 22:40 NL) en moet eerst een verse e2e (deel 1).

**Plakken pas ná de plak van Pro 1.2.9 en gratis 0.1.3 (ma 30 nov), door de hoofdchat, in de laatste meter.** Het mag dezelfde avond direct erachter, of di 1 dec. Saleregels en prijzen niet aanraken.

**Waarom (geld):** de kopersreis van Iris (#404) liep bij de eerste klik drie keer vast: Shift + rechtsklik op de schouder of heup gaf "Too thin here for a ball joint", de cursor precies op de as van een laagpoly been gaf "Put the 3D cursor inside the mesh", en een mesh in meters gaf "Mesh is 2.38e+05 mm in size" (GEZIEN, `commercie/outreach/kopersreis/kopersreis-pro-iris-2026-11-28.md`). Elke ontvanger van een gratis Pro-code en elke koper zonder rig loopt hier als eerste tegenaan. Effect op verkoop: GOK; vooral minder afhakers en terugbetalingen, en de mail belooft "a ball joint at the shoulders, hips and neck", wat nu ook waar is vanaf de huid.

**Gekeurd:** code Daan ja (8/8/8, #438, voorwaarde e2e 4.2.23 groen op 560eb9b: groen, GEZIEN check-runs 28 nov 22:09 NL). Gratis 0.1.3 (tenen, #306) Daan ja (8, #326). Deze zip komt van tak `claude/blender-1.2.10`: de gekeurde tak `claude/blender-410` plus de gekeurde gratis 0.1.3 van `claude/blender-306`, zonder conflict samengevoegd (commit cd8d22d, geen eigen code erbij).

## Volgorde (stopt bij de eerste fout)
1. Eerst moet `plak-1.2.9.md` en `plak-gratis-0.1.3.md` geplakt zijn met controle ALLES GOED. Zo niet: stop.
2. Zip ophalen (deel 1), op Gumroad en Superhive de 1.2.9-zip vervangen.
3. Gumroad: blok 2a, 2b, 2c.
4. Superhive: blok 3a, 3b, 3c.
5. Controle met curl (deel 4). Daarna regel in `commercie/geplaatst.md` en een regel onderaan `berichten/bram.md`.
6. Na de plak: tak `claude/blender-1.2.10` naar main (Bram doet dat zodra de regel in geplaatst.md staat).

## 1. De zip

| | |
|---|---|
| Bestand | `click_joints_pro-1.2.10.zip` |
| Waar | e2e-run **46190992288** op tak `claude/blender-1.2.10` (commit cd8d22d), artefact `click-joints-pro-zip-e2e-5.3.0`; ingelogd te downloaden via https://github.com/thijsduinhouwer2002-coder/dortus-hq/actions/runs/46190992288 |
| Groen in | Blender 4.2.23, 5.2.3 en 5.3.0 (alle drie de e2e-jobs `success`, GEZIEN via de API 28 nov ±22:50 NL), met de nieuwe toetsen (kogel na Shift-klik, as op laagpoly, leesbare maat), de tenen-toets op Human Base Meshes (gedownload, niet overgeslagen) en `[cj-zips] klaar: 0 FOUT` |
| sha256 | `484e4ddafd7f183316fe412fbc6a089b47b535d7a7691927dc41a436bbf36bad` (GEZIEN: zelf gedownload en nagerekend, gelijk aan het .sha256-bestand in het artefact) |
| Grootte en inhoud | 184.012 bytes; `version = "1.2.10"`, `name = "Click Joints Pro"`; 51 bestanden, met `betaald/kogel_huid.py`, `betaald/leesbare_maat.py` en de tenenfix in `een_lid.py` (GEZIEN) |
| Verloopt | **di 1 dec 22:40 NL** (GitHub `expires_at` 21:40 UTC, GEZIEN) |

**Bewaartijd:** de betaalde zip blijft 3 dagen in Actions. Verloopt het artefact vóór de plak (staat in de stand onderaan): start eerst een verse e2e op de tak (skill `actions`, workflow `blender-gewrichten-e2e.yml`, ±80 minuten) en neem runnummer en sha256 van die run over.

Niet uitpakken, niet hernoemen. Superhive: nieuwe versie 1.2.10 (Blender 4.2 tot 5.3 zoals nu). Gumroad: in de Content-tab de 1.2.9-zip vervangen door deze.

## 2. Gumroad, Click Joints Pro (beschrijving)
https://duinhouwer8.gumroad.com/l/click-joints-pro

### 2a. Versieblok: vervang de regel "Version 1.2.9 (30 Nov 2026). ..." door
```
Version 1.2.10 (1 Dec 2026). Blender 4.2 or newer, tested on 4.2 LTS, 5.2 LTS and 5.3.
```
Plak je op ma 30 nov: zet "30 Nov 2026".

### 2b. Kopje "What's new in 1.2.9" met zijn regels: vervang door
```
What's new in 1.2.10
- Shoulder, Hip and Neck now work right after Shift + right click on the surface: the ball joint moves to the middle of the limb and turns along the limb, so the arm or leg comes off as its own part. Before, this said "Too thin here for a ball joint".
- Knee, Elbow and Ankle now work with the 3D cursor exactly on the axis of a clean low poly limb (Shift + S, Cursor to Selected on a loop). Before, this could say "Put the 3D cursor inside the mesh".
- A mesh in the wrong unit now shows its size in plain numbers, like "Mesh is 238,000 mm in size", instead of "2.38e+05 mm".
- A knee joint on a figure with separate toes no longer leaves small loose pieces of the toes in the body part.
- Also in 1.2.9: enabling Pro turns the free Click Joints off for you.
```

### 2c. "After you buy" en de Content-tab
Alleen de bestandsnaam: `click_joints_pro-1.2.9.zip` wordt `click_joints_pro-1.2.10.zip`. Verder niets.

## 3. Superhive, Click Joints Pro
https://superhivemarket.com/products/click-joints-pro

### 3a. Version History: nieuwe versie 1.2.10 met deze update log
```
1.2.10 (1 Dec 2026): Shoulder, Hip and Neck work right after Shift + right click on the surface (the ball moves to the middle of the limb and turns along it). Knee, Elbow and Ankle work with the cursor exactly on the axis of a low poly limb. Wrong unit sizes now read in plain numbers. Separate toes stay with the lower leg after a knee joint.
```
Plak je op ma 30 nov: zet "30 Nov 2026", net als in 2a, zodat Gumroad en Superhive dezelfde datum hebben.

### 3b. Overview: blok "New in Pro 1.2.9": vervang door
Staat de Overview inmiddels in de nieuwe volgorde (eerst wat de add-on doet, de release-notes onderaan; plakkaart van #418): dan dit blok daar onderaan neerzetten in plaats van het 1.2.9-blok.
```
New in Pro 1.2.10
Shoulder, Hip and Neck now work right after Shift + right click on the surface: the ball joint moves to the middle of the limb and turns along it, so the arm or leg comes off as its own part.
Knee, Elbow and Ankle now work with the 3D cursor exactly on the axis of a clean low poly limb.
A mesh in the wrong unit now shows its size in plain numbers, like "Mesh is 238,000 mm in size".
Separate toes stay with the lower leg after a knee joint.
Tested on Blender 4.2 LTS, 5.2 LTS and 5.3.
```

### 3c. Docs-tab en FAQ
Alleen de bestandsnaam: `click_joints_pro-1.2.9.zip` wordt `click_joints_pro-1.2.10.zip` (komt twee keer voor: Getting started en de eerste FAQ-vraag).

## 4. Controle na het plakken (curl, GEZIEN noteren)
```
curl -sL https://duinhouwer8.gumroad.com/l/click-joints-pro | grep -c "1.2.10"        # minstens 2
curl -sL https://duinhouwer8.gumroad.com/l/click-joints-pro | grep -c "click_joints_pro-1.2.9.zip"   # 0
curl -sL https://superhivemarket.com/products/click-joints-pro | grep -c "1.2.10"     # minstens 1
curl -sL https://superhivemarket.com/products/click-joints-pro/docs | grep -c "click_joints_pro-1.2.10.zip"  # minstens 1
curl -sL https://superhivemarket.com/products/click-joints-pro | grep -ci "print tested"  # 0
```
Superhive geeft soms een lege pagina of 429: na 5 minuten opnieuw.

## Waar elke zin vandaan komt
| Zin | Bron | Keuring |
|---|---|---|
| Regels 1 tot 3 (2b, 3a, 3b) | `platformen/blender/pro-1.2.10.md` op de tak; toetsen `e2e/toetsen_kogel_huid.py`, `toetsen_as_laagpoly.py`, `toetsen_maat_leesbaar.py` | Daan ja #438 (8) |
| Tenen-regel | `CHANGELOG.md` 0.1.3; toets `e2e/toetsen_tenen.py` | Daan ja #326 (8) |
| "Mesh is 238,000 mm in size" | `betaald/leesbare_maat.py`, toets `toetsen_maat_leesbaar.py` | Daan #438 deel A punt 3 |

Nergens "print tested", "we printed" of AI. "Place joint with a ball" (kan-punt 2 van Daan) staat er bewust niet in: de toets dekt alleen de presets.

## Stand
- 28 nov ±22:15 NL (Bram): kaart gemaakt, tak `claude/blender-1.2.10` gepusht, e2e 46190992288 loopt.
- 28 nov ±22:50 NL (Bram): e2e 46190992288 groen in alle drie, zip en sha256 ingevuld. Klaar om te plakken na 1.2.9 en 0.1.3.
- 29 nov ±00:20 NL (Bram): Daan ja 8 op de tekst (#450). Zijn kan 1 (datum in 3a gelijk aan 2a) en kan 2 (uiterlijk di 1 dec 20:00 bovenaan) verwerkt, plus kan 3 van de automatische keurder (3b in gewone woorden). Gemeld in `berichten/hoofdchat.md`.
