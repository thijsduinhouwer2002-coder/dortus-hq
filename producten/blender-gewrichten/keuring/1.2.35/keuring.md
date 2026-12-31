# Keuring Click Joints Pro 1.2.35 (testversie), 31 dec 2026, onafhankelijke keurder
Wat ik keurde: commit 5b47b983ab op tak claude/project-thread-cldrv6, tegenover de live 1.2.34
Akkoord: nee

Zelf gedraaid op Linux met Blender 5.3.0, tenzij er iets anders staat. De bestanden in de test-zip zijn gelijk aan die in p39.zip, waarmee de bouwer mat. "Bestand van de bouwer" betekent: zijn opgeslagen resultaat, door mij zelf nagemeten.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | **De Ready Player Me-avatar komt kapot uit de knop.** De linkerschouder snijdt schuin door de hele romp. Het deel "left upper arm" bevat de halve borst, het rechterbovenbeen en losse stukken van het linkerbeen. Uit de heup is een groot blok weg. Dat deel ligt tot 12 mm diep in "left thigh". De knop meldt gewoon 5 gewrichten; alleen achteraan de melding staat "a loose piece ... check it before you print". Live 1.2.34 geeft op dezelfde figuur 5 nette gewrichten zonder overlap. | feit | hoog | `/tmp/f/uit/5.3.0-readyplayer-p39` tegen `-p34`, beeld uit het bestand gemaakt |
| A2 | A1 komt niet van vandaag. Met p35 (van voor 5b47b983ab) zelf gedraaid: dezelfde extra ronde "again with elbows up to 90", weer een arm die beide knieën raakt, en 382 van 441 kubieke cm over. | feit; de extra ronde als oorzaak is een vermoeden | hoog; oorzaak midden | dezelfde figuur zonder de krappe ronde |
| A3 | **De volledige toets op GitHub is rood in 4.2.23, 5.2.3 en 5.3.0** (run 53007904814, op 5b47b983ab), bij `toetsen_vroid_heup.py` op AvatarSample_D. In 5.3.0 vallen beide heupen weg (7 FOUT). In 4.2.23 en 5.2.3: "geen deel met beide dijen (Body torso)". De run voor deze commit (52609755811) was volgens de plakkaart groen. De eigen meting van de bouwer met de glb geeft wel 9; de vrm in de toets dus niet. De latere stappen zijn door de fout niet bewezen. | feit | hoog | log van de drie taken |
| A4 | **Cyber Hunter gaat van 4 naar 2.** Live 1.2.34 zelf gedraaid: 4. Bestand van de bouwer met 1.2.35: 2, beide heupen vallen af. In `afspraak-vooraf.md` staat bij punt 3 letterlijk "Cyber Hunter 4". Die eis is dus niet gehaald. De nieuwe vorm klopt wel beter met het model (doorsnede bekeken: vroeger was de ruimte tussen harnas en dij volgelopen). | feit | hoog | |
| A5 | Fout midden in de knop, eigen proef op vijf plekken, met vingerafdruk van elk object (vorm, UV, kleur, gewichten, materiaal, eigenschappen, stand van de rig, selectie). Rig, model, selectie, zichtbaarheid en alle eerdere delen van de koper komen terug. | feit | hoog | |
| A6 | Twee dingen komen na zo'n fout niet terug: de 3D-cursor blijft bij het laatste bot staan, en gaat het mis na het hernoemen, dan is de naam die de koper zelf aan eerdere delen gaf weg ("koperdeel 0" heet dan "lijf body"). De delen zelf zijn er nog. | feit | hoog | |
| A7 | "Touches another part" klopt. Nagemeten op een andere manier (punten die echt in een ander deel liggen) op 4 figuren: 3 graden ervoor niets, erna wel, op een halve tot een paar graden na. Voorbeeld Security Cyborg: 123 beloofd, op 120 niets, op 126 1,4 mm diep. | feit | hoog | |
| A8 | Raken twee delen elkaar al in rechte stand, dan telt `heel_bereik` dat als normaal. Bij A1 stond er daarom "Left knee at 3 degrees" en niet dat delen door elkaar liggen. | feit | hoog | |
| A9 | `dicht_gaten` op 12 zelfgemaakte modellen (lappen, gat, rok, cape, zwaard, twee lijven): uitkomst altijd dicht en twee keer draaien geeft hetzelfde. Een lijf in lappen met een gat is nu echt massief (510 in plaats van 149 kubieke cm). | feit | hoog | |
| A10 | Een lijf met een echt gat dat vrij ligt, plus een los voorwerp ernaast (zwaard, bal), wordt een holle schil van ongeveer 1,2 mm: 45 in plaats van 510 kubieke cm. Bij een lijf uit een stuk doet live dat ook. Bij een lijf in lappen is het nu holler dan live (58 tegen 162). Op acht echte figuren zag ik het niet: inhoud binnen 6 procent van live. | feit | hoog | `zomen_dik` geeft het hele eiland dikte, ook als het gat in het lijf zit |
| A11 | Rok met enkele punten vast aan een lijf dat zelf een gat heeft, alles een stuk: de rok wordt een massief blok. Live hield hem dun. Alleen op een zelfgemaakt model gezien. | feit | midden | een echt figuur met zo'n rok |
| A12 | Oude bestanden werken. Met 1.2.34 een kopie `lijf_gesloten` en een klaar figuur gemaakt, in 1.2.35 geopend: knop werkt, 6 gewrichten, namen "lijf left shin", lijst compleet. Alleen in 5.3.0 gelukt; 4.2 kan een bestand uit 5.3 niet openen. | feit | hoog | |
| A13 | Het origineel van de koper blijft ongemoeid: vorm, UV, kleuren en gewichten gelijk voor en na, op 8 echte en 12 zelfgemaakte modellen. Alleen verborgen, zoals altijd. | feit | hoog | |
| A14 | Van 15 andere figuren met 1.2.35 een beeld van voren gemaakt: geen gewricht dwars door het lijf en geen verdwenen stuk gezien. Winst: Michelle 0 naar 6, krijger 0 naar 5, Orion 0 naar 7. | feit | midden (alleen voorkant) | |
| A15 | Mech Suit, Overlord en de VRoid-figuren A en B hebben geen uitslag met deze zip. Punt 1 en 2 van de afspraak zijn voor deze versie dus niet bewezen. | feit | hoog | opnieuw meten |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen toets versoepeld. De naam `_gesloten` werd `_watertight`. De veertoets roept een andere functie aan met dezelfde grens (meer dan 100 punten, rand onder 25 mm). De nieuwe zwaardtoets faalt op p35 en slaagt nu: een echte toets. | feit | hoog | tests niet aanpassen om te slagen |
| B2 | De twee vast ingevulde hashes kloppen met de bestanden. In `gesloten.py` is alleen de naam anders, in `waaier.py` alleen het tekenen. Tegen deze twee bestanden heb ik geen bezwaar. | feit | hoog | gekeurde stand |
| B3 | `toetsen_zoom.py`: 0 FOUT in 5.3.0 en 4.2.23. `toetsen_meer_figuren.py` in 5.3.0: 26 OK en geen FOUT, daarna door mijn tijdgrens gestopt, dus niet af. | feit | hoog | |
| B4 | `rig.py` is 1848 regels. Dat was al ver boven de 400 en groeit nog. | feit | hoog | ongeveer 400 regels |
| B5 | `architectuur.md` is bijgewerkt, maar stond bij de keuring nog niet in een commit. De terugval van Cyber Hunter staat er niet in. `check.py` geeft OK. | feit | hoog | |

