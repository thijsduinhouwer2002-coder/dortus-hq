# D81: verloren werk na het samenvoegen, do 24 dec 2026, stand 05:45

**Uitslag:** er is nog werk weg, maar alles is terug te halen. Vier bestanden staan nog op de oude versie, en `keuring-d47-toets.py` is maar half hersteld. Niets zelf teruggezet.

**Oorzaak (GEZIEN in reflog):** drie keer mislukte `git merge` (04:19, 04:21, 04:28). Git zet dan alles terug naar de laatste commit. Vlak daarvoor maakt git zelf een momentopname van alle niet-vastgelegde wijzigingen aan bestaande bestanden. Die van 04:24:55 is de volledigste: **`9d335130142bf6ad26d2e78e75465f35a17155c2`** (20 bestanden). Voor de Bone Heat-check is er ook `3af316ba18` (04:28:04). Nieuwe, nog niet toegevoegde bestanden worden bij zo'n terugzetting niet geraakt.

R = `organisatie/codex/team/rollen-2112`

| Bestand | Wie | Wat was gewijzigd | Nu aanwezig | Bron voor herstel |
|---|---|---|---|---|
| R/keuring-d47-toets.py | E18 | pad naar concept c en twee sha's | **half**: pad c goed, regel 21 en 22 nog de sha's van b | `9d33513014` |
| R/d47-uitgave-0115-2312.md | E18 | sha's van c, besluit "met e18-exploded.patch", eindproef 8 van 8, terugweg naar b | **nee** | `9d33513014` |
| R/d57-controle.py | D57 | stopt als 8, 6, 3, 3, 2 of de 98 figuren van een pagina verdwijnt | **nee** | `9d33513014` |
| R/d16-langfiguur-2312.md | D16 | uitslag na keuring D30: film 4:38, 36 teksten, 55 knippen | **nee** | `9d33513014` |
| R/keuring-d38-2312.md | D38-keurder | Word-bestand CGDive nagekeken, kopje en volgorde kloppen | **nee** | `9d33513014` |
| R/d57-partner-cijfers.patch | D57 | was weggehaald, staat er weer | terug, laten staan (zie punt 2) | niet nodig |
| R/d47-zips.json, d47-wissel.py, d47-bouw-direct.py | E18 | concept c | ja, gelijk aan de momentopname | hersteld door hoofdchat |
| producten/maze-gift/src/shape/text.ts, text.test.ts | E16 | dunne accenten | ja, gelijk aan de momentopname | hersteld door E16 |
| R/e16-maze-gift-2412.md, R/e16-maze-gift/ (5 bestanden) | E16 | pagina en bouwscript | ja, met latere aanvulling | hersteld door E16 |
| producten/bind-to-rig/bone-heat-check/ (6 bestanden) | D48 | kop, voorbeeldknop, toetsen | ja; advies.js, pagina.js en pagina.css gelijk, de rest later bijgewerkt | hersteld door D48 |

## Herstel door de hoofdchat (eerst `git status`: niemand mag er intussen in werken)
```
cd C:/Users/thijs/Projects/dortus-hq
R=organisatie/codex/team/rollen-2112; C=9d335130142bf6ad26d2e78e75465f35a17155c2
for f in keuring-d47-toets.py d47-uitgave-0115-2312.md d57-controle.py d16-langfiguur-2312.md keuring-d38-2312.md; do git show $C:$R/$f > $R/$f; done
```
Veilig als geheel bestand: om 05:44 weken de vier precies nergens af van de versie van voor de wijziging, en de toets alleen op de twee sha's. Reserve voor de vier: `scratchpad/D81/herstel-4-bestanden.patch` (`git apply --check` goed). Leg het daarna meteen vast: de momentopname hangt nergens aan en git ruimt hem ooit op.

## Wat dit raakt
1. **Uitgave 29 dec:** de zips in `dortus-uitgaven/click-joints-0.1.15/` zijn versie c (sha nagerekend). Het draaiboek en de toets noemen nog b, dus de sha's kloppen daar niet met de zips.
2. **Partnerpagina, geen verlies maar wel open:** `d57-plaatsen-2412.md` zegt dat 8, 6, 3, 3, 2 en 0 op de partnerpagina staan. In `d57-partner-gratis-ja.patch` en `-nee.patch` staat nog alleen 9 en 7 van 9. De regel zit alleen in `d57-partner-cijfers.patch`, en daarin moet "all with clothes" nog weg (keuring D67). D57 of de hoofdchat moet dit nakijken.
3. **Voortaan:** eerst vastleggen, dan pas samenvoegen in de gedeelde map.

## Hoe zeker
- Alle eindverslagen sinds 23 dec 22:00 op woorden als "gewijzigd" en "hersteld" doorzocht, niet elk verslag helemaal gelezen; prikbord gelezen vanaf ongeveer 01:08, eerder alleen op die woorden.
- De lijst komt uit de momentopnames, niet uit de verslagen. In de reflog tussen 00:03 en 05:38 staat geen andere mislukte samenvoeging. Wijzigingen in de seconden tussen een momentopname en het terugzetten zijn niet te zien.
- Steekproef vastgelegd en aanwezig: D43, D48, D56, D57-plaats, E11 (glb_lezen.py), E25.
