# Keuring forum-antwoorden, di 15 dec 2026, Lotte
Wat ik keurde: commercie/plaatsrij/2026-12-15-forum-antwoorden.md (antwoorden 1, 2, 3, 6 en de feitenlijsten 7 tot 9)
Akkoord: nee

Moet eerst (kort):
1. AI-vermelding op 3D Printing SE voldoet niet aan hun regel: noem het hulpmiddel bij naam en zeg welk deel het schreef.
2. Schaal en eenheden in 2, 3 en 6 kloppen niet of missen de stap die een print 1000 keer te klein maakt.
3. Antwoord 3 noemt 15 cm als makkelijk; onze eigen gids zegt rond 300 mm voor een figuur met gewrichten.
4. Antwoorden 2, 3 en 6 zeggen "free add-on" en linken naar een gids waar de stappen met de betaalde Pro gaan.
5. Niet twee antwoorden met eigen link op één dag vanaf een (nieuw) account op 3D Printing SE.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Beide SE-vragen bestaan, zijn open en niet gesloten (API, 15 dec): 20743 "What is the best way to print an action figure?" (862 views, 3 antwoorden, resin Elegoo Mars, Chitubox) en 19461 "Software to Pose and Export FBX Character" (871 views, 1 antwoord van één zin, score 0). De cijfers in de kaart kloppen (GEZIEN). | feit | hoog | api.stackexchange.com/2.3/questions/20743;19461 |
| A2 | 19461: ons antwoord gaat precies op de vraag in. De vrager denkt dat Blender geen pose kan exporteren; stap 2 (Armature-modifier toepassen, of Object > Convert > Mesh) is het echte antwoord. Sterk. | feit | hoog | vraagtekst via API |
| A3 | 20743: de vrager print één figuur in resin en vraagt "does exist a good way to do the join between parts?". Het statische deel (snijden waar je het niet ziet, pen en gat, hol maken met afvoergaten) gaat erop in. Het poseerbare deel en de tool zijn meer dan gevraagd; het bovenste bestaande antwoord (score 5) noemt al pennen en gaten in Chitubox en Meshmixer. | feit | hoog | vraag en antwoorden via API |
| A4 | Beweringen over Click Joints kloppen met CHANGELOG 0.1.0 tot 0.1.14 en de kogelgids: 3D-cursor, Place joint, twee waterdichte delen, kogel of pin, speling in mm (0,20 standaard), melding bij te dunne wand, buighoek, één STL per deel, Blender 4.2 of nieuwer, gratis. Nergens "wij printten" of "het klikt". "Socket opening a bit smaller than the ball so it snaps in" is algemeen advies, geen belofte over onze tool. | feit | hoog | CHANGELOG.md; curl van de gids |
| A5 | **Schaal klopt niet (moet).** Antwoord 2 stap 3 en antwoord 6: "Mixamo files often come in at 0.01 scale". Onze eigen Mixamo-gids zegt "The character comes in at its real size" (het rig heeft objectschaal 0.01, de figuur is 1,65 m; CHANGELOG 0.1.7). Een beginner leest "0.01" als "te klein" en schaalt verkeerd. Erger: geen van de antwoorden 2, 3 of 6 zegt dat Blender in meters werkt en dat een slicer de STL in mm leest. Een figuur van 0,15 m komt dan als 0,15 mm in de slicer. Dat is de bekendste beginnersfout, en precies onze eigen "Mixamo-schaalfout". Onze VRoid-gids heeft de goede stap al (Unit Scale 0.001, Length Millimeters, dan schalen naar de hoogte in mm). | feit (gidsen gelezen) | hoog | curl dortus.com/click-joints/gids/mixamo-character-3d-print/ en /avatar/gids/vroid-vrm-to-3d-print/, stap 3 |
| A6 | **Maat in antwoord 3 (moet).** "15 cm or more is easier" botst met onze VRoid-gids: "at 300 mm an arm is only a few millimetres thick, so smaller than that gets fragile, and a joint needs even more room", en de Mixamo-gids: "We have not tested smaller figures yet". Voor een beeldje mag 15 cm; voor stap 6 (gewrichten) beloof je zo meer dan getest is. | feit | hoog | beide gidsen |
| A7 | Blender-stappen kloppen: File > Import > FBX; Armature-modifier Apply of Object > Convert > Mesh; N, Item, Dimensions; Ctrl+A > All Transforms; 3D Print Toolbox als extensie via Get Extensions (sinds 4.2); Solidify; Voxel Remesh; .vrm hernoemen naar .glb en importeren als glTF; VRM-add-on op Blender Extensions; File > Export > STL. Kleine kanttekening: bij Mixamo hangt de mesh onder een rig op schaal 0.01; Ctrl+A op alleen de mesh lost dat niet op. Onze Mixamo-gids schaalt het rig en past daarna beide toe. | feit, laatste zin vermoeden | midden | in Blender een Mixamo-FBX importeren, alleen de mesh Ctrl+A, STL exporteren en maat in de slicer lezen |
| A8 | Feitenlijsten 7 tot 9 kloppen (speling 0,2 mm, wand 1,5 mm, testgewricht eerst, Exact-solver, Merge by Distance). | feit | midden | kogelgids |
| A9 | pixivFACTORY: bron is een CGWorld-artikel uit 2021 (200, noemt de VRoid-koppeling). factory.pixiv.net/vroid geeft 200, maar of de dienst nu nog VRoid-figuren maakt heb ik niet gelezen. | vermoeden | laag | de pagina van pixivFACTORY zelf lezen |

