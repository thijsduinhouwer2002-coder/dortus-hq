# Nalooplijst hooks TikTok-wachtrij 1 tot 14 dec (#704, punt 1)

Regisseur, di 1 dec ±13:30 NL. Per filmpje de eerste 2 seconden bekeken (beeld op 0; 0,5; 1; 1,5; 2 s, strook `strook-oud-begin-13-tiktoks.jpg`) en gemeten met `beweging.py` (gemiddeld verschil tussen opeenvolgende beelden op een verkleinde grijze versie, schaal 0 tot 255; onder 0,1 = stilstaand beeld). Alle cijfers GEZIEN.

Lat (uit #704 en `marketing/hooks-onderzoek.md`): beweging vanaf beeld 1, tekst die de kijker aanspreekt, midden in de actie, te snappen zonder geluid.

| Dag | Filmpje | Tekst in beeld 0 | Beweging 0 tot 1 s | Oordeel |
|---|---|---|---|---|
| 1 dec | rig naar figuur (v8c) | reclamezin | | al vervangen door hook b3 (hoofdchat 1 dec 09:40) |
| 2 dec | cuts-draw-cut | "No seam through the face? Draw your own cut:" | 0,24, camera loopt vanaf beeld 3 | goed |
| 3 dec | gratis-get-extensions | "Want a knee that bends?" | 0,01, eerste 30 beelden gelijk | **vervangen**: inzoom vanaf beeld 1 (nu 1,85) |
| 4 dec | pro-stl-knie | omslagbeeld knie, dan "Got an STL with no rig?" | 0,43, na het omslag stil | **vervangen**: inzoom op omslag en daarna (nu 2,27) |
| 5 dec | cuts-fittest | omslag "TEST FIT FIRST", dan "Too big for your printer?" | 1,88 | goed |
| 6 dec | pro-een-knop | "Still cutting it apart by hand?" | 0,31, draaiende render vanaf beeld 1 | goed |
| 7 dec | gratis-stl-knie | "Figure STL that can't bend?" | 0,01, eerste 30 beelden gelijk | **vervangen**: inzoom vanaf beeld 1 (nu 1,57) |
| 8 dec | cuts-bed | "Too big for your bed? 520 mm tall. Bed: 256 mm" | 0,55, camera loopt vanaf beeld 3 | goed |
| 9 dec | pro-mixamo | omslag heup, dan "Got a character with a Mixamo rig?" en File > Import | 0,94, knip op 0,5 en 1,5 s | goed (kan: het grijze importvenster op 0,5 tot 1,5 s is saai) |
| 10 dec | cuts-paard | "Model too big for your printer? One click splits it:" | 0,41, camera loopt vanaf beeld 4 | goed |
| 11 dec | pro-eindstop | "Knee bends too far?" | 0,33, draaiende render vanaf beeld 1 | goed |
| 12 dec | ebb-dieren | "Which one breathes with you tonight?" | 6,21, nieuw dier elke 0,3 s | goed |
| 13 dec | pro-rig-export | omslag heup, dan "Rigged a character in Blender?" | 0,33, na het omslag stil | **vervangen**: inzoom op omslag en daarna (nu 2,81) |
| 14 dec | cuts-lite-gratis | "Too big for your bed?" | 0,07, bijna stil | **vervangen**: inzoom vanaf beeld 1 (nu 1,18) |

Uitkomst: 8 goed, 5 vervangen, 1 eerder al vervangen.

## Wat de nieuwe begin-2-seconden zijn
Geen nieuwe opname en niets bijgetekend: een rustige inzoom (5 tot 6%) op de echte opname, zoals een maker in zijn montage doet. Begint op beeld 1 met vaart en loopt in 1,5 s uit (bij een omslagbeeld van 0,5 s: eerst 0,5 s op het omslag, na de knip opnieuw), houdt vast tot de eerste knip, daarna is de film gelijk aan het origineel. Het middelpunt ligt op de tekst, zodat de tekst stil blijft staan en het beeld erachter dichterbij komt. Script: `zoom.py`.

Gelijk gebleven: beeld 0 (gemiddeld verschil 1,3 tot 1,7 op 255, alleen door opnieuw coderen), aantal beelden, lengte, tekst, geluid. Daardoor blijft de blinde test van het eerste beeld geldig.

| Bestand | Beelden | 30/1 | Tijdstempels buiten 1/30 s | geluid_check |
|---|---|---|---|---|
| 2026-12-03-tiktok-gratis-get-extensions-beweegt.mp4 | 721 (gelijk) | ja | 0 | GOED, -13,4 dB, piek -2,1 dB |
| 2026-12-04-tiktok-pro-stl-knie-beweegt.mp4 | 951 (gelijk) | ja | 0 | GOED, -13,6 dB, piek -1,5 dB |
| 2026-12-07-tiktok-gratis-stl-knie-beweegt.mp4 | 626 (gelijk) | ja | 0 | GOED, -13,4 dB, piek -2,1 dB |
| 2026-12-13-tiktok-pro-rig-export-beweegt.mp4 | 843 (gelijk) | ja | 0 | GOED, -13,4 dB, piek -2,1 dB |
| 2026-12-14-tiktok-cuts-lite-gratis-beweegt.mp4 | 777 (gelijk) | ja | 0 | GOED, -13,4 dB, piek -2,1 dB |

mpdecimate laat in de eerste 2,5 s alleen beelden vallen aan het eind van een uitlopende beweging en op het stilstaande omslagbeeld; geen haperingen. Strook nieuw begin: `strook-nieuw-begin-5.jpg` (beeld 0; 0,27; 0,5; 1; 1,5; 2 s, voor 4 en 13 dec 0; 0,27; 0,47; 0,5; 1; 2 s).

## Wachtrij
De 5 wachtrij-md's hebben een regel "nieuwe versie" onder het bestand. Tot Daan ja zegt plaatst de Maker van Roep het oude bestand; na de ja het nieuwe. Wat al in Metricool staat, verandert niet vanzelf.

## Ronde 2 voor 7, 13 en 14 dec (Daan #753: inzoom als hook 6,5; 3 en 4 dec blijven bij de "beweegt"-versie)
Regisseur, di 1 dec ±14:27 NL. Beeld 0 gelijk (alleen opnieuw gecodeerd), daarna meteen naar de eerste handeling geknipt in de echte opname. Niets bijgetekend. Geluid: dezelfde muziek doorlopend vanaf 0 (er zitten geen klikgeluiden aan het beeld vast: de drie sporen zijn gelijk, GEZIEN), aan het eind 0,5 s uitgefaded. Script: `knip_r2.py` (beeldlijst), voor 14 dec daarna `zoom.py` (nu met ANKER_X).

| Dag | Bronbeelden in volgorde | Wat de kijker in seconde 0 ziet | Beelden | Lengte | 30/1, buiten 1/30 s | geluid_check | beweging 0 tot 1 s |
|---|---|---|---|---|---|---|---|
| 7 dec | 0, 28 tot 625 | cursor op weg naar de knie, knie geselecteerd op 0,43 s, camera beweegt vanaf 0,93 s | 599 | 19,97 s | ja, 0 | GOED, -13,4 dB, piek -2,1 dB | 0,19 |
| 13 dec | 0, 405 tot 447, 28 tot 57, 96 tot 842 | na het omslag de echte inzoom op de heup, label "Right hip ±30°" beweegt mee; de hookvraag blijft staan (tekstkader van beeld 0 over 405 tot 447); dan de uitleg; stil stuk 58 tot 95 eruit | 821 | 27,37 s | ja, 0 | GOED, -13,4 dB, piek -2,0 dB | 0,84 |
| 14 dec | 0, 44 tot 776, snelle inzoom 12% in 0,4 s (beeld 1 tot 40, middelpunt x 330, y 1700 zodat de tekst stil staat) | cursor bij het paard, paard komt dichterbij, klik op het paard op 0,73 s, inzoom los bij de tekstwissel op 1,33 s | 734 | 24,47 s | ja, 0 | GOED, -13,4 dB, piek -2,1 dB | 1,77 |

Alle cijfers GEZIEN (ffprobe, `beweging.py`, `geluid_check.py`). Beweging bij 7 dec is laag als getal omdat alleen cursor en selectie bewegen; de handeling zelf zit op 0,43 s. Strook: `strook-r2-begin-3.jpg` (beeld 0; 0,1; 0,3; 0,5; 1; 1,5 s; rijen 7, 13, 14 dec).
