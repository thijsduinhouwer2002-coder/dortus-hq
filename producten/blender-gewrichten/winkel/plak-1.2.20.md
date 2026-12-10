# Plakkaart Click Joints Pro 1.2.20 (SCHARNIER, wo 9 dec 2026)

**VERVANGEN door `plak-1.2.21.md` (10 dec): deze kaart niet meer plakken.**

**Pas plakken na een ja op deze kaart.** De e2e is groen (zie onderaan).

**Bouwt voort op `plak-1.2.19.md`** (live: GEZIEN met curl op 9 dec, Gumroad 2 keer en BOOTH 8 keer "Version 1.2.19"; die kaart staat op tak `place-hinge-weigert`, commit 4ea8b00c, niet op main). 1.2.20 = alles van 1.2.19 plus één reparatie aan Place hinge. Werkwijze: loop de winkels zoals in `plak-1.2.19.md`, met de vervangingen hieronder. Prijzen en andere teksten niet aanraken.

**Waarom (geld):** na de knie (1.2.19) weigerde Place hinge met View direction nog de elleboog van een gewone mensfiguur, omdat die in de ruststand al gebogen staat. Een avatar met gebogen ellebogen is gewoon (MakeHuman, VRoid). Effect op verkoop: GOK.

## 1. De zip
| | |
|---|---|
| Bestand | `click_joints_pro-1.2.20.zip` |
| Commit | `d9e0a114c4eda9410802781450b01da18a522db7` (tak `place-hinge-elleboog` en `claude/blender-place-hinge-elleboog`, NIET op main). Bouwt op 466f4585 (1.2.19) |
| Inhoud-hash | **`df5764b144371f6fc7fe2072bec5217e5aa70085b7ebfd75a6963dddd850a79e`** (60 bestanden, GEZIEN; zelfde rekenwijze als `pro-zip-vast.sh inhoud`, die op 466f4585 precies 8ecc8346 van 1.2.19 gaf) |
| Manifest | `id = "click_joints"`, `name = "Click Joints Pro"`, `version = "1.2.20"` (GEZIEN). Bestanden met LF uit git, `betaald/` zit erin, nieuw bestand `betaald/scharnier_buig.py` |
| Getest | e2e run 48214966511 op d9e0a114 groen in 4.2.23, 5.2.3 en 5.3.0 (GEZIEN, Actions-API). Lokaal Blender 4.2.23 op deze zip: zie onderaan |

**Niet de uitgave-workflow gebruiken:** `click-joints-pro-uitgave.yml` eist een e2e-run van main, en d9e0a114 staat niet op main.

**Zo kom je eraan:** `bash producten/blender-gewrichten/winkel/pro-zip-vast.sh bouw d9e0a114c4eda9410802781450b01da18a522db7 1.2.20 click_joints_pro-1.2.20.zip df5764b144371f6fc7fe2072bec5217e5aa70085b7ebfd75a6963dddd850a79e`. De laatste regel moet `GELIJK aan de geteste zip` zijn. Of het artefact `click-joints-pro-zip-e2e-5.3.0` van run 48214966511. De zip komt nooit in de repo en niet in een openbare release (besluit Thijs 15 nov).

