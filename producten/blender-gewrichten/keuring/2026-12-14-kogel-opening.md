# Keuring kogelopening 0,85 naar 0,98, 14 dec 2026 17:53, aparte keurder (agent, niet de bouwer)
Wat ik keurde: niet-gecommitte wijziging in `click_joints/maat.py`, `kern/kogel.py`, `kern/tests/test_kern.py`, `e2e/hulp.py`, `levering/maak_kit.py`, `makerworld/figure_joint_generator.scad`, `architectuur.md` (git diff in de werkmap, 14 dec). Niet gekeurd: `betaald/scharnier.py`, `naden.py`, `toetsen_dun.py`, `toetsen_pro_verschoven.py` (andere agent).
Bronnen zelf gelezen met curl: steemit tara-bich "3D Printing Ball Joints", fb-library Ball Socket. Geen Blender gestart (opdracht); de e2e-gevolgen heb ik nagerekend met een los rekenmodel (arm als cilinder, zelfde formules als `maat.maten`, `passing.trechter_eind` en `passing.bodem`), niet gedraaid.

Akkoord: **nee**

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | **0,98 volgt uit de bron.** Opening = 2·sqrt(R_kom² − h²), kogel 20 mm. Zelf nagerekend: h 1 mm, speling 0: 0,995 (er makkelijk in en uit). h 2, speling 0: 0,980 (in, moeilijk eruit). h 2, speling 0,1: 0,985 ("most fitting"). h 3, speling 0,5: 0,980 (in, moeilijk eruit). h 5, speling 2: 0,980 (in). Niet in: h 3, speling 0,25: 0,967; h 3, speling 0: 0,954; h 5, speling 1,5: 0,952. Drie verschillende proeven op precies 0,980 gingen erin, alles op 0,967 of lager niet. 0,98 zit dus op de grens die nog ging, aan de strakke kant; de bron kiest zelf 0,985. | feit (rekensom), uitleg van "niet in" bij h 3 / 0,25 is afgeleid uit "0.5mm-2mm tolerances in" | hoog | Een eigen proef met de Fit test bij een koper of Jim. |
| A2 | **0,95 is niet te verdedigen**: in de bron gingen 0,952 en 0,954 er niet in. Sleuven (fb-library: vier radiale flexsneden in een losse kom met wand 1,5 tot 3 mm) geven geen getal voor de opening; de redenering van de bouwer (onze kom zit in het lijf, geen vrije ruimte achter de vingers) klopt. | feit (bron), vermoeden (sleuven in ons lijf) | hoog / midden | |
| A3 | **Houdt de kogel nog?** Bij 20 mm is 2% 0,2 mm rand per kant; bij onze kogels van 4 tot 7 mm is het 0,04 tot 0,07 mm per kant, kleiner dan wat een FDM-printer aan maatafwijking geeft (gaten vaak 0,1 tot 0,2 mm te klein). Rek in procenten schaalt mee, printfouten in mm niet: kleine kogels kunnen los zitten of toch weer te strak. De bron testte alleen 20 mm. | vermoeden | midden | Fit test of print met kogels van 5 en 12 mm. |
| A4 | **Bijwerking op de passing (belangrijkste punt).** Met een wijdere opening begint de trechter onder de klikrand bijna op de volle kogelbreedte en hoger; de wand van deel B rond de trechter wordt bij dezelfde kogel 0,4 tot 0,5 mm dunner. Rekenmodel, arm 10 mm, speling 0,2: kogel 5 mm was 25 graden Good fit (wand 1,63), wordt nu nergens Good fit (30: 0,99, 25: 1,17, 20: 1,35, alles Tight). Auto in een arm van 10 mm koos 6,0 mm (20 graden, 1,55), kiest nu 4,5 mm (20 graden, 1,52). Op arm 7 mm: geen enkele kogel meer Good fit. Op arm 20 mm: zelfde maat als voor. | vermoeden (rekenmodel, niet in Blender) | hoog (het oude model geeft precies de oude uitslagen waar de toetsen op slaagden) | e2e-run 4.2 en 5.x. |
| A5 | **Gevolg voor e2e (moet draaien voor akkoord):** `toetsen_correcties.meterscene` eist `cj_passing == "groen"` bij arm 10 mm, kogel 5 mm, speling 0,2 (regel 282) en zal volgens A4 Tight geven. `toetsen_auto.alles` eist diameter binnen 0,5 mm onder de 0,6-grens en 5,5 tot 6,5 mm (regels 34 tot 36); volgens A4 wordt het 4,5 mm. Verder te verwachten: minder gewrichten of meer "Too thin" in Figure from rig op slanke figuren (VRoid-gids 9 van 9, rig-armen 8 van 8), en `toetsen_beweeg`/`toetsen_boog` krijgen stand 30 met Tight in plaats van 25 met Good fit (die toetsen lezen de stand uit de delen, dus waarschijnlijk geen FOUT). | vermoeden | hoog voor de twee genoemde, midden voor rig | CI-log. |
| A6 | **Dun nekje:** bij dezelfde kogel en stand is de nek echt dikker (zelf nagerekend: kogel 12 mm, speling 0,2, 30 graden: 0,68 x kogel; was 0,43). Maar waar Auto of de rig door A4 een kleinere kogel kiest, blijft de nek in mm bijna gelijk: arm 10 mm, oud 6,0 mm kogel op 20 graden = nek ±3,5 mm, nieuw 4,5 mm kogel op 20 graden = nek ±3,4 mm. Juist in dunne nekken (de plek die bij Jim brak) is de winst dan klein. | vermoeden (rekenmodel) | midden | Nek in mm op de VRoid-kit 30 cm voor en na. |
| A7 | Kern, scad, maat.py en README gebruiken allemaal 0,98; `test_pro_gelijk` vergelijkt kern en Pro, beide met dezelfde OPENING, dus blijft gelijk. pytest kon ik niet draaien (geen pytest op deze laptop). | feit (code gelezen) | hoog | |
| A8 | **Fit test strip** (`betaald/testkaart.py`) roept dezelfde `click_joints.plaats` aan met Auto, staaf 20 mm, dus krijgt dezelfde kogel met 0,98 (rekenmodel: kogel 12 mm blijft Good fit). Maar de strip varieert alleen de speling (0,10 tot 0,30), en de opening hangt niet van de speling af (`open_r = OPENING * r`). Een koper bij wie de kogel er te strak in gaat, heeft dus niets aan de strip; de README zegt wel "Too tight? Print the fit test". | feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | **Toetswijziging is eerlijk van aard**: de oude eis 0,80 tot 0,90 legde precies het ontwerp vast dat bij de klant faalde; de wijziging staat in de docstring en architectuur.md als bewust en apart te keuren. Dat is een nieuwe eis, geen toets buigen. Hetzelfde voor `test_kern` (3,4 naar 3,92 = 0,98 x 4). | feit | hoog | tests niet aanpassen om te slagen |
| B2 | Maar de **ondergrens 0,95 is te ruim**: volgens de eigen bron gaat 0,95 er niet in. Zakt de code later naar 0,95, dan slaagt de toets en faalt de print weer. Beter 0,97 tot 0,99. | feit (bron) | hoog | |
| B3 | Steelmeting `stralen(a, -1.10, -1.02)`: daar is de kogel al voorbij (kogel raakt de nekcilinder bij ±−0,73r), dus het meet de nekcilinder; 64 segmenten geven ±0,1% fout, 3% marge is ruim genoeg en niet te streng. Overlapt met de nekmeting (−1,35 tot −1,05), dus "dunste plek" voegt weinig toe, maar kwaad kan het niet. De vloer 0,55 x kogel haalt de toets met kogel 5 mm net (speling 0,3: 0,57), maar faalt bij kleine kogels met grote speling (kogel 4, speling 0,3, stand 30: 0,54). Nu nergens zo getoetst; wordt een valkuil bij een nieuwe toets. | feit (rekensom) | hoog | |
| B4 | Oude opmerking in `hulp.toets_opening` (vorm v0.3-tak): "de grenzen 0,80 tot 0,90 blijven gelijk" klopt niet meer. | feit | hoog | |
| B5 | `click_joints/maat.py` heeft nu CRLF-regeleinden (in HEAD LF): de diff toont 266 regels terwijl er 9 echt veranderen. Blame weg, keuring van de echte wijziging lastig, en de gratis zip krijgt een ander bestand dan nodig. | feit | hoog | één commit, leesbaar |
| B6 | architectuur.md bijgewerkt (klikopening, scad, README, 14 dec-regel). Klein: "steel 0,66 tot 0,69 keer de kogeldiameter" geldt bij kogels vanaf ±8 mm met speling 0,2; bij 5 mm is het 0,61 tot 0,62 en met speling 0,3 0,57. | feit (rekensom) | hoog | cijfers kloppen |
| B7 | `maat.py` zit ook in de gratis extensie: deze wijziging vraagt een nieuwe gratis uitgave (extensions.blender.org) en nieuwe kits (gratis D-kit op Printables, Thangs, Cults3D, Gumroad). Niet fout, wel melden aan de hoofdchat. | feit | hoog | |
| B8 | Geen persoonsgegevens. Jim staat met naam in een codecommentaar in de openbare repo (`maat.py`: "Jim, PLA, Bambu X1C"); zijn naam als maker staat al in `commercie/antwoorden/`, maar of hij genoemd wil worden is gevraagd en nog niet beantwoord. Liever "eerste klantprint, 14 dec". | vermoeden | midden | regel 2 (voorzichtig) |
| B9 | Geen "clicks", geen "print tested", geen "we printed" in de nieuwe teksten (README-regel, scad-kop, commentaar). "click" staat alleen in de bestaande productnaam en de scad-kop "Click Joints Pro". | feit | hoog | regel 5 |
| B10 | Bestanden onder ±400 regels: maat.py 136, hulp.py 272. | feit | hoog | |

