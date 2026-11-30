# Ontwerpblad Hol 2.0 (Sanne, 28 nov, issue #371; bijgewerkt na Daan #390)

**30 nov: Thijs zei ja op Hol 2.0. Het plan om er een echt spel van te maken (doel per sessie, iets nieuws elke 1 tot 3 min, reden om terug te komen, planning tot 18 dec) staat in `BOUWPLAN.md` hiernaast (#686).**

Voor de wens van Thijs (28 nov 10:37 tot 11:01): alles kleiner zodat het hol veel groter kan, Gloop zelf besturen, 2 verdiepingen, een tuin, "een soort Fallout Shelter", iets meer retro, en minder lag. Bronnen: `organisatie/lat/hats.md` kopje "Hol 2.0 (28 nov)" (Afkijker, #373) en het beeld van Rusty dat Thijs stuurde (`organisatie/lat/beelden/hats/rusty-bureaublad-van-thijs-28nov.png`).

Beelden (maak opnieuw met `python3 maak_schets.py`):
- `hol2-ontwerpblad.jpg`: Rusty, Hats nu op 200 en 96 px, de maatschets van Hol 2.0 op ware maat en vier keer vergroot.
- `hol2-maatschets-120-1x.png`: alleen de strook van Hol 2.0, 1920 x 120, ware maat.
- `hol2-op-scherm-1080.png`: die strook op een scherm van 1920 x 1080 boven de taakbalk.

De maatschets is GEEN nieuwe kunst: het zijn bestaande renders en stukken van een spelbeeld, verkleind en op 6 tot 10 kleuren per ding gezet. Hij laat alleen de maat en de dichtheid zien. Fakkels en goud hebben nog een blokje achtergrond; dat is de schets, niet het plan.

## 1. Maat (gemeten)

| | strook tegenover scherm | figuur tegenover strook | figuur tegenover scherm | rijen | bron |
|---|---|---|---|---|---|
| Rusty's Retirement | ±27% (±156 van ±570 px in het beeld van Thijs) | robotje ±8 tot 12% | robotje ±3,5% (±20 van ±570 px) | ±5 rijen dingen boven elkaar | GEZIEN, eigen meting op het beeld van Thijs; Afkijker kwam op 27% en 12%; schermmaat GOK op het oog (Daan, #390) |
| Hats nu, 200 px | 18,5% van 1080 | Gloop ±100 px = ±50% | Gloop ±9,3% | 1 gang | GEZIEN, `bewijs-strook-hoger/minuut1-std-200-ware-maat.png` |
| Hats nu, 96 px (standaard sinds #372) | 9% | Gloop ±48 px = ±50% | Gloop ±4,4% | 1 gang | GEZIEN, `bewijs-fps-12/` |
| **Hol 2.0 voorstel, 120 px** | 11% | Gloop 20 px = 17%, held 16 px = 13% | Gloop 1,9%, held 1,5% (met hoed ±2%) | tuin + 2 verdiepingen | rekenen op 1080 |

Eerlijk tegenover het scherm: onze figuren worden ongeveer de helft van die van Rusty. Dat is een keuze, want Thijs vroeg "alles kleiner zodat het hol veel groter kan". Het risico is dat helden vlekjes worden (Daan zag dat in de proef, #394). Daarom drie regels voor de kunst (Mila #389): elke figuur een donkere rand van 1 spelpx, elk soort held één eigen felle kleur, en de hoed is te groot (zie hieronder). Leest het in de proef met Mila's kunst nog als vlekjes, dan gaan Gloop naar 24 en helden naar 20 px; de verdieping van 44 px heeft daar ruimte voor.

Wat het beeld zegt: bij ons is de strook al niet groot (96 px is 9%), maar ALLES erin is groot. Kleiner zetten (96 px) maakt het hol niet groter, alleen alles kleiner. Hol 2.0 houdt de strook laag en maakt de dingen erin 2,5 keer kleiner, zodat er 4 keer zoveel hol in past: 9 kamers en 10 helden in beeld (was 1 gang met 2 tot 3 helden).

**Eén regel voor de maat (was dubbel, Daan #390 M3c):** de kunst is altijd in spelpx. De vergroting hangt alleen af van de schermhoogte, in hele getallen, nearest: tot 2159 px hoog is het 1x, vanaf 2160 (4K) 2x, vanaf 3240 3x. Het venster is dus hoogte in spelpx maal die vergroting. De instelling Height kiest niet meer de grootte maar hoeveel verdiepingen je ziet: 120 spelpx (tuin plus 2), 168 (tuin plus 3), 216 (tuin plus 4). Gloop en de helden zijn op elke Height even groot. De oude stand van 96 px bestaat in Hol 2.0 niet meer: kleiner dan tuin plus 2 verdiepingen is geen hol.

Indeling van de strook op 120 spelpx:

| laag | hoogte | wat |
|---|---|---|
| tuin | 22 px | gras, struiken, bloemen; helden komen hier binnen; later groente of paddenstoelen die Gloop eet |
| maaiveld | 4 px | rand met ladders naar beneden |
| verdieping 1 | 44 px | kamers met vallen, helden lopen, ladder naar 2 |
| balk | 4 px | vloer en plafond |
| verdieping 2 | 44 px | troon van Gloop met de schat, de diepste vallen |
| rand | 2 px | |

Gloop 20 px, helden 16 px (lijf), vallen en luiken ±12 px breed. **Hoeden minstens 8 spelpx breed en ±5 hoog, bovenop het lijf** (Daan #390 M3b: hoeden van 4 tot 6 px lezen niet als hoed, en het spel heet Hats). Een held met hoed is dus ±21 px hoog: grote hoed op een klein lijf, zoals een poppetje. Je herkent een hoed aan drie dingen: hij is het breedste stuk van de held, hij heeft een eigen kleur per soort (ridder staal, dief groen, magier paars, kroon goud) en een donkere rand van 1 px. Op de toren van Gloop liggen dezelfde hoeden op dezelfde maat. Bord rechts wordt één regel: goud en doel (geen grote tekst meer in de strook, zoals Rusty: twee getallen).

## 2. Schuiven: JA, maar alleen omhoog en omlaag, en pas als er een derde verdieping is

Advies: **ja**, met het muiswiel boven het hol, verticaal, en alleen als het hol dieper is dan de strook laat zien. Niet horizontaal: de strook is al het hele scherm breed.

Waarom:
- Fallout Shelter en Project Highrise verslaven door "getting taller and taller" (DERDEN, reviews in de lat). Bij 2 verdiepingen is het hol op; groeien kan alleen in de diepte, dus moet je kunnen schuiven.
- Rusty biedt zoomen als keuze omdat klachten beide kanten op gaan ("too big on the screen" en "larger window mode", GEZIEN in de lat). Schuiven met het wiel is onze versie: de strook blijft laag, het hol mag groot worden.
- Het muiswiel pakt nooit een toets van het werk. Of het aankomt zonder focus is een GOK: op Windows 10 en 11 gaat het wiel naar het venster onder de muis zolang "Scroll inactive windows" aan staat (standaard aan); staat die uit, dan komt het niet aan (Daan #390). Test in de proef. Terugval: een klein pijltje omhoog en omlaag van 7 spelpx op de rechterrand van het hol, dat je aanklikt.
- De Height-instelling gaat niet meer alles vergroten maar laat meer verdiepingen zien (zie de regel voor de maat in punt 1): op 216 spelpx zie je tuin en 4 verdiepingen. Wie meer ruimte geeft, krijgt meer hol, geen grotere Gloop. Dat is precies wat Thijs vroeg.

Regels: een nieuwe verdieping komt vrij bij een aantal hoeden op de toren (onze "bewoners", zoals Fallout Shelter met bewoners). Na 10 s zonder muis schuift het beeld zacht terug naar de verdieping waar het meest gebeurt. In de proef: 2 verdiepingen plus een derde om het schuiven te voelen.

## 3. Gloop zelf laten lopen: klikken om te lopen, plus een besturen-stand

Keuze: **klikken om te lopen is de standaard**: klik ergens in het hol en Gloop loopt erheen (via de ladders), klik op een ding en hij doet het (val zetten, held opeten, oogsten in de tuin). WASD alleen in een **besturen-stand**. **Die zet je aan met een stuurknop, niet met een klik op Gloop** (Daan #390 M1: een klik op Gloop opent het kaartje, en dat is de kern van het spel en de eerste minuut, `kern/eerste_minuut.gd` r. 39, `kern/kaartje.gd` r. 289). De stuurknop is een klein vierkant van 9 spelpx met vier pijltjes op het bord rechts, naast goud; hetzelfde staat als "Steer Gloop (WASD)" in het menu van het systeemvak. Klik op de stuurknop, dan pakt het spel de focus en krijgt de strook een gouden rand van 1 spelpx; WASD of pijltjes lopen, W of S op een ladder klimt. Stopt vanzelf bij Esc, bij een klik buiten het hol, of na 10 s zonder toets; dan valt de focus terug.

Waarom: het spel mag nooit toetsen van het werk pakken (het venster heeft nu WS_EX_NOACTIVATE en no_focus, lat punt 2). Bij 61 bureaubladspellen doet niemand WASD (GEZIEN, Afkijker); klikken past bij het genre en werkt zonder focus. Thijs vroeg wel om WASD, dus die krijgt hij, maar alleen als hij er zelf om klikt, met een zichtbaar teken, en met een vaste uitweg.

### Waar je klikt om te kopen en te groeien (Daan #390 M2)

Gloop loopt nu rond en is 20 px hoog; een bewegend doel mag niet de enige knop zijn. Daarom:
1. **Vaste plek:** de troon met de goudberg op verdieping 2 staat altijd stil. Klik daarop opent het kaartje (kopen, groeien), ook als Gloop er niet zit. Het goudgetal op het bord rechts opent hetzelfde kaartje.
2. **Gloop staat stil als je naar hem wijst:** hangt de muis binnen 4 spelpx van Gloop, dan maakt hij zijn stap af en blijft staan en kijkt naar de muis, tot de muis weg is. Het klikvak is 4 spelpx ruimer dan zijn lijf. Klik op hem opent het kaartje, zoals nu. Of muisbewegingen aankomen in een venster zonder focus is een GOK (op Windows krijgt het venster onder de muis ze normaal wel); test in de proef.
3. De eerste minuut wijst naar de troon ("Click the gold to grow Gloop." concept, tekst is van Thijs), niet naar een lopende Gloop.

## 4. Gloop scharrelt zelf (tabel per plek, issue #374, les Shimeji)

Als je hem niet bestuurt, kiest Gloop elke keer als een gedraging klaar is één nieuwe uit de tabel van de plek waar hij staat, met één gewogen loting. Past niets (bijvoorbeeld een ladder weg), dan loopt hij terug naar de troon (vangnet). Na de besturen-stand pakt hij de tabel weer op op de plek waar hij staat. Wijst de muis naar hem, dan wacht de tabel (punt 3, M2). Bewegen op ±4 beelden per seconde, alleen op hele spelpx.

| plek | gedraging | gewicht | duur | daarna mag |
|---|---|---|---|---|
| troon | zitten en ademen | 4 | 6 tot 12 s | alles van troon |
| troon | munten tellen (goud wipt) | 2 | 3 s | troon, vloer |
| troon | slapen (zzz) | 2 | 10 tot 20 s | troon |
| troon | opstaan en wandelen | 2 | 0 s | vloer |
| vloer | wandelen naar een willekeurige plek op de verdieping | 4 | tot hij er is | vloer, ladder, rand |
| vloer | snuffelen aan een val (kijkt of hij scherp is) | 2 | 3 s | vloer |
| vloer | spugen (zoals nu) | 1 | 2 s | vloer |
| vloer | terug naar de troon | 2 | tot hij er is | troon |
| ladder | klimmen naar de andere verdieping | 5 | tot boven of onder | vloer, tuin |
| ladder | halverwege rondkijken | 1 | 2 s | ladder |
| rand (bij een balk) | over de rand gluren naar beneden | 2 | 2 s | vloer |
| rand | naar beneden laten ploppen (alleen boven een gat of ladder) | 1 | 1 s | vloer |
| tuin | zonnen (wordt plat en breed) | 3 | 5 tot 10 s | tuin |
| tuin | iets uit de tuin eten | 2 | 3 s | tuin |
| tuin | een held aanstaren die binnenkomt (alleen als er een is) | 4 | 2 s | tuin, ladder |
| tuin | terug naar beneden | 3 | tot bij de ladder | ladder |

Regel: een held op dezelfde verdieping binnen 40 spelpx gaat altijd voor (Gloop draait zich om en kijkt; eten doet hij alleen als hij die stap gekocht heeft, zoals nu). Gewicht en duur zijn een eerste GOK; Iris keurt het gevoel in de proef.

## 5. Retro en lag

Licht retro, zoals Thijs zei ("niet groots, hooguit een beetje"): niet alles opnieuw tekenen, maar de 3D-renders van Mila direct op de doelmaat in spelpx renderen (Gloop 20, held 16), zonder anti-aliasing, met 2 of 3 tinten per materiaal en een vast palet van ±32 kleuren (lat punt 4, les Dead Cells). Figuren bewegen alleen op hele spelpx, tegen flikkeren.

Lag: het spel tekent op 1920 x 120 en vergroot met een heel getal (Godot rekstand viewport). Olaf meet binnen één run tegen een placebo, zoals bij het palet, en schrijft de procent CPU op voor 120 px oud tegen 120 px Hol 2.0. Eis: Hol 2.0 kost niet meer CPU dan het hol nu op 96 px, terwijl er 4 keer zoveel in beeld is.

## 6. Wat dit doet met de planning (eerlijk)

Hol 2.0 is geen kleine wijziging: alle kunst opnieuw op kleine maat, een tweede verdieping met ladders, een tuin, lopen met klikken, schuiven, en Gloop met een tabel. Inschatting (GOK):
- **Speelbare proef** op een eigen tak (`hol2-proef`), met de huidige kunst verkleind en 2 nieuwe kleine figuren van Mila: ±2 tot 3 dagen. Main blijft zoals hij is.
- **Echt Hol 2.0** na een ja van Thijs op de proef: ±1,5 tot 2 weken (alle kunst, balans van goud en prijzen opnieuw voor 2 verdiepingen, eerste minuut opnieuw, keuringen).
- **Demo 18 dec: krap.** Een ja op 2 dec plus 1,5 tot 2 weken werk is 13 tot 16 dec; dan blijven 2 tot 5 dagen voor keuringen en een build (Daan #390). Zegt hij later ja, dan gaat de demo uit met het hol van nu (96 px) en komt Hol 2.0 vóór het fest (14 tot 18 jan). Er gaat dus niets verloren door de proef: main blijft uitbrengbaar.

## 7. Wie doet wat

- Olaf (issue "Hol 2.0 proef", nu #401): de proeftak met 2 verdiepingen en een derde om te schuiven, tuin, klikken om te lopen, besturen-stand via de stuurknop, stilstaan bij de muis, schuiven met terugvalpijltje, Gloop met de tabel, meting CPU, en een .exe voor Thijs.
- Mila (issue "Hol 2.0 kleine figuren", #389): Gloop op 20 px en 3 helden op 16 px met een hoed van minstens 8 px breed, direct klein gerenderd in retro (zie punt 5), plus een tegel voor tuin, wand en ladder.
- Iris speelt de proef en keurt het gevoel; Daan keurt dit blad.

## 8. Kernlus: wat je in Hol 2.0 doet (Sanne, 29 nov, bouwblad K)

Waarom nu: de proef (#401, Daan #414 ja) loopt, schuift en scharrelt, maar je kunt er niets in doen: geen bouwen, geen goud, geen doel (Olaf, 13:55). Thijs zei twee keer dat hij niet snapt wat hij moet doen (24 nov en 28 nov 10:40) en wil "er echt een spel element van maken" (28 nov 10:39). Een proef zonder doel krijgt dezelfde klacht. Deze lus maakt de proef een spelletje van 15 minuten, met wat de lat zegt dat werkt: Rusty laat je planten en oogsten en ziet je boerderij groeien, Fallout Shelter laat je kamers bouwen in de diepte en beloont naast elkaar bouwen (samensmelten), en elke nieuwe verdieping is een mijlpaal (`organisatie/lat/hats.md`, kopje Hol 2.0, DERDEN). Wat we bewust weglaten: wachten op klokken en betaalde dozen (grootste klacht over Fallout Shelter, GEZIEN in de reviews).

**De lus in één zin:** helden komen via de tuin binnen en zoeken een weg naar de schat van Gloop; jij bouwt vallen in de lege kamers, elke gevallen held geeft goud en laat zijn hoed achter, die hoed groeit in de tuin uit tot een hoedpaddenstoel die je oogst voor meer goud, en met goud bouw je meer.

| stap | wat de speler doet en ziet | getallen (GOK, Olaf zet ze vast met headless runs) |
|---|---|---|
| 1. bouwen | klik op een lege kamer (grijs vak met een stippellijn en een plusje als de muis erboven is): een klein keuzebordje met 3 dingen, elk met prijs en muntje | valluik 25, stekelput 40, tuinbed 30 (alleen in de tuin) |
| 2. vangen | een held die over een val loopt valt (valluik 50%, stekelput 80%), de val doet altijd iets zichtbaars zoals nu | goud per vangst 9 (zoals main, `kern/afloop.gd`); wie de troon haalt eet Gloop op, ook 9 |
| 3. hoed planten | de hoed van een gevangen held vliegt naar het eerste vrije tuinbed en wordt een klein knopje met de kleur van die hoed | tuinbed heeft 2 plekken; het eerste bed is er gratis bij de start |
| 4. oogsten | na de groeitijd staat er een hoedpaddenstoel met een glimmer; klik erop (of Gloop oogst hem zelf als hij in de tuin scharrelt, tabel punt 4) en het goud springt naar het bord | groeitijd 60 s, oogst 5 goud; hoed gaat daarna naar de toren van Gloop zoals nu |
| 5. samensmelten | twee dezelfde vallen naast elkaar worden één brede val met één luik over beide vakken (zoals kamers in Fallout Shelter) | brede val vangt 15 procentpunt vaker en geeft +3 goud |
| 6. dieper | bij 15 hoeden op de toren gaat verdieping 3 open: één keer een grote regel en het pijltje omlaag licht op; op 120 px schuif je erheen | verdieping 3 bij 15 hoeden, verdieping 4 bij 40 (alleen als Height 168 of 216, of door schuiven) |

**Doel op het bord (één regel, zoals Rusty twee getallen):** goud links, rechts het volgende doel in gewone woorden, bijvoorbeeld "Build a trap", "Harvest a hat", "15 hats: dig deeper". Spelerstekst is concept tot Thijs hem schrijft.

**Eerste minuut in de proef (3 stappen, dezelfde taal als main: één regel, een pijl en een gouden rand):**
1. 0 tot 5 s: "Heroes want Gloop's gold. Build a trap!" met de pijl op een lege kamer in verdieping 1 (startgoud 25, dus precies één valluik).
2. na de eerste vangst: "A hat! It grows in the garden." met de pijl op het bed.
3. als de eerste paddenstoel rijp is: "Click the hat to harvest." met de pijl erop. Daarna alleen het doel op het bord.

**Eisen (meten, niet raden):**
- Tempo: in headless runs van 15 min met een koper die altijd het goedkoopste koopt (zoals `platformen/steam/data/koop2/`): eerste koop vóór 90 s, langste stuk zonder koop of oogst onder 120 s, verdieping 3 tussen minuut 6 en 12. Minstens 8 zaden, mediaan en slechtste opschrijven.
- Nooit wachten om te wachten: er is altijd iets te kopen binnen 3 min, en oogsten kan nooit verloren gaan (een rijpe paddenstoel blijft staan).
- Focus en rust zoals de proef nu: bouwen en oogsten met één klik, geen toets nodig, geen venster dat de focus pakt; het keuzebordje sluit vanzelf na 5 s of bij een klik ernaast.
- CPU niet meer dan de proef nu, binnen één run tegen een placebo gemeten.

**Getallen zoals Olaf ze vastzette (#462, koper 12 zaden, GEZIEN in `platformen/steam/data/hol2-kernlus/LEESMIJ.md` op de tak `hol2-proef`; deze gaan voor de tabel hierboven):** valluik 20, stekelput 35, tuinbed 25; helden elke 8 tot 13 s (eerste 2 min 4 tot 7 s); een held die de schat haalt pakt 2 goud en vlucht zonder hoed (Daan #463 moet 1, zo heeft een val zin); een hoed bij volle bedden gaat meteen naar de toren (moet 3); het keuzebordje is per keuze een vak van 18 x 15 spelpx binnen de strook (moet 2); verdieping 3 bij 38 hoeden, 4 bij 80.

### 8b. Iets om te kopen na verdieping 3 (Sanne, 29 nov, na Daan #468 en Olaf #462)

Het gat (GEZIEN, koper 12 zaden, 900 s): na ±5 minuten liggen alle plekken op de route vol en loopt het goud op tot 493 tot 959 aan het eind (mediaan 698). Dan is de lus geen lus meer: je verdient, maar het doet niets. Rusty lost dit op met robots die je blijft verbeteren, Fallout Shelter met kamers die je opwaardeert naar niveau 2 en 3 (lat, kopje Hol 2.0, DERDEN). Wij nemen allebei, met wat we al hebben, dus geen nieuw soort bouwsel:

| uitgave | waar je klikt | wat je ziet | wat het doet | prijs (GOK, Olaf zet vast) |
|---|---|---|---|---|
| **val opwaarderen** | klik op een val die er al staat: hetzelfde keuzebordje, met één vak "pijl omhoog + prijs" | niveau 2 krijgt een ijzeren rand van 1 spelpx om het luik of de put, niveau 3 een gouden; bij de koop de gouden flits zoals nu | per niveau +10 procentpunt vangkans (hoogstens 95%) en +2 goud per vangst | niveau 2 is 2 keer de bouwprijs, niveau 3 is 4 keer (luik 40 en 80, stekels 70 en 140); een brede val het dubbele, want hij is twee vakken |
| **Gloop groeien** | de troon of het goudgetal (vaste plek, punt 3), dus het kaartje | Gloop wordt 2 spelpx groter (20, 22, 24, 26) en springt één keer blij | per groei +2 goud per oogst, en Gloop loopt sneller naar een rijpe hoed als hij scharrelt | 100, 200, 400; in de proef hoogstens 3 keer |

Waarom deze twee: opwaarderen geeft elke val die je al bouwde een tweede en derde leven, en je ziet het meteen aan de rand. Gloop groeien is wat het echte spel al doet ("Click Gloop to grow him.", het kaartje), dus Thijs herkent het en het past bij het weekdoel: je voelt je de baas van een monster dat groter wordt. Groter dan 26 px niet, want dan past hij niet meer goed in een verdieping van 44 px met zijn troon.

**Doel op het bord na verdieping 3:** eerst het goedkoopste wat je nog niet kunt betalen, bijvoorbeeld "Upgrade a trap: 40" of "Grow Gloop: 100" (concept, tekst is van Thijs). Eén keer bij verdieping 3 een korte regel met de pijl op een val: "Click a trap to make it stronger."

**Eisen erbij (zelfde koper, 15 min, minstens 8 zaden, mediaan en slechtste):** de koper koopt in deze volgorde: oogsten, een bed als alle bedden vol zijn, een val op een lege plek op de route, de goedkoopste opwaardering, Gloop groeien. Dan moet: (1) na minuut 5 tot minuut 15 nooit meer dan 180 s tussen twee kopen; (2) goud aan het eind mediaan onder 150; (3) verdieping 3 nog steeds tussen minuut 6 en 12 (opwaarderen vangt meer, dus misschien moet 38 omhoog); (4) de eisen van punt 8 blijven kloppen.

**Niet in de proef (later, na de ja van Thijs):** rampen die doorlopen naar de buren, reuzen, robijnen, de save van main overzetten, meer dan 3 soorten bouwsels.
