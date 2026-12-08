# Keuring TikTok 'Joints you can print? Part 1', 2026-12-08, Lotte
Wat ik keurde: groei/tiktok/joints-1/film-stil.mp4 (ac176f1), eerste-beeld.png, LEESMIJ.md (posttekst, meetlink, voorleestekst). Issue #1172.
Akkoord: nee

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Blinde test set groei-tiktok-joints-1 heeft geen uitslag: run 47983301110 kreeg van Gemini alleen HTTP 429 (quotum op) en 503. Geen uitslagbestand. Eerste beeld zonder GESLAAGD = nee. | feit (runlog GEZIEN) | hoog | nieuwe run met uitslag |
| 2 | Film klopt technisch: 19,1 s, 1080x1920, 30 bps, stil. Tien beelden bekeken: opname tool, twee delen, doorsnede, kantelen, eindbeeld. | feit (ffprobe, ffmpeg, GEZIEN) | hoog | |
| 3 | Live pagina /tools/joint/?utm_source=tiktok&utm_campaign=joints geeft 200 en zegt zelf "nothing is uploaded. No Blender needed", dus het eindbeeld klopt. | feit (curl GEZIEN) | hoog | |

## Deel B: regels
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen bewering dat het klikt of dat wij printten; "Print one joint first and check the fit" in de posttekst is eerlijk. | feit | hoog | eerlijk |
| 2 | "Room to tilt 30° each way" is de uitslag van de tool; in beeld kantelt hij minder. In orde. | feit | hoog | niet meer beloven dan getest |
| 3 | AI-vraag TikTok eerlijk ja bij ElevenLabs-stem staat in LEESMIJ. | feit | hoog | besluit 3 dec |

## Deel C: zou een kijker stoppen?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Eerste beeld is een platte paars-gele vorm zonder licht of schaduw. Op een telefoon lees je het niet als een print of als een gewricht; het lijkt een logo. De drie concurrenten tonen allemaal een herkenbaar ding (figuur, skelet, draak) in een hand. | Begin met iets herkenbaars dat beweegt: een echte figuur (bijv. de gratis Dummy 13 of een CC0-figuur) met het gewricht uit de tool, 3D gerenderd met licht en schaduw, en laat hem in de eerste seconde al bewegen. De doorsnede later als bewijs. | midden |
| 2 | Jouw eigen twijfel klopt: een rechte staaf is saai. Na de hook kijk je 5 s naar een webformulier. | Opname inkorten tot 2 à 3 s (klik op het model, Make joint) en sneller naar het resultaat op een figuur. | midden |
| 3 | 6,5 tot 9,3 s: bovenkant van de arm valt weg in de kijker. Ondertitelbalk dekt de tekst van de pagina; tool-tekst is op een telefoon te klein om te lezen. | Model in de kijker heel in beeld, inzoomen op knop en model in plaats van de hele pagina. | klein |
| 4 | Doorsnede (9,3 tot 16,3 s) is helder en eerlijk: bal zakt in de kom, kantelt. Dit is het sterkste stuk. | Houden. Iets schaduw op het snijvlak maakt het minder plat. | klein |

| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Top niveau? | 5 | Naast https://www.youtube.com/shorts/83chURmnMLU, /bQT38ujLEnM, /SSrYCnrmWFk (eerste beelden naast elkaar GEZIEN): die tonen een echt, herkenbaar ding; wij een abstracte vorm. |
| Zelf stoppen met scrollen? | 5 | Nee, het eerste beeld zegt niet wat het is. |
| Thijs trots? | 6 | De doorsnede wel, de opening niet. |

## Moet
1. Blinde test met uitslag GESLAAGD voor het eerste beeld (nu geen uitslag door Gemini-quotum).
2. Nieuw eerste beeld en eerste seconden: een herkenbare figuur met het gewricht uit de tool, 3D met licht en schaduw, die beweegt. Geen platte vorm.
3. Webformulier-stuk korter (hooguit 3 s) en ingezoomd zodat het op een telefoon leesbaar is.

## Kan
- Schaduw op het snijvlak in de doorsnede.
- Kijker-stuk: model heel in beeld.
