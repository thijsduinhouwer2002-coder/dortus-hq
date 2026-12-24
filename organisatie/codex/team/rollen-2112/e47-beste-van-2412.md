# E47: Click Bind rekent er een paar uit en houdt zelf de beste (do 24 dec 2026)
**In gewone taal.** Het idee werkt: met de oude versie 0.2.4 worden 57 van de 98 figuren bruikbaar in plaats van 45, en ze komen ook echt dichter bij het origineel. De beste keuzeregel is heel simpel: buig het figuur en houd de manier die het minst uitrekt; slimmere regels deden het slechter. Hoe beter onze eigen manier wordt, hoe minder dit toevoegt, dus voor 0.3 verwacht ik maar ongeveer 5 figuren extra. **Niet in 0.3 bouwen; pas in 0.4, en alleen als 0.3 zelf de 98 haalt en een nieuwe telling de grens onderaan haalt.**
GEZIEN = zelf nagerekend uit de ruwe uitslagen, GOK = schatting. Niets in Blender gedraaid. Som van E45 nagerekend: klopt (57 met kiezen, 45 voor 0.2.4, 52 als je alle vier gratis wegen zelf probeert).

## 1. Plafond en wat een regel ervan haalt (98 figuren, 69 makers, GEZIEN)
Winst / gelijk / verlies volgens "dichter bij het origineel" (`maat.vergelijk`). Manieren: 0.2.4, voxelkopie, losse delen.
| | Bruikbaar | Surface Heat | Voxelkopie | Losse delen | Automatic Weights |
|---|---|---|---|---|---|
| Altijd 0.2.4 | 45 | 44 / 5 / 49 | 31 / 34 / 33 | 57 / 7 / 34 | 81 / 9 / 8 |
| **Kleinste rek kiezen** | **57** | **59 / 5 / 34** | **34 / 57 / 7** | 64 / 18 / 16 | 89 / 4 / 5 |
| Plafond (kent het antwoord) | 56 | 62 / 6 / 30 | 44 / 54 / 0 | 70 / 28 / 0 | 93 / 3 / 2 |
| Plafond met Surface Heat erbij | 61 | 63 / 34 / 1 | 58 / 40 / 0 | 81 / 17 / 0 | 93 / 2 / 3 |
Het plafond kiest op dichtbij, daarom staat er 56; kies je op bruikbaar, dan 57. Meer zit er met deze drie dus niet in. Surface Heat toevoegen helpt de regel niet: weer 57.
Tegen 0.2.4 zelf: 31 beter, 62 gelijk, 5 slechter. Slechter dan minstens een gratis weg: van 57 naar 41 figuren. De winst zit bij anime (4 naar 10 van 13) en kleding (6 naar 9 van 17), niet bij robots en losse delen (22 van 46 blijft 22).

