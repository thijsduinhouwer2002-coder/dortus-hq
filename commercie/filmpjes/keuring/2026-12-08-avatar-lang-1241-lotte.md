# Keuring lange YouTube-video 'VRoid avatar to poseable 3D print' (#1241, regisseur-71), di 8 dec 2026, Lotte
Wat ik keurde: release regisseur-71 (`avatar-lang.mp4` 4:50, `avatar-lang.srt`, controles), `commercie/filmpjes/regisseur-71/beschrijving.md`, `thumb-a.jpg` met blinde-testuitslag 15:02.
Akkoord: nee (één moet-punt, klein: één zin opnieuw inspreken)

Hoe bekeken: hele film als beeldvellen om de 10 s plus losse beelden op 0:01, 2:50, 3:17, 3:36, 4:35 en 4:43 (ffmpeg, met Read bekeken), srt helemaal gelezen, ffprobe zelf gedraaid (1920x1080, 30/1, h264 + aac 48 kHz, 290,0 s), prijzen en links met curl (di 8 dec 21:30).

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Echte schermopname in Blender 5.3.0, alle stappen uit de hoofdstukken komen in beeld in dezelfde volgorde als de stem | feit (GEZIEN, beeldvellen) | hoog | |
| A2 | Ondertitels lopen gelijk met beeld; synchroon.txt 41 van 41 binnen 0,1 s | feit (GEZIEN) | hoog | |
| A3 | Knie buigt de goede kant op (naar achter): in het zijbeeld op 4:35 kijkt ze naar links, de boog zit achter de knie, op 3:36 gaat het onderbeen naar achter | feit (GEZIEN) | midden | stilstaand beeld uit de zijkant tijdens Bend |
| A4 | Op 2:50 tot 3:20 staat Pro's echte melding in beeld: "8 joints. 910 loose bits thinner than the voxel left out (a thi...(the neck ...)". De stem zegt alleen "Done: 8 joints, in 9 parts" en noemt bij de rok wel dat dunne kleding wegvalt, maar niet de 910 stukjes. Een kijker ziet een waarschuwingsdriehoek die niet uitgelegd wordt | feit (GEZIEN) | hoog | |
| A5 | Prijzen kloppen met live: $19 once, all Pro 1.x updates (dortus.com/avatar/), $29 (Gumroad yttrsb), "We don't print or ship anything: you get the files" staat op de kitpagina | feit (GEZIEN, curl) | hoog | |
| A6 | Alle drie links in de beschrijving geven 200, elke link eigen utm_campaign | feit (GEZIEN, curl) | hoog | |
| A7 | Lengte 4:50 in plaats van 5 tot 8 min: geen probleem. Voor een zoekvideo telt dat elke stap er is; opvullen maakt hem slechter | oordeel | midden | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Zin 2 (0:04): op "Can your VRoid avatar become a figure you can print and pose?" antwoordt de stem "Yes." Dat is een belofte dat het geprinte figuur werkt en beweegt. Dat hebben wij niet getest | feit (GEZIEN, srt regel 2) | hoog | CLAUDE.md 5: beloof niet meer dan getest is; nooit beweren dat het klikt |
| B2 | Geen "printed", geen "clicks", geen "not print tested", geen AI in titel of beeld; avatar CC0 met bronlink; stem Kokoro eerlijk in de beschrijving | feit (GEZIEN) | hoog | regel 5 |
| B3 | "Print the Fit test strip first: every printer is different." zit erin (2:00) | feit (GEZIEN) | hoog | |
| B4 | Thumbnail door blinde test GESLAAGD, maar alleen Gemini heeft geoordeeld (Mistral 402). Volgens LEESMIJ telt "elke rechter die antwoordde", dus geldig | feit (GEZIEN, uitslag 15:02) | hoog | blinde test |
| B5 | Geen persoonsgegevens in beschrijving of beeld; bestandskiezer toont alleen /home/maker/Documents/VRoid | feit (GEZIEN) | hoog | regel 2 |

## Deel C: zou een kijker het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Na "Make watertight" ziet de figuur er grof uit: trapjes van de voxels op shirt en gezicht, rok weg, alles grijs. Van een kleurige avatar naar een blokkerige paspop is het zwakste moment voor een koper. Eerlijk wel, en dat ligt aan het product, niet aan de film | geen filmfix; hoort bij Bram | groot |
| C2 | De knie in beeld zit achter in het been. Dat is precies wat de eerste betalende koper vandaag meldde (bord, Voorrang Bram: hinges snijden veel weg en staan te ver naar achter). Gaat Bram dit repareren, dan laat deze film oud gedrag zien | hoofdchat: wacht met plaatsen op Bram's verklaring; is het een fout en verandert het beeld, dan knie-stuk (3:22 tot 4:08) opnieuw opnemen | midden |
| C3 | Geen link of eindscherm aan het eind; na de laatste zin nog maar ±3 s. YouTube-eindschermen lopen 5 tot 20 s en dekken dan de laatste zin af | 10 s rustig eindbeeld toevoegen (figuur in delen, beide prijzen) zodat er een eindscherm op kan | klein |
| C4 | Muispijl staat van 4:22 tot 4:48 midden op het label "Left knee" | muis wegzetten | klein |
| C5 | Melding 910 losse stukjes (A4) | één zin: "Pro also leaves out tiny loose bits, like hair strands, and tells you how many." | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste? | 8 | Rustig, echte kliks, grote ondertitels, hoofdstukken, prijzen kloppen. Naast "How to 3d print Vroid models with Blender" (https://www.youtube.com/watch?v=uGuBhhExV3U, alleen thumbnail gezien, de film zelf niet, dus GOK over hun niveau) is een stap-voor-stap met één knop sterk |
| Zou ik het bekijken of kopen op basis hiervan? | 8 | Ja, voor wie een VRoid-avatar wil printen is dit precies de zoekvraag; het grove watertight-beeld (C1) remt |
| Zou Thijs er trots op zijn? | 7 | Niet met "Yes." als belofte in de eerste 5 seconden, en niet met een onverklaarde waarschuwingsdriehoek in beeld |

## Moet (blokkeert akkoord)
1. B1: vervang "Yes." door een zin zonder belofte, bv. "Let's see how." of "Here's how, step by step." (alleen deze ene zin opnieuw met Kokoro, de rest blijft gelijk).

## Kan (mag later, maar C2 vóór plaatsen nalopen)
- C2 wachten op Bram's verklaring van het hinge-probleem voor de hoofdchat plaatst.
- C5 één zin over de 910 losse stukjes.
- C3 10 s eindbeeld voor een YouTube-eindscherm.
- C4 muis van het label.
