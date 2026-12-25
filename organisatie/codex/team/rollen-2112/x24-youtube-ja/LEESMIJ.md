# X24 · Japanse titels, beschrijvingen en ondertitels voor vijf lange YouTube-video's · vr 25 dec 2026
STATUS: concept, niets geplaatst. Het Japans is door geen Japanstalige gelezen: eerst apart laten keuren. Geen eerdere Japanse titel of ondertitel op deze video's gevonden in `commercie/geplaatst.md`; YouTube zelf niet geopend.

| Volgorde | Video-ID | Titel nu (Engels, eigen logboek) | Duur | Weergaven (GEZIEN, scorebord) | Tijden komen uit |
|---|---|---|---|---|---|
| 1 | Yte--ysR1ZI | Click Joints Pro: your VRoid avatar to a printable figure in Blender (30 s demo) | 0:30 | 34 (24 dec) | tekst in beeld, geen stem |
| 2 | UtrFjU8r1aY | How to Make Two Characters Hold Hands in Blender (VRoid) | 3:42 | nog geen (25 dec live) | `commercie/filmpjes/touch-lang/ondertitels.srt` |
| 3 | 4-3l3MZZWPc | Ball Joints for 3D Printed Action Figures in Blender: One Button from Your Rig | 2:19 | 50 (4 dec) | tekst in beeld, geen stem |
| 4 | J8pO7x3YKdE | How to Split a Helmet for 3D Printing in Blender (Small Printer) | 1:42 | nog geen (25 dec live) | `dortus.com/click-cuts/helmet.vtt`; blok 33 en 34 berekend met de regel uit `montage.py` |
| 5 | m3sNvDOJYQ0 | Hinges for Poseable 3D Printed Figures in Blender: Stops at 115° | 2:07 | 36 (3 dec) | tekst in beeld, geen stem |

Andere lange video's: _jYrQXgm4qU (Click Cuts, 39 weergaven) bewust niet: de stem zegt "4.2 and newer" en raadt 3MF aan, onze pagina raadt allebei af. mpR4AGRZDs8 en 22MkDDqF-9M gebruiken dezelfde opnames als 3 en 5.

## Plaatsen in YouTube Studio (per video)
1. Inhoud, video openen, Details: videotaal op Engels. Titel, beschrijving en miniatuur in het Engels blijven staan.
2. Ondertiteling (Subtitles), taal toevoegen: Japans.
3. Titel en beschrijving: `ja-titel.txt` en `ja-beschrijving.txt` plakken, publiceren.
4. Ondertiteling: bestand uploaden, "met tijdcodes", `ja.srt`, publiceren.
5. Zoekwoorden gelden voor de hele video, niet per taal. `ja-tags.txt` achter de bestaande tags zetten; samen hooguit 500 tekens. Past het niet, dan de eerste vijf.
6. Nakijken: video openen met YouTube op Japans. Titel, eerste twee regels, link en ondertitels in beeld.

## Eerst weten
- **Fout in de Engelse beschrijving van m3sNvDOJYQ0:** de hoofdstukken vanaf het tweede staan 6 seconden te vroeg. Gemeten in het bestand (versie 3): 0:36, 0:50, 1:08, 1:38, 1:48. Het Japans heeft de goede tijden; het Engels nog aanpassen.
- Video 3 en 5 tonen in beeld een oude Engelse zin over printen. De ondertitel zegt daar alleen dat de cijfers uit Blender komen; de beschrijving zegt dat je geen geprinte figuur ziet.
- Click Together heeft geen Japanse pagina. De link gaat naar de Engelse, en dat staat erbij. De feiten komen daar vandaan.
- De maten van de helm (36 cm, 12 en 4 delen) staan niet op de Japanse pagina, wel in de gekeurde `cuts-helm/video.md`.
- De Engelse tekst van video 2 zegt dat de add-on met hulp van AI is gebouwd. In het Japans staat alleen "合成音声" (computerstem), volgens de regel van 23 dec. De hoofdchat beslist of dat zo blijft.
- Oude versies staan eerlijk in de tekst: 1 (1.2.25), 3 (1.1), 4 (1.1.21), 5 (november). Prijs ¥3,000 op BOOTH komt van onze Japanse pagina's; wijzigt die, dan ook hier.

## Meten
- Nieuwe bronnen, nog toe te voegen aan `meters/bronnen.py` (landt: dortus): `yt-demo-pro-ja`, `yt-touch-ja`, `yt-touch-ja-avatar`, `yt-rig-figuur-ja`, `yt-cuts-helm-ja`, `yt-cuts-helm-ja-gids`, `yt-hinge-ja`.
- Vooraf in Studio noteren: per video weergaven en aandeel Japan (Analytics, Publiek). Na 14 dagen opnieuw, plus bezoeken per bron.
- Controle: `python controle.py` (laatste uitslag: 0 fouten; 5, 74, 27, 34 en 17 blokken; breedste regel 17 tekens). `en-bron.srt` is de Engelse bron, alleen voor de controle.