## 2. Welk signaal kiest goed? Eerlijke toets
Afgesteld zonder de maker van het figuur waarop geteld wordt, en apart: afgesteld op 64, geteld op de laatste 34.
| Regel | Bruikbaar 98 | Tegen Surface Heat | Bruikbaar laatste 34 |
|---|---|---|---|
| Kleinste rek, niets afgesteld | **57** | 59 / 5 / 34 | **17** (0.2.4: 13, plafond 17) |
| Rek met afgestelde voorsprong per manier | 57 | zelfde: afstellen kiest voorsprong nul | 17 |
| Zes geleerde regels (rek, lege punten, soort figuur, waarschuwingen) | 52 tot 54 | 49 tot 54 winst | 15 tot 17 |
- **Zekerheid:** 12 bruikbare erbij, 95% tussen 5 en 20; netto 26 dichterbij dan 0.2.4, tussen 15 en 38 (makers opnieuw getrokken). 59 van 98 is precies 60%, dus geen veilige marge.
- **Per paar:** kleinste rek wijst de betere aan bij 81% (0.2.4 tegen voxelkopie), 76% (tegen losse delen), 67% (tegen Surface Heat). Aantal lege punten zegt niets (33 tot 64%).
- **Zwakke plek:** de rek is gemeten in dezelfde houding als de fout. In het echt moet de eigen posecontrole dit doen, met andere houdingen. Die is het bij 81 van de 98 eens met deze rek. Alleen wisselen als hij waarschuwt geeft 54 bruikbaar, 20 beter en 3 slechter.
- **De waarneming van E34 houdt niet stand bij 0.2.4:** de posecontrole waarschuwt bij 29 van de 98, daarvan verliezen er 27 van gratis, maar hij mist 30 van de 57 verliezen. Dus: een waarschuwing klopt bijna altijd, stilte bewijst niets. Voor 0.3 op de 98 nog niet gemeten.
- **Ver van het bot, sprongen, links tegen rechts:** niet te rekenen op de 98, want de gewichten zijn niet bewaard. Kleine proef buiten Blender, 10 figuren, 3 eigen manieren, 19 paren met de kern van 0.3: rek 19 goed, posecontrole 17, links-rechts 14, sprongen 12 van 18, ver van het bot 4. Een teken, geen bewijs: de kern van 0.3 wint daar altijd. Ver van het bot misleidt: de laagste waarde hoort meestal bij de manier met veel foute punten, niet bij het origineel.

## 3. Hoeveel blijft over bij een betere kern?
| Basis | Figuren | Alleen | Met kiezen | Dichterbij / verder dan de basis |
|---|---|---|---|---|
| 0.2.4 | 98 | 45 | 57 | 31 / 5 |
| Laatste code van het cloudproject | 34 | 18 | 20 | 3 / 3 (tegen Surface Heat van 26 naar 24 winst) |
| 0.3 plus losse delen (voxelkopie niet gemeten) | 20 | 16 | 17 | 1 / 0 |
Verwacht bij 0.3 op 98: rond 5 bruikbare erbij (GOK, tussen 0 en 10). Kans op de grens hieronder: 1 op 3 (GOK).

## 4. Mag het, en hoe lang duurt het?
- **Mag:** ja. Voxelkopie en losse delen zijn gewone Blender-stappen, kiezen is eigen code. Surface Heat niet meeleveren en niet nodig. Niet uniek: CageSkin doet de voxelkopie gratis (DERDEN, E45).
- **Tijd (cloudmachine, GEZIEN):** twee manieren erbij kosten midden 3,6 s, 1 op 10 meer dan 9 s, langste 36 s. Alleen rekenen na een waarschuwing of een mislukking: 65 van de 98 wachten dan niet langer. De posecontrole per extra manier komt erbij (niet gemeten).

## 5. Oordeel: 0.4, met deze grens vooraf
0.3 is bevroren en krijgt hiermee geen tweede kans: haalt hij GRENS.md niet, dan stopt Click Bind. Vorm voor 0.4: 0.3 rekent, waarschuwt de eigen posecontrole, dan ook voxelkopie en losse delen, en de kleinste rek volgens die controle blijft.
Bouwen alleen als **alle** punten kloppen: (1) grens van E45: minstens 7 bruikbare meer dan 0.3 alleen en minstens 60 van 98; (2) nieuw: minstens 10 figuren dichterbij dan 0.3 alleen en hooguit een derde daarvan verder weg, want bruikbaar telt de rek zelf mee; (3) niet minder winst tegen Surface Heat dan 0.3 alleen; (4) bevestigd op **40** nieuwe figuren van nieuwe makers in plaats van 20: bij 5 op 98 verwacht je op 20 maar 1 extra, dat is toeval.
**Meting die nodig is:** bij de 98 met 0.3 per manier de gewichten bewaren (npz, met kop en staart van de botten) en de posecontrole op elke manier draaien, ook op de gratis wegen. `meet_030.py` bewaart nu geen gewichten. Daarna is alles hier minuten rekenwerk.
Bestanden: `producten/bind-to-rig/proef-beste-van/` (kiezer.py, extra.py, signalen.py, proef_signalen.py).
