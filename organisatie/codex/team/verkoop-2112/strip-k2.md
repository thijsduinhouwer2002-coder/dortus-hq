# PRO-2112-K2: nieuwe Fit test strip, nummering en opleg uit de bron getoetst

Rol 4 Product, ma 21 dec ±17:00 NL. Bij geheugentekort volgens de K2-rij: eerst de nummering in de bron toetsen. Alleen code gelezen. Geen Blender, geen STL gemaakt, geen download vervangen, niets gepubliceerd, geen printopdracht, niet gecommit.

## Versie en vingerafdrukken
| Wat | Waarde | Status |
|---|---|---|
| Strip van Codex (buiten git, 5152fa56f, Blender 4.3.2, `maak_zip.sh betaald` + `maak_strip.py`) | bron-STL sha256 `d85038513939…` | genoemd door Codex, **niet lokaal**: geen fit-test-strip.stl of paar.stl van vandaag gevonden op de HP (find in C:/Users/thijs, gewijzigd na 21 dec 14:00). Niet nagerekend |
| Paar 20 uit `pasproef_paar.py` | sha256 `2655468d6620…` | idem, niet nagerekend |
| `commercie/blender-click-joints/testprint/maak_strip.py` | sha256 `3e7ee854a626…`, laatst gewijzigd b3d85df5a2 (22 nov) | GEZIEN |
| `organisatie/codex/samenwerking/groei/pasproef_paar.py` | sha256 `c6b3d8702413…` | GEZIEN |
| Gewrichtscode die de strip maakt | `betaald/testkaart.py` en `gewricht.py` van de commit waarop Codex bouwde. Standaard in een verse scène: `opening` 0.98, `kraag` aan (`eigenschappen.py:30-38`) | GEZIEN in main; 5152fa56f niet apart nagekeken |

Let op: `maak_strip.py` zelf is sinds 22 nov niet veranderd. Het verschil met de oude strip komt dus alleen uit de gewrichtscode (rand 0.98, dikkere steel, kraagspleet), niet uit het stripscript.

## Wat de code doet (GEZIEN)
1. **Nummer hoort bij speling.** `testkaart` maakt de vijf staafjes in de volgorde `SPELINGEN = (0.10, 0.15, 0.20, 0.25, 0.30)` op x = i × 30 mm (`stap = 2 × 10 + 10`), en zet per snede `inst.speling_mm = s`. `gewricht.py:372` schrijft `cj_speling_mm` op beide delen. `maak_strip.py` groepeert op `round(cj_speling_mm, 2)` en graveert `round(s × 100)`, dus "10", "15", "20", "25", "30", op beide delen van hetzelfde paar. Bij een paar met meer of minder dan 2 delen stopt het script met een fout (`a, b = paar`), en bij minder dan 10 delen met `assert`. Kolom k hoort dus altijd bij 0.10 + 0.05·k. Dat neemt `pasproef_paar.py` ook aan (kolom 2 = paar 20).
2. **Leesbaar.** Bfont, `LETTER_MM = 11` (cijfers ±7,7 mm hoog), 0,6 mm diep, in het midden van het platte eind van een staaf van 20 mm doorsnede. Twee cijfers van ±7,7 mm passen ruim. Het getal zit aan de bedkant van beide delen. A is gespiegeld gegraveerd, B leesbaar van boven en daarna 180° om X gekanteld. Zo leest het getal van beide delen goed als je ze omdraait (nagerekend: geen spiegeling na de kanteling). De lijndikte is gekeurd op de oude strip (Daan A3, smalste groef 0,82 mm met `meet_strip.py`). Het font en de grootte zijn gelijk, dus verwacht gelijk (GOK tot gemeten).
3. **Stil zonder nummer mogelijk.** `graveer()` geeft `False` als de boolean niet dicht is of niets toevoegt. Het deel blijft dan **zonder getal** in de STL, en alleen de regel `FOUTEN [...]` aan het eind van het log meldt het. Codex noemt "tien gesloten volumes", maar niet die FOUTEN-regel.
4. **Plat op Z nul.** Elk deel krijgt `-zmin` (r121 tot 124): A staat op zijn eigen platte ondereind, B wordt 180° om X om zijn midden gekanteld en ligt op zijn platte boveneind. Beide liggen met het gegraveerde eind op het bed, zonder kom of kogel naar beneden. Codex' "B begint op Z 34,09 in montagepositie" gaat over de losse bestanden in de D-zip (`fit_test/`), niet over deze strip: daar laat `maak_kit.py` de delen in montagepositie.
5. **Losse eilanden.** Het graveren haalt materiaal weg (DIFFERENCE, 0,6 mm diep). Daardoor kan er geen los stuk ontstaan: het binnenste van een 0 hangt boven de groef aan het deel vast. In de eerste laag is dat binnenste wel een apart vlakje; dat is normaal en print gewoon. Of de snede zelf een los stuk geeft, staat niet in `maak_strip.py`. `gesloten()` toetst dichtheid, niet het aantal lichamen. In de oude strip had elk deel 1 lichaam (trimesh `body_count`, GEZIEN in PRO-2112-K).
6. **Kraagspleet.** Niet af te leiden uit `maak_strip.py`: dat hangt af van `kraag` (standaard aan) en of er rond de kogel genoeg ruimte is (gewricht.py, changelog 0.1.14). De delen liggen los op het bed, dus de spleet kan bij het printen niet dichtgroeien. Of hij in elkaar gezet open is (de V tussen de delen), is alleen te zien in een samengestelde weergave of de slicer.

## Per paar
| Paar | Nummer bij speling | Leesbaar (bron) | Plat op Z 0 | Geen los eiland (bron) | Kraagspleet open | Oordeel uit de bron |
|---|---|---|---|---|---|---|
| 10 (0,10 mm) | akkoord, "10" op A en B, kolom 0 | akkoord, verwacht | akkoord | akkoord voor het graveren; snede niet af te leiden | niet af te leiden | **akkoord onder voorbehoud** |
| 15 (0,15 mm) | akkoord, "15", kolom 1 | akkoord, verwacht | akkoord | idem | niet af te leiden | **akkoord onder voorbehoud** |
| 20 (0,20 mm) | akkoord, "20", kolom 2 (= `pasproef_paar.py`) | akkoord, verwacht | akkoord | idem | niet af te leiden | **akkoord onder voorbehoud** |
| 25 (0,25 mm) | akkoord, "25", kolom 3 | akkoord, verwacht | akkoord | idem | niet af te leiden | **akkoord onder voorbehoud** |
| 30 (0,30 mm) | akkoord, "30", kolom 4 | akkoord, verwacht | akkoord | idem | niet af te leiden | **akkoord onder voorbehoud** |

Afwijkingen in de bron: geen.

Voorbehoud, op te lossen zonder Blender door wie het bestand heeft:
1. De `FOUTEN`-regel van Codex' run moet `geen` zijn. Anders mist een deel zijn getal.
2. Per deel 1 lichaam (trimesh `split`, `body_count`), en de sha256 van het bestand gelijk aan `d85038513939…`.
3. `meet_strip.py` op de nieuwe STL: 10 cijfergroeven, smalste minstens 0,8 mm.
4. Kraagspleet en eilanden in de slicer of in een samengestelde weergave, zoals de K2-rij vraagt (onafhankelijke keurder).

Als het STL-bestand op de HP komt (alleen kopiëren, geen download vervangen), kan ik punt 1 tot 3 met `fit_meet.py` en `meet_strip.py` in een paar minuten nalopen, zonder Blender.
