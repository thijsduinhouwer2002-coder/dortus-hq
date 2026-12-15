# Keuring informatieve pilot 1 "Why printed ball joints fuse", 15 dec 2026, aparte keurder (agent)
Wat ik keurde: `commercie/filmpjes/informatief-1/informatief-1.mp4` (1080x1920, 30 bps, 26,735 s), met `script.json`, `tijdlijn.json` en de kaart `commercie/plaatsrij/2026-12-15-informatief-pilot.md`, getoetst aan `commercie/filmpjes/formule-informatief.md`.
Akkoord: nee

Hoe gekeken (GEZIEN): 30 beelden zelf bekeken (contactbladen op 0,2 / 1,0 / 2,0 / 3,3 / 5,0 / 6,7 / 8,7 / 11 / 13,3 / 14,7 / 16,7 / 18,7 / 20,3 / 21,7 / 23,3 / 26,3 s en elke ±1 s tussen 9,3 en 19,5 s); sneden met ffmpeg scene > 0,06; transcript met faster-whisper small.en en woordtijden; stiltes met silencedetect (-40 dB); tekst- en labelranden per 0,25 s gemeten op pixels; bronnen zelf uitgeschreven met whisper (Maker's Muse XnJBpCWf9Mc 2:40 tot 3:25, Engineer3D 9vAkUrdSFvo 1:20 tot 2:05); naast WiseFrog x-RfewFysxM en Maker's Muse v05HU2nBrOs gelegd (contactblad 1 beeld per 4 s).

## Deel A: doet het wat beloofd is? (de 8 regels van de formule)
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Regel 1, stem op 0,0 s en de foute versie in beeld: **half**. Eerste woord "Don't" op 0,00 s (whisper), zin "Don't ever model a printed ball joint like this." Maar de fout is niet te zien: op 0,2 tot 2,8 s staat een kogel in een kom met een dunne rode boog onderaan, en de ondertitel "Don't ever model" ligt precies over die boog. De foute versie (1,4 s) en de goede versie (8,7 s) zien er op een telefoon bijna hetzelfde uit: dunne rode lijn tegen dunne donkere lijn. WiseFrog laat bij "like this" iets zien dat zichtbaar fout is (mayo-slinger op een worst). | feit (beelden) | hoog | de twee beelden naast elkaar op telefoonformaat |
| 2 | Regel 2, doorlopende stem 2,5 tot 4,5 w/s: **ja**. 91 woorden in 26,7 s = 3,4 w/s; pauzes tussen zinnen 0,25 tot 0,38 s; jij-vorm ("Your printer decides"). Transcript klopt woord voor woord met `script.json`; "0.2 and 0.4 mm" wordt uitgesproken als "point two and point four millimeters". | feit | hoog | |
| 3 | Regel 3, elke 1 tot 2 s iets nieuws: **ja**. 13 sneden (1,40 / 2,77 / 4,20 / 5,63 / 7,43 / 9,23 / 14,00 / 15,13 / 16,27 / 17,97 / 19,63 / 21,03 / 22,47 s) = 4,9 per 10 s; de wissels op 11,6 en 24,6 s (tijdlijn) zijn zachte overgangen die ffmpeg niet ziet. Het langste shot (9,23 tot 14,00 s, 4,8 s) heeft een groeiende spleet met teller 0.2 → 0.35 → 0.4 mm, dus er verandert wel iets. Wel: alle shots zijn hetzelfde grijs-oranje doorsnedebeeld, dus de sneden voelen als zoom in, zoom uit, niet als nieuwe beelden. | feit | hoog | |
| 4 | Regel 4, één ding leren met echte getallen, lengte 30 tot 65 s: **nee op lengte**. 26,7 s, onder de 30 s van de formule. Inhoud: spleet 0,2 tot 0,4 mm is het ene ding; zin 7 (opening smaller dan de kogel) is een tweede onderwerp dat er los bij hangt. | feit | hoog | |
| 5 | Regel 5, geen merk, product of prijs: **ja**. Niets in stem, ondertitel of beeld. Geen link in de video. | feit | hoog | |
| 6 | Regel 6, eindigen op de uitkomst zonder outro: **half**. Geen outro of logo (goed); de stem eindigt op een regel ("Your printer decides, not the model.", 25,58 s), daarna 1,15 s stilte op stilstaande testpennen. Er is geen uitkomst in beeld: nergens een gewricht dat vrij draait. WiseFrog eindigt op de ketchup zelf. | feit | hoog | |
| 7 | Regel 7, tekst groot en kort: **ja**. 2 tot 3 woorden, wit vet met donkere rand, het gesproken woord geel. Staat in het midden (y ±1080) in plaats van midden-onder; ligt daardoor vaak over het onderwerp (0,2 s, 21,7 s). Chips met getallen ("0 mm gap", "0.2 mm", "gap test 0.2 to 0.4 mm") zijn duidelijk. | feit | hoog | |
| 8 | Regel 8, staand, vol beeld, onderwerp groot: **grotendeels ja**. Staand en vol. Op 0 tot 2,8 s is de onderste ±35% van het beeld leeg grijs en het gewricht is een abstract blok, geen figuur: een scroller ziet niet dat het om een pop of figuur gaat. | feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen "Click Joints", "Dortus", prijs of winkel in stem, beeld of `script.json`. | feit | hoog | formule regel 5, opdracht |
| 2 | Nergens "we printed" of "it clicks"; geen print getoond. | feit | hoog | harde regel 5 |
| 3 | Label "Render" in elk bekeken beeld (alle 30), ook het laatste (26,5 s). | feit | hoog | harde regel 5 |
| 4 | Veilige zone: **niet helemaal**. Ondertitel rechts maar 138 px vrij op 9,25 tot 10,4 s ("How much bigger?", links 139 px), 145 px op 20,25 tot 20,9 s ("narrower than the"), 157 px op 11,25 tot 11,9 s. Eis is 160 rechts. Het zwarte Render-label begint op y 238 (eis 240) en heeft rechts 159 px vrij (eis 160): 1 tot 2 px, verwaarloosbaar. Onder: minimaal 668 px vrij, links minimaal 139 px: in orde. | feit (pixelmeting per 0,25 s) | hoog | opdracht veilige zone |
| 5 | Getal 0,2 mm: klopt met Maker's Muse ("knowing that .15 was fused ... However, .2 is a lot more free ... .2 can be achieved on my Cetus 3D printer", ±3:07 tot 3:23). Getal 0,4 mm bij print-in-place: klopt met Engineer3D ("that gap is approximately 0.4 millimeters. This gap is ideal when 3d printing the ball in mid-air", ±1:47 tot 1:57). | feit (DERDEN, zelf uitgeschreven) | hoog | harde regel 5 |
| 6 | **Bron zegt iets anders dan beeld en stem op 16,3 tot 19,6 s.** Engineer3D zegt dat bij 0,4 mm "the first few layers of the ball ... will still be ever so slightly attached to the bottom of the socket which will just require a little bit of force to break the actual ball free". Hij zegt dus: hecht een beetje, ook bij 0,4. Wij zeggen "sags onto the socket" en tonen 0,4 mm groen met een schone spleet, alsof 0,4 helemaal vrij print. Zakken komt niet uit de bron (de kaart zegt wel "tekening van wat de bron beschrijft"), en het zakken is in het beeld ook niet te zien (alleen een rode lijn op 0,2 mm). | feit | hoog | harde regel 5: beloof niet meer dan getest |
| 7 | "Makers who test this land between 0.2 and 0.4": Maker's Muse test echt; Engineer3D geeft een ontwerpwaarde, geen test. Klein, maar "test" is sterker dan de bron. | feit | midden | harde regel 5 |
| 8 | Op 16,3 tot 18 s staat "0.2 mm gap" in **rood** (fout), terwijl 9,3 tot 14 s net 0,2 mm als goed liet zien. Klopt wel in de context (print-in-place, grotere kant), maar wie scrollt ziet: 0,2 is goed, en 6 s later 0,2 is fout. | feit | midden | duidelijkheid |
| 9 | AI-stem gemeld in de kaart (Kokoro-82M, YouTube "Altered or synthetic content" aan, TikTok AI-label aan, niet in titel). Geen AI-beelden of personen. | feit | hoog | harde regel 5, besluit 19/24 nov |
| 10 | Geen persoonsgegevens in kaart, script of video. | feit | hoog | harde regel 2 |

## Deel C: zou een kijker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Thijs' drie bezwaren: "ik hoor geen stem" is opgelost (stem vanaf 0,0 s). "Ziet eruit als een ad" is opgelost (geen naam, geen product). "Statisch en sloom" is maar half opgelost: het knipt vaak, maar elk shot is hetzelfde grijs-oranje blok op grijs; er beweegt niets dat je voelt. Het gewricht draait nooit. | Laat het gewricht bewegen: de foute versie draait als één stuk mee (vast), de goede draait vrij in de kom. Dat is de hele les in één beeld. | midden |
| 2 | 0,0 tot 2,8 s: geen reden om te blijven. Abstract blok, fout onzichtbaar, ondertitel op de enige rode lijn. | Eerste beeld: een render van een figuur-arm of knie (iets wat de kijker herkent als pop of figuur), dan meteen inzoomen op het gewricht; fout groot en duidelijk (kogel en kom één massa, rood gekleurd, plus "FUSED"). | midden |
| 3 | 9,3 tot 14 s: de helft van het beeld is een effen oranje vlak; de spleet zelf is een smalle donkere boog rechts. Het getal is goed, het beeld zegt weinig. | Uitzoomen zodat je kogel, spleet en kom samen ziet, met een maatlijn of pijl op de spleet. | klein |
| 4 | Er is alleen stem, geen enkel geluid (stiltes tot -40 dB tussen de zinnen). WiseFrog en Maker's Muse hebben achtergrondgeluid. | Zacht muziekbed of een tik bij elke snede (geen klik-belofte over het product, gewoon montagegeluid). | klein |
| 5 | Wat je leert is echt en bruikbaar (0,2 tot 0,4 mm, print-in-place naar de grotere kant, test op je eigen printer). Dat is het sterkste punt. | | |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 5 | Netjes en schoon, maar het blijft een grijze doorsnedetekening. [WiseFrog](https://www.youtube.com/shorts/x-RfewFysxM) toont een echt Blender-scherm met een herkenbaar ding (worst, broodje) en eindigt op de ketchup; [Maker's Muse](https://www.youtube.com/shorts/v05HU2nBrOs) heeft handen, kleur en echte prints. Bij ons is geen beeld dat je wilt zien, alleen beelden die iets uitleggen. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 5 | Ik leer iets (score inhoud 7), maar ik zou na 1 s wegvegen: het eerste beeld laat geen probleem zien en geen figuur. Kijkduur wordt bepaald door 0 tot 2 s, en die zijn het zwakst. |
| Zou Thijs er trots op zijn? | 5 | Het lost twee van zijn drie bezwaren op, maar "statisch" blijft: niets beweegt zoals een gewricht beweegt, en het eindigt op stilstaande pennen. |

Elk cijfer onder 8, dus **Akkoord: nee**. De basis (stem, tempo, geen merk, getallen met bron) is goed; wat ontbreekt is het beeld dat je laat blijven.

## Moet (blokkeert akkoord)
1. **0,0 tot 2,8 s: maak de fout zichtbaar en herkenbaar.** Nu is de foute versie bijna gelijk aan de goede (vergelijk 1,4 s met 8,7 s). Laat een figuur of ledemaat zien en daarna een gewricht dat niet kan draaien (kogel en kom bewegen als één stuk, duidelijk gekleurd, chip "FUSED"). Ondertitel niet over de fout leggen.
2. **Laat de uitkomst bewegen.** Ergens tussen 5,6 en 9,2 s (de snijbol) en aan het eind (22,5 tot 26,7 s): het goede gewricht draait vrij in de kom. Eindig op dat beeld, niet op stilstaande testpennen. Dit lost ook de lengte op (nu 26,7 s, formule 30 tot 65 s).
3. **16,3 tot 19,6 s eerlijk maken naar de bron.** Engineer3D zegt dat ook bij 0,4 mm de onderste lagen licht vasthechten en met een beetje kracht loskomen. Dus niet "sags onto the socket" met 0,4 mm groen en vrij, maar bijvoorbeeld "The bottom of the ball prints in mid-air and can stick to the socket. With 0.4 it breaks free with a little force." en 0,4 mm niet als schoon vrij tekenen.
4. **Veilige zone rechts.** Ondertitel heeft rechts 138 px vrij op 9,25 tot 10,4 s, 145 px op 20,25 tot 20,9 s, 157 px op 11,25 tot 11,9 s; eis 160. Maximale breedte ondertitel ±780 px, gecentreerd tussen x 120 en 920.

## Kan (mag later)
1. Ondertitel van het midden (y ±1080) naar midden-onder (y ±1250 tot 1400), zodat hij niet over het gewricht ligt.
2. 9,3 tot 14 s uitzoomen zodat kogel, spleet en kom samen in beeld staan; nu is de helft van het scherm een effen oranje vlak.
3. "0.2 mm gap" in rood op 16,3 tot 18 s verwart na 0,2 als goed op 9,3 tot 14 s; zet er "print-in-place" bij of gebruik oranje in plaats van rood.
4. "Makers who test this" → "Makers land between ..." (Engineer3D test niet, hij ontwerpt).
5. Zin 7 (opening smaller dan de kogel) is een tweede les; kan eruit voor een eigen filmpje, of mag blijven als het met een beweging (kogel klikt er niet uit) getoond wordt.
6. Zacht muziekbed of montagetik onder de stem.
7. Laatste 1,15 s stilte inkorten of vullen met het bewegende gewricht.
8. Getallen op de testpennen (0.2 tot 0.4) zijn geel op grijs en slecht leesbaar; groter of wit.

## Nakeuring (de enige), 15 dec 2026, zelfde keurder, alleen moet 1 tot 4
Wat ik keurde: nieuwe `informatief-1.mp4` (1080x1920, 30,333 s), `script.json` en kaart.
Akkoord: nee

Hoe gekeken (GEZIEN): 37 beelden met Read (contactbladen op 0,2 / 1,0 / 2,0 / 2,7 / 5,8 / 6,7 / 7,7 / 8,8 / 10,7 / 13,3 / 16,7 / 18,0 / 18,7 / 20,0 / 21,3 / 22,7 / 24,0 / 25,3 / 26,7 / 27,7 / 28,3 / 29,0 / 29,7 / 30,2 s, plus uitsnedes op 5,7 tot 9,0 s en 26,3 tot 29,8 s, plus het hookbeeld op 1,2 s op volle grootte); transcript met faster-whisper small.en; rand van de tekst per 0,25 s op pixels gemeten.

| Moet | Opgelost? | Bewijs |
|---|---|---|
| 1. Fout zichtbaar in 0 tot 2,8 s | **grotendeels** | Chip "FUSED" in rood, dikke rode contactlijn, kom en kogel kantelen samen als één stuk (0,2 tot 2,7 s, duidelijk te zien). Ondertitel staat nu onder de kom (y ±1170) in plaats van op de rode lijn. Wat niet gedaan is: geen figuur of ledemaat vooraf; het is nog steeds een abstract oranje staafje in een grijs blok, en de onderste ±35% van het beeld (y 1240 tot 1920) is leeg grijs. |
| 2. Uitkomst beweegt, lengte | **ja** | 5,7 tot 9,2 s: de kom wordt eerst als cilinder en dan met een groeiende bol uitgesneden, daarna zwaait het lid vrij ("0.35 mm gap", groen). Slotzin op 26,40 tot 28,68 s "Get it right and the ball turns instead of fusing." met een vrij zwaaiend gewricht tot 30,3 s. Lengte 30,33 s, binnen 30 tot 65 s. |
| 3. Eerlijk naar de bron | **ja** | Whisper: "The bottom layers of the ball print in mid-air and can stick to the socket." (15,92 tot 19,44 s), chips "0.2 mm: can stick" (rood) en "0.4 mm: more room" (wit, niet groen, niet "free"). Dat past bij Engineer3D ("ever so slightly attached ... a little bit of force"). Zin 4: "Makers use between 0.2 and 0.4 millimeters." past bij beide bronnen. |
| 4. Veilige zone | **ja** | Ondertitel over de hele video: links minstens 144 px, rechts minstens 177 px, onder minstens 668 px vrij. Het Render-label staat net als eerst op y 238 en 159 px van rechts (1 tot 2 px, verwaarloosbaar). Label Render in alle 37 beelden. |

Verder gecontroleerd: stem begint op 0,00 s, 102 woorden in 30,3 s = 3,4 w/s, transcript klopt met het script; geen merk, product of prijs; geen "we printed" of "it clicks".

Nieuw gezien (geen moet, wel noemen):
- 26,4 tot 30,3 s: bij de grootste uitslag (±29,0 en 29,8 s) gaat de hals door de rand van de kom heen; in een echt gewricht stopt de hals daar. Wie print, ziet dat. Kleiner zwaaien of de opening laten zien waar de hals tegenaan komt. (feit, midden)
- In dezelfde slotbeelden lijkt de kom een paar graden mee te kantelen, terwijl de les juist is dat alleen het lid draait. (vermoeden, laag; kan ook camerabeweging zijn)

### Deel C opnieuw
| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste? | 7 | Duidelijk beter: er beweegt nu iets wat je begrijpt (vast tegen vrij). Maar naast [WiseFrog](https://www.youtube.com/shorts/x-RfewFysxM) (herkenbaar ding, echte Blender, resultaat met wow) blijft het een grijs-oranje doorsnedetekening in Workbench, zonder ding dat de kijker herkent. |
| Zou ik het zelf bekijken op basis van dit? | 7 | Als printer blijf ik nu hangen bij "FUSED" en het kantelen, en ik leer iets met echte getallen. Wie geen printer heeft, ziet in de eerste seconde niet waarom dit over figuren of poppen gaat. |
| Zou Thijs er trots op zijn? | 7 | Stem, tempo, geen ad en beweging: drie van zijn drie bezwaren zijn nu aangepakt. "Statisch" is minder, maar het beeld zelf blijft kaal. |

Elk cijfer onder 8, dus **Akkoord: nee**. Moet 2, 3 en 4 zijn opgelost, moet 1 voor het belangrijkste deel. Wat het van 7 naar 8 brengt is klein en concreet:

## Moet na nakeuring
1. **0,0 tot 1,0 s: een herkenbaar ding.** Begin op een render van een figuur-arm, knie of poppenheup (Workbench mag, geen AI-beeld), en zoom in 1 s naar het gewricht met "FUSED". Nu weet de kijker niet waarvoor dit gewricht is.
2. **0 tot 2,8 s het onderwerp groter.** De onderste ±35% is leeg; zoom in zodat kom en kogel het midden vullen.

## Kan na nakeuring
1. 26,4 tot 30,3 s: zwaai kleiner, zodat de hals niet door de rand van de kom gaat.
2. Controleer of de kom stil staat in het slotshot.
3. Kleur of materiaal (Workbench met een tweede kleur of een zachte achtergrondverloop) zodat het minder als een technische tekening oogt.
4. Zacht muziekbed of montagetik (nog steeds alleen stem).

## Ronde 2, 15 dec 2026, aparte keurder (niet de maker, niet de vorige keurder)
Wat ik keurde: `commercie/filmpjes/informatief-1/informatief-1.mp4` (1080x1920, 30,333 s, H.264 + AAC), `script.json` en de kaart `commercie/plaatsrij/2026-12-15-informatief-pilot.md` (kopje "Ronde 2"). Niet gecommit, werkmap van de maker.
Akkoord: **nee**

Hoe gekeken (GEZIEN): 21 beelden met Read (0,1 / 0,5 / 0,9 / 1,3 / 1,8 / 2,6 / 4,0 / 6,5 / 8,5 / 11,0 / 13,5 / 15,5 / 18,0 / 20,5 / 23,0 / 25,5 / 26,6 / 27,6 / 28,6 / 29,6 / 30,2 s) plus uitsnedes op volle grootte op 1,1 / 1,6 / 2,2 / 2,6 / 7,8 / 8,5 / 9,2 s; sneden met ffmpeg scene > 0,06; transcript met faster-whisper small.en (cpu, int8) met woordtijden; geluid met volumedetect, astats en ebur128, plus RMS per 0,5 s; tekstrand op pixels gemeten (4 beelden per seconde, wit en geel); WiseFrog (x-RfewFysxM, 45,05 s) zelf gedownload op 480x854, contactblad 1 per 2 s en de hook 2 per s, sneden met dezelfde drempel.

### Deel A: doet het wat de opdracht vraagt? (8 regels en de wensen van ronde 2)
| # | Regel of wens | Ja/nee | Bewijs | Zekerheid |
|---|---|---|---|---|
| 1 | Stem op 0,0 s, noemt de fout terwijl je die ziet | ja | Whisper: eerste woord "Don't" op 0,00 s. Figuur met oranje arm, rode ring en chip "FUSED" vanaf beeld 1; daarna de doorsnede die als één stuk kantelt (1,43 tot 2,87 s). Op de figuur zelf zie je de fout niet (alleen de ring), pas in de doorsnede. | hoog |
| 2 | Stem de hele tijd, 2,5 tot 4,5 w/s | ja | 102 woorden, stem 0,00 tot 28,66 s = 3,4 w/s over de hele video; langste pauze 0,52 s (10,18 s). Transcript klopt met de 9 zinnen van het script ("fuse" voor "fused" is whisper). | hoog |
| 3 | Elke 1 tot 2 s verandert er iets | ja | 16 sneden (1,43 / 2,87 / 4,33 / 5,80 / 7,67 / 9,50 / 13,57 / 14,73 / 15,87 / 17,77 / 19,67 / 21,13 / 22,63 / 24,47 / 26,33 / 28,33 s) = 5,3 per 10 s. Langste shot 9,50 tot 13,57 s (4,1 s), maar daarin beweegt de camera en wisselt de chip van 0.2 naar 0.4 mm. | hoog |
| 4 | Eén ding, echte getallen | ja | Spleet 0,2 tot 0,4 mm, testpennen 0,2 tot 0,35 in beeld. Zin 7 (opening smaller dan de kogel) blijft een kort tweede lesje. | hoog |
| 5 | Geen merk, product of prijs | ja | Niets in beeld of stem. Figuur zonder naam. | hoog |
| 6 | Eindigen op de uitkomst, geen outro | ja | Slotzin 26,40 tot 28,66 s "Get it right and the ball turns instead of fusing.", figuur met vrij zwaaiende arm tot 30,33 s; geen logo of eindkaart. | hoog |
| 7 | Tekst groot en kort, een gekleurd woord | ja | 2 tot 3 woorden per regel, wit vet met zwarte rand, het gesproken woord geel, op y ±1180 onder het onderwerp. | hoog |
| 8 | Staand, vol beeld, onderwerp groot | deels | Doorsnedes zijn groot, maar staan steeds in de bovenste helft; onder de ondertitel leeg verloop op 1,4 tot 2,9 s (onderste ±45%, y 1060 tot 1920), 5,8 tot 7,7 s (y 1240+), 13,6 tot 21,1 s (y 1210 tot 1400+), 22,6 tot 26,3 s (y 1100+). Alleen 2,9 tot 5,8 s en 9,5 tot 13,6 s vullen het hele beeld. | hoog |
| 9 | Ronde 2: figuur in de hook | ja | AvatarSample_G vol in beeld op 0,1 tot 0,5 s, camera duikt in 1,4 s naar de schouder. | hoog |
| 10 | Ronde 2: verloop als achtergrond | ja | Koel blauwgrijs boven, warm bruin onder, in elk shot. | hoog |
| 11 | Ronde 2: tik of zoef en muziekbed | ja | Bed na de laatste zin (29,5 tot 30,3 s): RMS -41,9 dB, piek -31,0 dB; stem rond -12 tot -16 dB per 0,5 s. Dus ±27 dB onder de stem: zacht, hoorbaar met oortjes, op een telefoonspeaker nauwelijks. Zoef en tik niet los gemeten; bron staat in de kaart. | midden |
| 12 | Ronde 2: leesbare testpennen | ja | 23,0 en 25,5 s: "0.25", "0.35" licht op donker en groot. De pennen links en rechts vallen half uit beeld ("0.2" afgesneden op 23,0 s). | hoog |
| 13 | Ronde 2: slot waarin de figuur poseert | deels | 26,33 tot 30,33 s: de oranje arm zwaait om de schouder, camera schuift in. Het hoofd valt aan de bovenrand weg (26,6 tot 30,2 s) en de rest staat stil: het leest als "arm beweegt", niet als poseren. | hoog |

### Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Nergens "we printed", "it clicks" of "not print tested" (transcript en chips). | feit | hoog | eerlijk |
| 2 | Label Render in alle 21 bekeken beelden, op dezelfde plek. | feit | hoog | eerlijk |
| 3 | Veilige zone: wit en geel over de hele video minstens 144 px links (19,75 s), 177 px rechts, 668 px onder; bovenste witte pixel op y 246 (Render-label). Binnen 240/660/120/160. | feit | hoog | veilige zone |
| 4 | Getallen volgen script.json: 0,2 tot 0,4 mm (Maker's Muse 0,2 vrij, Engineer3D 0,4 print-in-place), "can stick" en "0.4 mm: more room". | feit | hoog | GEZIEN/DERDEN |
| 5 | AI-stem (Kokoro-82M, af_heart) en geluidsbron (`commercie/filmpjes/geluid/geluid.py`, zelf gemaakt) staan in de kaart, met YouTube "Altered or synthetic content" en TikTok AI-label. | feit | hoog | eerlijk |
| 6 | Geen AI-beeld: VRoid-figuur in Workbench, delen uit Click Joints Pro (CC0-voorbeeld volgens de kaart). | feit (beeld), bron volgens kaart | midden | geen AI-beeld |
| 7 | De kaart zegt "stem op -14 LUFS"; gemeten integrated -16,0 LUFS (ebur128). Klein, YouTube trekt het gelijk. | feit | hoog | cijfers exact |
| 8 | Geen persoonsgegevens. | feit | hoog | openbaar |

### Deel C: zou een kijker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | **Gezicht van de figuur.** Op 0,8 tot 1,3 s (de duik) en 28,3 tot 30,3 s staat het gezicht groot in beeld: lege oogkassen met rafelige randen (de VRoid-ogen zijn een textuur, Workbench toont het gat), plus het Render-label precies op de kin (1,1 s) en op het gezicht (29,6 s). Leest als kapot of eng, juist voor VRoid- en poppenmakers. | Duik langs de schouder, niet langs het gezicht; in het slot het hoofd heel en klein, of buiten beeld; of de ogen effen donker. | klein |
| 2 | **Renderfout bij de snijbol.** 8,3 tot 9,4 s: waar de hals door de bovenplaat van het blok gaat een donkere ruizige vlek (z-fighting, uitsnedes 8,5 en 9,2 s); lichtere vlek op 2,4 tot 2,8 s. Een printer ziet: de hals gaat door de rand. | Kleiner zwaaien of de bovenplaat bij de hals uitsparen. | klein |
| 3 | Onderste ±40% leeg in de meeste doorsnedes (zie A8). | Onderwerp lager (midden op y ±900 tot 1000) of camera dichterbij. | klein |
| 4 | 9,5 tot 14,7 s: extreme close-up, je ziet een oranje vlak en een grijze rand, niet kogel en kom samen. | Iets uitzoomen. | klein |
| 5 | Grijs Workbench met platte vlakken: oogt als klei of technische tekening naast de texturen van WiseFrog. | Matcap of zachte huid- en stofkleur, de oranje arm blijft het accent. | midden |
| 6 | 28,66 tot 30,33 s alleen bed en zwaaiende arm (1,7 s). | 0,5 s korter. | klein |

### Vergelijking met WiseFrog (Why Your 3D Ketchup Looks Fake, 12,9 mln, gemeten)
| | WiseFrog | Wij (ronde 2) |
|---|---|---|
| Haak 0 tot 3 s | Getextureerde hotdog met witte saus als de foute versie, groot geel woord per woord ("DON'T", "TRY", "KETCHUP" in rood). Je ziet meteen wat het is en waarom het lelijk is. | Figuur met oranje arm en "FUSED", duik naar de schouder, dan doorsnede. Herkenbaar als figuur, maar de fout zie je op de figuur niet en het gezicht valt tegen. |
| Tempo | 8 sneden in 45 s (1,8 per 10 s), maar steeds een handeling in het Blender-scherm (menu's, panelen, sneltoets). | 16 sneden in 30,3 s (5,3 per 10 s) plus camerabeweging. Sneller dan WiseFrog. |
| Beeldvulling | Hotdog in het midden (±25 tot 70% van de hoogte); eromheen het Blender-scherm met raster en tijdlijn, leeg maar het hoort bij het verhaal. | Onderwerp in de bovenste helft, onderaan leeg verloop zonder betekenis. |
| Uitkomst | Rode glanzende ketchup die over de hotdog loopt: een wow-beeld. | Arm zwaait om de schouder: duidelijk, geen wow, hoofd half afgesneden. |
| Materiaal | Echte texturen en kleur. | Grijs Workbench met één oranje accent. |
Kort: in stem, tempo en eerlijkheid gelijk of beter; in beeldkwaliteit en het "dat wil ik zien" van haak en slot zit WiseFrog duidelijk hoger.

### Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste? | 7 | Echte stap: figuur, verloop, geluid, sneller dan [WiseFrog](https://www.youtube.com/shorts/x-RfewFysxM). Maar lege oogkassen in duik en slot, de ruisvlek op 8,5 s en grijs kleimateriaal ogen goedkoper dan de hotdog van WiseFrog. |
| Zou ik het zelf bekijken op basis van dit? | 8 | Als VRoid- of poppenmaker stop ik bij een anime-figuur met een rode "FUSED" op de schouder, en ik leer in 30 s een regel met getallen. |
| Zou Thijs er trots op zijn? | 7 | Zijn drie bezwaren (ad, geen stem, statisch) zijn weg. Maar het eerste wat hij na 1 s groot ziet is een gezicht zonder ogen met "Render" op de kin. |

Twee cijfers onder 8, dus **Akkoord: nee**. Het verschil met een 8 zit in drie plekken die in één nieuwe render op te lossen zijn.

## Moet (ronde 2, blokkeert akkoord)
1. **Gezicht, 0,8 tot 1,4 s en 26,3 tot 30,3 s.** Geen lege oogkassen groot in beeld en geen Render-label op het gezicht: duik langs de schouder, slot zo kaderen dat het hoofd heel en klein in beeld is of erbuiten; of de ogen effen donker.
2. **Ruisvlek weg, 8,3 tot 9,4 s (donker) en 2,4 tot 2,8 s (licht).** De hals gaat door de bovenplaat van het blok; kleiner zwaaien of uitsparen, geen z-fighting in beeld.
3. **Hook 1,4 tot 2,9 s: onderwerp lager en groter.** Nu is y 1060 tot 1920 leeg verloop; kogel en kom in het midden, tot net boven de ondertitel.

## Kan (ronde 2)
1. Overige doorsnedes (5,8 tot 7,7 s, 13,6 tot 26,3 s) ook lager in beeld.
2. 9,5 tot 14,7 s iets uitzoomen zodat kogel, spleet en kom samen te zien zijn.
3. Matcap of zachte kleur op de figuur in plaats van grijs Workbench.
4. Kaart: "-14 LUFS" wordt "-16 LUFS integrated" (gemeten), of de mix 2 dB harder.
5. Na de laatste zin 0,5 s inkorten.
6. Op 0 tot 0,5 s de fout ook op de figuur laten zien (de arm probeert te bewegen en blijft hangen), niet alleen een ring.

## Ronde 2, nakeuring (de enige), 15 dec 2026, zelfde keurder, moet 1 tot 3 plus een algemene blik
Wat ik keurde: nieuwe `informatief-1.mp4` (1080x1920, 30,333 s) en de kaart.
Akkoord: **ja**

Hoe gekeken (GEZIEN): 25 beelden met Read (0,1 / 0,6 / 0,9 / 1,2 / 1,6 / 2,4 / 4,0 / 6,5 / 8,0 / 8,8 / 9,3 / 11,0 / 13,5 / 15,5 / 18,0 / 20,5 / 23,0 / 26,6 / 27,8 / 28,8 / 29,8 s), uitsnedes op volle grootte op 0,75 / 0,9 / 1,05 s (gezicht) en 2,5 / 8,4 / 8,9 / 9,3 s (hals en rand); sneden met scene > 0,06; transcript faster-whisper small.en; ebur128 en volumedetect; tekstrand op pixels (4 per seconde).

| Moet | Opgelost? | Bewijs |
|---|---|---|
| 1. Gezicht | **ja, grotendeels** | De duik gaat nu langs de schouder: op 0,75 s is het gezicht klein en bovenaan, op 0,9 s half uit beeld, op 1,05 s alleen de kin. De lege oogkassen zijn nog ±0,3 s klein te zien (0,6 tot 0,9 s), niet meer groot. Render-label staat niet meer op het gezicht. Slot 26,3 tot 28,3 s: hele figuur, hoofd heel en klein, arm zwaait naar buiten; 28,3 tot 30,3 s close-up van arm en schouder, gezicht buiten beeld. |
| 2. Ruisvlek | **ja** | Op 2,5 / 8,4 / 8,9 / 9,3 s op volle grootte: geen vlek meer, de hals gaat door een open sleuf boven de kom. |
| 3. Hook 1,4 tot 2,9 s lager en groter | **ja** | Doorsnede loopt nu van de bovenrand tot y ±1650; ondertitel ligt op de kogel en blijft leesbaar door de zwarte rand. Ook 9,5 tot 13,6 s, 15,9 tot 21,1 s vullen nu tot y ±1500 tot 1560. |

Opnieuw gecontroleerd: stem op 0,00 s, 102 woorden, laatste woord 28,66 s, transcript gelijk aan ronde 2 en aan het script. 16 sneden op dezelfde tijden (5,3 per 10 s). Veilige zone: links 144, rechts 177, boven 246, onder 668 px. Label Render in alle bekeken beelden. Integrated -16,0 LUFS, bed na de stem -41,9 dB gemiddeld; de kaart noemt nu "gemeten -16,0 LUFS integrated". Geen merk, prijs, "we printed" of "it clicks". Chip op 4,0 s zegt nog "0 mm gap" terwijl de vorm 0,02 mm is: voor de kijker juist, geen punt.

Naast WiseFrog: tempo en stem blijven gelijk of beter. Haak: nu een herkenbare figuur die in 1,4 s naar een volle doorsnede duikt, zonder storend gezicht. Het slot is nu een figuur die de arm vrij naar buiten zwaait. WiseFrog blijft mooier van materiaal (getextureerde hotdog tegen grijs Workbench) en zijn slot heeft meer wow, maar het verschil zit nu in afwerking, niet meer in fouten.

### Deel C opnieuw
| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste? | 8 | Geen renderfouten meer, beeld vol, figuur heel. Naast [WiseFrog](https://www.youtube.com/shorts/x-RfewFysxM) minder rijk van materiaal, maar schoon en verzorgd. |
| Zou ik het zelf bekijken op basis van dit? | 8 | Figuur met "FUSED" op de schouder en een duik naar de doorsnede houdt een VRoid- of poppenmaker vast; de les met getallen zit erin in 30 s. |
| Zou Thijs er trots op zijn? | 8 | Zijn drie bezwaren zijn weg en er is niets meer dat als kapot oogt. |

Alle cijfers 8, dus **Akkoord: ja** (voor de pilot aan Thijs; plaatsen pas na zijn ja, zoals op de kaart).

## Kan (na nakeuring ronde 2)
1. 0,6 tot 0,9 s: de lege oogkassen zijn nog even klein te zien; ogen effen donker maken haalt dat weg.
2. 22,6 tot 26,3 s (testpennen) en 5,8 tot 7,7 s: onderste ±40% nog leeg verloop.
3. Matcap of zachte kleur op de figuur in plaats van grijs Workbench.
4. Na de laatste zin (28,66 s) 0,5 s inkorten.