## 2. Vervangingen ten opzichte van plak-1.2.19.md
- Overal `1.2.19` wordt `1.2.20` in versieregels, bestandsnamen en "is a free update". De datum wordt de dag van plakken.
- **Gumroad:** de kop `What's new in 1.2.19` wordt `What's new in 1.2.20`. Zet als eerste regel in dat blok (de regel van 1.2.19 blijft eronder staan, zonder de zin "An elbow can still be refused."):
```
- Place hinge with View direction on a limb that is already bent, like an elbow that is bent in the rest pose: the hinge is now placed along the limb axis taken from the mesh, and the message says so. Tested on a MakeHuman figure at 300 mm (elbow bent 47 degrees) in Blender 4.2, 5.2 and 5.3. If it still does not fit, the message tells you what to try.
```
- **Superhive update log:** begin met `1.2.20 (<datum>): Place hinge with View direction now also places a hinge on a limb that is already bent (an elbow bent in the rest pose), using the limb axis from the mesh (MakeHuman figure, 300 mm, Blender 4.2, 5.2 and 5.3).` Haal bij de regel van 1.2.19 het stuk `; an elbow can still be refused` weg.
- **Superhive "New in Pro":** de kop wordt `New in Pro 1.2.20`, met als eerste regel: `Place hinge: you can now place a hinge on a limb that is already bent, like an elbow in the rest pose (tested on a MakeHuman figure at 300 mm).` Bij de regel van 1.2.19 het stuk `; an elbow can still be refused` weghalen.
- **itch.io:** `Version 1.2.20. GPL-3.0-or-later. Made by Dortus.`, zip 1.2.20 erbij, 1.2.19 verbergen.
- **BOOTH:** beide versieregels worden `Version 1.2.20`. Nieuw, onder de zin van 1.2.19 (en in die zin het laatste deel 「肘ではまだ断られることがあります。」 weghalen):
```
Version 1.2.20：View direction で Place hinge を使うとき、すでに曲がっている部位（たとえば基本ポーズで曲がった肘）にも、メッシュの形から求めた部位の軸でヒンジを配置するようになりました。そのことはメッセージで知らせます。MakeHuman のフィギュア（高さ300 mm、肘は47度曲がった状態）、Blender 4.2・5.2・5.3でテスト。
```
  (Japans van SCHARNIER: de keurder kijkt het extra na. Twijfel: alleen de versieregels veranderen.)
- **Blendkit:** `bash producten/blender-gewrichten/winkel/blendkit-zip.sh click_joints_pro-1.2.20-blendkit.zip`, verwacht inhoud-hash `09263b0038018771eee89b9ea6556abdd1e6203f214133b897eca727156d60a6` (60 bestanden, GEZIEN eigen bouw; dezelfde bouwwijze gaf voor 1.2.19 precies a2c45605).
- **Controle:** dezelfde curl-regels als bij 1.2.19 met `1\.2\.20`, plus `grep -o "already bent" | wc -l` op Gumroad (minstens 1).

## Waar de nieuwe zin vandaan komt
| Zin | Bron (GEZIEN) |
|---|---|
| Gebogen lid geplaatst, as uit de mesh, melding zegt het | `betaald/scharnier_buig.py`, commits 66df33dc, 8a96aa65, 8968b8b2, db617895, d9e0a114. Toets `e2e/toetsen_mens_buig.py` (MakeHuman 300 mm, linkerelleboog 47 graden gebogen): faalde op 1.2.19 (geweigerd), slaagt op 1.2.20 (geplaatst, bereik 135,23, lidas 0,1 graden van de looprichting) |
| Getest in 4.2, 5.2 en 5.3 | e2e run 48214966511 (d9e0a114): groen in alle drie, met de stap toetsen_mens_buig |
| "If it still does not fit, the message tells you what to try" | `scharnier_buig.MELDING_BUIG` (kijk langs de buigas, cursor in het midden; anders verder het lid in) en de TIP bij "overlap before they move". Toets `e2e/toetsen_place_buig.py` (scherp geknikte buis) |
| Keuring | aparte keurder: 66df33dc ja na nakeuring; 8968b8b2, db617895 en d9e0a114 ja op voorwaarde dat run 48214966511 groen is (bericht kapitein 9 dec); die is groen |

**Niet beweren:** Rigify is voor de elleboog niet getest (alleen de knie, voor een meting van het verlies). Niet getest op VRoid. Nergens "print tested", "we printed" of AI. Klanten niet mailen.

## e2e
- Run **48214966511** (commit d9e0a114): **groen in 4.2.23, 5.2.3 en 5.3.0** (GEZIEN, Actions-API, wo 9 dec ±04:40 NL).
- Eerder: 48200664687 (8a96aa65) rood in 4.2.23 op toetsen_mens_buig (overlap na de Exact-snede, alleen op Linux); opgelost met de volgende kandidaat (8968b8b2, run 48206155148 groen in alle drie). 48214743609 (db617895) rood door een plakfout in de toets, hersteld in d9e0a114.
- Lokaal Blender 4.2.23 (Windows) op precies deze zip (inhoud df5764b1), wo 9 dec: `toetsen_place_buig` KLAAR 0 FOUT (ook toets (c): herstart na overlap met verlies._Stil, geplaatst na 2 beweegproeven) en `toetsen_mens_buig` KLAAR 0 FOUT (geplaatst, 135,23). Toets (c) op 8968b8b2 (zonder de reparatie van db617895): 1 FOUT, AttributeError '_Stil' object has no attribute 'execute' (GEZIEN).
