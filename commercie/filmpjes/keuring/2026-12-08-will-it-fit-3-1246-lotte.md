# Keuring TikTok 'Will it fit your printer? Part 3', 8 dec 2026, Lotte
Wat ik keurde: groei/tiktok/fit-3/film-stil.mp4 (commit 6b8faac), LEESMIJ.md, BRON.md, keuring.md (issue #1246, Groei #1244)
Akkoord: nee (alleen door de blinde test; de film zelf is goed genoeg)

Nakeuring na de keurder in de run (die zei ja 8/8/8 na versie 2).

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Bewijs |
|---|---|---|---|---|
| A1 | ffprobe: 1080x1920, 30 bps, 18,17 s, alleen beeldspoor. Klopt met LEESMIJ | feit | hoog | ffprobe, GEZIEN |
| A2 | Beeld 1 (0,5 s): kat steekt ver boven de rode doos van de A1 mini uit, label "A1 mini: too big". Mijn moet 2 uit #1242 is opgelost | feit | hoog | beeld 0,5 s met Read |
| A3 | De knipper in actie staat erin: tik op "Split it for this printer (12 pins)" (9 s), knipper met A1 mini ingevuld en Split to fit (11 s), 4 genummerde delen die draaien (12,5 en 14 s) | feit | hoog | beelden 9 / 11 / 12,5 / 14 s |
| A4 | "4 parts. Each fits the A1 mini." staat boven de regel van de tool "4 numbered parts, all fit the bed", en de maten in LEESMIJ (grootste 173 mm) liggen onder 180 mm | feit | hoog | beeld 12,5 s, LEESMIJ |
| A5 | "Nothing uploaded" op het eindbeeld klopt met de live pagina's | feit | hoog | curl /tools/split/ en /tools/fit/, beide 200, tekst "nothing uploaded" en "never leaves your computer" |
| A6 | Op 5 s zegt de ondertitel "Only 1 of 9 printers fits it", maar de kijker toont "Bambu Lab A1: too big" terwijl de muis op de H2D staat. Klein, maar de kijker hangt een stap achter | feit | midden | beeld 5 s |
| A7 | Delen niet zelf nagemeten: de STL staat niet in de repo. Ik vertrouw op delen.mjs en de keurder in de run | vermoeden | midden | node delen.mjs op kat-320mm.stl |

## Deel B: regels
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | **Geen blinde test GESLAAGD voor beeld 1.** blindtest.yml faalt nog: laatste vier runs failure (18:31 tot 20:07 UTC), geen uitslag voor fit-3 in organisatie/blindtest/uitslag | feit | hoog | opdracht keurder, CLAUDE.md, blindtest/LEESMIJ.md |
| B2 | Geen "printed", geen "clicks", geen AI, geen "not print tested". CC0 met bron en credit in de posttekst | feit | hoog | harde regel 5 |
| B3 | Cijfers in LEESMIJ hebben GEZIEN | feit | hoog | harde regel 5 |
| B4 | utm_source=tiktok met eigen campaign willitfit3; link geeft 200 | feit | hoog | meten |

## Deel C: leuk en fijn?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Beeld 1 oogt nog bijna als Part 1 en 2 (zelfde lijst, zelfde blauw) | ander kleur model of de knipdelen al half in beeld | klein |
| C2 | Het lange grijze formulier van de knipper (11 s) is saai | dat stuk korter, sneller naar de delen | klein |
| C3 | Draaiende gekleurde delen op 12 tot 15 s zijn het sterkste beeld van de reeks | zou als beeld 1 ook kunnen werken (dan wel opnieuw blinde test) | midden |

## Deel C: goed genoeg?
| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit? | 8 | Echte tool, echte actie, de beloning is groot in beeld. Naast de lat (één tool in actie, korte haak) staat het nu |
| Zou ik het bekijken? | 8 | Haak laat "te groot" nu echt zien, en binnen 12 s zie je het antwoord |
| Zou Thijs er trots op zijn? | 8 | Eerlijk, nagemeten, en de film doet wat hij zegt |

## Moet
1. Blinde test GESLAAGD voor beeld 1 (groei/tiktok/fit-3/eerste-beeld.png) zodra blindtest.yml werkt (hoofdchat, #1236). Daarna is dit akkoord ja zonder nieuwe keuring van de film.

## Kan
- A6: kijker op 5 s gelijk laten lopen met de ondertitel.
- C1, C2.
