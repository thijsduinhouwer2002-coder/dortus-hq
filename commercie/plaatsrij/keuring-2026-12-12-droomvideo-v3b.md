# Keuring droomvideo versie 3b (Short, 16 s), vr 11 dec, aparte keurder (Claude, niet de maker)
Wat ik keurde: `dortus-uitgaven/werk-droomvideo/uit2.mp4` (1080x1920, 30 fps, 16,0 s, met geluid), tekstlagen en muziek uit `tekst_v3b.py`, montage `maak2.sh`. Bekeken: beelden elke 0,5 s, de eerste 1,5 s op 10 beelden per seconde, vijf beelden op volle maat, uitsneden van gezicht (voor en na) en knie, naast Cleave (`tt/b.mp4`, 19.500 weergaven) elke 0,5 s. Geluid gemeten (ebur128, astats, RMS per 0,5 s), niet beluisterd. Beelden: scratchpad `keur-droom/v3b/`.
Akkoord: **nee**

## Deel A: doet het wat beloofd is?
(opdracht Thijs: duidelijk verhaal, geen technisch gelul, aandikken mag; haak met spanning in seconde 0, 2 tot 3 woorden per beeld, muziek met energie, payoff om te delen, "9 joints" als felle flits)
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Tekst is kort en zonder techniek: "Stuck on / a screen?", "Your avatar.", "Now a figure.", "9 JOINTS", "Built to pose.", "Wave hi.", "Walk.", "Strike a pose.", eindkaart "Your avatar. / In your hand." Hooguit 3 woorden per beeld, groot, goed leesbaar met rand. "Render" staat de hele video linksonder. | feit | hoog | |
| A2 | **Het verhaal loopt in de verkeerde volgorde.** 0 tot 1,3 s: losse delen die in elkaar schuiven (uiteengevallen figuur). 1,3 tot 2,4 s: witte flits, de originele avatar heel. 2,4 s: weer de figuur. 3,4 s: weer uit elkaar, hetzelfde beeld als seconde 0. De kijker ziet figuur, avatar, figuur, delen: dat is geen "van scherm naar hand", dat is heen en weer. De tekst "Stuck on a screen?" staat over zwevende lichaamsdelen; er is geen scherm te zien, beeld en tekst horen niet bij elkaar. | feit | hoog | |
| A3 | **Het woord "print" komt nergens voor.** Van "Now a figure." springt het naar "In your hand." zonder dat je ziet of leest hoe het in je hand komt. Een TikTok-kijker kan denken dat het een pose-tool in VRoid of Blender is, of dat wij een figuur verkopen. De droom ("eindelijk in je hand") is duidelijk, de weg erheen niet. | feit (geen "print" in beeld) / vermoeden (dat kijkers het missen) | hoog / midden | 3 mensen die de app niet kennen laten kijken en vragen "wat doet dit product?" |
| A4 | **"9 JOINTS" is fel als tekst, maar de gewrichten zie je niet.** Onder de tekst hangt dezelfde uiteengevallen figuur als in seconde 0; de gele ringetjes zijn een paar pixels groot. De witte flits op 3,4 s (0,35 s, volle sterkte) maakt het eerste beeld van "9 JOINTS" bijna wit (`full_3.6.png`). Daarna staat het beeld 2 s nagenoeg stil. | feit | hoog | |
| A5 | **De figuur wordt lelijker na de omzetting, en de montage zet dat nu pal naast elkaar.** Voor (1,3 tot 2,4 s): egaal donkerblauw haar, rustig gezicht, nette mouwen. Na (vanaf 2,4 s, "Now a figure."): haar vlekkerig grijs en blauw, mond een rode veeg, oogranden rafelig, grijze vlekken op de witte mouw, vest in blokken (`faces.png`). In versie 2 was dit ook al zo (zelfde render, `beelden/` niet opnieuw gemaakt); door de flits van mooi naar minder mooi onder "Now a figure." valt het nu meer op. | feit | hoog | |
| A6 | **Veel stilstand.** Van de 31 stappen van 0,5 s zijn er 12 (6 s van 16) waarin het beeld nauwelijks verandert (gemiddeld pixelverschil onder 1,5): het uiteenvallen bij "9 JOINTS", het vasthouden van de zwaai, de stap, de pose en de hele eindkaart. Cleave: 0 van 32, mediaan verschil 18,5 tegen onze 2,3. Eén camerahoek de hele video, geen close-up. | feit | hoog | |
| A7 | Poses: "Walk." is goed zichtbaar (knie duidelijk gebogen, voet los, `knee_9.5.png`). "Wave hi." is één arm omhoog die stil blijft, het leest eerder als groeten of de zon afschermen dan als zwaaien. "Strike a pose." (handen in de zij, kin omhoog) werkt. | feit | hoog | |
| A8 | Muziek: 128 bpm, opbouw met riser en roffel tot de drop op 3,4 s (precies op "9 JOINTS"), klap op 12,3 s bij de eindkaart. Energie volgt het beeld (RMS stijgt van -14 naar -5,6 dB naar de drop). Goed opgezet. | feit (gemeten) | hoog | |
| A9 | **Geluid te hard en boven 0 dB.** Geheel -7,8 LUFS, true peak +3,8 dBFS in de AAC (astats piek +3,4 dB). Dat geeft vervorming bij afspelen, en TikTok en YouTube zetten het toch terug naar ongeveer -14. Bereik (LRA) 2,4 LU: door de tanh-verzadiging klinkt het waarschijnlijk plat en dicht. Of de zelfgebouwde saw-synths en ruis-drums goed klinken naast een gewone TikTok-track kan ik niet horen. | feit (cijfers) / vermoeden (klank) | hoog / laag | normaliseren naar -14 LUFS, true peak -1; een mens laten luisteren |
| A10 | Eindkaart 12,3 tot 16 s (3,7 s): "Click Joints Pro", "No Blender experience needed", "link in bio". De figuur staat er donker achter. Payoff-tekst is goed, maar het beeld is geen pronkstuk en staat 2 s volledig stil. | feit | hoog | |
| A11 | De kaart `2026-12-12-droomvideo.md` beschrijft nog de oude tekst en de oude mp4-naam; deze versie staat er niet op. | feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen bewering dat wij printten of dat het klikt; geen klikgeluid in de muziek (script: kick, klap, hats, synths, impact). "Render" de hele video in beeld (ook op de eindkaart). | feit | hoog | 5 |
| B2 | **"In your hand." met het Render-label.** Mijn oordeel: als droom en belofte van het product (je print de figuur zelf) is het toelaatbaar; het zegt niet dat wij hem printten. Maar in deze video staat nergens "print", dus "In your hand" onder een render kan gelezen worden als "je krijgt een figuur" of "dit werkt al in het echt". Het is daarmee op het randje van "beloof niet meer dan getest is", zolang er geen geslaagde testprint is. Met één woord print erbij ("Print it. In your hand." of "Yours to print.") is het eerlijk en tegelijk duidelijker (zie A3). | oordeel | midden | 5 |
| B3 | Geen AI-beeld: VRoid AvatarSample_D (CC0), muziek eigen werk in Python. Geen v1.3-functies. "9 joints" klopt met wat de add-on maakt (ellebogen, knieën, heupen scharnier; schouders en nek kogel = 9). | feit | hoog | 5 |
| B4 | "No Blender experience needed" mag volgens CLAUDE.md. | feit | hoog | |
| B5 | Geen persoonsgegevens in beeld of script. | feit | hoog | 2 |
| B6 | Blinde test niet nodig (geen hoofdbeeld van een winkelpagina), conform de nakeuring van versie 2. | feit | hoog | |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Seconde 0 heeft nu wel beweging (delen die samenkomen) en een vraag, dat is beter dan versie 2. Maar de vraag past niet bij het beeld en is vaag: "Stuck on a screen?" over een uiteengevallen pop. | Begin met de mooie originele avatar op een scherm (telefoon- of monitorkader in de nabewerking) plus "Stuck on a screen?", dan de flits en de delen die samenkomen tot figuur. Dan is het één richting: scherm, figuur, hand. | klein tot midden (montage, beelden bestaan) |
| C2 | Na de drop zakt de spanning in: 2 s stil uiteengevallen beeld, daarna drie poses die elk ruim een seconde stil staan. | Montage strakker: de vaste stukken eruit knippen, stap en zwaai sneller, een punch-in (uitsnede op de knie bij "Walk.", op de arm bij "Wave hi."), zodat er elke 0,5 s iets verandert. | klein tot midden (montage) |
| C3 | Bij "9 JOINTS" zie je niet waar de gewrichten zitten. | In de nabewerking 9 felle gele stippen of ringen die één voor één oplichten op de 9 plekken, op de maat van de muziek (het beeld staat daar toch stil, dus makkelijk te plaatsen). Witte flits korter of zwakker zodat "9 JOINTS" niet in het wit verdwijnt. | klein (montage) |
| C4 | Het gezicht, haar en de mouwen zijn na de omzetting minder mooi dan ervoor. Wie kijkt ziet "mijn avatar wordt slechter". | Textuur van haar, mond en mouwen in de 3D-scène goed zetten (egaal haar, gewone mond) en opnieuw renderen. | midden tot groot (nieuwe render) |
| C5 | Eindkaart: figuur donker en stil. | Figuur in haar mooiste pose licht houden, langzaam inzoomen (ken-burns in de nabewerking), en eindkaart 2,5 s in plaats van 3,7 s. | klein (montage) |
| C6 | Tegenover versie 2: korter, minder techniek, betere tekst, muziek met een echte drop. Stap vooruit in tempo en toon. | | |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 6 | Zelfde render als versie 2, dus naast Cleave (`tt/b.mp4`) nog steeds: één camerahoek, gewrichten niet te zien, haar en gezicht vlekkerig na de omzetting, 6 van de 16 s stil. Cleave heeft felle kleuren per deel, een teller (1/16, 16 parts), wisselende camera en nergens stilstand. Tekst en muziek zijn wel op niveau. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 6 | De droom is nu voelbaar ("your avatar, in your hand"), maar je snapt niet hoe: geen print, geen gewricht dat je ziet werken. En je ziet je avatar er net iets slechter uitzien. |
| Zou Thijs er trots op zijn? | 6 | De opdracht (verhaal, geen techniek, energie) is in tekst en muziek gehaald, maar het verhaal loopt heen en weer en de figuur ziet er na de omzetting minder uit dan de avatar. Dat valt hem op. |

