# Keuring gewrichten-check (E22), 24 dec 2026, D76
Wat ik keurde: `producten/blender-gewrichten/gewrichten-check/`. **Cijfer 7. Akkoord: nee, wel na de zes moet-punten.** Idee, rekenwerk en toon zijn goed; het blijft een 7 door de wachttijd, de weg naar gratis en Pro onderaan en een te mooi hoofdcijfer. Niet in een browser gezien; dat moet nog voor hij live gaat.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Zekerheid |
|---|---|---|
| 1 | **Weglaatproef: 79 van 90** (grenzen op negen figuren, dan de tiende voorspellen; midden van de beste grenzen, uitersten 72 en 81). Zelf ingesteld: 83. Vaste gok, ook met weglaten: 60. **Zonder een enkele grens: 81.** Het meeste komt dus uit "zit het lid los", niet uit het afstellen; dat is goed nieuws | feit, hoog |
| 2 | Knie en heup in de proef 40 van 40, elleboog 18 van 20, nek 8 van 10, **schouder 13 van 20** (vaste gok 11). De schoudermaat scheidt niets: figuur D lukt bij 0,41, Fumiriya mislukt bij 0,40 | feit, hoog |
| 3 | "Alle missers te hoopvol" klopt voor de 83, maar komt deels door het afstellen. In de weglaatproef: 8 te hoopvol, 3 te somber | feit, hoog |
| 4 | De proef toetst alleen de grenzen. De plekken, de mouwregel en de vorm van de regels zijn ook op deze tien gekozen. Zes uitslagen zijn via kleding aan een figuur gekoppeld (E19); G en Victoria hebben bijna hetzelfde lijf. E gaf een keer 8 in plaats van 9 (D67) | feit, midden |
| 5 | Boven 30 cm verandert bij geen van de tien iets. Onder 25 cm rust alles op figuur D. F op 40 cm (oudere Pro, proeven/1123): 8 van 9 goed, nek weer te hoopvol | feit, hoog |
| 6 | **Snelheid:** 15 tot 25 s per figuur in node, 45 s met twee tegelijk. Tijd: blokjes 38%, doorsneden 27%, los of vast 17%. **Met 300 in plaats van 400 blokjes: 3 tot 19 s en bij alle tien precies dezelfde uitslag.** 250 is te grof: G en Victoria verliezen dan ten onrechte knieën en heupen | feit, hoog |
| 7 | Rekent in een werker, dus het scherm bevriest niet (code). Teken van leven: een stilstaande zin. Tweede bestand erin: de eerste werker rekent door (nagespeeld, 2 bezig) | feit, hoog |
| 8 | **Kapot krijgen (node, kunstfiguren):** leeg, tekst, plaatje, half bestand, kapotte kop, geen skelet, vreemde botnamen, te veel driehoeken: steeds een nette melding. VRM 0 en 1, spiegelschaal, schaal 0,001 en 100: goed. Geen benen: 5 van 9, netjes uitgelegd. Twee figuren naast elkaar: beoordeelt een, tekent beide, zegt niets. Ding op 60 m afstand: figuur wordt piepklein en de redenen kloppen niet. Liggend figuur: goed, maar 113 s. Twee figuren 30 m uit elkaar: geheugen vol bij mijn grens van 250 MB | feit, hoog |
| 9 | Geen netwerkcode in lezer, rekendeel en werker; de proeven draaiden met netwerk op slot. Umami krijgt alleen het aantal en VRoid ja of nee | feit, hoog |

## Deel B: regels en rechten
- Niets van de figuren in map of pagina: acht tekstbestanden, 66 kB, geen namen op de pagina. Modellen staan buiten de repo. Volgens de bestanden zelf: Shino, Fumiriya en Victoria CC0; D, E, F, G VRoid Hub, alles toegestaan; **A, B en C geen CC0 maar eigen voorwaarden** (zelf niet gelezen). Toon A, B en C dus niet als voorbeeld.
- De alinea over geklede figuren wijkt af van D70: "our VRoid sample", geen soort kleding, en "the most common reason" is de uitleg van E19, geen melding van Pro.

