# Controle wachtrij 1 tot 15 dec: 'not print tested', 'print tested', 'tested by us' en AI

Regisseur, ma 30 nov ±19:45 NL, issue #678. Alles GEZIEN tenzij anders gezegd.

**Hoe gekeken**
- Tekst: grep op `print tested`, `tested by us`, ` AI`, `AI-` in elke .md van 1 t/m 15 dec. Telt alleen in titel, tekst en eerste reactie (wat naar buiten gaat). Treffers in de eigen controlelijst ("geen AI-beeld: ja") of bronnen tellen niet als fout; de twee bronregels met de letterlijke zin zijn toch weggehaald, zodat niemand ze overneemt.
- Beeld: elk filmpje dat een .md noemt (repo of release) met curl opgehaald, om de 2 s een beeld plus het laatste beeld (eindkaart), 33 filmpjes, tekstherkenning (tesseract) over alle beelden op "tested", "Measured", "AI", "voice". Daarnaast met eigen ogen een overzicht van alle beelden bekeken van elk filmpje dat nog naar buiten kan (12 stuks, onderregels en eindkaart gelezen).

**Uitslag**

| bestand (.md) | filmpje | status .md | tekst | beeld | wat |
|---|---|---|---|---|---|
| 2026-12-01-yt-lang-cuts-split-stil | repo .mp4 (89,9 s) | keuring r2 | GOED | GOED | eindregel "Click Cuts: link in the description", geen verboden zin |
| 2026-12-01-yt-lang-zoek-articulated-3d-prints | youtube-zoek-1 / -2 | ingepland, Metricool 440578342 | GOED (hoofdchat haalde de zin 30 nov weg) | **FOUT in zoek-1**, GOED in zoek-2 | zoek-1: "Measured in Blender, not print tested by us yet." onderin 0:00 tot ±0:10, bij Good to know en op de eindkaart. Vervanging youtube-zoek-2 (zelfde opname, alleen die zin anders), Daan ja #672. Regel "bestand:" stond nog op zoek-1, nu op zoek-2 |
| 2026-12-01-yt-short-cc-pas | regisseur-20 | vervallen | GOED | GOED | gaat niet uit |
| 2026-12-01-yt-short-cuts-fittest | repo .mp4 en -eind.mp4 | groen | GOED | GOED | "Print this block first", "Every printer is different" |
| 2026-12-01-yt-short-cuts-paard | repo v8b.mp4 | concept | GOED | GOED | |
| 2026-12-01-yt-short-gratis-stl-knie | repo .mp4 | klaar om te plaatsen | GOED | GOED | |
| 2026-12-01-yt-short-tip-plat | regisseur-4 | rood (vervangen door -v2) | **FOUT** | **FOUT** | "Measured in Blender, not print tested by us yet." in tekst en de hele film in beeld, plus "Voice: AI text to speech" in de tekst. Al rood en vervangen door -v2, die ook vervallen is: gaat niet uit, dus geen nieuwe versie |
| 2026-12-01-yt-short-tip-plat-v2 | regisseur-7 | vervallen | GOED | GOED | gaat niet uit |
| 2026-12-02-yt-short-cc-nummers | regisseur-21 | vervallen | GOED | GOED | gaat niet uit |
| 2026-12-02-yt-short-ebb-sea-friends | ebb-roep-1 | rood | GOED | GOED | geen verboden zin; staat om een andere reden op rood |
| 2026-12-02-yt-short-pro-stl-stil | repo .mp4 | ingepland op YouTube (EXUnYa1Bvvk) | GOED | GOED | "Print the Fit test first", "Every printer is different" |
| 2026-12-02-yt-short-tip-glad | regisseur-7 | vervallen | GOED | GOED | gaat niet uit |
| 2026-12-03-yt-lang-zoek-blender-hinge-3d-print | youtube-zoek-1 / -2 | ingepland, Metricool 440578360 | GOED (zin 30 nov weggehaald) | **FOUT in zoek-1**, GOED in zoek-2 | zelfde als 1 dec; .md wees al naar zoek-2 (Daan ja #672) |
| 2026-12-03-yt-short-cuts-bed-stil | repo .mp4 | klaar om te plaatsen | GOED | GOED | |
| 2026-12-03-yt-short-tip-voet | regisseur-8 | vervallen | GOED | GOED | gaat niet uit |
| 2026-12-04-yt-short-cuts-lite-get-extensions | repo .mp4 | pas na Lite live | GOED | GOED | |
| 2026-12-04-yt-short-tip-binnen | regisseur-9 | vervallen | GOED | GOED | gaat niet uit |
| 2026-12-05-yt-short-tip-val | regisseur-10 | vervallen | GOED | GOED | gaat niet uit |
| 2026-12-06-yt-short-tip-tekst | regisseur-11 | vervallen | GOED | GOED | gaat niet uit |
| 2026-12-07-yt-short-tip-export | regisseur-12 | vervallen | GOED | GOED | gaat niet uit |
| 2026-12-08-yt-short-tip-dubbel | regisseur-13 | vervallen | GOED | GOED | gaat niet uit |
| 2026-12-09-yt-short-pro-robot-delen | regisseur-14 (gewoon en sale) | vervallen | GOED | GOED | gaat niet uit |
| 2026-12-10-yt-short-pro-botnamen | regisseur-16 (gewoon en sale) | vervallen | GOED | GOED | gaat niet uit |
| 2026-12-11-yt-short-pro-enkels | regisseur-17 (gewoon en sale) | vervallen | GOED | GOED | "AI" staat alleen in een interne notitie, niet in de post |
| 2026-12-12-yt-short-tip-speling | regisseur-18 | vervallen | GOED | GOED | "Measured after the cut" is een meting, geen printclaim |
| 2026-12-13-yt-short-tip-es-kogel | regisseur-22 | vervallen | GOED | GOED | gaat niet uit |
| 2026-12-14-yt-short-pro-mixamo-stil | repo .mp4 | gekeurd | GOED | GOED | |
| 2026-12-15-yt-short-pro-rig-export | repo .mp4 | gekeurd | GOED | GOED | |

**Samen:** 28 .md, 33 filmpjes. FOUT: 3 filmpjes (youtube-zoek-1 a en b, regisseur-4 tip-plat) en 1 tekst (tip-plat versie 1). Het enige wat echt nog live kan gaan met de fout zijn de twee Metricool-posts die nog de bestanden van youtube-zoek-1 hebben. Voor die twee ligt de vervanging (youtube-zoek-2) gekeurd klaar (Daan ja #672). Tip-plat versie 1 is rood en zijn opvolger vervallen: gaat niet uit.

**Wat in Metricool anders moet** (kan alleen de Maker van Roep of Thijs; staat ook onderaan `berichten/hoofdchat.md`):
1. 440578342 (di 1 dec 17:00): bestand wisselen naar `https://github.com/thijsduinhouwer2002-coder/dortus-hq/releases/download/youtube-zoek-2/zoek-a-articulated-3d-prints-blender-geluid.mp4`.
2. 440578360 (do 3 dec 17:00): bestand wisselen naar `https://github.com/thijsduinhouwer2002-coder/dortus-hq/releases/download/youtube-zoek-2/zoek-b-blender-hinge-3d-print-geluid.mp4`, en de halve zin uit de beschrijving halen als die er nog staat.
Lukt dat niet op tijd: post weghalen (vangnet van de hoofdmanager 18:45).

**Afgerond 30 nov 20:15 NL:** Daan ja 8 op deze lijst (#685). Roep-Maker wisselde beide posts naar youtube-zoek-2 met thumbnail: di 1 dec 17:00 nu 448296907, do 3 dec 17:00 nu 448296730, PENDING (GEZIEN door Roep-Maker, `commercie/geplaatst.md`). De beschrijving in de wachtrij-md's heeft de halve zin niet meer (GEZIEN); de tekst in Metricool kreeg al eerder een tekstwijziging door de hoofdchat (dagrapport), dat kan ik zelf niet zien in Metricool.