Elk cijfer onder 8, dus **Akkoord: nee**.

## Moet (blokkeert akkoord)
1. **Eén richting in het verhaal** (A2, C1): begin met de originele avatar (op een scherm), dan flits, dan de delen die samenkomen tot figuur, dan poses, dan eindkaart. Niet twee keer hetzelfde uiteengevallen beeld. Op te lossen in de **montage**: de beelden bestaan (originele avatar 1,3 tot 2,4 s, samenkomen 0 tot 1,3 s).
2. **"Print" één keer in beeld** (A3, B2): bijv. "Now a figure." wordt "Print it." of de eindkaart "Print it. / In your hand." Maakt het verhaal snapbaar en "In your hand" eerlijk. **Tekst**.
3. **Gewrichten zien bij "9 JOINTS"** (A4, C3): 9 oplichtende markeringen op de plekken, op de maat; flits korter of zwakker. **Montage** (overlay).
4. **Stilstand eruit** (A6, C2, C5): van 12 stille halve seconden naar hooguit 3, met strakker knippen, punch-ins op knie en arm en een langzame zoom op de eindkaart. **Montage**. Een echte tweede camerahoek kan alleen met een nieuwe render, maar punch-ins zijn genoeg om dit punt te halen.
5. **Geluid normaliseren** (A9): -14 LUFS, true peak -1 dBFS. **Muziek** (nabewerking, klein).
6. **Haar, mond en mouwen na de omzetting even mooi als ervoor** (A5, C4): egaal donkerblauw haar, gewone mond, geen grijze vlekken op de mouw. **Alleen met een nieuwe 3D-render**. Zolang dit niet kan: in elk geval de originele avatar en de figuur niet direct na elkaar in close-up zetten, maar dan blijft het cijfer voor "ziet het er top uit" onder 8.
7. **Kaart bijwerken** naar deze versie: nieuwe tekst, bestandsnaam, bijschrift met "(Render)" (A11). **Tekst** (kaart).

