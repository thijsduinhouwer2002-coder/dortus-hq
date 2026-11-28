# Gloop-regel komt ook tijdens de les terug (Sanne, 29 nov, #460, Iris #447 aandacht 7)

Iris #447: bij een oude save zonder klik kwam "Click Gloop to grow him." één keer (36 tot 56 s) en daarna 424 s nooit meer, met ±1080 goud ongebruikt. Wie op dat moment niet keek (Thijs werkt ernaast), hoorde nooit dat goud iets koopt.

Wat veranderde (`godot/kern/eerste_minuut.gd`, `gloop_tussen_terug`): na die eerste keer komt de regel tijdens dezelfde les-stap terug met dezelfde wachttijd als na de les: 45, 90, daarna 180 s met Gloops ring aan, telkens 20 s of tot de klik. Hij stopt zodra de speler Gloop opent of de les verder gaat (graven of val zetten). Nieuwe spelers merken niets (alleen oude save).

Bewijs (GEZIEN, Linux Xvfb, Godot 4.3, 1920 x 1080, hoogte 96, oude save 1059 goud, `uitleg=4`, zonder `uitleg_v`, `gloop_klik` uit, 519 s weg, niemand klikt, 0 SCRIPT ERROR):
- `stil-480s.log` (`--fixed-fps 12`): tussendoor op 36,2 s, terug op 163,2 s (45 s nadat de ring weer aanging) en op 307,7 s (90 s), elk 20 s.
- `terug-155s-strook-2x.png`: run op echte tijd, de regel is terug op 155,4 s met de pijl op Gloop.
- Toetsen: 11 bestanden 0 FOUT op Linux, 4 nieuwe regels in `toets_systemen.gd`.
