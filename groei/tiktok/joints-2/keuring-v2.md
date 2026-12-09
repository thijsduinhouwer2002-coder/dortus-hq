# Keuring TikTok "Joints you can print? Part 2" (haai), versie 2, 9 dec 2026, aparte keurder
Wat ik keurde: groei/tiktok/joints-2/film-stil.mp4 (nieuwe versie, nog niet gecommit, 9 dec 02:00), met LEESMIJ.md, BRON.md, rauw/web.json en de moet-punten van Lotte (keuring-2026-12-09-1251-lotte.md)
Akkoord: ja (nakeuring 9 dec, 8/8/8; eerste keuring van deze versie was nee, 7/7/8)

Hoe ik keek: ffprobe; 3 beelden per seconde over de hele film (54 beelden, drie rasters van 18); losse beelden op 0,1, 6,0, 6,3, 6,5, 6,7, 6,9, 7,1, 7,2, 7,27, 7,3, 7,33, 7,4, 7,6, 8,0, 8,6, 9,2, 9,8, 10,1, 10,4, 11,2 en 12,6 s op halve of hele grootte. Live tool met curl (https://dortus.com/tools/joint/, 200; "Make joint", "Clearance (mm)", "each way" en "nothing is uploaded" staan erop). Uitslag van de tool in rauw/web.json.

## Toets van de drie moet-punten van Lotte
| Moet | Opgelost? | Wat ik zie |
|---|---|---|
| 1. Snede-stuk begint met de hele haai, kop tot staart, en zoomt pas daarna in | **nee** | Het snede-stuk begint op 7,4 s met de haai van boven: borstvinnen, rugvin, lijf, paarse staart. De kop zit onder de donkere ondertitelbalk ("Cut open: the ball sits in the socket.") of boven de rand van het beeld. Op 7,4, 7,6, 8,0 en 8,6 s eindigt het lijf bovenaan tegen de balk; op 9,2 en 9,8 s steekt alleen een geel puntje (de snuit) boven de balk uit. Een kop, bek of oog zie je in geen enkel beeld van het snede-stuk. Het is wel beter dan versie 1: je ziet nu tot 9,8 s het hele lijf met vinnen, dus het leest als een vis van boven. |
| 2. Kom als holte zichtbaar (snedevlak andere kleur) en staart herkenbaar | **half** | Kom: ja. Vanaf 10,1 s is het snedevlak van het lijf licht crème, de buitenkant blijft geel; op 11,2 s (staart weggeschoven) zie je een donkere ronde holte in het crème vlak, dat leest als kom. Bal en hals zijn lila, ook duidelijk. Staart: nee. In de snede (10,4 tot 14,2 s) is de staart een lila zak met een dun donkerblauw puntje eronder; een staartvin zie je niet. Ook in het bovenaanzicht (7,4 tot 9,8 s) is de staart een smalle blauwe spies, omdat je de vin van de zijkant ziet. In de tool-beelden (6,9 tot 7,3 s) en de opening is de staart wel duidelijk een staart. |
| 3. Muis op "Make joint" op het klikmoment, knop in beeld onder "Hit Make joint." | **ja** | Onder "Hit Make joint." (6,3 tot 6,8 s) staat het formulier in groot beeld met de knop "Make joint" erin. Op 6,3 s staat de muis eronder, op 6,5 en 6,7 s staat de pijl op het woord "joint" in de knop. Daarna (6,9 s) het resultaat: paarse staart los van gele haai met de uitslagtekst. Duidelijk. |

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | 1080x1920, 30/1 bps, 538 beelden, 17,93 s, alleen een videospoor (bewust stil). | Feit (ffprobe) | hoog | |
| 2 | Opening 0 tot 1,8 s: gele vraag "Want a tail that swings?", PART 2, haai met licht en schaduw, paarse staart zwaait meteen. Sterk. | Feit (beelden) | hoog | |
| 3 | Cijfers in beeld gelijk aan de tool: "Cut at 145.6 mm of 200.0 mm. Width here 14.0 mm, ball 8.0 mm.", Ball 8.0, Clearance 0.20, "30° each way", "Ball joint: 8.0 mm ball, 0.20 mm clearance", tekst over 30 degrees en socket opening 6.8 mm. Alles gelijk aan rauw/web.json; de live pagina heeft dezelfde velden en "each way". | Feit (beelden, web.json, curl) | hoog | |
| 4 | "Click where it should bend." (5,2 tot 6,2 s): de muis gaat naar de staart, het paarse snijvlak schuift naar de staart, de regel springt van 100.0 naar 145.6 mm. De klik is te volgen. | Feit (beelden) | hoog | |
| 5 | Moet 1 niet opgelost: kop nergens in het snede-stuk (zie tabel hierboven). | Feit | hoog | Een beeld rond 7,4 s waarin de snuit onder de balk vrij staat |
| 6 | Moet 2 half: kom ja, staart in de snede nee. | Feit | hoog | |
| 7 | Moet 3 opgelost. | Feit | hoog | |
| 8 | Zwaai in de snede (11,5 tot 14,2 s): de lila staart kantelt om de bal naar beide kanten; de hoek oogt kleiner dan of gelijk aan 30 graden. Belooft niet meer dan de tool zegt. | Feit (beelden), hoek geschat | midden | Hoek meten in toon.mjs |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Model CC0 (Poly Haven, Bronze Shark Statue, Tina), bron in BRON.md, credit in de posttekst. Geen merk of bekend figuur. | Feit (BRON.md; licentie door Lotte met curl gecontroleerd) | hoog | vrije licentie |
| 2 | Geen "wij printten", geen "it clicks", geen "not print tested". Posttekst: "Print one joint first and check the fit." | Feit | hoog | eerlijk (regel 5) |
| 3 | Geen AI in titel of beeld; alles is de echte tool en de echte STL's. AI-vinkje voor een gemaakte stem eerlijk beschreven in LEESMIJ. | Feit | hoog | geen AI |
| 4 | Meetlink met eigen utm_source=tiktok en utm_campaign=joints-2; eindbeeld "dortus.com/tools/joint" goed over te typen. | Feit | hoog | meten |
| 5 | LEESMIJ noemt nog 17,3 s en de oude tijden (snede 7,3 tot 13,8 s); de film is nu 17,9 s, eindbeeld vanaf ongeveer 14,4 s. Klein. | Feit | hoog | eerlijk, kleine fout |
| 6 | Geen persoonsgegevens gezien. | Feit | hoog | openbare repo |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Opening en tool-stuk zijn nu goed: je ziet de klik op de staart en de klik op Make joint, en het resultaat. | Zo laten | |
| 2 | 7,4 tot 9,8 s: een haai zonder kop, van boven, met de ondertitelbalk over de plek waar de kop hoort. Lijkt eerder een banaan met vinnen dan een haai. | Camera iets verder weg of de haai lager in beeld, zodat de kop onder de balk vrij staat; of de balk in dit stuk onderaan zetten. | klein |
| 3 | 10,4 tot 14,2 s: het grote crème vlak vult de linkerhelft, de staart is een lila zak. Wie hier instapt ziet geen haai en geen staart. Bal en kom zijn wel duidelijk; dat is de winst van deze versie. | Snede net onder de bal zo kiezen dat de staartvin in de snede meekomt, of de staart als vast (niet doorgesneden) blauw model laten zien en alleen het lijf opensnijden; dan blijft het een staart. | midden |
| 4 | Het crème snedevlak heeft geen omtrek in een andere kleur; de rand van de haai valt weg tegen de lichte achtergrond. | Dunne gele rand langs het snedevlak, of iets donkerder achtergrond. | klein |
| 5 | Kleine donkere driehoekjes naast de kom (10,4 tot 14,2 s, links van de bal). Op een telefoon lijkt het een vlekje. | Verbergen of weglaten | klein |

## Deel C: is het goed genoeg?
Vergeleken met de vorige versie (Lotte: 7, 7, 8) en met het voorbeeld uit de lat (@nikko_industries, organisatie/lat/tiktok-2026-12-07-middag.md punt 9 en 16: hele model, klik, resultaat).
| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste? | 7 | Opening, tool-stuk en eindbeeld zijn netjes; de kom is nu echt te zien. Maar in het snede-stuk ontbreekt de kop en is de staart geen staart meer, en dat is 7 van de 18 s. |
| Zou ik het bekijken op basis van dit? | 7 | De eerste 7 s houden je vast. Daarna een koploze haai en een crème vlak met een lila zak: het gewricht zie je, het dier niet. |
| Zou Thijs er trots op zijn? | 8 | Echt, eerlijk, cijfers kloppen, duidelijk beter dan versie 1. |

Een cijfer onder 8, dus akkoord nee.

## Moet (blokkeert akkoord)
1. Snede-stuk (vanaf 7,4 s): de hele haai inclusief kop in beeld, niet onder of achter de ondertitelbalk, voor er ingezoomd wordt. (Moet 1 van Lotte, nog open.)
2. Snede-stuk (10,4 tot 14,2 s): de staart moet als staart herkenbaar blijven (vin te zien), niet alleen een lila zak met een puntje. (Tweede helft van moet 2 van Lotte, nog open; de kom is opgelost.)

## Kan (mag later)
1. Rand langs het crème snedevlak zodat de vorm van het lijf blijft.
2. Donkere driehoekjes naast de kom weg.
3. LEESMIJ bijwerken naar 17,9 s en de nieuwe tijden.
4. Part 3 een andere opening (van Lotte).

## Nakeuring
Wat ik keurde: nieuwe groei/tiktok/joints-2/film-stil.mp4 (9 dec, nog niet gecommit), alleen mijn twee moet-punten plus een blik op de hele film.
Hoe ik keek: ffprobe (1080x1920, 30/1 bps, 538 beelden, 17,93 s, alleen beeld); 10 beelden per seconde van 7,0 tot 11,3 s in twee rasters; 2 beelden per seconde over de hele film; losse beelden op 7,4, 8,5, 10,0 en 10,6 s op halve grootte.
Akkoord: ja

| Moet | Opgelost? | Wat ik zie |
|---|---|---|
| 1. Hele haai met kop, kop vrij van de ondertitel | **ja** | Van ongeveer 7,45 tot 9,6 s staat de hele haai schuin van boven in beeld: spitse kop bovenaan, borstvin, lijf, paarse gevorkte staart onderaan. De ondertitel "Cut open: the ball sits in the socket." staat onderaan; de kop staat er vrij boven. Daarna (9,6 tot 10,2 s) zoomt de camera in en verschijnt het crème snijvlak. |
| 2. Staart als staart herkenbaar | **ja, met de uitleg van de maker** | In de hele-haai-beelden (7,45 tot 10,0 s) is de staart duidelijk een gevorkte staartvin met twee punten. Van 10,0 tot 10,3 s zie je hoe dezelfde blauwe staart opengaat in het lila snijvlak, dus de kijker kan volgen dat de lila vorm de staart is. Dat de dunne vin in de snede zelf niet te zien is, volgt uit de vorm; ik vind dit genoeg. |

Nieuw stuk: niets gevonden. Opening, tool-stuk (muis op Make joint op 6,5 s), zwaai en eindbeeld zijn gelijk aan de vorige versie. Cijfers in beeld ongewijzigd en gelijk aan rauw/web.json.

| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste? | 8 | Nu het hele verhaal in beeld: haai, klik, twee delen, hele haai, opensnijden, bal in kom, zwaai. Dicht bij het lat-voorbeeld (@nikko_industries: hele model, klik, resultaat). |
| Zou ik het bekijken op basis van dit? | 8 | Na de tool zie je weer een herkenbare haai voor er ingezoomd wordt, dus je raakt de draad niet kwijt. |
| Zou Thijs er trots op zijn? | 8 | Echt, eerlijk, cijfers kloppen. |

### Kan (mag later)
1. Op 8,5 s raakt de onderste punt van de staartvin de ondertitelbalk; haai een paar procent hoger of kleiner maakt hem helemaal vrij.
2. De schuine hoek toont maar één borstvin, waardoor de haai even op zijn zij lijkt te liggen; een iets rechtere blik van boven leest nog sneller als haai.
3. De kan-punten van de eerste keuring blijven staan (rand langs het snijvlak, driehoekjes naast de kom, LEESMIJ naar 17,9 s).