## Kan (mag later)
- "Wave hi." echt laten zwaaien (hand heen en weer) in plaats van een stilstaande arm (nieuwe render), of de tekst veranderen in "Say hi." die beter bij het beeld past (tekst).
- Een mens laten luisteren of de zelfgebouwde muziek niet goedkoop klinkt naast een gewone TikTok-track; anders een rechtenvrije track met een drop op 3,4 s.
- Delen bij het uiteenvallen elk een eigen felle kleur, zoals Cleave (nieuwe render).

## Zou je hier op TikTok voor blijven hangen? (naast Cleave)
Misschien de eerste seconde, daarna waarschijnlijk niet. Beeld 1 is beter dan in versie 2: er gebeurt iets (delen die samenschuiven) en er staat een vraag. Maar de vraag ("Stuck on a screen?") past niet bij wat ik zie, en meteen daarna krijg ik een flits naar een andere versie van hetzelfde meisje en dan weer de figuur. Ik weet na 3 seconden niet waar het over gaat. De drop op "9 JOINTS" voelt goed, maar het beeld eronder staat stil en ik zie geen gewricht. Daarna drie poses die elk blijven hangen. Goedkoop ogen vooral: het vlekkerige haar en de rode mondveeg vlak na de mooie originele avatar, en de stilstand. Cleave laat elke halve seconde iets nieuws zien en telt mee (1/16, 16 parts, 2 plates), zodat je wilt weten hoe het afloopt. Het grootste verschil voor ons zou zijn: het verhaal in één richting (scherm, print, figuur, hand) met de 9 gewrichten die op de maat oplichten, en strak geknipt zonder stilstand. Dat kan bijna allemaal in de nabewerking; alleen het mooier maken van de figuur na de omzetting vraagt een nieuwe render.

