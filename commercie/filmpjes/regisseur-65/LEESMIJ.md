# Regisseur 65: Pro-Short "Can this dog become a poseable print?" (hond, vr 4 dec 2026), IN WERK

Geen open regisseur-issue. Pro-Shorts staan klaar t/m do 10 dec (64, Daan ja #845). Deze is voor de Pro-plek vr 11 dec, $19.
Waarom een hond: na acht Shorts met een mensfiguur (robot, tekenpop) een nieuw beeld, met dezelfde knop. Effect op weergaven: GOK.

## Wat werkt (GEZIEN)
- `../studio/figuur_hond.py`: gestileerde hond, helemaal door ons gemaakt met ovale vormen (geen download, geen AI-model, geen bekend figuur), rig met gewone namen (voorpoten upper_arm/forearm/hand, achterpoten thigh/shin/foot, spine, neck, head), Limit Rotation 0 tot 120 graden op onderpoten. Keuze `laad_figuur("hond")` in `figuur_laden.py`.
- `proef_hond.py` (zonder interface, Blender 5.3.0, Pro 1.2.12 van main): eerste versie 4 scharnieren en 0 kogels (bovenpoten te kort onder de romp); na romp 14 mm hoger 8 gewrichten; na nekbot hoger 9.
- Echte opname `neem_op.sh` (interface onder Xvfb 1080x1920, echte muis, instellingen van 64): `film.json` 9 gewrichten, 10 delen, rechterelleboog (voorpoot) stop 120,0 uit de rig, bij de stop 119,8, rood 137,3 (11 vlakken), pose hond_poot (nieuw in `regisseur-29/poses7.py`) met 0 botsingen, vangnet leeg.

## Waarom nog niet aangeboden (eigen keuring, `proef-r1-strook.jpg`)
1. De hond bleef grijs: de kleurstap van de robot werkt niet op dit figuur. Al aangepast: `verloop8.py` geeft de hond nu hout en messing zoals de tekenpop (een houten speelgoedhond). Nog opnieuw opnemen.
2. De uitsnedes in `plan65.json` komen van 64 (staande pop): de kop valt buiten het eerste beeld en bij de elleboog staat de romp in beeld, niet de poot. Hond is breed: uitsnedes breder en lager, eerst losse beelden uit de opname bekijken.
3. Pose "poot geven" leest niet: voorpoot verder naar voren (schouder ±-60, elleboog ±100) en de opgetilde poot aan de kant van de camera.
4. Daarna: ffprobe (30/1, 0 stappen buiten 1/30 s), geluid_check, 10 beelden zelf bekijken, keuring Daan.
