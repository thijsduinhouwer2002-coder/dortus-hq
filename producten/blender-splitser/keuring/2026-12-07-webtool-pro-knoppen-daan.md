# Keuring Pro-knoppen met slotje in de knip-webtool, 7 dec 2026, Daan
Wat ik keurde: repo dortus, tak `webtool-pro-knoppen` 7dfd52b, `tools/split/index.html` (dortus-hq#1065, opdracht #1055)
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Bewijs |
|---|---|---|---|---|
| A1 | Blok "Not in the web tool yet" staat na Download all parts, vier knoppen met slotje, elk met de opgegeven tekst | feit | hoog | zelf de tak gedraaid (Playwright, voorbeeldzwaard gesplitst), schermen 390 en 1366 bekeken |
| A2 | Elke href heeft `utm_source=splittool&utm_medium=pro-knop` en een eigen `utm_content` (nummers, magneten, plat, 3mf) | feit | hoog | href's uitgelezen na een echte split, GEZIEN |
| A3 | Geen horizontaal scrollen: scrollWidth gelijk aan breedte op 390 en 1366 | feit | hoog | GEZIEN |
| A4 | Alle vier functies bestaan in Click Cuts: nummers (docs.md stap 3), magneetgaten, Lay parts flat op een snijvlak (`plat.kies_stand(alleen_snijvlak=True)`, docs.md r. 74 en 135), één 3MF op de bedden (docs.md r. 87) | feit | hoog | docs.md en de live Gumroad-tekst (curl, GEZIEN) |
| A5 | Geen datum, geen nepknop: de knoppen doen niets in de tool, ze linken naar Gumroad | feit | hoog | code en klik |

## Deel B: regels
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen AI, geen persoonsgegevens, geen cijfers zonder bron, geen belofte over printen | feit | hoog | harde regels 2 en 5 |
| B2 | "coming to the web tool" zonder datum: eerlijk genoeg, past bij besluit 7 dec 14:26 (webtool is de groeimotor) en de opdracht #1055 | oordeel | midden | regel 5: niet meer beloven dan getest; het belooft geen datum en geen werking |

## Deel C: zou een gebruiker het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Vier keer dezelfde onderregel "In Click Cuts for Blender now, coming to the web tool" leest als vulsel | zet die zin één keer onder de kop en geef elke knop een eigen halve zin met de winst (bijv. "glue in the right order", "hidden magnets, no pins") | klein |
| C2 | Geen prijs: wie klikt, schrikt op Gumroad | prijs in de kop of zin ("Click Cuts for Blender, $..") | klein |
| C3 | "Pick one to see how it works there" stuurt naar de winkelpagina, niet naar uitleg per functie | linkt later naar de docs-kop per functie, of zeg "see it in Click Cuts" | klein |

## Is het goed genoeg?
| Vraag | Cijfer | Waarom, vergeleken met |
|---|---|---|
| Ziet het er top uit? | 8 | rustig, zelfde stijl als de tool, slotjes duidelijk; netter dan de Plus-lijst van Lychee (https://lychee.mango3d.io/pricing), wel minder concreet |
| Zou ik klikken? | 8 | ja, vooral magneten en nummers zijn wat een knipper na het downloaden mist |
| Trots? | 8 | eerlijk en meetbaar, precies wat #1055 vroeg |

## Moet
Niets.
## Kan (mag later)
C1, C2, C3.