## Nakeuring versie 3c
Vr 11 dec, dezelfde aparte keurder. Wat ik keurde: `dortus-uitgaven/werk-droomvideo/uit3.mp4` (1080x1920, 10,7 s), kaart `2026-12-12-droomvideo.md`. Bekeken: beelden elke 0,5 s, de eerste 1,5 s op 10 per seconde, 2,5 tot 5 s op 6 per seconde, drie beelden op volle maat, naast Cleave (`tt/b.mp4`). Geluid gemeten. Beelden: scratchpad `keur-droom/v3c/`.
Akkoord: **nee**

| Moet | Nu | Opgelost? |
|---|---|---|
| 1 Eén richting | Avatar op een telefoonscherm "Stuck on a screen?", flits, figuur "Now a figure.", uiteen "9 JOINTS", terug "Print it.", drie poses, eindkaart. Het loopt nu van scherm naar hand. Het samenkomen uit seconde 0 is eruit. | ja |
| 2 "Print it." | Fel geel in beeld op ±3,9 s, vóór de poses en vóór "In your hand." | ja |
| 3 Gewrichten bij "9 JOINTS" | Negen gele stippen lichten één voor één op: nek, 2 schouders, 2 ellebogen, 2 heupen, 2 knieën. Klopt met de add-on. Flits zwakker, "9 JOINTS" blijft leesbaar. | ja |
| 4 Stilstand | 0 van 20 halve seconden stil (was 12 van 31), mediaan verschil 19,2 (Cleave 18,5). Punch-ins op arm, knie en pose, zoom op de eindkaart van 2,5 s. | ja |
| 5 Geluid | -15,0 LUFS, true peak -3,6 dBFS (gemeten). | ja |
| 6 Haar, mond, mouwen | Niet opgelost (zelfde render). Haar vlekkerig grijs en blauw, mond een rode veeg, vest in blokken, witte naden bij de knieën (`row.png`). De avatar staat nu klein op een scherm, dus het verschil springt minder in het oog, maar in de punch-ins ("Say hi.", "Walk.") zie je het van dichtbij. | nee |
| 7 Kaart | Tekst en verhaal bijgewerkt, "Say hi." past bij het beeld. **Maar** `marketing/wachtrij/2026-12-12-droom-vroid.mp4` is nog de oude video van 16,0 s (andere md5 dan `uit3.mp4`), terwijl de kaart 10,7 s zegt. En de STATUS-regel bovenaan de kaart noemt nog de cijfers 6/6/7 van versie 2. | half |

