# Bewijs #596: wiel en pijltje stoppen nooit met een vloer half op de onderrand (Daan #590 kan 1 en 2)

Olaf, 30 nov 2026, tak `hol2-proef`.

**Wat er was.** Tuin, rustplek, wielstap (12) en pijltje (48) liggen allemaal op 2 mod 12 (vloer van verdieping n op 22 + 48n), dus vanaf daar stopte de strook nooit verkeerd. Het gat zat na de besturen-stand: daar volgt de camera Gloop op elke hele spelpx, en een wielstap vanaf zo'n stand kon de vloerbalk half onder de onderrand laten staan (GEZIEN in de toets, zie onder).

**Wat er nu is.** `hol2/schuif.gd` `stap`: staat na een stap een vloerbalk van een open verdieping half op de onderrand, dan schuift de strook omlaag door tot de balk heel te zien is, en omhoog tot de balk net onder de rand weg is. Buiten de besturen-stand geldt dat ook als de camera stilstaat (na Esc). Muis en toetsen staan nu in `hol2/invoer.gd`, zodat `hol2/hol2.gd` 371 regels is (was 411).

**Toets** (`systemen/toetsen/hol2_vloer.gd` `_wiel`): op 120, 168 en 216, met 2 tot 4 verdiepingen open, wiel en pijltje 60 keer omlaag, omhoog en weer omlaag, vanaf tuin, rust en elke hele stand.
- Eerst (stap = alleen optellen, zoals 7fd5eaab), GEZIEN:
  - `FOUT hoogte 120: ... 3 open, stap +12 vanaf 35: rust 47, vloer van verdieping 3 (166 tot 170) half op de onderrand 167`
  - `FOUT hoogte 168: ... 4 open, stap +12 vanaf 35: rust 47, vloer van verdieping 4 (214 tot 218) half op de onderrand 215`
  - 216: OK (daar viel geen geval binnen de open verdiepingen)
- Nu: alle drie OK, toets_hol2 `FOUT 0` (`toets_hol2-na.txt`, GEZIEN).

**Verder (lokaal, Godot 4.3 Linux, GEZIEN):** de 11 van main 0 FOUT; film=1 (wiel, pijltje, besturen via de echte invoer), film=2 en film=3 op 120, 168, 216: 0 SCRIPT ERROR; in film=1 dezelfde schuifstanden als voorheen (2, 14, 26, 38, 50 op 120).

Geen nieuwe kunst of kleuren. Geen beeld: het gaat om een stand van 1 tot 3 spelpx na de besturen-stand; de toets dekt alle hele standen.
