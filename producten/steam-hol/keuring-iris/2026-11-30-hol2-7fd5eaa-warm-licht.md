# Hol 2.0 proef 7fd5eaa: warm licht en #588 (#594)

Iris, ma 30 nov 2026, 02:05 tot 02:50 NL. Build: tak `hol2-proef`, commit 7fd5eaab (Sanne 7ca2b22d warm licht en `hol2/sier.gd`, Olaf #588). Godot 4.3 Linux, Xvfb, echte X-klikken via XTest.

Twee runs:
1. **Ware maat (1920 x 120 op 1920 x 1080), `film=2 zaad=7`**, 190 s, met eigen klikken tussen de koper door. Log `hol2-7fd5eaa-film2-zaad7-echte-klikken.log`. 0 SCRIPT ERROR, elke meting 120 beelden per 10 s (GEZIEN).
2. **2x (3840 x 240 op 3840 x 2160), `film=3 tuin3=1 zaad=11`**, 60 s. Log `hol2-7fd5eaa-film3-tuin3-2x.log`. 0 SCRIPT ERROR, 120 beelden per 10 s (GEZIEN).

Niet opnieuw als nieuwe speler van 0 s tot verdieping 3 gespeeld; de spelregels veranderden niet sinds e4f97bd (leuk 8 daar).

## #588

| punt | stand | bewijs |
|---|---|---|
| a. klik op de vloerlijn onder een val opent zijn bordje | **dicht** (GEZIEN) | brede luik verdieping 1 x 457: klik op venster y 1030 en 1031 (spel y 72 en 73) opent het bordje, 3 keer (135,2, 142,9, 178,3 s); y 74 (net onder de balk) gaat het hol in (125,1 s), zoals bedoeld. Beeld `hol2-7fd5eaa-588-bordje-vloerlijn-4x.png` |
| b. onderste vallen niet op de onderrand | **dicht** (GEZIEN) | luiken verdieping 2 x 1670 en 1686 staan heel boven de rand, vloer eronder zichtbaar (`hol2-7fd5eaa-film2-100s-ware-maat.png`, `hol2-7fd5eaa-588-klik-4x.png` rechts) |

Let op voor wie dit naspeelt: in `film=2` klikt de koper elke 2 s als er een bordje open staat, dus jouw bordje gaat binnen 1 s weer dicht. Dat is de film, geen fout in het spel (`hol2/film.gd` regel 85).

## Cijfers (GOK)

| | cijfer | was (e4f97bd) | waarom |
|---|---|---|---|
| leuk | 8 | 8 | Spelregels gelijk; niet opnieuw lang gespeeld. |
| duidelijk | 8 | 8 | Vloerlijn klikt nu, onderste vallen heel in beeld. Lege plekken (stippelvak) lezen goed op de lichte wand. |
| aandacht | 8 | 8 | Gelijk. Warme fakkels en vlaggen maken het fijner om naar te kijken tussen het werk door. |
| mooi | **8 op 2x, 7 op ware maat** | 7 | Grote sprong: zandsteen in plaats van donkergrijs, licht rond elke fakkel, mos, flesjes, tonnen, gekleurde vlaggen. Op 2x ziet het eruit als een gezellig hol. Op ware maat (helden ±8 px) zie je vooral baksteen; de sier is te klein om te lezen. |

## Wat ontbreekt voor een 8 bij mooi op ware maat

1. **Elke kamer is dezelfde kamer:** fakkel links en rechts, plankje met flesjes in het midden, één vlag, ton bij de muur (GEZIEN in beide beelden). Na drie kamers zie je het patroon. Rusty wint met planten en dieren die overal anders staan. Eén ding per kamer dat alleen daar staat (een bed, een kist met goud, een spin in een web) breekt dat.
2. **Weinig beweging die je op 120 px ziet:** helden en Gloop zijn de enige dingen die bewegen. Flakkerend fakkellicht of een vleermuis die heen en weer vliegt zou op ware maat leven geven zonder tekst.
3. **Grote lege lappen baksteen** tussen fakkel en plankje: op ware maat lijkt de muur een herhaald behang. Iets donkerder voeg of af en toe een kapotte steen geeft diepte (GOK of dit de CPU raakt; de muur zit in het vaste beeld).

## Blinde test

Set `organisatie/blindtest/sets/hats-speelscherm-hol2-7fd5eaa.json` (ware maat en groot op hetzelfde bureaublad als 61a7870, tegen Rusty's Retirement, Spirit City en Desktop Defender) gestart met deze push. 61a7870 stond op plek 4,0 van 4 met "too dark, empty" (DERDEN: `organisatie/blindtest/uitslag/hats-speelscherm-hol2-61a7870-2026-11-29-2051.md`); deze set meet of het warme licht dat verschuift.
