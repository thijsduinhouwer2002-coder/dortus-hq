# Keuring pro-stem-1812 (short "eerdere proef met G"), 2026-12-18, keurder-pro-stem
Wat ik keurde: C:/Users/thijs/dortus-lokaal/pro-stem-1812/pro-stem-1812-A.mp4 en -B.mp4 (lokaal), beelden werk/A-00 t/m A-07, B-00 en B-07, tijden.json, monteer.py (alleen namen gezocht)
Akkoord: ja als ruwe interne montage (opdracht gehaald, kijker vertelt het goed terug); nee voor plaatsen (zie Moet)

## Blinde kijk
Gedaan voor ik iets anders las, alleen met de tien beelden.

1. Welke twee plekken ontbreken, en aan welke kant?
   Antwoord blind: "De nek en de linkerschouder. De linkerschouder is de linkerkant van de figuur zelf, dus rechts in beeld; de ring en het label 'Left shoulder' staan rechts in beeld. Aan de andere schouder (links in beeld, de rechterschouder van de figuur) zie ik wel een losse kogel, rechts in beeld zit de bovenarm nog vast aan de romp zonder kogel."
   **Klopt.** G-uitslag.json: overgeslagen "Neck" en "Left shoulder"; "Right shoulder · Ball" wel geplaatst. In exploded.jpg zit de kogel aan de schouder links in beeld (rechterschouder van de figuur) en rechts in beeld loopt de bovenarm zonder kogel door in de romp.
2. Wat betekent 7/9?
   Antwoord blind: "Van de negen verbindingen die Click Joints Pro op dit avatar wilde zetten, heeft hij er zeven geplaatst; twee (nek en linkerschouder) heeft hij overgeslagen."
   **Klopt.** De json noemt zeven gewrichten (twee ellebogen, twee knieën, rechterschouder, twee heupen) plus twee overgeslagen.
3. Nieuw product of eerdere proef?
   Antwoord blind: "Een eerdere proef. Bovenaan staat in elk beeld 'Earlier test · Avatar G'. Het is geen nieuw product; het gaat over hoe Click Joints Pro het op één avatar deed."
   **Klopt.** Bron: "Houd 'Earlier test · Avatar G' zichtbaar. Deze cijfers zeggen niets over Gc."
4. Iets verwarrends of iets dat op een Blender-scherm of meetgegevens lijkt?
   Antwoord blind: "Geen Blender-menu's, knoppen of getallen uit een log; de 7/9 staat in een eigen zwart vlak met gele rand, dat leest als een titelkaart, niet als software. Wel: (a) de grijze achtergrond met dat zachte verloop is duidelijk een 3D-weergave; (b) de armen hangen los in stukken (uiteengetrokken weergave) en dat wordt nergens uitgelegd, een nieuwe kijker kan denken dat er iets kapot is; (c) de nekring zit hoog, meer op de kin dan op de hals; (d) de schouderring zit vrij dicht bij de nek en raakt de haarlokken, en de twee ringen raken elkaar bijna; (e) heupen en knieën zie je alleen als kleurwissel, dus de 7 geplaatste kun je niet tellen; (f) 'Avatar G' klinkt als een interne naam; (g) de gele balk 'Check before export' lijkt een beetje op een knop."
   **Klopt** wat betreft "geen Blender-interface": monteer.py tekent ringen, labels en de 7/9-kaart zelf, er staat geen schermafdruk van Blender of logregel in beeld. De verwarpunten (b) t/m (g) blijven staan als opmerkingen.
5. Welke openingszin maakt nieuwsgieriger?
   Antwoord blind: "A, 'Can you spot the two missing joints?'. Het is een vraag aan mij, ik ga meteen zoeken in het beeld, en het beeld staat nog zonder aanwijzers zodat ik echt kan zoeken. B 'Two joints are missing from this avatar.' is een mededeling; daar kijk ik naar, niet in. A is ook korter (1,65 s tegen 2,12 s gesproken, GEZIEN in tijden.json)."
   **Geen bron om tegen te toetsen** (smaak); A sluit wel beter aan op de bron, die nadruk op "two" vraagt en G eerst zonder aanwijzers toont.

