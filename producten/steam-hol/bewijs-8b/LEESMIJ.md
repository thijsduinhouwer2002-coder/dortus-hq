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
