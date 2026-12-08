# Nakeuring Short knip-webtool 'Model too big for your printer?', di 8 dec 2026, Daan
Wat ik keurde: release regisseur-70, webtool-short.mp4 (commit dc7d7dc). Eerste keuring: Daan #1210. Alleen moet 1 en 2.
Akkoord: ja

## Deel A
| # | Bevinding | Feit of vermoeden | Zekerheid | Bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Moet 1 weg: in de zwaardshots (10, 13, 22,5, 25, 27, 29,5 s) staat de ondertitel bovenin, deel 1 en nummer 1 zijn vrij. | feit (beelden met ffmpeg, zelf bekeken) | hoog | |
| 2 | Moet 2 weg via de tweede route: zin 5 (pengaten) is geschrapt (tijden.json 'geschrapt: [5]'). Geen enkele zin belooft nog pengaten. Overgang zin 4 naar 6 op 15,8 s is een gewone snede, geen hapering in beeld (15,0 tot 16,1 s bekeken). | feit | hoog | |
| 3 | Film 1080x1920, 30,267 s, h264 plus aac (ffprobe, GEZIEN). Enige stilte langer dan 0,6 s is het eindbeeld 29,05 tot 30,27 s (silencedetect -40 dB, GEZIEN): geen gat waar zin 5 stond. | feit | hoog | |
| 4 | Eindbeeld 'FREE, NO BLENDER / DORTUS.COM/TOOLS/SPLIT' groot en rustig boven het genummerde zwaard (kan 4 uit #1210 gedaan). | feit | hoog | |

## Deel B
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Stem blijft ElevenLabs (mp3 ongewijzigd), echte opname van de live tool, geen AI-beeld. | feit (tijden.json, beelden) | hoog | harde regel 5 |

## Deel C: plezier
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | In de bestandslijst staat 'dpins_5mm_x3.stl' terwijl de kop '5 pins' zegt. Staat zo in de live tool, niet in de montage, en wordt niet uitgesproken. Vermoeden: 'd' is een rest van een icoon of een tikfout in de tool; x3 tegen 5 pins kan een klant laten twijfelen. | Webtool: bestandsnaam en aantal laten kloppen. | klein |
| 2 | Bestandslijst blijft rechts afgesneden (kan 3 uit #1210, kan niet in 607 px). | Mag zo. | |

## Deel C: goed genoeg?
| Vraag | Cijfer | Waarom |
|---|---|---|
| Top niveau? | 8 | Ondertitel bedekt niets meer, geen belofte die het beeld niet waarmaakt. Was 7 door de wazige pengat-close-up; die is weg. |
| Zou ik kijken/klikken? | 8 | Hook vanaf beeld 0, zwaard van 1030 mm in 5 nummers is duidelijk, adres groot in beeld. |
| Thijs trots? | 8 | Eerlijk en strak, 30 s. |

## Moet
Geen.

## Kan
- Webtool: 'dpins_5mm_x3.stl' en '5 pins' laten kloppen (zie C1).
