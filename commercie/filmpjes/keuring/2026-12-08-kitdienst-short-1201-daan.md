# Keuring Short kitdienst "No Blender?" (#1201), di 8 dec 2026, Daan
Wat ik keurde: kit-short.mp4 uit release regisseur-69 (run 48001544625), tijden.json uit dezelfde release.
Akkoord: nee

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het bevestigt |
|---|---|---|---|---|
| 1 | Vanaf zin 5 lopen beeld en ondertitels 2,3 tot 3,4 s achter op de stem. Stem (spraakherkenning faster-whisper base.en, woordtijden): zin 5 17,9 tot 22,5; zin 6 22,7 tot 26,4; zin 7 26,7 tot 30,6; zin 8 30,9 tot 35,3. tijden.json zegt: zin 5 tot 25,0; zin 6 25,3 tot 28,8; zin 7 29,1 tot 34,0; zin 8 34,3 tot 35,3. | feit | hoog | Beelden: op 23,5 s zegt Max "plus a small fit test strip", in beeld staat "AT THE HEIGHT" met de STL-kaart. Op 27,5 s stem "your figure pulled apart", ondertitel "EVERY PRINTER IS". Op 31,5 s stem "We don't print or ship", ondertitel "PULLED APART,". Op 33,5 s stem "you get the files", ondertitel "ALL WITHIN FIVE" (blad: 2026-12-08-kitdienst-short-1201-daan-blad.jpg). Silencedetect: de stilte op 24,98 is de dubbele punt in zin 6, niet de grens 5/6. (GEZIEN) |
| 2 | Zin 8, de eerlijkheidszin "We don't print or ship anything: you get the files", staat als ondertitel maar 1,0 s in beeld en grotendeels onder de verkeerde kaart. Juist deze zin moet je kunnen lezen. | feit | hoog | volgt uit 1 |
| 3 | Tekst klopt met de live pagina (de bouwer heeft het met curl gecontroleerd; ik heb de zinnen tegen voorlees.md gelegd en de stem zegt ze letterlijk zo). | feit | hoog | spraakherkenning |
| 4 | Hook: de vraag staat vanaf beeld 0 groot in beeld, en "but no Blender?" is na 2,9 s gezegd. Prima voor de eerste 1,5 s, omdat de tekst er meteen staat. | feit | hoog | beeld 0 en 1,4 s |

## Deel B: regels
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen AI-beeld, stem Max, voorbeeldkaarten met "Example: free VRoid sample avatar (CC0)". Geen persoonsgegevens. | feit | hoog | regel 5 |
| 2 | Grijze avatar in Blender naast getextureerde render op de kaarten: niet verwarrend, de voetregel zegt dat het een voorbeeld is. 9 tegen 10 delen wordt nergens gezegd, geen probleem. | vermoeden | midden | |

## Deel C: leuk en fijn?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Twee kaarten "YOUR FIGURE PULLED APART" achter elkaar met precies hetzelfde beeld (gezien op 27,5 en 31,5 s). Voelt als stilstand. | Na goede tijden valt de tweede helft vanzelf korter; zo niet: andere uitsnede of de fit test erbij. | klein |
| 2 | Eindkaart 2,4 s. Met de juiste tijden begint zin 8 op 30,9 s en kan de eindkaart ±5 s blijven staan, met "Files only: we don't print or ship" groter dan de huidige kleine voetregel. | klein |

## Is het goed genoeg?
| Vraag | Cijfer | Waarom |
|---|---|---|
| Top, op niveau van de beste? | 5 | Een Short waar de ondertitels 3 s achterlopen ziet er meteen slordig uit; elke goede maker-Short (bv. de knip-video's van @nikko_industries en @layerlab in organisatie/lat/tiktok-2026-12-07-middag.md) heeft ondertitels die woord voor woord meelopen. Opname en kaarten zelf zijn sterk (8 als het synchroon was). |
| Zelf kijken op basis hiervan? | 6 | Eerste helft wel, tweede helft raak je de draad kwijt. |
| Thijs trots? | 5 | Niet zolang beeld en stem uit elkaar lopen. |

## Moet
1. Zinsgrenzen uit woordtijden halen, niet uit stilte. faster-whisper base.en werkt hier (pip install faster-whisper, model komt van HuggingFace; audio als numpy-array geven, het `av.open`-pad faalde bij mij op metadata_errors). Neem per zin het eerste en laatste woord.
2. Daarna opnieuw controleren op 4 tijden (zoals hierboven) dat ondertitel en stem dezelfde woorden hebben.
3. Eindkaart minstens 4 s.

## Kan
- Tweede "pulled apart"-kaart vervangen of inkorten.
- "Files only: we don't print or ship." op de eindkaart groter.

Blinde test eerste beeld: GESLAAGD (7 dec), eerste beeld ongewijzigd. Nakeuring alleen op de moet-punten.

## Nakeuring Daan, 8 dec 10:55 (#1207, release regisseur-69, commit 723aaf2)
Akkoord: **ja** (8/8/8)

Zelf nagemeten: faster-whisper base.en op de klare kit-short.mp4 (woordtijden, GEZIEN) en 14 beelden van 18,3 tot 36,2 s zelf bekeken.
| # | Moet-punt | Uitslag | Bewijs (GEZIEN) |
|---|---|---|---|
| 1 | Sync vanaf zin 5 | Opgelost | Woorden: "You" 17,92, "plus" 22,48, "And" 26,70, "We" 30,82; tijden.json 17,90 / 22,57 / 26,63 / 30,79. Ondertitels gelijk met stem: 24,0 s TEST STRIP TO, 25,6 s EVERY PRINTER IS, 28,4 s PULLED APART, 31,0 s WE DON'T PRINT, 32,2 s ANYTHING:, 33,2 s YOU GET THE, 34,6 s DESCRIPTION. Kaarten volgen de zinnen (fit test vanaf 22,8, figuur uit elkaar vanaf 27,1). |
| 2 | Eerlijkheidszin lang genoeg in beeld | Opgelost | "We don't print or ship anything: you get the files" van 31,0 tot ruim 33,2 s als ondertitel, plus vaste voetregel op de eindkaart. |
| 3 | Eindkaart minstens 4 s | Opgelost | Eindkaart begint tussen 30,5 en 30,7 s, film eindigt op 36,5 s: ongeveer 5,9 s. |

Cijfers: de opname en kaarten waren al sterk; wat het onder 8 trok was alleen de sync. Nu loopt alles gelijk.
Kan (blijft): "Files only: we don't print or ship." op de eindkaart is nog klein grijs-wit; groter maakt de eerlijkheid sterker.