## Deel C: zou een koper het fijn vinden? (geen beeld, alleen de README-zin)
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | "a little narrower than the ball (0.98 times the ball), so it takes firm, even pressure" klopt en is eerlijk. Met 2% klopt "firm" misschien niet meer bij grote kogels; "some pressure" is veiliger. | "it takes some pressure" | klein |
| C2 | "Too tight? Print the fit test ... looser clearance" helpt niet bij een te strakke rand (A8). | Of de strip ook de opening laten variëren, of de README zeggen: "too tight to push in: reply and we'll make the kit with a wider opening". | klein (tekst) / midden (strip) |

Cijfers deel C (goed genoeg): niet van toepassing, er is geen beeld; de zin zelf is helder (8).

## Moet (blokkeert akkoord)
1. **e2e draaien en het log laten zien** (4.2 en 5.x, ten minste `test_achtergrond` met `toetsen_correcties` en `toetsen_auto`, plus een rig-toets op een slank figuur). Volgens mijn rekenmodel falen `meterscene: passing groen` en `auto: diameter 55 tot 65%`. Niet die toetsen ruimer maken; óf de code zo aanpassen dat de wand van deel B rond de trechter bij de oude kogelmaat weer Good fit haalt (bijvoorbeeld de trechter niet op de volle opening laten beginnen, of de bolnaad/trechter anders), óf een expliciet besluit (Daan of hoofdchat) dat Auto in dunne ledematen kleiner mag kiezen, met de nieuwe eis in de toets en de reden erbij.
2. Ondergrens in `hulp.toets_opening` van 0,95 naar ±0,97 (B2): de eigen bron zegt dat 0,95 er niet in gaat.
3. `maat.py` terug naar LF-regeleinden (B5), zodat de commit alleen de echte 9 regels toont.
4. Laat in `architectuur.md` zien wat de nek in mm doet op de plek waar het misging (VRoid D, 30 cm, nek en schouders), voor en na (A6). Anders weten we niet of de nek die bij Jim brak nu echt dikker is.

## Kan (mag later)
- Overweeg 0,985 (de keuze van de bron zelf) in plaats van 0,98, die op de grens zat van wat er nog in ging (A1).
- Voor kleine kogels een vaste rand in mm in plaats van procenten, of een ondergrens voor de rand per kant (A3).
- Fit test laten variëren in opening, of de README-zin bij "Too tight" aanpassen (A8, C2).
- Steelvloer 0,55 afhankelijk maken van stand en speling, of alleen voor kogels vanaf 5 mm (B3).
- Oude opmerking "0,80 tot 0,90 blijven gelijk" weghalen (B4); cijfer steel in architectuur.md preciezer (B6); Jim niet bij naam in code (B8).
- Melden aan de hoofdchat dat gratis extensie en alle kits opnieuw moeten (B7).
