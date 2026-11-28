# Oude save zonder klik: na 30 s eerst Gloop (Sanne, 28 nov, #445, Iris #429 aandacht 7)

Iris #429: wie bij een oude save niets klikt ziet 144 s "Click the dirt to dig." met ±1060 goud ongebruikt en hoort nooit dat goud Gloop laat groeien.

Wat veranderde (`godot/kern/eerste_minuut.gd`): staat de les bij een oude save 30 s stil op graven of val en is Gloops ring aan, dan pauzeert de les en staat één keer "Click Gloop to grow him." met pijl op Gloop (20 s, tot de klik, of tot de ring uitgaat). Daarna gaat de les verder waar hij was. Eén regel tegelijk. Nieuwe spelers merken niets (alleen oude save).

Bewijs (GEZIEN, Linux Xvfb, Godot 4.3, 1920 x 1080, hoogte 96, oude save 1059 goud, `uitleg=4`, zonder `uitleg_v`, 519 s weg, niemand klikt, 0 SCRIPT ERROR):
- `oude-save-30s-les-44s-gloop-2x.png`: boven 30 s ("Click the dirt to dig." met gouden vak), onder 44 s ("Click Gloop to grow him.", pijl op Gloop met ring en munt).
- `stil-60s.log`: Gloop tussendoor op 36,1 s, weg op 56,2 s (tijd), dan weer de les. `stil-110s.log`: tussendoor op 36,0 s, weg op 47,2 s omdat de ring uitging (Gloop plat), dus 11 s in beeld.
- Toetsen: 11 bestanden 0 FOUT, 3 nieuwe in `toets_systemen.gd` (na 30 s stil, niet ervoor en niet bij een nieuwe speler, niet na klik, niet twee keer, niet zonder ring).