## Deel A: doet het wat beloofd is?
(getoetst tegen organisatie/codex/samenwerking/groei/pro-voorwerk-1812.md, sectie "Short · eerdere proef met G")
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Vier zinnen letterlijk zoals de bron, in de goede volgorde; "two" geel uitgelicht in A en B | Feit (beelden A-00, B-00, A-01, A-03, A-06) | hoog | |
| A2 | "Earlier test · Avatar G" staat in alle beelden bovenaan | Feit | hoog | |
| A3 | Opening toont G zonder aanwijzers; 7/9 komt op 4,5 s (A) binnen de zin "seven out of nine" (2,30 tot 5,44 s) | Feit (tijden.json, A-00, A-02) | hoog | |
| A4 | Nek en linkerschouder één voor één aangewezen (6,58 en 6,96 s), beide binnen "It skipped the neck and left shoulder" (6,14 tot 7,71 s); kant klopt: links vanuit G = rechts in beeld | Feit (A-04, A-05, tijden.json, exploded.jpg) | hoog | |
| A5 | Slot toont beide plekken samen en eindigt met "Check before export" (11,46 s) | Feit (A-07) | hoog | |
| A6 | A en B verschillen alleen in de openingszin; zelfde stem (Kokoro af_heart, snelheid 1,06), zelfde beelden; beide voorlezingen geklokt | Feit (tijden.json, B-07 gelijk aan A-07) | hoog | |
| A7 | Verticaal 1080x1920 met geluid, 13,1 s (A) en 13,6 s (B), binnen de 15 s van de bron | Feit (ffprobe) | hoog | |
| A8 | Alleen bestaand G-materiaal: het beeld is exploded.jpg van w-G | Feit (zelfde figuur, zelfde kleuren, zelfde stand) | hoog | |
| A9 | Nekring zit iets te hoog: midden op kin en onderkaak, de hals zelf valt in de onderste helft van de ring | Feit (A-04 naast exploded.jpg) | midden | Ring 15 tot 20 beeldpunten lager zetten en opnieuw blind laten aanwijzen |
| A10 | Schouderring staat op de goede schouder maar iets naar binnen (richting nek, over de haarlokken); hij raakt de nekring bijna | Feit (A-05) | midden | Ring 15 tot 20 beeldpunten naar buiten zetten |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Eerlijk: zegt zelf dat Pro 2 van 9 oversloeg, noemt het een eerdere proef, belooft niets over Gc of over printen | Feit | hoog | Regel 5 eerlijk, beloof niet meer dan getest |
| B2 | Cijfers 7/9, nek en linkerschouder kloppen met G-uitslag.json (GEZIEN) | Feit | hoog | Cijfers met bron |
| B3 | Geen AI-beeld of AI-persoon: het figuur is een render van een klantmodel uit onze eigen proef; stem Kokoro, toegestaan (besluit 8 dec) | Feit | hoog | Regel 5 |
| B4 | Geen persoonsgegevens in beeld of in tijden.json | Feit | hoog | Regel 2 |
| B5 | Meetgegevens niet als Blender-interface gepresenteerd: geen menu, paneel, logregel of graden ("±20°", "0–135°") in beeld; alleen een eigen 7/9-kaart | Feit | hoog | Opdracht: "Presenteer interne meetgegevens nooit als een Blender-interface" |
| B6 | Geen merknaam van een ander, geen gedachtestreepjes in de tekst | Feit | hoog | Stijl |
| B7 | Montage staat lokaal (dortus-lokaal), in de repo alleen tijden.json, monteer.py en contactblad; dat is goed voor een openbare repo | Feit | hoog | Regel 2 |

## Deel C: zou een kijker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Zeven van de acht beelden zijn hetzelfde stilstaande beeld; alleen kaart en ringen komen erbij. Na 5 s voelt het als een dia | Korte inzoom op nek en schouder bij "skipped", of de ring laten "ploppen" | klein |
| C2 | Losse armdelen worden niet uitgelegd; zonder context lijkt het of het model kapot is | Eén ondertitelwoord of beeldje "exploded view", of een tel waarin de delen uit elkaar schuiven | midden |
| C3 | 7 geplaatste verbindingen kun je niet tellen: heupen en knieën zie je alleen als kleurwissel | Kort de zeven geplaatste plekken met kleine vinkjes laten oplichten voor de twee ringen komen | klein |
| C4 | Het slot is een waarschuwing ("check before export") zonder reden om Pro te willen; als verkoopfilmpje werkt het tegen ons | Slot dat zegt wat Pro wel deed (7 in één klik) en dat je de 2 zelf ziet en bijzet; of dit filmpje alleen als eerlijk steunfilmpje naast een droomfilmpje | midden |
| C5 | "Avatar G" zegt een kijker niets | "Earlier test · anime avatar" of "VRoid-style avatar" (als dat klopt met de bron) | klein |
| C6 | Gele balk "Check before export" valt over de voeten en lijkt op een knop | Balk onder het beeldvlak of als ondertitelstijl | klein |
| C7 | Openingszin A werkt beter dan B (vraag nodigt uit tot zoeken) | A houden | klein |

## Deel C: is het goed genoeg?
Gewogen als ruwe interne montage, niet als plaatsbaar filmpje. Naast een goede uitleg-short van een concurrent (beweging per 1 tot 2 s, inzoom op het probleem) is dit statisch.
| Vraag | Cijfer 1 tot 10 | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste? | 6 | Strak en leesbaar, ondertitels groot, kleuren rustig; maar één stilstaand beeld en ringen net naast de plek |
| Zou ik het zelf kopen of bekijken op basis van dit? | 6 | A maakt nieuwsgierig; daarna weinig beweging en het slot geeft geen reden om Pro te nemen |
| Zou Thijs er trots op zijn? | 7 | Eerlijk en duidelijk, precies wat de opdracht vroeg; als ruwe montage netjes |

Alle cijfers onder 8: niet plaatsen in deze vorm. Als ruwe interne montage om de tekst en de twee openingszinnen te toetsen: geslaagd.

## Moet (blokkeert plaatsen) / Kan (mag later)
Moet, voor er een plaatsbare versie komt:
1. Nekring lager, op de hals in plaats van de kin (A9).
2. Schouderring iets naar buiten, los van de nekring (A10).
3. Slot moet een reden geven om Pro te willen, of het filmpje blijft intern en wordt alleen steunmateriaal (C4).
4. Beweging toevoegen: inzoom of oplichten bij nek en schouder (C1).

Kan:
- Openingszin A kiezen (C7).
- Losse armdelen kort uitleggen (C2), de zeven geplaatste kort laten zien (C3).
- "Avatar G" vervangen door een woord dat een kijker snapt (C5), gele balk niet over de voeten (C6).