Eerlijkheid: in orde. "In your hand." komt nu na "Print it." en leest als de belofte dat je hem zelf print, niet als bewering dat wij printten. "Render" de hele video, geen klikgeluid, bijschrift met "(Render)" en "print it yourself".

Nieuw gezien:
- De haak is samenhangend maar nog niet spannend: een kleine T-pose op een telefoon met een vraag, de eerste seconde beweegt alleen een lichte zoom. "Aandikken mag" is hier niet gebruikt: geen scherm dat barst, geen figuur die tegen het glas duwt.
- Eén camerahoek blijft (punch-ins zijn uitsneden van hetzelfde beeld); Cleave wisselt echt van hoek en heeft per deel een eigen kleur.

### Is het goed genoeg? (naast Cleave)
| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste? | 7 | Tempo en montage zijn nu op het niveau van Cleave (geen stilstand, felle stippen, duidelijke tekst). Wat het onder 8 houdt is de figuur zelf: vlekkerig haar, rode mondveeg, blokkerig vest, en dat zie je in de punch-ins juist goed. Cleave's delen zijn egaal en fel. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 7 | Nu snap je het in 10 s: avatar, 9 gewrichten, printen, poseren. De droom komt over. Je denkt nog niet "wauw, wat mooi". |
| Zou Thijs er trots op zijn? | 7 | Precies wat hij vroeg in verhaal, tempo en toon. Hij ziet wel dat zijn avatar er als figuur minder uitziet dan op het scherm. |

Elk cijfer onder 8, dus **Akkoord: nee**. Van de zeven moet-punten zijn er vijf opgelost, één half (kaart en bestand) en één open (render).

### Wat nog moet
1. **Render: haar egaal donkerblauw, gewone mond, vest egaal, geen witte naden bij de knie** (moet 6). Alleen met een nieuwe 3D-render. Dit is het punt dat tussen 7 en 8 staat.
2. **Bestand in de wachtrij vervangen door `uit3.mp4`** en de STATUS-regel van de kaart bijwerken. Klein, nabewerking.
3. **Haak aandikken** (kan in de montage met de bestaande beelden): het telefoonscherm laten barsten of met een klap breken bij de flits op 1,1 s, en de eerste 0,3 s sneller inzoomen. Geen blokkade op zichzelf, wel nodig voor een 8 op "zou ik blijven kijken".

### Zou je hier op TikTok voor blijven hangen?
Misschien wel, en dat is nieuw. De eerste seconde is nog rustig (een poppetje op een telefoon), maar de flits naar de figuur en de drop met "9 JOINTS" en de stippen die oplichten komen nu binnen 2 s, en daarna verandert er elke halve seconde iets. Het verhaal is in één keer te volgen. Wat goedkoop oogt is het gezicht en haar van dichtbij in de punch-ins. Het grootste verschil voor een 8: een nieuwe render waarin de figuur net zo mooi is als de avatar, en een haak waarin het scherm barst.

## Nakeuring versie 4
Vr 11 dec, dezelfde aparte keurder. Wat ik keurde: `dortus-uitgaven/werk-droomvideo/uit4.mp4` (1080x1920, 10,7 s), nieuwe render `beelden4/`. Bekeken: beelden elke 0,5 s, de eerste 1,5 s op 10 per seconde, vier beelden op volle maat (barst, scherven, pose, eindkaart), uitsneden van gezicht (5,0 s en 7,6 s) en knie (6,5 s), naast dezelfde uitsneden uit 3c en naast Cleave (`tt/b.mp4`). Geluid gemeten. Beelden: scratchpad `keur-droom/v4/` (`cmp.png` = 3c links, 4 rechts).
Akkoord: **ja**

