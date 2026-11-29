# Bewijs Hol 2.0 punt 8b: opwaarderen en Gloop groeien (Olaf, #462, 29 nov)

Alleen op tak `hol2-proef`. Linux onder Xvfb, Godot 4.3 met OpenGL, beelden als png per beeld, `film=3 zaad=7 hoogte=168` (tuin en 3 verdiepingen). Log `film-8b.log`, 0 SCRIPT ERROR (GEZIEN).

- `niveau-1-2-3-1x.png` (ware maat, geen les, geen rand) en `niveau-1-2-3-4x.png`: op verdieping 1 drie valluiken, links naar rechts niveau 1, 2, 3; op verdieping 2 drie stekelputten zo (Daan #481 moet 1). Niveau 2: twee zilveren stipjes van 2 x 2 spelpx boven de val, niveau 3: drie gouden en een gouden randje langs de vloer. Elk stipje heeft een donker schaduwpixel eronder. `hol-3s-1x.png` is de hele strook.
- `bordje-opwaarderen-4x.png`: klik op een val: hetzelfde bordje met de val, de stipjes van het volgende niveau en de prijs (40).
- `plus-boven-troon-4x.png`: zodra je Gloop kunt laten groeien knippert een gouden plusje boven de troon (Daan #481 kan).
- `bordje-gloop-4x.png`: klik op de troon: bordje met Gloop, een pijl omhoog en 100.
- `gloop-groeit-2x.png`: vier beelden (14,7 s, 15,2 s, 15,4 s, 16,7 s): bordje open, klik met gouden flits, Gloop springt en is daarna 22 in plaats van 20 spelpx.
- `film-8b-20s-1920x168.mp4`: alles achter elkaar (20 s).

Zelf bekeken (skill kijken): op 1x houd ik niveau 1, 2 en 3 uit elkaar aan het aantal en de kleur van de stipjes, ook bij de stekels. Zwak: zilveren stipjes zonder rand lezen op 2x even als oogjes; het gouden randje van niveau 3 zie je op 1x amper (de gouden stipjes doen het werk); Gloop van 20 naar 22 is klein, het sprongetje maakt het zichtbaar; het Gloop-icoon in het bordje is een groene vlek met pijl. Les "Click a trap to make it stronger." en het doel "UPGRADE A TRAP: 40" staan in de toets, niet in deze film (film begint na de les).
Toetsen: `toets_hol2` 0 FOUT met 15 nieuwe regels voor 8b; de 11 van main 0 FOUT; `film=2` 0 SCRIPT ERROR (GEZIEN).
Tempo: `platformen/steam/data/hol2-8b/LEESMIJ.md`.

## #499 (29 nov): sterretjes in plaats van oogjes, Gloop 45 / 65 / 85

Daan #490 kan 1: de twee zilveren stipjes van niveau 2 lazen als oogjes. Nu twee sterretjes: een kruisje van 3 x 3 spelpx met een lichte kern, zilverblauw (170, 196, 236; was 214, 222, 232 zonder blauw), 1 spelpx verder uit elkaar dan eerst (gat 3, was 2), met een schaduwpixel onder de kern. Niveau 3 (drie gouden) is niet veranderd. Het bordje bij een val laat dezelfde sterretjes zien.
- `sterretjes-niveau-1-2-3-1x.png` (ware maat) en `...-2x.png`: verdieping 1 valluik niveau 1, 2, 3; verdieping 2 stekelput zo. `oogjes-oud-niveau-1-2-3-2x.png` is hetzelfde beeld van vóór de wijziging; `oud-boven-nieuw-onder-8x.png` de stipjes van dichtbij.
- Blinde lezer (los, wist niets van het ontwerp; GEZIEN): nieuw "vonkjes" of "glinstering", "nee, lijken meer op glinsteringen of kruisjes dan op ogen"; het oude beeld "ja, lezen als twee oogjes". Rang las hij goed: niets, twee witte, drie gele; sterkste de val met drie gele. Hij koos het nieuwe als duidelijkst "deze val is beter gemaakt".
- Gemaakt met `film=3 zaad=7 hoogte=168 schaal=1` onder Xvfb, beeld 40 (3,3 s), 0 SCRIPT ERROR (GEZIEN). Het bordje van Gloop zegt nu 45 in plaats van 100 (prijzen: `platformen/steam/data/hol2-8b/LEESMIJ.md`).

## Les en doel gelijk bij verdieping 3 (#499, Daan #503 moet 1), zo 29 nov
- Eerst zei de les "Click a trap to make it stronger." terwijl het doel bovenin "GROW GLOOP: 45" zei (Gloop groei 1 is sinds #499 goedkoper dan de eerste opwaardering). Op hoogte 168 met vier verdiepingen zei het doel zelfs "38/80 HATS: DIG DEEPER" (GEZIEN in `les3.log` vóór de wijziging).
- Nu: zolang de les staat (30 s, of tot de eerste opwaardering) zegt het doel "UPGRADE A TRAP: <prijs>" met de prijs van dezelfde val die de les aanwijst. Daarna weer het goedkoopste (Gloop 45). Code: `lus.les_op_actief()` en de eerste regels van `lus.doel()`; `lus_teken` gebruikt dezelfde grens.
- `les-en-doel-verdieping3-1x.png` (ware maat 1920 x 168) en de twee helften op 2x: links de les met het gouden kader om het valluik op verdieping 1, rechts bovenin het doel "UPGRADE A TRAP: 40". Gemaakt met `film=3 les3=1 zaad=7 hoogte=168 schaal=1`, beeld 40, 0 SCRIPT ERROR (GEZIEN).
- Zelf bekeken: les en doel wijzen nu naar hetzelfde. Wat blijft: het kleine plusje boven de troon (Gloop kan groeien) staat er ook; dat is een teken, geen tekst, en het doel noemt Gloop pas na de les.
- Toetsen: `toets_hol2` 0 FOUT met twee nieuwe regels (doel volgt de les; na 30 s weer Gloop 45), de 11 van main 0 FOUT (Linux, Godot 4.3, GEZIEN).
