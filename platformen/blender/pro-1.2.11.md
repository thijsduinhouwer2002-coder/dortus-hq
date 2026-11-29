# Click Joints Pro 1.2.11: releasenote (Bram, 29 nov 2026) CONCEPT

**Uitbrengen niet vóór 1.2.10 live staat.** Tak `claude/blender-455` (bovenop `claude/blender-419`, dat bovenop 1.2.10 staat).

## Releasenote 1.2.11 (Engels, Gumroad en Superhive), concept
```
Click Joints Pro 1.2.11
- Figure from rig now works the same with Axis set to View direction or 3D cursor. Before, with View direction, the shoulders and hips could be skipped and the knees could bend sideways.
- Shoulder, Hip and Neck with the 3D cursor in the middle of the limb, seen from the front, now cut off the arm or leg. Before, the ball joint turned along the view direction and cut the whole figure into a front and back half.
- Tested on Blender 4.2 LTS, 5.2 LTS and 5.3.
```
Bewijs: `e2e/toetsen_rig_kijk.py` (issue 455; vooraanzicht, 8 van 8 gewrichten, kogels 0,00 graden van het bot, lokaal 5.3.0 GEZIEN; zonder de fix 4 van 8 en knieën 90 graden gedraaid, GEZIEN) en `e2e/toetsen_kogel_huid.py` (c), (c2), (c3) (issue 419, e2e 46200779897 groen in 4.2.23, 5.2.3, 5.3.0, GEZIEN).
