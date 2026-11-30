# Hol 2.0: kost het leven in de kamers CPU? (Olaf, #663, ma 30 nov 2026)

Vraag (Sanne, #663): sinds de meting van #401 kwam er veel sier bij (`hol2/sier.gd`, `hol2/sier_leven.gd`). Lagt de proef daardoor weer? Vergeleken: de nieuwste proef (`hol2-proef` 85f7fd32, de meet-commits erna veranderen alleen de workflow), de proef van vóór het leven in de kamers (d7eaa5f6^ = 4d8a7e8a) en main (het hol van nu op 96 px).

## Uitkomst in het kort

- **Geen versnelling nodig; het spel is niet veranderd.** In de starts waarin Windows elk beeld echt tekent kost de proef op 120 px +7 procent boven 4d8a7e8a (placebo -11 procent); onder Linux +2 procent (placebo +5 procent). Beide binnen de grens van 20 procent en binnen de ruis (GEZIEN).
- **Beelden:** overal precies 120 beelden per 10 s (12 per s), op Windows voor alle drie de .exe's, uit `--print-fps` en uit het eigen log van Hol 2.0 (GEZIEN). Er valt dus geen beeld weg.
- **Waarom het weinig kost:** de vaste sier wordt al één keer in een eigen beeld gebakken (`hol2.gd`, `SubViewport` met `UPDATE_ONCE`, sinds #388) en alleen opnieuw als er iets in het hol verandert. Per beeld komt er alleen `sier_leven.gd` bij: per fakkel 9 kleine rechthoekjes en per vleermuis hooguit 9. De diff 4d8a7e8a..85f7fd32 raakt verder geen code die elk beeld draait (`bord.gd` +1 regel, de aanroep).
- **Main op 96 px** kost op dezelfde Windows-runner meer dan beide proeven (bovenste kwart 2,27 tegen 1,98, GEZIEN).

## Windows (de echte .exe's)

Workflow `.github/workflows/steam-hol2-cpu.yml` op tak `hol2-proef`: drie .exe's in één job, om en om gestart, elke start 12 s opwarmen, dan meten (run 1: 25 s, run 2: 20 s met CPU per seconde). Placebo: de proef twee keer (`proef120` en `proef120b`). Runner `windows-latest`, scherm 1024 breed, tekenen via de Microsoft Basic Render Driver (geen GPU, staat in elke `.out`).

- Run 1: **46461691721** (4 rondes), ruwe getallen in `run1/`.
- Run 2: **46467499299** (8 rondes, CPU per seconde), ruwe getallen in `run2/`, per seconde in `run2/per-seconde.txt`.
- Samen gerekend met `python3 reken.py` (GEZIEN):

| stand | n | gemiddeld | mediaan | bovenste kwart |
|---|---|---|---|---|
| main96 | 12 | 1,826 | 2,082 | 2,273 |
| voor120 (4d8a7e8a) | 12 | 0,891 | 0,644 | 1,848 |
| proef120 | 12 | 1,272 | 1,492 | 1,981 |
| proef120b (placebo) | 12 | 1,057 | 1,068 | 1,767 |
| voor216 | 12 | 1,533 | 1,737 | 2,173 |
| proef216 | 12 | 1,174 | 1,113 | 1,921 |
| proef216b (placebo) | 12 | 1,586 | 1,749 | 2,099 |

CPU-seconden per 10 s. Beelden per 10 s: 120 in alle 84 starts.

**Waarom het gemiddelde hier niets zegt:** de runner zet een start soms in een stand waarin hij bijna niets tekent. `per-seconde.txt` laat het zien: ronde 1 voor120 staat 20 s lang op 0 tot 0,3, ronde 2 proef120b 20 s lang op 0,6, de andere starts op 1,4 tot 2,5. Welke start in welke stand valt is toeval. Daardoor:
- op 120 lijkt de proef +43 procent duurder (gemiddeld), maar de placebo (zelfde .exe) scheelt -17 procent;
- op 216 lijkt dezelfde proef juist -23 procent goedkoper, placebo +35 procent.
Het verschil tussen twee keer dezelfde .exe is dus groter dan wat we zoeken. Alleen het bovenste kwart (de starts waarin hij echt elk beeld tekent, zoals bij een speler met een scherm) is vergelijkbaar: 120 px +7 procent (placebo -11), 216 px -12 procent (placebo +9).

## Linux (rustiger, ter controle)

Op deze machine, Xvfb 1920 x 1080, llvmpipe, Godot 4.3, om en om, 2 rondes, 12 s opwarmen en 20 s meten, script `meet_linux.py` (GEZIEN):

| stand | rondes | gemiddeld |
|---|---|---|
| voor120 | 1,190 / 1,225 | 1,208 |
| proef120 | 1,250 / 1,215 | 1,232 (+2 procent) |
| proef120 placebo | 1,295 / 1,280 | 1,288 |
| voor216 | 1,640 / 1,725 | 1,683 |
| proef216 | 1,860 / 1,755 | 1,808 (+7 procent) |
| proef216 placebo | 1,740 / 1,715 | 1,728 (+3 procent) |

## Klaar als (#663)

- (a) Windows-meting op proef, 4d8a7e8a en main, op 120 en 216, met placebo: hierboven.
- (b) Niet nodig: binnen 20 procent (bovenste kwart Windows +7, Linux +2). Er is niets aan het spel veranderd, dus de strook ziet er precies hetzelfde uit; een beeldvergelijking is niet nodig.
- (c) 12 toetsen (de 11 van main en toets_hol2): Windows-run 46443617387 op 85f7fd32 groen (GEZIEN), en lokaal op dezelfde commit 12 groen (GEZIEN).

Voor een volgende meting: de Windows-runner is voor verschillen onder ±30 procent te onrustig. Meet dan per seconde en vergelijk alleen de starts die echt tekenen, of meet op de laptop van Thijs.
