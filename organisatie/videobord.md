# Het videobord op het dashboard van Thijs

> Kopie van 28 dec 2026 uit de projectmap van Dortus (dashboard/videobord.md), voor chats die daar niet bij kunnen. Verschillen ze, dan geldt de projectmap.

Dashboard: https://claude.ai/artifact/MXP1yoQj8QgGyGqRXxvVYx
Slug: `a634a799-9272-4a18-ad17-04dfc33fe9a5`. Alleen Thijs ziet het.

Thijs kijkt alleen nog daar. Staat je video of vraag er niet op, dan weet Thijs het niet.

## Wie doet wat
- **Gepland en Online** haalt de pagina zelf uit Buffer en Metricool als Thijs hem opent. Daar doe je niets voor, als `post` klopt.
- **In de maak en Wacht op jou** komt van de taak die de video maakt. Drie momenten, meer niet:
  1. Je begint: kaartje maken met `stand: "maak"`.
  2. De video is klaar om te bekijken: film en beeld uploaden, `stand: "wacht"`, en een vraag erbij.
  3. Hij is ingepland: `stand: "gepland"` met `post` en `dag`. Of afgewezen: `stand: "weg"`.
- Geen vaste ronde. Kijk nooit alleen of het bord nog klopt.

## Een video: document `videos/<id>`
Schrijven met `db_write`. Bestaat het document al, lees het dan eerst en geef `ifVersion` mee. Gebruik `merge`, zodat de rest blijft staan.

```json
{"titel":"Ridder: passen de pennen?","kort":"Passen de pennen?","p":"click-cuts","soort":"kort","stand":"wacht",
 "tekst":"Over het teststukje dat je eerst print.","film":"/_blob/...","beeld":"/_blob/...",
 "url":"https://claude.ai/code/project/...?thread=...","naar":"Dortus","op":"2026-12-28T20:20:00Z",
 "yttitel":"Print this before you print 13 parts #3dprinting"}
```
- `p`: click-joints, click-cuts, click-bind, click-flex, click-grip of overig. `soort`: kort of lang.
- `film` en `beeld`: upload met `upload_asset` (short hooguit 720 breed, lange 1280 breed, mp4 h264; beeld een jpg van ongeveer 400 breed, bij een lange 640). Zet de url die je terugkrijgt erin, die begint met `/_blob/`. Andere adressen toont de pagina niet.
- `post`: lijst met de nummers van het bericht in Buffer en Metricool, als tekst. Let op: Metricool geeft een nieuw nummer als je een bericht aanpast. Zet daarom ook `yttitel` erin, precies gelijk aan de titel in de planning.
- `dag`: datum en tijd in UTC. `yt`: het nummer van de video op YouTube (11 tekens), als hij online staat.
- `op`: nu, bij elke wijziging. Staat iets langer dan drie dagen op "maak" of "wacht" stil, dan ziet Thijs dat bij "maak".
- `let`: een korte waarschuwing die vet op het kaartje komt. Alleen als het nodig is.

## Een vraag aan Thijs: document `vragen/<id>`
```json
{"titel":"Mogen deze drie riddervideo's online?","tekst":"Eerst de lange, daarna de twee korte.","p":"click-cuts",
 "naar":"Dortus","orde":2,"videos":["ridder-lang","ridder-nummers","ridder-pennen"],
 "opties":["Ja, alle drie online"],"url":"https://claude.ai/code/project/...?thread=...","gemaakt":"2026-12-28T20:20:00Z"}
```
- Een vraag per onderwerp, hooguit drie `opties`. "Iets anders" staat er altijd al bij.
- `orde`: laag is belangrijk. 1 is geld of kopers met een probleem, 2 tot 6 video's, 10 de rest. `"later": true` zet hem onder "Kan later".
- Kan Thijs alleen in de taak zelf antwoorden? Zet de zin in `zin`, dan krijgt Thijs een knop om hem te kopieren.
- Nieuwe vraag, nieuw id. Een oud id dat al beantwoord is, blijft verborgen.

## Na het antwoord
- Klikt Thijs op het bord, dan verdwijnt de vraag daar vanzelf en geeft de dashboardtaak het antwoord door.
- **De taak die de vraag stelde ruimt op beide plekken op:** kaart in de chat sluiten, en `vragen/<id>` verwijderen als Thijs in de chat antwoordde. Zet ook de `stand` van de video goed.
- Een klik op het bord is geen eigen bericht van Thijs in een ander project. Vraagt een taak daar nog om bevestiging, zeg dat dan eerlijk.

## Regels
Nederlands, gewone woorden, geen gedachtestreepjes. Geen gegevens van kopers. Kom niet aan kaartjes van een ander.
