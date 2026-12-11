# Keuring vijf tipvideo's (TikTok en YouTube Shorts), 11 dec 2026, aparte keurder
Wat ik keurde: `commercie/plaatsrij/2026-12-11-tipvideos.md`, de vijf video's `marketing/wachtrij/2026-12-18-tiktok-tip1-speling-geluid.mp4` tot `2026-12-22-tiktok-tip5-breken-geluid.mp4`, de vijf wachtrijkaarten `marketing/wachtrij/2026-12-1[89]-tiktok-tip*.md` en `2026-12-2[0-2]-tiktok-tip*.md`, en de scripts `commercie/plaatsrij/beelden/2026-12-11-tipvideos/` (renders.py, stem.py, maak.py). Niet gecommit, lokaal gekeurd.
Akkoord: **nee** (als pakket). Per video:

| Video | Akkoord | Kern |
|---|---|---|
| 1 Ball joint stuck or too loose? | **ja** | klopt, echte opnames, korte tip; alleen Kan-punten |
| 2 Which clearance do joints need? | **nee** | inhoud goed, maar 15 s bijna hetzelfde beeld (proefje) |
| 3 Knee flops sideways? | **nee** | sterkste idee en sterkste Pro-beeld, maar het eerste beeld (render) is half zwart en lelijk |
| 4 One piece or in parts? | **nee** | renders zien er goedkoop uit, gewrichten vliegen weg op het moment dat de tekst zegt "joints are the place to split" |
| 5 Where does a printed figure break? | **nee** | "cuts the figure into parts that can lie flat" zonder bron over een render die geen Click Joints is; breuk drie keer herhaald |

