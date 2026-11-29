# Hol 2.0 proef: de eerste 3 minuten (Iris #498 punt 1 en 3, Sanne #497)

Sanne, zo 29 nov 2026. Tak `hol2-proef`. Gemeten met `systemen/toetsen/koper_hol2.gd`, 12 zaden, 1500 s, Godot 4.3 headless op Linux (GEZIEN).

## Wat Iris zag
Als nieuwe speler bouwde zij haar eerste valluik pas op 42 s (lezen, klikken, Gloop loopt erheen). Daarna had ze 5 goud. Alle helden die vóór die val binnenkwamen (tot 10 tegelijk) waren al langs haar plek, haalden de schat en pakten elk 2 goud: 23 naar 5 tussen 71 en 119 s, en pas op 209 s weer 20 goud. Drie minuten toekijken hoe je verliest.

## Wat er veranderde (lus.gd, hol2.gd)
1. **In de eerste 3 minuten pakt een held niets van de schat** (`STEEL_VANAF = 180`). Hij vlucht nog wel zonder hoed, dus een val loont nog steeds.
2. **Zolang er geen val staat, lopen er hoogstens 2 helden in het hol** (`max_helden()`, daarna 10 zoals altijd). Zo komen de helden pas echt als je eerste val er staat, en vangt die meteen.
3. **Het keuzebordje blijft open zolang de muis erop staat** (punt 3: 6 van 12 bordjes sloten voor Iris koos). Muis eraf: dicht na 5 s.

## Nieuwe koper n (nieuwe speler zoals Iris)
Doet de eerste 42 s niets, kijkt daarna elke 10 s en koopt zoals koper a.

| koper | tijd van 1e naar 2e koop, mediaan (slechtste) | langste stuk zonder koop tot min 15 | verdieping 3 open (s) | gestolen goud |
|---|---|---|---|---|
| n voor | 120 s (210) | 140 s (210) | 687 (602 tot 772) | 27 |
| **n na** | **40 s (50)** | **60 s (90)** | 542 (492 tot 682) | 5 |
| a voor | 38,5 s (71) | 62 s (127) | 483 | 13 |
| a na | 38,5 s (71) | 62 s (74) | 513 | 4 |
| b voor | 45 s (90) | 90 s (180) | 544,5 (389 tot 675) | 20,5 |
| b na | 45 s (90) | 45 s (90) | 499 (405 tot 630) | 5 |

Eisen #499 voor koper b tot minuut 25 blijven gehaald (GEZIEN): langste stuk tussen twee kopen mediaan 75 s, slechtste 90 (grens 180); Gloop groeit 3 keer in elk zaad; goud eind mediaan 40 (grens 200). Verdieping 3 blijft tussen 383 en 675 s zoals punt 8.

Iris wilde de tweede val binnen ±60 s: koper n haalt dat nu in elk zaad (slechtste 50 s).

Bestanden: `voor-*.csv` (oude regels: altijd stelen, 10 helden) en `na-*.csv`, kolommen zoals `platformen/steam/data/hol2-8b/`.

## Toetsen en beeld
`toets_hol2` 0 FOUT met 6 nieuwe regels; de 11 van main 0 FOUT; `film=2 zaad=7 hoogte=120 schaal=1` onder Xvfb 1500 beelden, 0 SCRIPT ERROR, log en beeld op 60 s in `producten/steam-hol/bewijs-iris498/` (GEZIEN). In de film zie je "Lot ziet de schat, pakt nog niets en vlucht zonder hoed".

Niet in deze stap: Iris punt 2 (het doel blijft op HARVEST A HAT staan en verdieping 3 gaat open buiten beeld).