## Deel C: zou een koper het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| C1 | Het getal bij de buighoek is goed leesbaar op zijn donkere vlak, ook "past limit", en ze liggen niet over elkaar (drie standen bekeken op de samoerai). | niets nodig | |
| C2 | De melding na de knop is een lap tekst; "check it before you print" staat helemaal achteraan. | een waarschuwing over een los of overlappend stuk vooraan | klein |
| C3 | "Left knee at 3 degrees" zegt een koper niets. | bij een heel klein getal zeggen dat er iets mis is met de snede | klein |

| Vraag | Cijfer 1 tot 10 | Waarom |
|---|---|---|
| Ziet het er top uit? | 8 voor de buighoek, 2 voor de Ready Player Me-avatar | geen winkelbeeld gekeurd, dus niet naast een concurrent gelegd |
| Zou ik het zelf kopen op basis van dit? | 5 | meer figuren lukken, maar een gewone avatar gaat stuk |
| Zou Thijs er trots op zijn? | 5 | zelfde reden |

## Moet (blokkeert akkoord)
1. **A1:** een schoudersnede mag nooit door de romp of een been gaan. Zo'n gewricht weigeren en terugdraaien. De Ready Player Me-avatar minstens zo goed als live, met een toets die een snede door de romp en overlap tussen delen in rust afkeurt.
2. **A3:** `toetsen_vroid_heup.py` weer groen zonder hem aan te passen, daarna de hele run groen in 4.2, 5.2 en 5.3.
3. **A4:** de heupen van Cyber Hunter terug, of Dortus besluit vooraf en op papier dat 2 mag, en in de afspraak komt te staan dat punt 3 niet gehaald is. Ik vind de nieuwe vorm beter, maar een koper die bijwerkt en 2 gewrichten kwijt is ziet een achteruitgang. Stil laten gaan kan niet.
4. **A15:** Mech Suit, Overlord en VRoid A en B meten met de zip die uitgaat, en elk resultaat op een beeld bekijken. Alleen het aantal gewrichten tellen liet A1 door.

## Kan (mag later)
1. A6: ook de 3D-cursor en de eigen namen van de koper terugzetten.
2. A10 en A11: een lijf met een gat niet als dunne stof behandelen.
3. A8, C2 en C3: overlap in rust apart melden, en vooraan.

