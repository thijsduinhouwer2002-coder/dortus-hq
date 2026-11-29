# Keuring blender-gewrichten elleboogtoets, 29-11-2026, automatische keurder
Wat ik keurde: commit e866280be (40964da..e866280), bestand producten/blender-gewrichten/e2e/toetsen_elleboog_lijf.py
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De wijziging raakt alleen de e2e-toets, niet de add-on. Er verandert dus niets voor de gebruiker. | Feit (diff: één bestand) | hoog | Een diff zonder bestanden onder `click_joints/` bevestigt het. |
| 2 | Op Blender 4.2 (Exact-solver) valt de toets nu helemaal weg. De reden staat in de code: Knight.blend is opgeslagen in 5.x en CI 46237804502 gaf geen `gewrichten.json`. | Vermoeden: ik zie dat log niet | midden | Het log van die run, of een 4.2-run waarin Knight.blend echt niet opent. |
| 3 | De ontwerptekst belooft Blender 4.2 LTS tot 5.2 LTS. Het scharnier op een heel figuur (elleboog Knight) wordt in 4.2 nu niet meer getoetst. | Feit uit de diff, gevolg is vermoeden | midden | Een 4.2-run met een figuur dat 4.2 wel opent en waarop het scharnier plaatst. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | De toets is versoepeld zodat 4.2 groen wordt. Geval (b), dat eerder in 4.2 geplaatst moest worden, wordt nu ook overgeslagen. De reden is een beperking van het testbestand en niet een fout in het product. Dat maakt het een kan en geen moet. | Feit (diff) | hoog | Tests niet aanpassen om te slagen |
| 2 | De overslag telt als geslaagd (`stap(..., True)`). De tekst zegt wel "overgeslagen", dus het is te zien in het log. | Feit | hoog | Eerlijke uitslag |
| 3 | De docstring van (a) is bijgewerkt. Die van (b) zegt nog "geplaatst en 250 mm hoog" zonder te melden dat 4.2 overslaat. | Feit | hoog | Duidelijke documentatie |
| 4 | Het bestand is klein, ver onder 400 regels. Er staan geen persoonsgegevens of sleutels in. Voor een toetswijziging hoeft `architectuur.md` niet mee. | Feit | hoog | Bestandsgrootte, privacy, architectuur |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Niet van toepassing. Het is een toetsbestand, er is niets te zien of te spelen en geen beeld dat een klant krijgt. Daarom geef ik geen cijfers.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Zorg voor een testfiguur dat 4.2 wel kan openen, bijvoorbeeld een vooraf geëxporteerde STL en `gewrichten.json`. Dan loopt het scharnier op een heel figuur ook in 4.2 weer mee.
- Zet de overslag in het log apart, bijvoorbeeld als "SKIP", zodat niemand het voor een echte groene proef aanziet.
- Vul de docstring van (b) aan met de 4.2-uitzondering.
- Controleer in het log van run 46237804502 dat de reden klopt. Dat log zag ik niet.

---
Automatische keurder, model `claude-sonnet-5-5`, 18821 tokens in, 2558 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