## Deel C: als VRoid-gebruiker zonder Blender
Plaatje, lijst en redenen snap ik. Onduidelijk: waarom ik zou schuiven, wat links is, welke kleding wel werkt, en waar ik na de uitslag heen moet (de links staan onder vier alinea's). Goed genoeg om te gebruiken: 7. Trots: 7. Geen concurrent met zo'n check naast gelegd.

## Moet
1. **How sure is this?, eerste alinea:** "Likely, not certain. We compared the check with what Pro did on ten VRoid characters at 30 cm, and it was right for 83 of 90 joints. That is a little flattering, because we set some of its limits on those same ten. When we left out one character at a time and set the limits on the other nine, it was right for 79 of 90. Trust the knees and hips most: right on all ten. Trust the shoulders least: four of the seven misses. The others were two elbows and a neck. All seven looked likely here, and Pro skipped them. Other heights are less sure, most of all below 25 cm."
2. **Zelfde deel, derde alinea:** "Clothes matter most. One VRoid sample avatar in a skirt got all 9 joints. Two other VRoid characters, in a dress and a short skirt, got 8 and 6, with both knees and both hips. Four in trousers or a long coat got 3, 3, 2 and 0. The neck and shoulders were often skipped too."
   **Tip:** "**Want the knees and hips?** A short skirt or a dress above the knee, with a clear gap between the legs, works best. Long coats, and trousers whose legs touch, join both legs into one piece. Change the outfit in VRoid Studio, export again and drop the new file here."
   **Onder de kop van de uitslag:** "An estimate, not a promise. Pro may place fewer: in our comparison, every miss was a joint that looked likely here."
3. **Direct onder de uitslag, na de tip:** "**What next?** <a href="/click-joints/free/">Try the free version</a> and place a joint yourself, or let <a href="/click-joints/">Click Joints Pro</a> ($19) do the whole figure in one click." Zelfde umami-kenmerken als onderaan, met plek "uitslag".
4. **Snelheid:** `FIJN = 300` in gewrichten.js, daarna `node test.js` (hoort 83 te blijven; 17 en 25 cm heb ik op 300 niet getoetst). In pagina.js de lopende werker bij elk nieuw bestand stoppen. Wachttekst met lopende teller: "Checking your character ... 12 s. Usually under half a minute, longer on a busy computer." Teller niet laten voorlezen (aria-live).
5. **Melding bij te veel driehoeken** zegt nu "Export only the mesh that fails" (van de Bone Heat-check). In pagina.js vervangen door: "This character has more than 500,000 triangles, too many for this page. Export it again with fewer polygons."
6. **Vinkjes:** `.prose ul li::before` van de site geeft elk punt een grijs blokje van 7 px; pagina.css zet dat niet uit, dus het staat achter elk vinkje en kruisje (uit de code). Zet in `.gwc #lijst li::before` erbij: `top: 0; width: auto; height: auto; background: none; border-radius: 0;`. Daarna echt kijken, ook op 375 px breed.

## Kan
- Onder de schuif: "Set this to the height you want to print. Small figures lose joints first. Above 30 cm nothing changed on our ten characters." En "From about 25 cm it likely fits" wordt "it may fit": rust op een figuur.
- Een .vrm 0 kijkt de andere kant op, dus je ziet de rug. aria-label: "Outline of your character with nine joint spots ...". Bijschrift erbij: "Left and right are your character's own."
- Bij twee skeletten: "We found more than one character in this file and checked only one. Export one at a time for a better answer."
- Bij live zetten: "Send us your character first" staat nog op /click-joints/, /free/ en docs. Weghalen vraagt een ja van Thijs (D70); op /free/ loopt een proef (D69), ook nieuwe bezoekers van deze pagina tellen daar mee.
- Beste echte toets: E19 fase 1 draaien en `HairSample_Male.vrm` meenemen. Die heeft de check nooit gezien; eerst voorspellen, dan meten.