## Deel B: houdt het zich aan onze regels en die van het forum?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | **AI-vermelding is te vaag (moet).** 3D Printing SE gen-ai-policy (curl, 200) vraagt via /help/referencing twee dingen: "clearly describe what content is generated by generative artificial intelligence tools, and which isn't" en "specify the specific generative artificial intelligence tool/service you used". "Drafted with help from an AI assistant" doet geen van beide. Voorbeeld: "This answer was drafted with Claude (Anthropic) from my notes; I went through every step myself." Alleen "I checked it myself" schrijven als Thijs (of een test in Blender) de stappen echt nagelopen heeft; anders eerlijk "I reviewed it". | feit | hoog | regel 5 eerlijk; 3dprinting.stackexchange.com/help/gen-ai-policy en /help/referencing |
| B2 | Vermelding als maker staat in elk antwoord, bovenaan op SE. Klopt met /help/promotion ("you must disclose your affiliation in your post"). | feit | hoog | help/promotion |
| B3 | **Patroon van een verkoper (moet).** Dezelfde promotion-pagina: "If you respond only to questions where the answer can be something you're selling, they'll assume you're just here to sell." Twee antwoorden met eigen link op één dag, vanaf een leeg of nieuw account, is precies dat patroon. Ook de gen-ai-policy waarschuwt voor "frequent posting ... in a short window of time". Plaats er één (19461 is het sterkst), alleen vanaf een account dat ook antwoorden zonder link heeft; de tweede later, of zonder de toolregel. | feit (regeltekst), vermoeden (hoe mods reageren) | midden | help/promotion, gen-ai-policy |
| B4 | **"Free" en de link (moet).** Antwoord 2 en 6 linken naar de Mixamo-gids, waarvan stap 3 helemaal over Click Joints Pro gaat ("Figure from rig in Click Joints Pro"). Antwoord 3 linkt naar de VRoid-gids, waarvan stap 5b ook Pro is. De tekst zegt "a free Blender add-on". Een lezer of moderator voelt zich dan in de val gelokt. Oplossen: link naar de kogelgids (gratis stappen), of zeg erbij dat er ook een betaalde Pro-versie is. Op SE hoort het zakelijke belang bij de vermelding. | feit (gidsen gelezen) | hoog | regel 5; help/promotion |
| B5 | Geciteerde regels kloppen: 3DP SE promotie en AI (letterlijk gelezen); Blender SE "may not be used to generate content" (gelezen); ZBrushCentral "Don't advertise on ZBC. This is not a commercial site." (gelezen). Blender Artists: staf schrijft in t/1598841 "words ideated and written by humans" en "majority AI generation is a no-go"; de letterlijke zin "Using AI to write a reply is not fine" vond ik in de eerste posts niet terug, de strekking klopt. "Eén zelfpromotie per week" niet in de FAQ gevonden. | feit, laatste zin vermoeden | midden | blenderartists.org/t/1598841.json, /faq |
| B6 | Blender SE en Blender Artists: alleen een feitenlijst voor Thijs, geen tekst van ons. ZBrushCentral: niet doen. Juist. | feit | hoog | gen-ai-policy, faq |
| B7 | Reddit en Adobe: geen AI-vermelding in de tekst. Regels van r/VRoid en Adobe zijn onbekend; veel VRoid-gemeenschappen zijn fel tegen AI. Thijs moet in de zijbalk ook naar een AI-regel kijken, en bij twijfel de vermelding erbij zetten. | vermoeden | midden | zijbalk r/VRoid |
| B8 | Links: de drie gidsen 200, Adobe-draad 200, Blender Artists 200, ZBrushCentral faq 200, CGWorld 200. SE-vraagpagina's geven 403 aan curl (botcontrole), de API geeft ze wel; geen dode link. | feit | hoog | curl, 15 dec |
| B9 | Geen persoonsgegevens of gebruikersnamen van privépersonen in de kaart. check.py: "Controle openbare repo: OK". | feit | hoog | regel 2 |
| B10 | Antwoord 6 mist een utm_campaign (alle andere hebben er één). | feit | hoog | meten |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Zou een lezer van die draad dit nuttig vinden? | 7 | 19461 krijgt het beste antwoord van de draad (het bestaande is één zin). Maar wie de stappen volgt met een Mixamo- of VRoid-model krijgt zonder de mm-stap een figuur van een paar tienden millimeter in de slicer. Bij 20743 is het statische deel nuttig, het poseerbare deel is meer dan gevraagd. Vergeleken met het bovenste antwoord op 20743 (score 5): dat is korter en noemt Chitubox, het gereedschap van de vrager; wij niet. |
| Zou Thijs er trots op zijn? | 7 | Toon is behulpzaam, één toolregel aan het eind, geen prijs, geen reclamewoorden. Maar een vage AI-zin en "free" met een link naar een Pro-pagina kunnen hem op SE een spamvlag of een verwijderd antwoord opleveren onder zijn eigen naam. |
| Past het bij het forum? | 6 | Opbouw en lengte passen bij SE. Regels van SE worden half gevolgd (vermelding maker ja, AI-referentie nee). Twee antwoorden met link op één dag van een nieuw account past niet. Reddit en Adobe: onbekend, terecht als "misschien". |