Wat ik zelf deed (GEZIEN, 11 dec):
- ffprobe: alle vijf 1080x1920, 30/1, h264 + aac 48 kHz mono; 20,2 / 25,4 / 18,3 / 17,7 / 21,1 s. Binnen 15 tot 30 s.
- `python3 organisatie/controle/geluid_check.py`: alle vijf **GOED** (gemiddeld -15,9 / -15,5 / -15,9 / -15,3 / -16,0 dB, piek -1,4 tot -1,5 dB). Gelijk aan de kaarten.
- Beelden op 0, 1, 2, 3,5, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25 s en het laatste beeld per video uit de bestanden gehaald (`C:\Users\thijs\AppData\Local\Temp\claude\s\124162530576\scratchpad\keur-tips\`) en met Read bekeken; eerste beelden ook groot, en de vijf eerste beelden naast elkaar.
- Stemtekst in `stem.py` met een script naast de vijf stemblokken in de kaart gelegd: **woord voor woord gelijk** (5 van 5). Niet beluisterd (geen whisper); uitspraak van "zero point two" is GOK.
- curl: Prusa KB 200, Hubs 200, `/click-joints/docs/` 200, `/yt/` 200, `/tt/` 200, `/yt/?utm_source=yt-tip1` 200, `/tt/?utm_source=tiktok-tip1&...` 200. Citaten van B3, B4, B5, B7, B8, B9, B10, B11 letterlijk teruggevonden op de bronpagina's.
- raw.githubusercontent voor tip1 en tip5: **404** (bestanden zijn nog niet gepusht).
- `marketing/STOP` bestaat niet. `check.py`: OK; geen gedachtestreepje, geen `<` of `>`, geen Gumroad-adres, geen "link in bio" in de wachtrijkaarten.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Vorm volgt de opdracht: staand 1080x1920, 17 tot 26 s, de eerste zin is het probleem en staat vanaf beeld 1 groot bovenin, één tip per video, slot met de gratis versie (eindkaart "Click Joints FREE in Blender, Get Extensions > Click Joints"). | feit | hoog | ffprobe, beelden 0 s en laatste beeld |
| A2 | Video 3 wijkt af van het vaste slot ("Click Joints Pro places them ... Start free, with the ball joints"). Terecht: het scharnier zit alleen in Pro (docs "Hinges PRO", "For a knee or elbow that bends one way and stops, use a hinge in Pro"). In beeld staat "Click Joints Pro places them for you in Blender" over de Pro-opname, daarna pas de gratis kaart. Geen Pro-functie als gratis getoond. | feit | hoog | beelden 13 tot 18 s, curl docs |
| A3 | Bronnen kloppen: Prusa "no single universal value ... Horizontal or vertical orientation ... Calibration ... Properties of the material" (video 2); "visual and mechanical properties ... improved by splitting it into multiple parts ... better orientation and placement on the print platform" (video 4); "Like wood, FFF prints are stronger in one direction than another" (video 5); Hubs "avoid snap-fit cantilevers built vertically in the Z direction ... raises the risk of fracture" (video 5); docs "stuck or fused: more clearance ... loose ... less clearance", "0.10 to 0.30 mm", "turns without wobble", "Ball turns in every direction", "Get Extensions" (video 1, 2, 3). | feit | hoog | curl, citaten teruggevonden |
| A4 | Video 2 zegt "Prusa says it depends on your printer, your material, and how the part lies on the bed". Prusa noemt zes dingen (grootte, ligging, vorm, kalibratie, instellingen, materiaal). "your printer" voor kalibratie en instellingen is een redelijke samenvatting, niet te sterk. | feit | midden | curl Prusa |
| A5 | Video 5 "Where does a printed figure break? Between the layers." Als vast antwoord iets sterker dan de bronnen (die zeggen: zwakker in één richting, meer kans op breuk bij staand geprinte uitsteeksels). De volgende zin zegt wel "can snap". Hubs gaat over snap-fit-armpjes; "thin arm or pin" is een redelijke overdracht, met "can". | feit | midden | curl Hubs, Prusa |
| A6 | Video 5 en de YouTube- en TikTok-tekst: "cuts the figure into parts **that can lie flat**". Geen bron (B11 zegt alleen dat Click Joints op het gewricht snijdt; de docs zeggen niets over plat leggen). Het beeld eronder is de render van een eigen vormenpop, geen uitvoer van Click Joints. Samen wekt het de indruk dat de add-on de delen plat legt. | feit | hoog | curl docs (geen "lie flat"), beelden 14 tot 19 s |
| A7 | Video 1: "clearance is per side" is eigen test (komstraal = kogelstraal + speling, 0,1996 mm gemeten, `platformen/blender/tips-nagekeken.md` r. 26 en 30). Docs: "The gap between ball and socket". Klopt. | feit | hoog | bestand gelezen |
| A8 | Video 2 noemt "Our free fit test strip" maar zegt niet waar die staat; de kijker gaat naar /tt of /yt, en die pagina gaat over Pro (rig tot figuur), met alleen een link "Try the free version first". Wie de strip zoekt, vindt hem daar niet direct. | feit | midden | curl /tt/ en /yt/ |
| A9 | Plan TikTok 18 tot 22 dec: de stopregel in REGELS zegt dat de Maker vanaf ma 14 dec geen TikTok meer inplant als er dan geen TikTok met meer dan 1.000 weergaven en meer dan 5 s kijktijd staat. Dan komen deze vijf daar nooit. De kaart noemt dat niet. | feit (regel), uitkomst onbekend | hoog | TikTok-cijfers op 14 dec |
| A10 | Bestanden staan nog niet op de openbare url uit de wachtrijkaarten (raw 404). Metricool neemt alleen openbare url's. Verwacht: na de commit wel 200. | feit | hoog | curl -sIL na push |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen AI-beeld of AI-persoon: echte opnames van Click Joints (Blender 5.3.0), eigen renders van eenvoudige vormen (renders.py, EEVEE, alleen primitieven), slot uit een eerder gekeurde Short. Nergens staat of blijkt dat wij iets printten of dat het klikt. | feit | hoog | CLAUDE.md regel 5, REGELS vraag 5 en 9 |
| B2 | Stem Kokoro am_michael (Apache 2.0); `isAigc: true` in alle vijf wachtrijkaarten, "Altered content: Yes" in het plan voor YouTube; geen AI in titels of teksten. | feit | hoog | besluit 8 dec, REGELS 23 nov |
| B3 | Geluid: `-geluid.mp4`, geluid_check GOED (5 van 5). | feit | hoog | REGELS vraag 5 |
| B4 | Meten: YouTube-beschrijvingen hebben elk een eigen `utm_source` (yt-tip1 tot yt-tip5), url's 200. TikTok: alleen het over te typen `dortus.com/tt` zonder https, doel met `utm_source=tiktok-tip1..5` in de kaart; in de praktijk telt /tt per plaatsdag. 6 hashtags per TikTok, geen eerste reactie, geen klikbare link. | feit | hoog | CLAUDE.md "Meten", REGELS TikTok |
| B5 | Schrijft als Dortus ("Our free fit test strip"), geen naam van Thijs, geen persoonsgegevens, geen Gumroad-link, geen `<` of `>`. | feit | hoog | REGELS vraag 6 en 10 |
| B6 | Niet bijna gelijk aan een recente post: de oude `2026-12-12-yt-short-tip-speling.md` en `2026-12-13-yt-short-tip-es-kogel.md` gaan ook over speling, maar staan op "vervallen" en gaan niet uit. | feit | hoog | REGELS vraag 8 |
| B7 | Slot wijkt af van de Short-vorm in REGELS ("Click Joints Pro, on Gumroad", 40 tot 60 s). De opdracht van de hoofdchat van 11 dec vraagt 15 tot 30 s en het gratis slot; de opdracht is nieuwer. Geen fout van de maker, wel iets wat de hoofdchat in de besluiten kan zetten. | feit | midden | REGELS YouTube Short, opdracht 11 dec |
| B8 | TikTok gaat volgens REGELS (30 nov) pas uit na de Regisseur (#704, haak in 2 s) en Daan "lijkt door een mens gemaakt" 8 of hoger. De kaarten zeggen dat goed; deze keuring vervangt dat niet. | feit | hoog | REGELS "Kwaliteit eerst" |
| B9 | Scripts: 117 + 238 + 55 regels, onder 400. Geen eigen omslag gepland, dus geen blinde test nodig. | feit | hoog | skill keuren |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Video 1 en 2 delen dezelfde twee opnames (kogel en kom, proefje). In video 2 staat van 3,5 tot 21 s bijna steeds het proefje in beeld, ingezoomd zodat de buitenste staafjes half uit beeld vallen; er verandert niets terwijl de stem drie zinnen praat. Na de reeks (eerst 1, dan 2) voelt het als herhaling. | Video 2 korter (de zin over het proefje mag weg of samen), of een ander beeld: de speling-schuif in het paneel, of het proefje heel in beeld. | klein tot midden |
| C2 | Video 3 opent op een render waarin het been half zwart is (harde schaduw over de hele cilinder, lichtbron van één kant). Het eerste beeld oogt donker en goedkoop, terwijl 4 tot 15 s (Pro-scharnier met 0 tot 115 graden en rood "+9° past limit") het mooiste beeld van de reeks is. | Render opnieuw belichten (tweede licht of wereldlicht omhoog), of openen op de Pro-opname en de wiebel als tweede beeld. | klein |
| C3 | Video 4: witte vormenpop op grijs met een vage lichtvlek op de vloer en een lichtere strook bovenin het beeld. Bij het uit elkaar vallen vliegen de groene ringen (de gewrichten) omhoog uit beeld; de delen liggen daarna zonder kogel of kom op het bed. Juist dan zegt de stem "the joints are the natural place to split". De liggende staaf (5 tot 8 s) hoort bij video 5, niet bij "delen". | Delen tonen mét kogel en kom (bijv. de echte Click Joints-opname van een gesneden ledemaat), lichtvlek weg, liggende staaf eruit. | midden |
| C4 | Video 5: dezelfde breuk-animatie drie keer achter elkaar (0 tot 11 s); de bovenste helft van de staaf is van begin af aan donkerder dan de onderste, zodat je de breuk al ziet voor hij komt. Het slot toont de vormenpop terwijl de stem over Click Joints praat. | Eén breuk, daarna liggend (de oplossing) langer en mooier in beeld; dezelfde belichting op beide helften; onder de Click Joints-zin een echte opname uit de add-on. | midden |
| C5 | Alle eerste beelden: veel lege donkergrijze ruimte boven en onder (vooral 1, 3 en 5). De kop staat goed en groot. Lat 24 nov: "geen lege grijze ruimte". | Onderwerp groter in beeld (camera dichterbij) in de renders. | klein |
| C6 | Vergeleken met het voorbeeld uit de opdracht (TikTok @obloid.app "Why holes print undersized (it's shrinkage)", 157.000 weergaven volgens de hoofdchat; ik heb het niet zelf bekeken): de vorm is goed overgenomen, probleem als vraag in de eerste seconde, korte tip, antwoord met reden. Wat het voorbeeld (volgens de beschrijving) heeft en wij niet: een echt antwoord met "waarom" in de titel. Video 1 en 5 komen het dichtst bij ("It's the gap", "Between the layers"). | Titel met het antwoord tussen haakjes, bijv. "Ball joint stuck or too loose? (it's the gap)". | klein |
| C7 | Video 2 en 4 eindigen op dortus.com/tt of /yt, een Pro-pagina over rigs, terwijl de kijker een tip over speling of delen kreeg. Bij video 3 sluit de pagina wel aan (scharnier met eindstop). | Geen wijziging nodig voor deze keuring; voor meting goed om te weten. | klein |

## Deel C: is het goed genoeg?
Eigen omslag: geen; blinde test daarom niet nodig. Eerste beeld zelf groot bekeken en gevraagd: zou ik stoppen met scrollen?

| Vraag | Video 1 | Video 2 | Video 3 | Video 4 | Video 5 | Waarom, en waarmee vergeleken |
|---|---|---|---|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | 7 | 7 | 5 | 6 | Video 1: echte opname, scherp, kop groot, kogel en kom duidelijk; middenstuk wat statisch. Video 2: hetzelfde beeld 15 s lang, staafjes half uit beeld. Video 3: Pro-deel op het niveau van onze beste Short lcUBuWMaJ_A "How far can a 3D printed knee bend?" (1.260, `organisatie/meten/wat-werkt.md`), maar het openingsbeeld is half zwart. Video 4 en 5: renders van primitieven met slechte belichting; niet "een mooi stuk techniek" (lat 24 nov). |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | 7 | 8 | 5 | 6 | Video 1 en 3 beantwoorden een vraag die elke printer van figuren heeft, kort en concreet; ik stop bij 1 en kijk 3 af. Video 2 verlies ik bij 10 s. Video 4 en 5 zou ik doorscrollen op het eerste beeld. |
| Zou Thijs er trots op zijn? | 8 | 7 | 7 | 5 | 6 | Eerlijk en met bronnen, dat is sterk. Maar 4 en 5 zien er goedkoop uit en 3 opent zwak. |

Video 1: alles 8, akkoord ja. Video 2, 3, 4 en 5: cijfer onder 8, akkoord nee.

## Moet (blokkeert akkoord)
Video 2
1. Minder herhaling: niet 15 s hetzelfde proefje-beeld; korter, of afwisselen met een ander echt beeld (speling in het paneel, proefje heel in beeld). [C1]

Video 3
2. Eerste beeld: de wiebel-render opnieuw belichten (been niet half zwart) of openen op de Pro-opname. [C2]

Video 4
3. Beeld dat bij de zin past: delen mét kogel en kom op de naad (de gewrichten mogen niet wegvliegen als de stem zegt dat je daar splitst), lichtvlek en lichte strook weg, liggende staaf eruit of vervangen. [C3]

Video 5
4. "cuts the figure into parts that can lie flat": weg of met bron, in stem, onderschrift, YouTube-tekst en TikTok-tekst (bijv. "and cuts the figure into parts at the joints"). Onder die zin een echte opname uit Click Joints, niet de vormenpop. [A6, C4]
5. Breuk één keer in plaats van drie keer; beide helften van de staaf dezelfde belichting. [C4]

Alle vijf, vóór inplannen (geen keuring, wel voorwaarde)
6. Na de commit controleren dat de raw-url's 200 geven (nu 404). [A10]
7. TikTok: eerst de vaste TikTok-keuring (Regisseur #704 en Daan 8+), en de hoofdchat beslist wat er gebeurt als de stopregel op 14 dec de TikToks stopzet (dan blijven alleen de Shorts). [A9, B8]

Na de fixes keur ik alleen punt 1 tot 5 opnieuw (één nakeuring).

## Kan (mag later)
- Video 1 en 5: titel met het antwoord, zoals het voorbeeld van obloid ("... (it's the gap)", "... (between the layers)"). [C6]
- Video 5: "Between the layers." zachter, bijv. "Usually between the layers." [A5]
- Video 2: zeg waar de gratis strip staat, of laat de zin weg (de landingspagina noemt hem niet bovenaan). [A8]
- Renders: camera dichterbij, minder lege ruimte boven en onder. [C5]
- Hoofdchat: in de besluiten zetten dat tip-Shorts 15 tot 30 s met het gratis slot mogen (wijkt af van de Short-vorm in REGELS). [B7]
- Stem een keer beluisteren of met whisper nalopen (niet gedaan; tekst is wel gelijk). 

## Nakeuring (11 dec 2026, zelfde keurder, alleen Moet 1 tot 5)
Wat ik keurde: de vervangen video's in `marketing/wachtrij/` en "Na de keuring" onderaan `commercie/plaatsrij/2026-12-11-tipvideos.md`. ffprobe: alle vijf 1080x1920, h264 + aac; 20,2 / 20,0 / 18,3 / 17,7 / 20,8 s. `geluid_check.py`: alle vijf GOED (-15,4 tot -16,0 dB, piek -1,4 tot -1,5 dB). Beelden zelf uit de bestanden gehaald en met Read bekeken (`C:\Users\thijs\AppData\Local\Temp\claude\s\124162530576\scratchpad\keur-tips\na\`): video 2 heel (om de 1,5 s), video 3 eerste beeld groot, video 4 elke seconde van 0 tot 13 s en het eerste beeld groter, video 5 heel (17 beelden, ook rond de breuk). `grep "lie flat"`: niet meer in `stem.py`, niet in `marketing/wachtrij/2026-12-22-tiktok-tip5-breken.md`; in de kaart alleen nog in de regel "Na de keuring" die zegt dat het weg is.

| Moet | Oordeel | Bewijs |
|---|---|---|
| 1 Video 2 minder herhaling | **opgelost** | 20,0 s; proefje 0 tot 3 s, kogel en kom 3 tot 7,5 s, proefje 7,5 tot 15 s, dan het slot. De zin over de strip is weg, dus ook Kan A8 is weg. Nog steeds dezelfde twee opnames als video 1, maar niet meer 15 s hetzelfde. |
| 2 Video 3 eerste beeld | **opgelost** | 0 s: been gelijkmatig belicht, groene kogel als knie duidelijk, onderbeen al opzij. Niet meer half zwart. Nog veel lege ruimte rechts en onder, maar het been vult de hoogte. |
| 3 Video 4 beeld bij de zin | **opgelost, maar eerste beeld zwak** | Groene gewrichten blijven aan de delen (2 tot 4 s), delen liggen met groene uiteinden op het bed; lichtvlek en strook weg; liggende staaf eruit; daarna echte opnames kogel en kom (5 tot 8 s) en proefje (8 tot 12,5 s). Wel: op 0 s staat de pop klein in de bovenhelft, de kop valt over zijn hoofd, de onderste 40% is lege vloer, de benen hebben nog geen groen gewricht. |
| 4 Video 5 "lie flat" | **opgelost** | Stem, onderschrift ("cuts the figure into parts at the joints"), YouTube en TikTok gelijk en zonder "lie flat". Onder die zin echte opnames uit Click Joints (kogel en kom, proefje), niet de vormenpop. Klopt met B11. |
| 5 Video 5 één breuk, gelijke belichting | **opgelost** | De staaf staat van 0 tot 7 s heel (langzame inzoom), breekt één keer rond 7,2 tot 9 s op een laaglijn, daarna liggend. Beide helften even licht; je ziet de breuk niet meer aankomen. |

### Deel C opnieuw (alleen waar het veranderde)
| Vraag | Video 2 | Video 3 | Video 4 | Video 5 |
|---|---|---|---|---|
| Ziet het er top uit? | 8 | 8 | 7 | 8 |
| Zou ik het bekijken? | 8 | 8 | 6 | 8 |
| Zou Thijs er trots op zijn? | 8 | 8 | 7 | 8 |

Waarom: video 2 is nu strak en kort, met de sterkste bron (Prusa). Video 3 opent schoon en het Pro-scharnier met graden blijft het mooiste beeld van de reeks. Video 5: de breuk is nu één helder moment met een echte oplossing erachter. Video 4: inhoud en midden kloppen, maar het eerste beeld (kleine witte pop op lege vloer, kop over het hoofd) is het zwakste eerste beeld van de vijf; op dat beeld scrol ik door. Vergeleken met de eerste beelden van video 1, 3 en 5 in deze reeks, die het onderwerp groot en scherp tonen.

### Uitslag per video
| Video | Akkoord |
|---|---|
| 1 Ball joint stuck or too loose? | **ja** (al ja; alleen opnieuw gemonteerd, beeld en geluid GOED) |
| 2 Which clearance do joints need? | **ja** |
| 3 Knee flops sideways? | **ja** |
| 4 One piece or in parts? | **nee** |
| 5 Where does a printed figure break? | **ja** |

**Moet voor video 4 (blijft):** het eerste beeld: pop groter en lager in beeld (camera dichterbij, geen lege vloer onder), kop niet over het hoofd, en ook aan heupen een groen gewricht; of open op de echte opname van kogel en kom en zet de pop als tweede beeld. Dit was mijn ene nakeuring; een volgende keuring van video 4 doet een andere keurder of de hoofdchat.

**Blijven staan voor alle vijf (geen keuring, wel voorwaarde):** raw-url's 200 na push (punt 6), en voor TikTok de Regisseur (#704) en Daan 8+ en het besluit van de hoofdchat over de stopregel van 14 dec (punt 7).

## Keuring video 4 (tweede keurder)
# Keuring tipvideo 4 "One piece or in parts?", 11 dec 2026, tweede aparte keurder (niet de maker, niet keurder aaeabf9)
Wat ik keurde: `marketing/wachtrij/2026-12-21-tiktok-tip4-delen-geluid.mp4` (werkkopie, niet gecommit), "Video 4", de bronnentabel en "Na de keuring" punt 6 in `commercie/plaatsrij/2026-12-11-tipvideos.md`, de wachtrijkaart `marketing/wachtrij/2026-12-21-tiktok-tip4-delen.md`.
Akkoord: **nee**

GEZIEN door mij: ffprobe 1080x1920, 30/1, h264 + aac 48 kHz mono, 17,716 s. `geluid_check.py`: GOED, gemiddeld -15,4 dB, piek -1,4 dB. Beelden op 0, 1, 2, 3, 4, 5, 6, 8, 10, 12, 14, 16 s en het laatste beeld, plus het eerste beeld op 1080x1920, met Read bekeken (`C:\Users\thijs\AppData\Local\Temp\claude\s\124162530576\scratchpad\keur-tip4\`), en het eerste beeld naast dat van video 1 en 5 (`naast.png`) en naast video 1 op 1, 2, 3 en 5 s (`v1-rij.png`). Prusa-pagina met curl: de zin "Both the visual and mechanical properties of your model can be improved by splitting it into multiple parts. This way, they can be optimized for better orientation and placement on the print platform." staat er letterlijk. `marketing/STOP` bestaat niet.

### Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | De Moet uit de nakeuring is uitgevoerd zoals voorgesteld: 0 tot 3 s echte opname kogel en kom met de kop "One piece or in parts?" groot bovenin, vanaf 3 s de pop (groene gewrichten aan schouders, vanaf 4 s ook aan de heupen) die op de naden uit elkaar gaat en plat komt, 7 tot 12,6 s het proefje, 12,6 s het slot met installeren en eindkaart. | feit | hoog | beelden t0 tot t16 |
| A2 | Stem en onderschrift kloppen met Prusa (B8): "splitting ... lets you lay each part the best way on the bed, so it looks better and holds up better" is een eerlijke samenvatting van "visual and mechanical properties ... improved ... better orientation and placement on the print platform". "The joints are the natural place to split" staat als eigen zin, niet als Prusa. | feit | hoog | curl Prusa |
| A3 | Het eerste beeld is nu precies dezelfde opname en kadrering als het eerste beeld van video 1 ("Ball joint stuck or too loose?"); alleen de kop verschilt. Ook 7 tot 12,6 s is hetzelfde proefje als in video 1 en 2. Van de 17,7 s is ongeveer 4 s nieuw beeld (de pop). | feit | hoog | `naast.png`, `v1-rij.png` |
| A4 | Het beeld bij de vraag "One piece or in parts?" toont geen figuur en geen keuze tussen heel of in delen; het antwoord zie je pas vanaf 3 s. De haak in de eerste 1,5 s is daardoor zwakker dan het onderwerp toelaat. | vermoeden | midden | kijkduur op 1 tot 3 s na plaatsen (YouTube Analytics) |

### Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen AI in titel, beschrijving of TikTok-tekst; AI-stem (Kokoro) met Altered content Yes en `isAigc` true geregeld in kaart en wachtrijkaart. | feit | hoog | REGELS 23 nov, harde regel 5 |
| B2 | Nergens dat wij printten of dat het klikt; geen "not print tested". De pop is een uitleg-render van vormen, geen print, en wordt ook niet zo genoemd. | feit | hoog | harde regel 5 |
| B3 | YouTube-beschrijving heeft een eigen `https://dortus.com/yt/?utm_source=yt-tip4` (tip 1 tot 5 elk een eigen bron); TikTok `dortus.com/tt` met doel `utm_source=tiktok-tip4`, geen klikbare link, eerste reactie leeg. Geen Gumroad, geen `<` of `>`. | feit | hoog | REGELS meetadressen, techniek-check |
| B4 | Bestand eindigt op `-geluid.mp4`, `geluid_check` GOED; beeld uit het echte product plus eigen Blender-renders, geen AI-beeld of AI-persoon. | feit | hoog | vraag 5 en 9 |
| B5 | Vraag 8 (niet bijna gelijk aan een post van de laatste 14 dagen op hetzelfde kanaal): de video als geheel is een ander onderwerp, maar de eerste 3 s zijn dezelfde als video 1, die 3 dagen eerder op hetzelfde YouTube-kanaal uitgaat (12 en 15 dec; TikTok 18 en 21 dec). Wie video 1 zag, ziet bij het opengaan een herhaling. | feit (overlap), vermoeden (effect) | hoog / midden | vraag 7 en 8 |
| B6 | Wachtrijkaart noemt geluid_check -15,3 / -1,5 dB; het huidige bestand meet -15,4 / -1,4 dB. Klein, waarschijnlijk van het vorige bestand. | feit | hoog | eerlijk cijfer |

### Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Eerste beeld is schoon, groot en scherp, veel beter dan de kleine pop van de vorige versie. Maar het is het beeld van video 1, en het zegt niets over "heel of in delen". | Open op de pop die al uit elkaar valt of al in delen met groene uiteinden op het bed ligt (het beeld van 4 tot 5 s), camera dichterbij zodat de delen de breedte vullen, kop erboven. Dat is nieuw beeld én het antwoord in één oogopslag. | klein |
| C2 | Daarna nog eens kogel en kom of het proefje: na 3 tipvideo's met dezelfde twee opnames voelt het herhalend. | Bij "the joints are the natural place to split" een echte opname waar Click Joints een figuur op het gewricht snijdt (Place joint), als die er is; anders het proefje korter. | midden |
| C3 | De pop zelf blijft een eenvoudige vormenpop; in beweging werkt het uit elkaar vallen wel. | mag zo | - |

### Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 7 | Losse beelden zijn net en scherp; vergeleken met video 5 (eigen staaf met laaglijnen, eigen haak) en video 3 (Pro-scharnier met graden) heeft video 4 geen eigen beeld in de eerste 3 s. Lat van @obloid.app ("Why holes print undersized"): het eerste beeld toont het probleem zelf. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 7 | Als nieuwe kijker zou ik misschien blijven hangen; als iemand die video 1 drie dagen eerder zag, denk ik op 0 s "die heb ik al gezien" en scrol ik door. |
| Zou Thijs er trots op zijn? | 7 | Het eerste probleem is opgelost, maar met hergebruik: de vraag over delen wordt geopend met een beeld dat een ander onderwerp al gebruikte. |

Elk cijfer onder 8: **Akkoord: nee**.

### Moet (blokkeert akkoord)
1. **Eerste beeld eigen en op het onderwerp:** open niet met de opname van video 1. Open op de pop die al in delen uiteenvalt of in delen op het bed ligt, groot in beeld (delen vullen de breedte, geen lege vloer onder), kop "One piece or in parts?" erboven. Kogel en kom mag daarna als tweede beeld.

### Kan (mag later)
1. Wachtrijkaart: geluid_check-cijfers bijwerken naar het huidige bestand (-15,4 / -1,4 dB).
2. Bij "the joints are the natural place to split" een opname van het snijden op het gewricht in plaats van weer het proefje (C2).
3. Plan: zet video 4 niet direct na video 1 op hetzelfde kanaal, ook als de Moet is opgelost.

Voorwaarden die blijven staan (geen keuring): raw-url 200 na push, voor TikTok de Regisseur (#704), Daan 8+ en het besluit van de hoofdchat over de stopregel van 14 dec. Hierna keurt de hoofdchat of een derde keurder alleen Moet 1.

## Keuring video 4 (derde keurder)
# Keuring tipvideo 4 "One piece or in parts?", 11 dec 2026, derde aparte keurder (niet de maker, niet keurder 1 of 2)
Wat ik keurde: alleen de Moet van de tweede keurder (eigen eerste beeld op het onderwerp) en de cijfers van deel C, voor `marketing/wachtrij/2026-12-21-tiktok-tip4-delen-geluid.mp4` (werkkopie, niet gecommit); kaart "Video 4" en "Na de keuring" punt 7.
Akkoord: **ja**

GEZIEN door mij: ffprobe 1080x1920, 30/1, h264 + aac 48 kHz mono, 17,716 s. `geluid_check.py`: GOED, gemiddeld -15,4 dB, piek -1,4 dB (wachtrijkaart noemt nu ook -15,4 / -1,4, dus Kan 1 van keurder 2 is gedaan). Beelden op 0, 1, 2, 3, 4, 5, 6, 8, 10, 12, 14, 16 s en het laatste beeld, het eerste beeld op 1080x1920, en het eerste beeld naast dat van video 1 en 5 (`naast.png`), met Read bekeken in `C:\Users\thijs\AppData\Local\Temp\claude\s\124162530576\scratchpad\keur-tip4-3\`. `marketing/STOP` bestaat niet.

### Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Moet uitgevoerd: 0 tot ongeveer 2,5 s opent op een eigen render, de pop al in zes delen op het bed (romp met hoofd, twee armen, twee benen), groene kogels en kommen aan de gewrichtseinden, van schuin boven; de delen vullen de breedte, kop "One piece or in parts?" groot erboven. Het beeld beantwoordt de vraag in één oogopslag. | feit | hoog | `eerste-groot.png`, t0 t/m t2 |
| A2 | Niet meer de opening van video 1: naast elkaar zijn video 1 (kogel en kom op de buis), video 4 (pop in delen) en video 5 (staaf met laaglijnen) drie verschillende eerste beelden met dezelfde huisstijl. | feit | hoog | `naast.png` |
| A3 | Verloop klopt met kaart punt 7: 3 s de hele pop die op de naden uit elkaar gaat, ongeveer 8 tot 10 s kogel en kom (echte opname), 12 s kort het proefje, daarna het slot (installeren, eindkaart). Kogel en kom komt nu pas na 8 s, niet als opening. | feit | hoog | t3 t/m laatste |
| A4 | In het eerste beeld liggen de armen met de kogel aan de handkant (onderaan), terwijl de kommen voor de schouders bovenaan de romp zitten; staand (3 s) zitten de armgewrichten wel aan de schouders. Een oplettende kijker ziet dat de arm omgekeerd ligt. Het beweert niets onwaars, het is een vormfout in de uitleg. | feit | hoog | `eerste-groot.png` naast t3 |

### Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Het eerste beeld is zichtbaar een eenvoudige render van vormen (cilinders, bol, effen vloer), geen print: geen laaglijnen, geen printbed, geen tekst die zegt dat wij printten of dat het klikt. Onderschriften zeggen "Prusa says ..." en "the joints are the natural place to split", niets over eigen prints. Geen "not print tested". | feit | hoog | harde regel 5 |
| B2 | Geen AI-beeld of AI-persoon; render uit Blender, echte opnames uit Click Joints, slot uit eerder gekeurde video. | feit | hoog | harde regel 5 |
| B3 | Overlap met video 1 in de eerste seconden is weg; video 1 en 4 delen nog het kogel-en-kom-beeld en het proefje later in de video. | feit | hoog | vraag 8 |

### Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Zou ik stoppen met scrollen: ja, waarschijnlijk. Een figuur in losse delen met felgroene gewrichten is meteen leesbaar als "bouwpakket", en de vraag erboven is kort. Beter dan de vorige opening. | - | - |
| C2 | Armen liggen omgekeerd (A4). | In `delen_dicht` de armen 180 graden draaien zodat de kogels bij de schoudercommen liggen. | klein |
| C3 | Onder de benen nog wat lege vloer (ongeveer het onderste zesde); de bovenkant is donker. Mag. | Camera iets lager of dichterbij, als de render toch opnieuw gaat. | klein |
| C4 | Volgorde delen, dan heel, dan weer uit elkaar voelt even terug in de tijd, maar werkt als "zo zag hij eruit, zo gaat hij uit elkaar". | mag zo | - |

### Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Schoon, scherp, grote kop, eigen beeld dat het onderwerp toont; zelfde lat als @obloid.app ("Why holes print undersized"): het eerste beeld laat het onderwerp zelf zien. Eenvoudige vormen, en de omgekeerde armen houden het op 8. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Als printer van figuren blijf ik hangen bij "one piece or in parts" met het antwoord al in beeld; ook wie video 1 zag, ziet nu iets nieuws. |
| Zou Thijs er trots op zijn? | 8 | De Moet is echt opgelost met nieuw beeld in plaats van hergebruik; drie tipvideo's naast elkaar ogen als één reeks. |

Geen cijfer onder 8: **Akkoord: ja**.

### Moet (blokkeert akkoord)
Geen. Moet 1 van de tweede keurder is opgelost.

### Kan (mag later)
1. Armen in de render `delen_dicht` omdraaien, kogel bij de schouder (A4, C2). Klein; doen als de video toch opnieuw gerenderd wordt.
2. Kan 2 en 3 van keurder 2 blijven staan (snij-opname bij "natural place to split"; video 4 niet direct na video 1 op hetzelfde kanaal).

Voorwaarden die blijven staan (geen keuring): bestand committen en raw-url 200 na push, voor TikTok de Regisseur (#704), Daan 8+ en het besluit van de hoofdchat over de stopregel van 14 dec.
