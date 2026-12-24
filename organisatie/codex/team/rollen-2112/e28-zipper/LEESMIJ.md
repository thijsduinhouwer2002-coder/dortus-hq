# E28: Zipper Anything, proef op Windows en de weg naar verkoop (do 24 dec 2026)
Register: staat er nog niet in, regel van E27 geldt (5,8, wacht).

**Stand: de code is veilig en de proef staat klaar, maar er is nog niets in Blender op Windows gedraaid.** Let op: het project telde zelf 53 van 91 goed (58%, versie 0.9.8). Dat ligt onder onze grens van 7 op 10; versie 1.1.0 is daarna verbeterd maar niet opnieuw geteld.

## Draaien (vanuit de repo, een voor een, op de achtergrond)
1. `python -X utf8 organisatie/codex/team/rollen-2112/e28-zipper/e28-proef.py --alleen kist` : 2 starts, 2 tot 6 minuten (GOK). Kijk naar het plaatje.
2. `python -X utf8 organisatie/codex/team/rollen-2112/e28-zipper/e28-proef.py` : de rest, 20 tot 60 minuten (GOK), hooguit 10 minuten per model.
3. Vul `BEOORDELING.md` in met `blad-5.3.jpg` en `blad-4.2.jpg` uit `dortus-uitgaven/e28-zipper`.

Onderbroken: zelfde opdracht opnieuw, hij gaat verder. Worden de plaatjes zwart of leeg: `--motor cycles`. Buitenkant getoetst met een nep-Blender (hervatten, tijdslimiet, vastlopen, slot terug); het deel binnen Blender is alleen gelezen. Ongedaan maken (Ctrl Z) kan niet zonder scherm: het project toetste dat op Linux in 4.2, 4.5, 5.0 en 5.3, op Windows nog niemand.

## Code gelezen (commit 4a815854bf)
| Vraag | Uitslag |
|---|---|
| Netwerk, bestanden, andere programma's | Niets. De add-on leest en schrijft geen enkel bestand |
| Vaste paden die op Windows misgaan | Geen in de add-on. Wel in het gereedschap: `maak_zip.sh` vraagt `zip`, dat hier ontbreekt; mijn script maakt dezelfde zip zelf |
| Origineel van de klant | Werkt op een kopie; het origineel wordt alleen verborgen en krijgt een merkje. De proef vergelijkt het voor en na |
| Licentie | GPL-3.0-or-later, tekst zit in de zip, geen code of modellen van anderen gezien |
| Blender | 4.2 en nieuwer |

**Drie fouten uit de code, nog niet nagespeeld:**
1. Gaat het halverwege mis, dan zegt hij "Nothing was changed", maar een half afgemaakt object "... Zipper" blijft staan (`make.py`, `zip_up`: na `assemble` ruimt niemand het op).
2. Bij meer gekozen delen of een curve vangt `__init__.py` alleen zijn eigen fouten af. Elke andere fout geeft de klant een vel Python-tekst.
3. Hangt een deel los aan een bot (robots, helmen, wapens), dan krijgt alleen het grootste deel de rits. Hij zegt dat wel netjes.

## Wat er nog tussen nu en verkoop zit
| Punt | Stand |
|---|---|
| Proef en cijfer | Nog doen, zie boven |
| Fouten 1 en 2 | Herstellen voor plaatsing, klein werk |
| Foutmeldingen | 14 eigen meldingen gelezen: gewone taal, met wat je kunt doen. Alleen "This model gave trouble (...)" toont de ruwe fout |
| Handleiding | Ontbreekt. Nodig: een pagina met installeren, een klik, zelf een lijn tekenen, wat niet gaat, exporteren, hulp |
| Beelden | Zes filmpjes van 4 tot 7 seconden, liggend, zonder geluid, zien er goed uit (zelf bekeken). Ontbreekt: winkelbeelden, staande versie, begin bij de lopende schuiver, en een gewoon model van een ander |
| Winkeltekst | Concept. Mac eruit (regel 7), "Tested on Linux" pas aanvullen na de proef. "Any model" belooft te veel zolang het er 7 van 10 zijn |
| Naam | Vrij voor zover gezien: 0 op GitHub, niets in de Engelse lijst van Addon Radar, niets met webzoeken. Er bestaan wel Rust Anything en Stack Anything. Niet gekeken: merkenregister, extensions.blender.org |
| Broncode | Staat al in onze openbare repo, dus wie zoekt heeft hem gratis. Mag met GPL, maar kies bewust |
| Prijs, en ja op plaatsen | Aan Thijs |

## Goedkope ritsen (GEZIEN 24 dec, 04:50, met curl)
- [BOOTH, omena](https://booth.pm/ja/items/7015013): **gratis**; de 100 yen is steun voor hetzelfde bestand. Legt de rits ook op een oppervlak. Dit verbetert E27: de 686 hartjes zeggen niets over betalen.
- [Jovanoc](https://jovanoc.gumroad.com/l/ysfup) $0 of meer, 6 keer 5,0. [Tidebone Lite](https://addonradar.com/addon/tidebone-zipper-lite/) $1, schuif open en dicht, geen beoordeling.
- [Workman3d](https://addonradar.com/addon/blender-zipper-generator/) $7,50 (op Gumroad $5), 100+ verkocht, 4,0 (DERDEN): stond niet bij E27 en komt het dichtst bij ons. Zet ritsen op de meeste modellen; openen heet daar nog beta (DERDEN, uit de zoekuitslag).
- Een heel model openritsen met iets erin: ook met mijn twee zoekvragen niet gevonden. Dat blijft ons enige verschil.