Elk cijfer onder 8: **Akkoord: nee.**

### Wat het beter maakt (ook als niemand erom vroeg)
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | De vrager van 20743 gebruikt Chitubox | Zeg dat hol maken en afvoergaten in Chitubox zelf kan, en verwijs naar het bestaande antwoord over pennen in plaats van het te herhalen | klein |
| C2 | Poseerbaar deel van 20743 | Inkorten tot 2 regels; de vraag gaat over een figuur die één keer geprint wordt | klein |
| C3 | Antwoord 2 | Eén zin "In Blender 4.2+ set Scene > Units > Unit Scale 0.001 and Length to Millimeters, then set the height in mm" lost A5 op en maakt het antwoord beter dan alles in de draad | klein |

## Moet (blokkeert akkoord)
1. B1: AI-vermelding op SE met naam van het hulpmiddel en welk deel; "checked it myself" alleen als het waar is.
2. A5: in 2, 3 en 6 de 0.01-zin vervangen en de stap meters naar mm (Unit Scale 0.001 en Length Millimeters, of schalen naar de hoogte in mm) toevoegen, zoals in onze VRoid-gids.
3. A6: in 3 "15 cm" alleen voor een beeldje; voor gewrichten rond 30 cm, zoals onze gidsen.
4. B4: in 2, 3 en 6 linken naar de kogelgids (gratis stappen), of zeggen dat er ook een betaalde Pro is.
5. B3: in "Wat de hoofdchat doet" vastleggen: op 3DP SE eerst één antwoord (19461), alleen vanaf een account met ook antwoorden zonder link; 20743 later of zonder toolregel.

