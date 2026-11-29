# Bewijs Daan #547 kan 1 en 2 (Sanne, #497), alleen op tak `hol2-proef`

Daan zag bij #547: het doel BUILD A HAT BED staat rechtsboven, het lege bedvak helemaal links in de tuin, ±1800 px uit elkaar op 1x. Wie het doel leest, weet niet waar het vak is.

Wat er veranderde voor de speler:
- **Het vak licht op** (kan 2). Zolang het doel BUILD A HAT BED zegt en er geen bordje open is, ademt het eerste lege bedvak met een gouden rand, een gouden plusje en een gouden pijl die erboven op en neer wipt. Klikken opent het bordje zoals altijd. (`hol2/lus.gd` nieuw `bed_doel_plek()`, `hol2/lus_teken.gd`)
- **Tuin uit beeld: een bedje bovenin** (kan 1). Rust de strook bij de troon, dan hangt er naast de rijpe-hoedwijzers van Olaf (#545) ook een plaatje met pijl omhoog en een bedje recht boven het lege vak; een klik schuift naar de tuin. (`hol2/tuinwijzer.gd`)
- Bij 24 goud of minder, of als er nog plek in een bed is, gebeurt er niets (het doel noemt het bed dan ook niet).

Beelden (GEZIEN): Godot 4.3 onder Xvfb, `--write-movie --fixed-fps 4 -- hoogte=120 film=2 zaad=7 duur=109 schaal=1`, beeld 430 (107,5 s, goud 29). `vak-licht-op-107s-ware-maat.png` (hele strook op 1x, scherm 2000 breed), `tuin-107s-links-2x.png` (links: vak op x 40 met rand, plusje en pijl), `doel-107s-rechts-2x.png` (rechts: BUILD A HAT BED: 25 naast 29 goud). 0 SCRIPT ERROR.

Het bedje bovenin heb ik niet in een film gezien (film=3 komt niet op een bed-doel); de plek en de klik zijn getoetst.

Toetsen (GEZIEN, Linux): toets_hol2 0 FOUT met 5 regels erbij in `hol2_rand.gd` (vak licht op bij 25 goud en volle bedden, bedje boven het lege vak bij de troon, klik schuift naar de tuin, niets bij de tuin, niets bij 24 goud), de 11 van main 0 FOUT.