## Niet kunnen controleren
- Windows en Mac, en een echte print.
- De fout midden in de knop en de oude bestanden in 4.2.
- De samoerai opnieuw door Make watertight: alleen de toets met de zwaardpunt gedraaid.

# Nakeuring, 31 dec 2026, zelfde keurder
Wat ik keurde: commit 2bde8906 en de test-zip met sha256 8cacc2ed...
Akkoord: ja, als testversie. Uitbrengen mag pas als de twee punten onder "Moet voor het uitbrengen" klaar zijn.

| Punt | Akkoord | Wat ik zelf heb gezien |
|---|---|---|
| 1. Schoudersnede door de romp | ja | Ready Player Me zelf opnieuw gesneden met deze zip: 6 gewrichten (live 5), romp heel, geen losse stukken, geen overlap. Evenveel van het model kwijt als bij live (392 tegen 395 kubieke cm over). `toetsen_meer_figuren.py` helemaal gedraaid in 5.3.0: 41 OK, 0 FOUT, met 9b en 9c. |
| 2. Heupen van AvatarSample_D | ja, onder voorbehoud van GitHub | De oorzaak klopt: nieuwe punten telden als het laatste eiland. De nieuwe toetsen (e) en (g) falen op de vorige zip en slagen nu, in 5.3.0 en 4.2.23. Bestand van de bouwer met de glb: 9 gewrichten. De toets met de vrm kon ik niet zelf draaien. |
| 3. Cyber Hunter van 4 naar 2 | ja, voor de testversie | Het staat in de plakkaart, met de zin voor de uitgavetekst. Het is een voorlopig besluit van de coördinator, niet van Thijs. Thijs beslist over uitbrengen. |
| 4. Ontbrekende figuren | ja, met een kanttekening | Mech Suit zelf opnieuw gesneden met deze zip: 3 gewrichten, geen los onderbeen meer. Overlord is hetzelfde bestand als "krijger": 5. VRoid A 4 en B 2 (live volgens de tabel van de bouwer 2 en 2). Alle beelden bekeken. |

**Overlap in rust.** Zelf gemeten op een andere manier dan de bouwer (punten die in een ander deel liggen), op 13 opgeslagen figuren uit p44, p46 en p47 en op mijn eigen drie: nergens overlap. Voor deze ronde is dat genoeg. Een vaste toets in de repo is er niet, en zonder die toets kan A1 ongemerkt terugkomen.

**Drie bouwen door elkaar.** Ready Player Me, Michelle en Mech Suit heb ik met de laatste zip gedraaid. Ze geven hetzelfde aantal en dezelfde inhoud als de tabel. Orion, Overlord, Draconic Sorceress, Cyber Hunter, sample-knight en UE4 zijn niet met precies deze zip gemeten.

**De afspraak vooraf is niet gehaald.** Punt 2 vroeg minstens 5 van de 7 slechte figuren met 5 of meer gewrichten. Gemeten: Draconic Sorceress 7, Overlord 5, VRoid A 4, Mech Suit 3, VRoid B 2, UE4 2. HairSample_Male is niet met een van deze bouwen gemeten. Het zijn er dus 2 van de 6, hooguit 3 van de 7. Punt 3 is ook niet gehaald (Cyber Hunter). De afspraak zegt zelf dat dit er dan zo moet staan; dat staat nog nergens.

**GitHub.** Run 53041149294 liep nog om 22:30 UTC, nergens een fout. De stap waar het vorige keer misging was in alle drie de versies langer bezig (34 tot 40 minuten) dan toen hij rood werd (11 tot 25 minuten). Dat wijst erop dat de heuptoets voorbij is, maar het is geen bewijs.

## Moet voor het uitbrengen
1. Run 53041149294 groen in 4.2.23, 5.2.3 en 5.3.0.
2. In `afspraak-vooraf.md` of de plakkaart zetten dat punt 2 en punt 3 niet gehaald zijn, met deze aantallen, en HairSample_Male nog meten. Thijs moet dat zien bij de keuze over uitbrengen. De uitgavetekst mag dus niet beloven dat de meeste figuren nu lukken.

## Kan (mag later)
1. Overlap in rust als vaste toets, ook na een hele knop.
2. `kogel_fout` vangt alleen een arm met een been eraan. Een arm met een halve romp, of met romp en hoofd, maar zonder been, gaat er nog door (zelf nagespeeld op die ene functie: geen melding). Op geen echt figuur gezien. Ook kijken naar het bot van romp, nek of hoofd zou dit dichten.
3. Michelle gaat van 6 naar 5 gewrichten tegenover de vorige testversie: de linkerschouder valt af met "joint outside the mesh". Live gaf 0, dus het blijft winst.
4. A6, A10, A11, C2 en C3 van hierboven staan nog open. De holle schil en de rok als blok zijn onveranderd.