## Kan (mag later)
- B7: zijbalk r/VRoid ook op een AI-regel lezen; bij twijfel AI-vermelding toevoegen.
- B10: utm_campaign aan antwoord 6.
- A9: pixivFACTORY vandaag nog eens nalezen op de eigen site.
- B5: letterlijke Blender Artists-zin vervangen door de staftekst die ik wel vond ("words ideated and written by humans").
- C1 en C2.

## Nakeuring (di 15 dec 2026, Lotte)
Wat ik keurde: de verwerkte kaart commercie/plaatsrij/2026-12-15-forum-antwoorden.md, alleen de moet-punten plus B5 en B10.
Akkoord: ja

| Punt | Uitkomst |
|---|---|
| B1 AI-vermelding | Opgelost. Op SE: "The whole text of this answer was drafted with Claude (Anthropic), an AI assistant, from the add-on's documentation, and posted by me." Daarmee staan de naam van het hulpmiddel en welk deel erin, zoals /help/referencing vraagt. De onware zin "checked it myself" is weg. Reddit en Adobe hebben een AI-regel onderaan, en punt 1b zegt dat er niet geplaatst wordt als het forum AI-tekst verbiedt. |
| A5 schaal en mm | Opgelost in 2, 3 en 6: Unit Scale 0.001, Length Millimeters, het rig schalen, dan Ctrl+A. De zin "0.01 scale" is vervangen door de juiste uitleg (ware grootte op een rig met schaal 0.01). Dit klopt met de Mixamo- en VRoid-gids. |
| A6 maat | Opgelost: 15 cm alleen voor een beeldje, rond 30 cm voor een figuur met gewrichten. |
| B4 gratis en Pro | Opgelost. 1, 2 en 6 linken naar de kogelgids (gratis stappen). Elk antwoord zegt "free, with a paid Pro version". Antwoord 3 meldt dat de laatste stap van de VRoid-gids Pro is. |
| B3 patroon | Opgelost: eerst alleen 19461, alleen vanaf een account dat ook antwoorden zonder link heeft; 20743 minstens een week later of zonder de toolalinea. |
| B5 | Opgelost: Blender Artists wordt geciteerd met de staftekst die ik zelf las ("ideated and written by humans"). |
| B10 | Opgelost: antwoord 6 heeft nu utm_campaign=frame-obj. |
| Links | Alle 5 dortus.com-links met utm geven 200 (curl, 15 dec). check.py: OK. |

Deel C opnieuw:
| Vraag | Cijfer | Waarom |
|---|---|---|
| Zou een lezer van die draad dit nuttig vinden? | 9 | 19461 krijgt nu een volledig antwoord dat werkt tot in de slicer, met de stap die de meeste beginners missen. |
| Zou Thijs er trots op zijn? | 8 | Eerlijk over AI, over de maker en over Pro; geen prijs, geen reclametoon, geen beloftes boven wat getest is. |
| Past het bij het forum? | 8 | Volgt de SE-regels voor promotie en AI-referentie; plaatsing gespreid. Reddit en Adobe blijven terecht "misschien". |

Kan (niet blokkerend):
- In de kaart zegt "Eerlijk" nog "Geen prijs, geen Pro", terwijl de antwoorden nu "with a paid Pro version" noemen. Maak de regel gelijk aan de antwoorden ("geen prijs; Pro alleen genoemd als betaalde versie").
- De rest uit "Kan" van de eerste keuring blijft staan (pixivFACTORY nalezen, C1 en C2).
