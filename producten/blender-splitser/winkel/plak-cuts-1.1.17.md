# Plakkaart: Click Cuts 1.1.17 op Gumroad, itch.io, BOOTH en de hulppagina (Productbouwer, za 5 dec 2026, issue #923)

Waarom (geld): de gebruikerstest (#923) vond twee fouten die een koper raken. Een glTF/GLB-model (veel VRoid-, game- en scanmodellen) werd als open gezien en grover gesneden, en een helm van één laag (game-asset) kwam eruit als schil van ±0,9 mm terwijl Check groen zei. Beide zijn in 1.1.17 gerepareerd. Gekeurd: Daan #935, nakeuring Lotte #939 ja. e2e run 47533356821 op 02b1378 groen in 4.2.23 en 5.3.0 (GEZIEN).
Geen klantmail (gaat onder de naam van Thijs). Prijzen, titel en beelden blijven.

## 1. Zip bouwen (één keer, in een kloon van dortus-hq)
```
bash producten/blender-splitser/winkel/cuts-zip-vast.sh bouw 02b1378 gumroad click_cuts-1.1.17.zip 5d049d26bdeeb8e524fb27febab53f8866ade951cb76c81d502eb0880b7e10bb
```
Laatste regel moet `GELIJK aan de geteste zip` zijn (33 bestanden, `version = "1.1.17"`). GEZIEN za 5 dec 16:35: drie keer gebouwd (uit 02b1378 en uit main ce1af49), alle drie GELIJK, ±112 kB.

## 2. Gumroad (Click Cuts, tab Content)
1. Oude `click_cuts-1.1.16.zip` eruit, `click_cuts-1.1.17.zip` erop.
2. Installatiezin: `click_cuts-1.1.16.zip` wordt `click_cuts-1.1.17.zip`.
3. Bovenaan, boven "What's new in 1.1.16", dit blok (letterlijk uit `CHANGELOG.md` 1.1.17):

> **What's new in 1.1.17**
> - Fixed: glTF and GLB files come in split at every texture seam, and some OBJ or FBX exports do too, so Click Cuts took a closed model for an open one and split a rougher voxel copy. Split to fit now joins those seams first and says "Seams joined, the model keeps its detail": every face of your model stays.
> - Fixed: a model that is one layer of faces with openings, like many game helmets, became a skin of about one voxel thin (0.9 mm on our test helmet) and Check still showed green. Split to fit now first gives such a surface a 2 mm wall on the inside, then makes the closed copy, and says "Open surface made 2 mm thick".
> - Fixed: Cut piece gave a Python error when the cut box caught nothing of the part. It now refuses with a message.
> - Better: each note under More settings shows once, instead of the same line for every spot on a cut.

## 3. itch.io (https://thijs-dortus.itch.io/click-cuts)
Zip erbij, `click_cuts-1.1.16.zip` verbergen (niet wissen), tekst `Version 1.1.16` wordt `Version 1.1.17`.

## 4. BOOTH (items/9304014)
Zip `click_cuts-1.1.17.zip` erop, 1.1.16 uitvinken (niet verwijderen). 更新情報: `Version 1.1.17`. Onderaan de beschrijving: `Version 1.1.16。` wordt `Version 1.1.17。`. Verder niets.

## 5. Hulppagina dortus.com/click-cuts/
Tak `claude/click-cuts-hulp-1.1.17` in de repo dortus (69350d2) samenvoegen: alleen de zipnaam (twee keer) en `softwareVersion` naar 1.1.17. `controleer_hulppagina.py` OK.

## Bron per zin
| Zin | Bron |
|---|---|
| What's new 1.1.17 | `CHANGELOG.md` 1.1.17, laatst gewijzigd in cb97a0a, gekeurd in #935 en #939; de wand komt er alleen als die echt materiaal toevoegt (02b1378), dat valt binnen "such a surface" |
| 0.9 mm | gebruikerstest DamagedHelmet, `gebruikerstest-2026-12-05.md` (GEZIEN) |
| zipnaam en versie | `blender_manifest.toml` r. 3 in 02b1378: `version = "1.1.17"` |

## Controle (hoofdchat, met curl)
1. itch.io en dortus.com/click-cuts/: `click_cuts-1.1.17` staat er, `1.1.16`/`1.1.15` niet meer.
2. BOOTH `items/9304014.json`: `Version 1.1.17`.
