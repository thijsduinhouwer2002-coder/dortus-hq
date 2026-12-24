# D74: zin over het tweede gewricht op dortus.com (do 24 dec 2026)
**Uitslag:** patch klaar voor 8 pagina's. Niets live gezet. Aparte keurder en een taalkeurder voor Koreaans en Chinees zijn nog nodig.
**Belangrijk, los van deze patch:** `d57-japans.patch` past sinds 9f9355b niet meer op de live site (`/ja/avatar/` kreeg daar een nieuwe regel). `d74-d57-japans-hersteld-2412.patch` is dezelfde patch met alleen die ene buurregel bijgewerkt. D57 of de hoofdchat: eerst over `d57-japans.patch` heen kopiëren, anders stopt `d57-plaats.sh`.

## Plaatsen (elke volgorde met D57 kan)
1. `git apply --index d74-tweede-gewricht-2412.patch` op een verse kopie van de live site.
2. Sitemapdatums: `python d57-controle.py sitemap MAP BASIS 2026-12-24 d74-tweede-gewricht-2412.patch` (zit met opzet niet in de patch), daarna `links MAP BASIS`.
3. Pas als `/ja/click-joints/free/` bestaat (na D57): ook `d74-ja-gratis-na-japans-2412.patch`.

## Wat er staat, in het Nederlands
| Pagina | Betekenis |
|---|---|
| `/click-joints/free/`, bij "Too close or too thin" | Er is niets gesneden. Zet Exploded view uit en Bend terug op 0 als je die hebt verschoven. Klik dan de borst (2), zet de 3D-cursor opnieuw op de andere knie (3) en klik Place joint. |
| zelfde, onder "Now your own character" | Bend geprobeerd? Zet hem op 0 voor je de cursor voor het volgende gewricht zet, anders kan de snede geweigerd worden. |
| `/click-joints/docs/` stap 3 en `/click-joints/vroid/` | Voor elk volgend gewricht: Exploded view uit, Bend terug op 0 als je die hebt verschoven, klik het deel dat je wilt snijden. Zet pas daarna de cursor. Ook bij Pro met de hand. |
| docs: Exploded view, knoppen per lichaamsdeel, drie meldingen | Zelfde regel, plus: laat je hem aan, dan kan een goede plek geweigerd worden. |
| `/ko/avatar/`, `/zh-hans/avatar/`, `/zh-hant/avatar/` stap 4 | Voor het volgende gewricht: Exploded view uit, Bend op 0 als je die hebt verschoven. Klik dan het deel dat je wilt snijden en zet de cursor op de plek van het volgende gewricht. |
| `/ja/click-joints/vroid/`, onder de stappen | Zelfde regel, met de namen van de twee meldingen, en: geldt ook bij Pro met de hand. |
| `/ja/click-joints/docs/`, melding "Too thin" | Bij een tweede of later gewricht: kijk eerst of Exploded view uit is en Bend op 0. Stap 8 daar was al goed. |

## Keuzes
- **Bend heet in Blender in een andere taal anders** (GEZIEN in de taalbestanden van 4.2.23 en 5.3.0): ベンド, 굽히기, 弯曲, 彎曲. Daarom staat die naam er in het Japans, Koreaans en Chinees tussen haakjes bij. Exploded view en Place joint staan niet in die bestanden en blijven Engels. Niet op een scherm gezien.
- "Als je die hebt verschoven": Bend staat standaard op 0 en is pas zichtbaar als er een kogelgewricht is. Zo zoekt een beginner niet voor niets.
- Koreaans en Chinees wijken licht af van de zinnen van D61: Bend erbij, en hetzelfde woord voor "deel" als de rest van de pagina (파츠, 零件).
- Japans `/vroid/`: de zin staat onder de stappen en niet erin, omdat D57 dat hele blok vervangt.
- Op `/free/` loopt een proef tot 60 bezoeken of 20 jan. Er zijn twee hulpzinnen gewijzigd, geen link of knop.

## Hoe zeker ben ik van de taal?
Engels: hoog. Japans: hoog tot midden. Vereenvoudigd en traditioneel Chinees: midden tot hoog. Koreaans: midden. Alles door mij nagelezen als beginner, niet door een moedertaalspreker.

## Getest op kopieën
- Patch gemaakt op ddcca92, past ook op 2df3fe7 (live om 05:12). De scripts zijn op ddcca92 gedraaid. Past voor en na `d57-japans` (hersteld) en `d57-gidsen`, met op 2df3fe7 precies dezelfde eindstand. `d45-hulppagina` past er daarna ook nog op.
- Achter elkaar op een kopie met deze patch erin: `d57-plaats.sh nu-ja` goed, `d74-ja` erop, `d68-m61.sh` (oefening) SCHOON, `d57-plaats.sh 29dec` met `d47-wissel.py site1` goed. Links en `check.py` goed.
- **Let op, 29 dec:** `d47-zips.json` en `d47-wissel.py` staan sinds 04:25 weer op concept b, maar de winkelzip op schijf is c (c68fc691). Zo stopt stap 29dec met "verkeerde zip" (GEZIEN). In mijn oefening stonden de sha's van c in een kopie; de echte bestanden heb ik niet aangeraakt.
- Geen browser geopend, geen Blender gedraaid.
## Open
- Pro: de fout is daar uit de code gelezen (E18), niet door mij in Blender gemeten.
- Niet in de patch, wel zelfde valkuil: het nieuwe stuk `/click-joints/#no-rig` en de gidsen mixamo, ai-3d-model-poseable en articulated-figure (Pro met de hand). Zin: "Before each next joint, turn off Exploded view, set Bend back to 0 if you moved it, and click the part you want to cut."
- Vraag voor wie `#no-rig` testte ("hips mostly failed"): stond Exploded view toen uit? Zo niet, dan kan een deel van die missers deze fout zijn (GOK).
