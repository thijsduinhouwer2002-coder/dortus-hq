# Shorts-sjabloon Click Joints Pro (17 dec 2026)

Eén vaste formule. Per Short wissel je alleen het figuur (de Pro-delen) en de vier zinnen in `figuren/<naam>.json`.

## Maken
1. Figuur door Pro: `bash pro_run.sh <model.blend|glb> <hoogte_mm> <naam>` (Pro 1.2.30, Figure from rig, lege Blender-instellingen, via het Blender-slot). De uitslag staat in `dortus-lokaal/sjabloon/pro/<naam>-<hoogte>.json`: gewrichten, bereik, overgeslagen.
2. Delen als STL: `blender -b --factory-startup --python pro_delen.py -- <pro.blend> <stlmap>`.
3. Zinnen invullen in `figuren/<naam>.json`. Gebruik alleen feiten uit die json: het aantal delen, de hoogte en de soort gewricht met het bereik.
4. `python maak_short.py figuren/<naam>.json proef` geeft 5 losse beelden. Zonder `proef` krijg je de hele Short, plus `yt.txt` en `tiktok.txt`.
5. Kijken: `bash controle.sh <mp4> <map> <cleave.jpg>` maakt een storyboard op 4 bps, het eerste beeld naast Cleave, freezedetect en het pixelverschil per 0,25 s.

## Wat vastligt
- **Studio:** de werkplaats van Codex (`organisatie/codex/winkelbeelden/animatiestudio/studio.py`): werkbank, snijmat, draaischijf, planken met filament. De studio wordt geschaald naar het figuur.
- **Hook (zin 1, minstens 2 s):** beeld 1 en 2 grijs, daarna kleur. Binnen 0,65 s schieten de delen uit elkaar en remmen ze zacht af (tempo van Cleave, zie Codex `onderzoek.md`). De schijf zwaait. Bovenin staat de hooktekst op een papieren kaart, met probleem plus personage.
- **Stap (zin 2, minstens 3,2 s):** de delen gaan terug in elkaar. Op elk gewricht dat Pro zette verschijnt een witte knop. Die staat op de plek waar twee delen elkaar echt raken, gemeten uit de STL's. Bovenin staat het kaartje "Click Joints Pro: Figure from rig".
- **Los (zin 3, minstens 3 s):** de delen schieten los langs hun gewricht.
- **Eind (zin 4 plus 1,6 s):** de delen gaan nog iets verder open en de schijf draait door. Bovenin staat de uitkomst ("9 PARTS · 30 CM").
- **Camera:** vast kader op de stand die het verst uit elkaar staat. Het hele figuur is altijd in beeld, zonder close-ups, dus je ziet geen rafelige kraag of gaatjes. Het figuur draait altijd en staat nooit stil.
- **Tekst:** kaarten alleen in de bovenste band, ondertitels alleen onderin, boven de werkbank. Een ondertitel is precies de gesproken zin.
- **Stem:** Kokoro am_michael (besluit 8 dec). Er is geen muziek. De duur is 13 tot 20 s.

## Stand 17 dec, 19:40 NL: keuring 1 is nee (S1 5/4/4, S2 4/3/3, S3 6/5/5), zie `keuring-1.md`
De feiten, de teksten, de licenties en `controle.sh` mogen blijven. Het beeld moet anders. De mp4's staan niet in git maar in `dortus-lokaal/sjabloon/mp4/`. Volgende stap, in deze volgorde:
1. Camera strakker op het figuur. Nu vult het figuur 40 tot 45% van de hoogte, bij Cleave is dat 70 tot 80%.
2. Elke 1,5 s een zichtbare actie. Het eind is een pose waarin elk gewricht dat Pro zette echt buigt, binnen het bereik uit de json. Dat lost de belofte uit de hook in.
3. De hook begint met de voorkant en noemt het personage: "This 30 cm anime girl can't even wave".
4. Per Short een andere beginhoek, pose of achtergrond, zodat het niet drie keer hetzelfde filmpje is.
5. De ridder (S2) valt af. Zijn elleboog en knie zitten bij pols en enkel. Neem een figuur dat in 1 s herkenbaar is, zoals de mech.