| Punt uit 3c | Nu | Opgelost? |
|---|---|---|
| Render: haar, mond, vest, mouwen | Haar egaal donkerblauw met de glans van de textuur, kleine rustige mond (de rode veeg is weg), witte mouw schoon zonder grijze vlekken, vest één textuur. Naast 3c (`cmp.png`) een duidelijk verschil: de figuur lijkt nu op de avatar op het scherm. | ja |
| Haak aandikken | Telefoon zoomt snel in, scherm barst in twee stappen (0,73 en 0,93 s), bij de flits op 1,1 s vliegen scherven weg terwijl de figuur er staat. Spanning en een reden om te blijven kijken in de eerste seconde. Gebruikt "aandikken" zoals Thijs vroeg, zonder feit te verdraaien. | ja |
| Eén richting, "Print it.", 9 stippen, geen stilstand | Ongewijzigd goed. 0 van 20 halve seconden stil, mediaan verschil 19,1 (Cleave 18,5). | ja |
| Geluid | -15,5 LUFS, true peak -3,5 dBFS (gemeten). | ja |

Eerlijkheid: in orde. "Render" de hele video, geen print- of klikclaim, "In your hand." na "Print it." als belofte. De gele ringen bij knie en schouder zijn de echte gewrichten van de add-on. Het glasgeluid is een effect bij een barstend scherm, geen klikgeluid van een gewricht.

Wat ik nog zie (geen blokkade):
- Dunne witte lijntjes rond het oog en langs de haarlok naast het oog (rand van de ooglaag), en donkere puntjes aan de haarpunten (`face76.png`). Alleen zichtbaar in de punch-ins.
- Twee dunne witte naadlijntjes op de sok (enkel en boven de schoen, `cmp.png` rechtsonder). Nieuw in deze render.
- De scherven zijn platte halfdoorzichtige driehoeken; ze lezen als glas, maar wel als 2D-effect.
- Nog steeds één camerahoek (punch-ins zijn uitsneden); Cleave wisselt echt van hoek.

### Is het goed genoeg? (naast Cleave)
| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste? | 8 | Tempo, tekst en haak zijn nu zo strak als Cleave, en de figuur is schoon en lijkt op de avatar. Cleave heeft meer camerahoeken en felle kleuren per deel; wij hebben de barst, de oplichtende gewrichten en een figuur met een gezicht. De kleine randjes rond oog en sok zie je op een telefoon nauwelijks. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | In 10 s snap je het: je avatar komt van het scherm, krijgt 9 gewrichten, je print hem, hij poseert. De figuur ziet er nu uit als iets dat je wilt hebben. |
| Zou Thijs er trots op zijn? | 8 | Precies zijn opdracht: één verhaal, geen techniek, aangedikt in beeld en tempo, eerlijk in feiten. Beter dan elke video die we eerder hadden. |

Alle drie 8, dus **Akkoord: ja**.

### Voorwaarde voor plaatsen (geen nieuwe keuring nodig)
- `marketing/wachtrij/2026-12-12-droom-vroid.mp4` vervangen door `uit4.mp4` (nu nog de oude video van 16 s), poster uit uit4, en de STATUS-regel van de kaart bijwerken. Daarna met ffprobe en md5 controleren dat de wachtrij echt uit4 is.

### Kan (mag later)
- Witte randjes rond het oog, donkere haarpuntjes en de naadlijntjes op de sok wegwerken in een volgende render.
- Een echte tweede camerahoek (laag, of close-up op een buigende knie) voor een volgende video.

### Zou je hier op TikTok voor blijven hangen?
Ja, waarschijnlijk wel. Het scherm dat barst geeft in de eerste seconde een reden om te stoppen met scrollen, de figuur die uit de scherven komt is de beloning, en daarna gebeurt er elke halve seconde iets: drop, 9 stippen, "Print it.", drie poses. Het verhaal is in één keer te volgen. Wat nog een tikje goedkoop oogt: de platte scherven en de witte randjes rond het oog in de close-up. Het grootste verschil met Cleave is nu nog de camera: zij wisselen echt van hoek, wij zoomen in.
