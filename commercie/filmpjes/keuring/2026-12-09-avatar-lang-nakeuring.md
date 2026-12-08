# Keuring lange YouTube-video 'VRoid avatar to poseable 3D print' (nakeuring, regisseur-71, run 48175415393), wo 9 dec 2026, aparte keurder
Wat ik keurde: release regisseur-71 (`avatar-lang.mp4` 5:02, `avatar-lang.srt`, controles), `commercie/filmpjes/regisseur-71/beschrijving.md`. Nakeuring op de keuring van Lotte (`2026-12-08-avatar-lang-1241-lotte.md`).
Akkoord: ja

Hoe bekeken (wo 9 dec ±00:05): losse beelden op 0, 1, 5, 10, 14, 178 tot 200, 214 tot 224, 260 tot 302 s en beeldvellen 176 tot 212 s, 212 tot 236 s, 278 tot 302 s (ffmpeg, met Read bekeken), de hele srt gelezen (48 regels), ffprobe zelf gedraaid, prijzen en links met curl.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Moet-punt Lotte (B1) is weg: na de hookvraag (0:00 tot 0:04) volgt meteen zin 2 "In this video I take a VRoid avatar from the VRM file all the way to printable parts with joints, step by step, in Blender." Geen "Yes.", geen belofte dat de print werkt of beweegt. Nergens anders in de srt een "Yes" of een vergelijkbare belofte | feit (GEZIEN, srt regel 1 en 2, beeld 10 s) | hoog | |
| A2 | Zin 28 (srt 32, 3:00,5 tot 3:06,4) "Done: 8 joints, in 9 parts. The thinnest bits, like parts of the skirt, are left out." Klopt met beeld: lijst "8 joints" in het paneel, en Pro's melding (in beeld vanaf ±3:11) zegt "910 loose bits thinner than the voxel left out (a thin skirt or frill ...". Er wordt niet meer naar een melding verwezen die nog niet in beeld staat, en "frills I mentioned" is weg | feit (GEZIEN, beelden 183 en 196 s) | hoog | |
| A3 | Zin 30 (nek, srt 34 en 35, 3:11 tot 3:24): melding met waarschuwingsdriehoek staat in beeld zolang de stem de nek uitlegt; tekst in beeld ("the neck is short or sits inside the head, place it by hand") komt overeen met de stem | feit (GEZIEN, beeldvel 176 tot 212 s) | hoog | |
| A4 | Knie rood (3:40 tot 3:44): onderbeen kleurt rood met "+3° past limit" en "+11° past limit", daarna terug naar groen op 0. Klopt met "Go past the stop and it turns red" | feit (GEZIEN, beelden 220,5, 222,5, 224 s) | hoog | |
| A5 | Hoofdstukken in beschrijving.md zijn gelijk aan avatar-lang-hoofdstukken.txt (9 van 9) en vallen elk op het begin van de juiste zin in de srt (0:34 zin 5, 1:10 zin 11, 1:39 zin 16, 2:15 zin 23, 2:44 zin 28, 3:25 zin 36, 4:11 zin 43, 4:22 zin 45) | feit (GEZIEN) | hoog | |
| A6 | Prijzen: dortus.com/avatar/ noemt "$19 once" en "$29)"; stem en beschrijving zeggen $19 en $29. Alle drie links in de beschrijving geven 200 (curl -L, di 8 dec 23:06 UTC) | feit (GEZIEN, curl) | hoog | |
| A7 | ffprobe: h264 1920x1080, r_frame_rate en avg_frame_rate 30/1, aac 48 kHz, 302,63 s; ffprobe.txt: 0 tijdstempels buiten 1/30 s; geluid_check GOED; synchroon 41 van 41, grootste afwijking 0,08 s | feit (GEZIEN, zelf gedraaid plus bestanden) | hoog | |
| A8 | Kan-punten Lotte opgelost: C3 na de laatste zin (eind 4:50) nog ±12 s rustig draaiend eindbeeld, ruimte voor een eindscherm; C4 muispijl staat aan het eind linksonder, niet op het label "Left knee" | feit (GEZIEN, beeldvel 278 tot 302 s, beeld 299 s) | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen "printed", geen "clicks", geen "not print tested", geen AI in titel, beeld of stem; "Print the Fit test strip first: every printer is different." staat erin (2:00) en in de beschrijving | feit (GEZIEN, srt en beschrijving) | hoog | CLAUDE.md 5 |
| B2 | "You get the files: we don't print or ship." in stem en beschrijving | feit (GEZIEN) | hoog | regel 5 |
| B3 | Geen persoonsgegevens in beschrijving of in de bekeken beelden | feit (GEZIEN) | hoog | regel 2 |
| B4 | Laatste zin "Pro always tells you why a joint was skipped" is een belofte voor elke avatar. Op deze avatar klopt het (nek), maar "always" is breder dan getest | vermoeden (GOK) | laag | regel 5: beloof niet meer dan getest is |

## Deel C: zou een kijker het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Het getal 910 in de melding wordt niet genoemd; door zin 28 ("thinnest bits ... left out") is de driehoek nu wel begrijpelijk | eventueel later: "Pro tells you how many." | klein |
| C2 | Ondertitel toont "doesn 't" met een gat voor de apostrof (3:11) | lettertype of tekenruimte nalopen in de ondertitelmaker | klein |
| C3 | Knie-plaats en koperfeedback (Lotte C2) vallen buiten deze nakeuring; hoofdchat loopt dat na voor plaatsen | | |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste? | 8 | Echte Blender, grote ondertitels, rustig eindbeeld, hoofdstukken kloppen. Vergelijking als bij Lotte: "How to 3d print Vroid models with Blender" (https://www.youtube.com/watch?v=uGuBhhExV3U, die film niet zelf bekeken, GOK over hun niveau) |
| Zou ik het bekijken of kopen op basis hiervan? | 8 | Precies de zoekvraag, elke stap in beeld; grove watertight-figuur blijft het zwakste beeld (product, geen filmfout) |
| Zou Thijs er trots op zijn? | 8 | De belofte in de eerste seconden is weg en de melding wordt nu uitgelegd; dat waren de redenen voor Lotte's 7 |

## Moet (blokkeert akkoord)
Geen.

## Kan (mag later)
- B4: "always" in de laatste zin zachter maken ("Pro tells you why a joint was skipped").
- C1: één zin over het aantal losse stukjes.
- C2: gat voor de apostrof in de ondertitels.
- Lotte C2 (knie-plaats) blijft voor de hoofdchat om na te lopen voor plaatsen.
