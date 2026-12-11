# Keuring droomvideo VRChat (Short), vr 11 dec 17:36 NL, aparte keurder (Claude)
Wat ik keurde: `dortus-uitgaven/werk-droomvideo/uit4_vr.mp4` (1080x1920, 30 fps, 10,7 s, geluid GEZIEN met ffprobe), kaart `commercie/plaatsrij/2026-12-12-droomvideo-vrchat.md`, link https://dortus.com/yt/?utm_source=yt-droom2-vrchat. Beelden: elke 0,2 s in de eerste 1,6 s, elke 0,07 s rond de breuk (0,9 tot 1,3 s), daarna elke 0,5 s, in `C:\Users\thijs\AppData\Local\Temp\claude\s\124162530576\scratchpad\keur-vr\`. Vergeleken met `uit4.mp4` (Engels, 8/8/8, live) en Cleave (`scratchpad/tt/b.mp4`).
Akkoord: nee

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Opbouw volgt de opdracht: haak nacht en neon (0 tot 1,1 s), figuur ("Now a figure."), "9 JOINTS" met 9 lichtpunten (nek, 2 schouders, 2 ellebogen, 2 heupen, 2 knieën, geteld op 3,5 s), "Print it.", drie poses, eindkaart "Click Joints Pro / No Blender experience needed / link in bio". Eén richting: van scherm naar figuur, geen terugsprong. | feit | hoog | beelden b_2 tot b_10.5 |
| A2 | De "spiegel" leest niet als spiegel. Het is dezelfde afgeronde kaart met lichte rand als de telefoon in de Engelse versie, maar dan zonder notch, klein midden in beeld op een wazige achtergrond. Geen wandlijst, geen kamer eromheen, geen speler ervoor, niets dat spiegelt. Een VRChat-speler ziet een app-kaart of een telefoon, niet de wereldspiegel waar hij elke avond voor staat. | feit (wat er staat), vermoeden (hoe een speler het leest) | hoog | 3 VRChat-spelers 1 s laten kijken: "wat is dit voor scherm?" |
| A3 | De avatar staat in de spiegel in T-pose. In VRChat betekent een T-pose: avatar niet geladen, kapot, of kalibreren. Juist de doelgroep leest dat als "fout", niet als "mijn avond in de spiegel". Een mirror dweller poseert, zwaait of staat los. | vermoeden (op bekende VRChat-cultuur) | midden tot hoog | dezelfde 3 spelers |
| A4 | De nachtsfeer zelf werkt wel: donker, paarse en cyaan neonbuizen, gloeiende vloerstrook. Herkenbaar als "club-wereld bij nacht", al is de kamer kaal (twee buizen en een strook). | feit | hoog | f0_full.jpg |
| A5 | De breuk (twee stappen, 1,0 tot 1,1 s) en de witte flits naar de lichte kamer zijn een sterke, duidelijke wissel van nacht naar echt. Geluid loopt vanaf 0 s (gemiddeld -17 dB, piek -5 dB, geen stiltes). Het glasgeluid zelf heb ik niet beluisterd. | feit (beeld, niveau) | hoog | afspelen met geluid |
| A6 | Het bestand staat niet waar de kaart zegt: `marketing/wachtrij/2026-12-12-droom-vrchat.mp4` en `.jpg` bestaan niet (ls GEZIEN, alleen de Engelse en Japanse versie staan er). Poster bestaat als `werk-droomvideo/poster4_vr.jpg`. | feit | hoog | ls marketing/wachtrij |
| A7 | Kaart zegt "de figuur staat op een bureau"; in beeld staat hij levensgroot in een kamer met plint en vloermat. Kleine onjuistheid in de kaart, niet in de video. | feit | hoog | b_2.jpg |
| A8 | Link: `curl -sIL` geeft HTTP 200, pagina "Click Joints Pro for Blender: rig to printable figure", met Gumroad-knop en utm-door.js. Werkt. | feit | hoog | curl |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | "Render" staat linksonder in elk bekeken beeld, ook tijdens de breuk; alleen in de witte flits (één frame) vaag. Goed. | feit | hoog | regel 5 |
| B2 | Geen VRChat-beeld, -logo of -wereld in de video; neonkamer is eigen render. Naam VRChat alleen in titel en tekst. Goed. | feit (beeld) | hoog | opdracht |
| B3 | Geen bewering dat wij printten of dat het klikt. "Print it." en "In your hand." zijn een opdracht aan de kijker. "Render, not a print." in de beschrijving. Goed. | feit | hoog | regel 5 |
| B4 | Titel "Your VRChat avatar as a posable figure" belooft meer dan getest is. Getest (architectuur.md, #1152/#1153, GEZIEN): VRoid AvatarSample_D, en een MakeHuman-mens met hernoemde CATS- en Unity-botten. Geen echte VRChat-avatar van Booth of Jinxxy (losse kleding, veel meshes, Unity-pakket) is getest; "echte Rexouium nog niet getest" staat er letterlijk. "Shown here with a VRoid avatar" zegt wat je ziet, niet wat werkt. Er moet één eerlijke regel bij over wat er nodig is en wat getest is. | feit (wat getest is) | hoog | regel 5: beloof niet meer dan getest is |
| B5 | CC0-avatar met bron, eigen muziek, geen AI-beeld of -stem: genoemd in kaart en beschrijving. Goed. | feit (kaart) | midden (bron niet nagelopen) | regel 5 |
| B6 | Geen persoonsgegevens in kaart of beschrijving. | feit | hoog | regel 2 |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Seconde 0 is een stilstaande kaart met tekst; er beweegt pas iets bij de breuk op 1,0 s. "Your avatar. Every night." is een vaststelling, geen spanning (de Engelse "Stuck on a screen?" is een vraag die je wilt zien beantwoord). | Tekst in VRChat-taal met een haakje, bijvoorbeeld "Mirror dweller?" of "Every night in the mirror." | klein (montage) |
| C2 | T-pose in de spiegel (zie A3). | Avatar in de spiegel in een rustpose of zwaai (de poses bestaan al in de figuurrender), dan breekt de spiegel en staat hij als figuur in T-pose: dat contrast is ook sterker. | midden (render van alleen de haak, nacht/) |
| C3 | Spiegel is een zwevende kaart (zie A2). | Grote spiegel in een wandlijst in de neonkamer, schermvullend, eventueel het silhouet of de VR-bril-hand van de speler ervoor; dan het glas laten barsten. | midden (zelfde haakrender) |
| C4 | Na 1,1 s is de video gelijk aan de Engelse (8/8/8). Daar blijft het sterk: drop, gewrichten, drie poses. | niets | |
| C5 | Eindkaart "In your hand." terwijl de figuur levensgroot in een kamer staat; dat gold ook in de Engelse versie. | Later: eindbeeld met een hand of bureau voor schaal. | groot (nieuwe render) |
| C6 | Geen hashtags voor de doelgroep in de beschrijving. | #vrchat #vroid #3dprinting toevoegen. | klein (tekst) |

## Deel C: is het goed genoeg?
Blinde test: niet nodig voor een Short (geen winkelhoofdbeeld); de poster `poster4_vr.jpg` is niet blind getest en niet bekeken.
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 7 | Vanaf 1,1 s hetzelfde niveau als de Engelse 8/8/8. De nieuwe haak is minder: een kaal neonkamertje in een UI-kaart, geen echte spiegel. Cleave (`tt/b.mp4`) zet vanaf frame 0 een echt object in een echte ruimte met een duidelijke vraag ("Too big to print?"). |
| Zou ik het zelf kopen of bekijken op basis van dit? | 7 | Als VRChat-speler herken ik anime-avatar en neon, maar niet "mijn spiegel", en de T-pose zegt "kapotte avatar". Ik blijf misschien hangen voor de breuk, niet voor de herkenning. |
| Zou Thijs er trots op zijn? | 7 | Het idee (de spiegel waar je elke avond voor staat spat uiteen, en je avatar staat ineens als figuur in je kamer) is sterk, maar de uitvoering van juist dat idee is de zwakste seconde van de video. |

Zou je hier op TikTok voor blijven hangen? Als VRChat-speler: een halve seconde, door de anime-avatar en de neon. Of ik de 1,0 s haal tot de breuk is twijfelachtig, want er beweegt niets en het "aha, mijn spiegel" komt niet. Wie de breuk ziet, blijft tot het eind, net als bij de Engelse.

## Moet (blokkeert akkoord)
1. **Spiegel moet een spiegel zijn en de avatar mag er niet in T-pose staan** (A2, A3, C2, C3). Alleen met een nieuwe render van de haak (`nacht/`, scene_hero.py NACHT=1): grote spiegel in een wandlijst, schermvullend, avatar in een rustpose of zwaai. De rest van de video kan blijven.
2. **Haaktekst in VRChat-taal met spanning** (C1), bijvoorbeeld "Mirror dweller?" of "Every night in the mirror.". In de montage (`tekst_vr.py`, laag h1). Lost moet 1 niet op zijn eentje op.
3. **Eerlijke regel over wat werkt** (B4), in de beschrijving, bijvoorbeeld: "Works with avatars you can open in Blender with a humanoid rig (VRM or FBX). Tested on VRoid avatars." In de tekst.
4. **Bestand en poster in de wachtrij zetten** onder het pad dat de kaart noemt (A6), en "op een bureau" in de kaart verbeteren (A7). In de montage/tekst.

## Kan (mag later)
- Hashtags #vrchat #vroid #3dprinting in de beschrijving (tekst).
- Eindbeeld met schaal (hand of bureau) zodat "In your hand." klopt (render).
- Glasgeluid even beluisteren op een telefoon voor plaatsen.
- Echte Booth- of Jinxxy-avatar door Figure from rig halen; dan mag de titel zonder voorbehoud "your VRChat avatar" zeggen.

## Nakeuring
vr 11 dec 17:47 NL, dezelfde keurder. Wat ik keurde: de nieuwe `uit4_vr.mp4`, byte voor byte gelijk aan `marketing/wachtrij/2026-12-12-droom-vrchat.mp4` (cmp GEZIEN), poster `.jpg`, en de bijgewerkte kaart. Beelden: elke 0,2 s in de eerste 1,6 s, elke 0,07 s van 0,85 tot 1,3 s, daarna elke 0,5 s (`keur-vr/n_*.jpg`). Vergeleken met Cleave (`tt/b.mp4`) en de Engelse 8/8/8.
Akkoord: ja

| Moet | Uitslag | Bewijs |
|---|---|---|
| 1 Spiegel en geen T-pose | OPGELOST. De grote wandspiegel vult het beeld vanaf frame 0 (lijst met gloed, schuine glansstrepen over het glas), en leest nu als spiegel en niet als app-kaart. De avatar zwaait met de rechterarm omhoog in de neonkamer, geen T-pose meer. Daarna barst het glas in twee stappen precies over de avatar heen, en na de flits staat ze als figuur in T-pose. Dat contrast (levend in de spiegel, figuur in de kamer) is sterker dan in ronde 1. | n_f0.jpg, n_tile_a.jpg, n_tile_breuk.jpg |
| 2 Haaktekst | OPGELOST. "Every night, / in the mirror." is herkenbare mirror-dweller-taal voor een VRChat-speler en staat leesbaar boven de spiegel. | n_f0.jpg |
| 3 Eerlijke regel | OPGELOST. Beschrijving: "Tested on VRoid avatars; your avatar needs a humanoid rig you can open in Blender (for example VRM or FBX)." Op de kaart staat dat een echte Booth- of Jinxxy-avatar niet getest is. De zwaai is als pose van het originele model benoemd. check.py: OK. | kaart |
| 4 Wachtrij en kaart | OPGELOST. mp4 en jpg staan in de wachtrij, "bureau" is weg. | ls, cmp |

Verder ongewijzigd en goed: "Render" in elk bekeken beeld, geen VRChat-beelden of -logo, 9 gewrichten, geluid vanaf 0 s (gemiddeld -17 dB), link opnieuw HTTP 200 (curl).

| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | De haak is nu een verzorgd beeld: schermvullend, neon, glans op het glas, een barst die op de avatar inslaat. Daarna het niveau van de Engelse 8/8/8. Cleave is gelijkmatiger uitgelicht, maar heeft geen beeld dat zo hard wisselt als de spiegel die naar de lichte kamer breekt. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Als VRChat-speler zie ik in seconde 0 mijn avond: spiegel, neon, zwaaiende anime-avatar, "Every night, in the mirror." Dan breekt dat en staat ze als figuur in een kamer. Daar wil ik het eind van zien. |
| Zou Thijs er trots op zijn? | 8 | Het idee komt nu ook in beeld over, en de video is eerlijk over wat getest is. |

Zou je hier op TikTok voor blijven hangen? Ja, als VRChat-speler: herkenning in frame 0, de barst al op 1,0 s, en daarna het tempo van de Engelse versie.

## Kan (na de nakeuring)
- De zwaai staat stil (0 tot 0,9 s alleen een lichte inzoom); een bewegende hand of een knik in de spiegel maakt seconde 0 nog levendiger (render van de haak).
- "In your hand." met een eindbeeld voor schaal (render), zoals in ronde 1.
- Na plaatsen de vasthoudtijd van de eerste 2 s vergelijken met de Engelse Short, om te zien of de spiegelhaak beter werkt.
