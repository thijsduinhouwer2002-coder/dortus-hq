# Keuring M12: blok over game-personages en aanvraag bij magictools · wo 23 dec 2026 · aparte keurder
Wat ik keurde: `m12-gameregel-2312.md` en `m12-gameregel-2312.patch`

**GOEDGEKEURD, alleen met de vervangtekst hieronder.** De oorspronkelijke patch en aanvraag dus niet ongewijzigd plaatsen. Volgorde: eerst de pagina live, dan pas de aanvraag.

## Moet 1: tweede alinea van het blok (in `click-bind/index.html`)
Vervang de hele `<p class="qs-after">Click Bind saves the weights as ...</p>` door:
```html
<p class="qs-after">Click Bind saves normal Blender vertex groups, with up to four deform bones per vertex, and doesn't add or rename bones. Four is also the default in Blender's glTF exporter and in Unity's model import settings, and Godot and Unreal Engine can use four per vertex too. So far we tested the binding in Blender, not the import into a game engine. Start with one character: export it as FBX or glTF and check a pose in your engine.</p>
```
- "not the import into each engine" kan gelezen worden als: in sommige wel. Er is er geen een getest (GEZIEN).
- De zin over Unreal klopt met een regel in de projectinstellingen, maar diezelfde pagina noemt ook een onbeperkte stand. "Can use four" klopt altijd.
- De kop en de eerste alinea blijven zoals ze zijn.

## Moet 2: regel voor magictools
```
- :moneybag: [Click Bind](https://dortus.com/click-bind/?utm_source=magictools&utm_medium=listing&utm_campaign=bindgids-2312#games) - Blender add-on that binds a game character to the rig it already has when Automatic Weights fail, so you can pose it before you export it to your engine. Up to four deform bones per vertex.
```
- `#games` brengt de beoordelaar meteen bij het gameblok. Hun controle weigert algemene tools zonder gamedoel, en de rest van de pagina noemt games niet.
- Hun regels vragen een korte, feitelijke omschrijving. De testuitslag en het voorbehoud horen in de beschrijving, en staan daar.

## Moet 3: beschrijving van de aanvraag, eerste antwoord
> **Why do you think the link is worth adding on this list?** Game characters built from layered or separate parts can fail in Blender with "Bone Heat Weighting: failed to find solution". Click Bind binds them to the rig they already have, so you can pose them in Blender before you export them to a game engine. We tested the binding in Blender on nine KayKit game characters, not the import into a game engine. Results vary by model, and some weight painting may remain. I'm the maker. The line is in alphabetical order between Cascadeur and Fusion Character Animator.

Het tweede antwoord (GPL-3.0-or-later, $14.99, `:moneybag:`) en de titel zijn goed zoals ze zijn.

## Deel A: klopt het?
| Bewering | Oordeel (alles GEZIEN) |
|---|---|
| Negen KayKit-figuren, gewichten weg, arm en knie volgen | klopt: `breedte.py` (`strip`), 9 keer "goed" in LEESMIJ, afwijking 1,3 tot 4,4%. Beelden van Skeleton Minion en Barbarian zelf bekeken: zo goed als gelijk aan het origineel |
| Hooguit 4 botten, gewone groepen, geen bot erbij of hernoemd | klopt: `kern.py` (`MAX_BOTTEN`, `beperk`, `_schrijf`); nergens in de code worden botten gemaakt of hernoemd |
| glTF-export en Unity standaard 4, Godot 4 of 8, Unreal 4 | klopt met de broncode en de drie handleidingen |
| Automatic Weights faalt op KayKit bij 4 van de 6 | klopt met `codex/click-bind/breedtetest.md`; de tekst zegt terecht "can fail" |
| Niet getest in een engine | staat er, na Moet 1 duidelijk en met een eerste stap voor de lezer |

## Deel B: patch, botsing en regels
- Past schoon op een kopie van de site, en die pagina is gelijk aan live. HTML sluit goed, geen dubbele id's, ankers kloppen.
- **Geen botsing met m3-bindgids.** Beide volgordes gaan goed, ook met Moet 1, en geven precies hetzelfde bestand. Aanrader: eerst m3 (als die apart is goedgekeurd), dan m12. M12 kan ook alleen. M3 niet half plaatsen: de gids geeft nu nog 404.
- Magictools: https, link geeft 200, een label, alfabet klopt in de README van nu, staat er nog niet in, 79 aanvragen open, geen van de titels noemt Click Bind. De sterrenregel geldt alleen voor GitHub-links. Andere regels daar hebben ook utm-links.
- Restrisico: "not a general tool" blijft een oordeel van hun kant.
- Nergens staat iets over hoe het product gemaakt is. Geen persoonsgegevens.

## Deel C: toon
| Vraag | Cijfer | Waarom |
|---|---|---|
| Past het bij de pagina? | 8 | begint met het bewegende personage, techniek staat klein eronder |
| Zou ik verder lezen? | 8 | voorbehoud eindigt nu met iets wat je kunt doen |
| Zou Thijs er trots op zijn? | 8 | eerlijk en kort, maar zonder beeld |

Cijfers gelden alleen voor de tekst. Niet gedaan: de pagina in een browser bekeken of naast een concurrent gelegd (geen Chrome voor agents). De hoofdchat kijkt na plaatsen een keer breed en op telefoonmaat.

## Kan (later)
- Beeld in het blok: een KayKit-figuur voor en na (CC0). Dat verkoopt hier meer dan de tekst.
- Blok boven "Where it still needs your hand" zetten, zodat de droom voor de grenzen komt.
- In `sitemap.xml` de datum van `/click-bind/` op de plaatsdag zetten.
