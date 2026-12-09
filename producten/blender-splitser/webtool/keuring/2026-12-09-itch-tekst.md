# Keuring itch-pagina gratis STL Splitter (tekst), 9 dec 2026, aparte keurder (tekst)
Wat ik keurde: commercie/plaatsrij/2026-12-09-splitpro-itch.md (titel, korte tekst, tags, beschrijving, projectinstellingen, volgorde beelden, utm-links). Omslag niet: dat doen de blinde test en Daan of Lotte.
Akkoord: nee (drie moet-punten, alle drie klein; daarna nakeuring alleen op die punten)

Bronnen (GEZIEN, curl 9 dec): https://dortus.com/tools/split/ (How it splits, FAQ), app.js, knip.js, procard.js, pro.js, formats.js, /utm-door.js; Gumroad split-pro; itch: click-cuts, bedsplit-lite, printforge-split-pin, zoekresultaten, tagpagina's, https://itch.io/docs/creators/quality-guidelines en /html5.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | STL, 3MF en OBJ inlezen: klopt (formats.js ACCEPT .stl,.3mf,.obj; parseOBJ). | feit | hoog | |
| A2 | Recht dwars over de langste kant, 90 graden draaien waar dat helpt: staat zo in "How it splits" en de FAQ. | feit | hoog | |
| A3 | Pengaten aan beide kanten waar plek is, speling naar keuze, start 0.20 mm, pennen erbij: klopt (live pagina, app.js readme(), standaardwaarde 0.20 in het veld). | feit | hoog | |
| A4 | D-pin met één platte kant als er maar één pen past: klopt (How it splits en FAQ). | feit | hoog | |
| A5 | Nummers in bouwvolgorde, in 3D-beeld, bestandsnamen en README: klopt (README.txt in de zip, How it splits). | feit | hoog | |
| A6 | Snijvlak te dun voor 3 mm pen krijgt geen pennen, pagina meldt het, lijmen: klopt woord voor woord met de live pagina. | feit | hoog | |
| A7 | **"one 3MF for Bambu Studio, PrusaSlicer, OrcaSlicer or Cura"**: de live tool belooft alleen "One 3MF for your slicer". De drie slicernamen op de live pagina gaan over 3MF *inlezen* (uit Bambu/Prusa/Orca), en Cura staat er alleen bij het openen van de STL's. Ik vind in de repo geen test waarin de 3MF van de tool in deze vier slicers is geopend (de enige vermelding, keuring 7 dec A4, zegt "niet hier getest"). Dit belooft meer dan getest is. | feit (tekst wijkt af van de tool), vermoeden (dat het in Cura werkt is niet getest) | hoog | de 3MF openen in elk van de vier slicers en dat vastleggen |
| A8 | Geen account, geen watermerk, bestand blijft op je computer: klopt (FAQ). | feit | hoog | |
| A9 | Split Pro $19 eenmalig, drie dingen (nummers op beide snijvlakken "2-3", magneetgaten twee per snede waar ze passen, op grootste platte vlak): klopt met pro.js (price "$19"), Gumroad ($19, USD) en de Pro-box op de pagina. Kanttekening: procard.js zegt dat een verbinding te klein voor een nummer geen nummer krijgt; "every joint" is dus iets ruimer dan de code. De live pagina zegt ook "every joint". | feit | hoog | |
| A10 | Knop "Try Split Pro on this model" na een gratis knipbeurt, nummers zien op je eigen delen voor je koopt: klopt (procard.js; preview zonder downloadknoppen). | feit | hoog | |
| A11 | Links: dortus.com/tools/split/?utm..., Gumroad split-pro?utm..., thijs-dortus.itch.io/click-cuts geven alle drie 200. | feit | hoog | |
| A12 | utm: de knipperlink bovenaan, de link in de zijbalk en de Gumroad-link hebben alle drie `utm_source=itch&utm_medium=itch-page&utm_campaign=split-webtool`. Bovenaan en zijbalk zijn dus niet te onderscheiden, en de Gumroad-link alleen aan het pad. Onze regel: elke link naar buiten een eigen utm_source. Let op: utm-door.js (op de pagina geladen, ook voor knoppen die later verschijnen) zet de bron van aankomst op de Gumroad-knop, dus de bron van de dortus-links komt in Gumroad terug. | feit | hoog | |
| A13 | Ter info: de Click Cuts-pagina op itch gebruikt `utm_source=itchio`. Deze pagina `itch`. Dat is juist goed om de twee pagina's uit elkaar te houden, maar zet het in meters zodat niemand ze bij elkaar optelt of mist. | feit | hoog | |
| A14 | Projectsoort "Downloadable zonder bestanden, alleen een link": de itch-kwaliteitsregels zeggen letterlijk "Avoid only uploading keys or links to other stores" en "Prefer uploading your files directly to itch.io", en wie zich er niet aan houdt kan uit de zoekindex en browse worden gehaald ("remove your page from itch.io's discovery index"). Een pagina zonder bestand die alleen naar dortus.com en Gumroad wijst is precies dat. Het hele doel (vindbaar op "split stl") valt dan weg. | feit (regeltekst), vermoeden (dat het bij ons gebeurt) | hoog voor de regel, midden voor de kans | itch-zoekplek een week na plaatsen (staat al in Meten) |
| A15 | HTML-project: de html5-docs gaan uit van een zip met een spel dat op itch draait. Een HTML-pagina die alleen doorlinkt is hetzelfde probleem als A14, en toont een knop "Run game" terwijl de tool daar niet draait (misleidend). De tool zelf als HTML op itch zetten is niet getest (downloads uit itch-iframe), terecht niet doen. | feit (docs) / vermoeden (iframe) | midden | |
| A16 | "Platforms: Web browser" zonder HTML: bij Downloadable komen de platformen van de geüploade bestanden (Windows, macOS, Linux, Android), niet uit een los vinkje. Verwacht: kan niet, laat leeg. | vermoeden | midden | het bewerkscherm op itch |
| A17 | Concurrentie en zoeken (GEZIEN, itch.io/search 9 dec): "split stl", "stl splitter" en "split stl online" tonen alleen Blender-add-ons (Click Cuts 1e, PrintForge, BedSplit Lite). Geen browserknipper. De titel "Free STL Splitter: Split an STL Online to Fit Your 3D Printer Bed" bevat alle drie de zoektermen letterlijk en zegt "Free" en "Online", wat geen concurrent heeft. Sterk. | feit | hoog | |
| A18 | Botsing met Click Cuts (zelfde account): Click Cuts heet "Click Cuts: STL Splitter, ... (Blender Add-on)". Beide hebben "STL Splitter", maar het verschil is direct duidelijk (Free/Online tegenover Blender Add-on), en twee plekken bovenaan op hetzelfde account is winst. Kans dat de gratis tool Click Cuts-kopers wegtrekt bestaat, maar de beschrijving stuurt wie eigen snijlijnen wil naar Click Cuts. Geen probleem. | vermoeden | midden | itch Analytics van beide pagina's na een week |
| A19 | Tags: alle tien zijn geldig (kleine letters, koppelteken) en hebben een tagpagina onder Tools (GEZIEN: 3d-printing 60, stl 35, split 7, splitter 5, 3mf 3, tool 6736, browser 237, cosplay 5, miniatures 19, props 19). "tool" is dubbel met de categorie Tools en verdrinkt in 6736 projecten; "free" (BedSplit Lite gebruikt het) of "3d-printer"/"slicer" (8 en 12) zegt meer. | feit | hoog | |
| A20 | Korte tekst "Split an STL, 3MF or OBJ in your browser": klopt, maar op itch denkt een lezer dat het op de itch-pagina zelf draait. De beschrijving zegt pas bij klikken dat het naar dortus.com gaat. | vermoeden | midden | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen persoonsgegevens; check.py: "Controle openbare repo: OK". De Gumroad-winkelnaam is al openbaar op de site. | feit | hoog | 2 |
| B2 | Geen "AI" in titel of tekst, geen bewering dat wij printten of dat het klikt, geen "not print tested". "Every printer is different: print a pin and two small parts first" is eerlijk. | feit | hoog | 5 |
| B3 | Belooft meer dan getest: de vier slicernamen bij de 3MF (A7). | feit | hoog | 5 |
| B4 | utm: drie links met dezelfde utm_source (A12). | feit | hoog | Meten |
| B5 | AI-vraag van itch eerlijk met ja beantwoorden: past bij regel 5. Gevolg om te weten: itch zet het project dan ook op de browsepagina "AI Assisted". | feit | hoog | 5 |
| B6 | Cijfers in het "Waarom"-blok staan als GEZIEN met bron en tijd; ik zag dezelfde volgorde. | feit | hoog | 5 |
| B7 | Beelden: uit de echte tool (GEZIEN itch-2-parts en itch-4-pro-preview met Read: echte schermen, voorbeeldzwaard, onderschrift "Preview of Split Pro"). Geen AI-beeld, geen print. | feit | hoog | 5 |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Een gratis itch-pagina met alleen een link voelt voor een itch-bezoeker als een omweg. Een echt bestand om te downloaden geeft meteen iets in handen. | Upload de uitvoer van de gratis tool op het voorbeeldzwaard (zip met 5 delen, pennen, 3MF, README; zwaard is van Dortus, CC BY 4.0) als "Example: what you get". Eerlijk, laat zien wat je krijgt, en voldoet aan "upload your files". | klein |
| C2 | Volgorde beelden (delen, Pro-preview, Pro-kaart, eerste scherm) is goed: eerst het resultaat. | | |
| C3 | "Open the free STL splitter" bovenaan zegt niet dat het naar een andere site gaat. | "Open the free STL splitter on dortus.com". | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Op het niveau van de beste in de winkel? | 8 | Duidelijker en concreter dan BedSplit Lite (https://mendbox.itch.io/bedsplit-lite, opsomming van features van de betaalde versie) en PrintForge (geen tags). Eigen voordeel staat vooraan: gratis, geen installatie, geen upload. |
| Zou ik het zelf bekijken op basis van dit? | 8 | Ja, de titel vangt precies wie geen Blender heeft. |
| Zou Thijs er trots op zijn? | 8 | Ja, mits de 3MF-belofte klopt en de pagina niet uit de zoekindex valt. |

## Moet (blokkeert akkoord)
1. **Beschrijving, vijfde punt.** Nu: "a zip with one STL per part, or one 3MF for Bambu Studio, PrusaSlicer, OrcaSlicer or Cura". Wordt: "a zip with one STL per part and the pins, or one 3MF with every part for your slicer". (Of eerst de 3MF in alle vier openen en dat vastleggen; dan mag het blijven.)
2. **utm: elke link een eigen utm_source.** Voorstel: knipperlink bovenaan `utm_source=itch-split-top`, zijbalk (Links/Website) `utm_source=itch-split-sidebar`, Gumroad-link `utm_source=itch-split-gumroad` (medium en campaign mogen blijven). Pas het blok Meten aan: Gumroad telt Split Pro uit itch als alles wat met `itch-split` begint.
3. **Projectsoort: niet zonder bestand.** Downloadable houden, maar upload minstens één echt bestand, bijvoorbeeld `example-sword-split.zip` (de echte uitvoer van de gratis tool op het voorbeeldzwaard: delen, pennen, 3MF, README), zonder OS-vinkje. Zet in de beschrijving onder de eerste link: "The download below is an example: the example sword (CC BY 4.0) split by the free tool, so you can see what you get." Geen HTML-project. "Platforms: Web browser" weglaten.

## Kan (mag later)
- Tag "tool" vervangen door "free" (of "3d-printer").
- "Open the free STL splitter" wordt "Open the free STL splitter on dortus.com"; in de korte tekst "in your browser" eventueel "free, in your browser on dortus.com".
- Split Pro, eerste punt: "on both cut faces of every joint that has room for them", zodat het precies is wat procard.js doet (en dan ook op de live pagina gelijk trekken).
- In meters vastleggen dat Click Cuts op itch `itchio` gebruikt en deze pagina `itch-split-...`.

## Nakeuring (alleen moet 1 tot en met 3), 9 dec 2026, dezelfde keurder
Akkoord: ja

| Moet | Uitslag | Bewijs |
|---|---|---|
| 1 | Opgelost. Vijfde punt luidt nu "a zip with one STL per part and the pins, or one 3MF with every part for your slicer". Geen slicernamen meer bij de 3MF. | plaatsrij-bestand gelezen |
| 2 | Opgelost. Drie eigen bronnen: itch-split-top (bovenaan), itch-split-sidebar (zijbalk), itch-split-gumroad (Gumroad). Alle drie geven 200 (curl). Het blok Meten telt alles wat met itch-split begint en noemt itchio voor Click Cuts. | curl, bestand |
| 3 | Opgelost. Downloadable met example-sword-split.zip, geen OS-vinkje, geen HTML, "Platforms" weg, voorbeeldzin staat onder de eerste link. Inhoud zelf nagekeken met Python zipfile: piece_01 tot en met piece_05.stl, pins_5mm_x2.stl en dpins_5mm_x3.stl (5 pennen, gelijk aan de README), example-sword_all_parts.3mf (geldige zip), README.txt met bouwvolgorde en pengegevens, click_cuts_settings.json (alleen printer, maat en speling, geen persoonsgegevens). Alle zeven STL's zijn geldige binaire STL's (lengte = 84 + 50 x aantal driehoeken). | Python zipfile en struct |

check.py op het plaatsrij-bestand: "Controle openbare repo: OK". De drie meegenomen kan-punten (tag free, "on dortus.com", "that has room for them") kloppen met de tool.

Kan (mag later): de links in README.txt in de zip hebben utm_source=webtool-zip (de standaard van de tool), dus een koop via de zip van itch is niet als itch te herkennen. Klein; laten zoals het is is eerlijk, want het is de echte uitvoer.
