# Keuring kraag-naad, 14 dec 2026, aparte keurder (Claude, niet de bouwer)
Wat ik keurde: `git diff origin/main...HEAD` op HEAD 8abbf5263 (tak `claude/blender-kraag-naad-2`, gerebased op main
742713b74): 03188deea, b0b313c57, f56df417d, f96dcb1d0, 8abbf5263. Eerder op de oude tak ook c1b0f6090 en 3da55c326
gelezen. Code gelezen (maat.py, gewricht.py, vormen.py, eigenschappen.py, paneel.py, toetsen_kraag.py, workflow),
CI gelezen (actions.py en de annotaties van de jobs), renders van de meetruns bekeken met Read.
Akkoord: **nee**

## CI die ik zag (GEZIEN)
- e2e 49392412990 (8abbf526, tak -2): stap 7 (alle gratis toetsen, ook toetsen_kraag) groen op 4.2.23, 5.2.3, 5.3.0;
  stap 8 groen. Stap 9 rood op alle drie, alleen `[cj-zips]` "gratis zip gelijk aan de gekeurde stand": eigenschappen.py,
  gewricht.py, maat.py, paneel.py, vormen.py (precies de vijf gewijzigde bestanden; passing.py komt nu overeen met de
  GEKEURD-lijst van main, ook lokaal nagerekend met sha256). Stappen 11 tot 15 en 23 (Pro) niet gedraaid.
- e2e 49389342115 op **main** 742713b7: ook rood, los van deze tak. 4.2.23: stap 9 `[cj-betaald]` "Herstart na overlap
  met verlies._Stil als self ... AttributeError: '_Stil' object has no attribute 'properties'"; 5.2.3 en 5.3.0: stap 11
  "Geen terugval" rood. De Pro-e2e is dus nergens groen; de volumetoetsen (toetsen_een_lid 0,93, toetsen_tenen 6 %,
  rig.verloren_stuk 6 %) zijn met de kraag nooit gedraaid.
- e2e 49385274089 (c1b0f609, oude tak): stap 7 groen op alle drie, stap 9 rood op de GEKEURD-toets.
- Meetrun 49392412913 (8abbf526), D en G, Figure from rig 30 cm, Blender 5.3.0 (annotaties GEZIEN):

| | gewrichten | nek bij de kogel | vrije steel | kraag A/B graden | rand A |
|---|---|---|---|---|---|
| D-voor nek | 9 | 5,66 mm (kogel 8,5) | 14,22 mm | geen | |
| D-na nek | **8: Right shoulder overgeslagen, "joint outside the mesh"** | 6,16 mm | 2,93 mm | 35,75 / -12,25 | 1,971 mm |
| D-na linkerschouder | | 8,8 mm (was 7,06, kogel 11 was 10,5) | 3,22 (was 10,85) | 21,75 / 1,75 | 1,661 |
| G-voor schouders | 8 (nek overgeslagen: tiny ball) | 5,66 en 4,78 | 8,59 en 10,1 | geen | |
| G-na schouders | 8 (nek overgeslagen: blocked) | 6,7 en 6,7 | 3,09 en 3,09 | 11,75 / 11,75 | 1,78 en 1,9 |

- Meetrun 49385273920 (c1b0f609, voor de regel "dikste steel"): D 9 gewrichten, nek 4,35 mm (dunner), stand 30.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Met 8abbf526 verdwijnt een gewricht van D: Right shoulder "joint outside the mesh" (voor 9, na 8). De opdracht zegt: geen gewricht van D of G verdwijnt. | feit (meetrun 49392412913) | hoog | meetrun na de reparatie met 9 gewrichten bij D |
| A2 | De nek van D haalt nu de rand van A pas met kegel A 35,75 graden (en B -12,25). Die kegel loopt tot kraag_r 17,6 mm en zakt daar 17,6 x tan 35,75 = 12,7 mm onder het kogelmidden: de borst en de kraag van het shirt worden een kegel ("vulkaan"), de kraagpunten van het shirt hangen nu aan het hoofd (deel B), en rechts staat een los, dun stuk kraag. Vermoedelijk ook de oorzaak van A1 (de rechterschouder ligt ±19 mm lager). | feit (render nek-D-na-buiten en -doorsnede van run 7); oorzaak A1 vermoeden | hoog (beeld), midden (oorzaak) | render met A en B per stuk geteld (aantal losse stukken per deel), en de meetrun met KRAAG_A_MAX lager of zonder kraag op de nek |
| A3 | Wat wel werkt: vrije steel overal 2,9 tot 3,2 mm (was 8,6 tot 14,2), nek van D 6,16 mm (was 5,66), schouders dikker (D 8,8, G 6,7), opening 0,98 gebleven, Good fit, wand 1,57 tot 2,0. Doel "vrije steel ruim korter dan 8 mm" gehaald. | feit | hoog | |
| A4 | Meetkunde van de spleet klopt: top van beide kegels in het kogelmidden; B over de grens gedraaid laat tussen de kegels precies kraag - grens = MARGE_HOEK = 3 graden, ook met de ongelijke verdeling A/B (b - grens + a = 3). De toets bewijst het in de mesh (vrij tot kraag - 1, botst bij kraag + 2). | feit (nagerekend) | hoog | |
| A5 | De spleet kan toch beperken buiten kraag_r: kraag_r is de grootste huidafstand alleen op twee hoogtes bij het snijvlak (`passing.grootste_straal`, eerste treffer). Buiten kraag_r blijft het vlakke snijvlak zonder spleet en heeft A een staande wand bij kraag_r tot de kegel. Waar het lijf binnen de hoogte van de spleet breder wordt (schouders, kraag, haar) kan B daar eerder botsen dan de grens. In de oude meetrun had de nek van D stand 30 maar "Bends ±23". | vermoeden | midden | cj_buig_graden per richting van de nek en welk vlak botst (rood vlak) |
| A6 | `te_dicht` (kern) telt voor het nieuwe gewricht wel `kraag_reik` langs de as, maar niet dat de spleet zijwaarts tot kraag_r reikt (de afstand is in alle richtingen gelijk). Voor 14 dec telde naad_r = kraag_r mee; de regel is dus losser geworden terwijl de snede zijwaarts even ver gaat. Ook het oude gewricht telt aan de komkant alleen r + s, terwijl de kegel van B nu boven het vlak kan uitkomen (bij b > 0). | feit (code) / gevolg vermoeden | hoog (logica), midden (komt voor) | toets met twee kogels naast elkaar op 1,2 x kraag_r |
| A7 | `betaald/afstand.py` (Pro, scharnier naast kogel) rekent nog met naad_r + 0,4r (nu de kleine bol, 8,25 mm bij de nek van D) en aan de komkant r + s + 0,5. Met de kraag reikt de spleet 12,7 mm onder het midden (D-nek) en zijwaarts tot kraag_r. De uitleg in afstand.py ("aan de komkant ligt alleen de kom") klopt niet meer als kegel B boven het vlak ligt. | feit (code) | hoog (logica), laag (komt bij D/G niet voor) | Pro-proef scharnier op 10 mm van een kraagkogel |
| A8 | De rand van deel A wordt nu gemeten (maat.kraag_rand, en in de mesh in de toets: platte nek 1,57 mm). Goed. Maar alleen op één hoek, langs de kegel van A; dieper is de rand bij een rechte nek dikker, bij een lid dat smaller wordt onder de kraag niet. | feit / vermoeden | midden | |
| A9 | KRAAG_WINST_MM = 2 is een redelijke drempel (staaf 10 mm met kogel 5 blijft gelijk, toets_teksten groen), maar meet de winst aan de grootste huidafstand; de echte beperking is de rand van A (nu apart gemeten). Geen bezwaar meer na 8abbf526. | feit | midden | |
| A10 | kern/snede.py, kern/kogel.py en de scad volgen de kraag niet (staat eerlijk in architectuur.md). kern/tests/test_snede_pro.py blijft gelijk omdat die zijn maat uit kern.kogel haalt (geen kraag_r). Gevolg: de kern geeft nu een andere snede dan de add-on met de standaardinstelling. | feit | hoog | |
| A11 | Volumetoetsen: de spleet haalt bij de nek van D nu een wig tot 17,6 mm straal en 12,7 mm diep weg (zie A2); bij een los lid kan dat toetsen_een_lid (A+B > 0,93 x figuur) of verloren_stuk (6 %, bol 15 mm of 0,6 x lengte, kleiner dan kraag_r 17,6) raken. Niet gedraaid. | vermoeden | midden | Pro-stappen 11 tot 15 groen |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Bestaande toetsen niet aangepast; toetsen_kraag is nieuw. Verboden bestanden (naden.py, toetsen_dun.py, grof_net.py) niet geraakt. GEKEURD-lijst niet zelf bijgewerkt. | feit | hoog | tests niet aanpassen |
| B2 | De nieuwe toetsen kunnen echt falen: "kraag + 2 graden botst wel", spleet leeg (punten tellen), rand A en wand B in de mesh, vrije steel in de mesh tegen de rekensom, kraag uit tegen kraag aan. De wijziging naar "midden van het vlak" in `botst` is terecht uitgelegd. Zwak: alleen een ronde en een elliptische staaf; geen toets op een figuur met schouders of kraag (waar A1 en A2 gebeuren), geen toets dat het aantal gewrichten gelijk blijft. | feit | hoog | |
| B3 | gewricht.py 480 regels (was al 465), boven de ±400. | feit | hoog | bestanden onder ±400 |
| B4 | architectuur.md bijgewerkt voor de eerste stand; de verdeling A/B en de rand van A (8abbf526) staan alleen in de code-uitleg, controleer de regel in architectuur.md. | vermoeden | laag | architectuur bijgewerkt |
| B5 | Eerlijkheid: paneeltekst "like on a ball-jointed doll, so the joint can still bend" beweert niet dat het klikt of geprint is. KRAAG_WAND_MM als GOK gemerkt. Dummy 13 met bron. Goed. | feit | hoog | eerlijk |
| B6 | Geen persoonsgegevens gezien. | feit | hoog | |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Stand 3da55c3 (kegels 16,75/16,75): hoofd met een kort rond nekje in de kraag van het shirt, net een BJD-pop. Mooi en geloofwaardig. | dat beeld is het doel | |
| C2 | Stand 8abbf526: de kraag van het shirt is half aan het hoofd geplakt (oranje flappen onder de kin), de borst is een scherpe kegel, een los dun stuk kraag rechts. Een koper ziet dit als stuk. | kegel van A niet ver laten zakken; liever geen kraag (bolnaad) of een kleinere kraag_r tot de huid van de nek zelf dan een kegel van 35 graden door kraag en borst | midden |
| C3 | Render "doorsnede": in de oudere runs was de bovenhelft van de kom zwart; in run 7 is de kogel blauw en heel. Geen punt meer. | | |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit? | 4 | nek-D-na-buiten van run 7: kraagflappen aan het hoofd, kegelvormige borst (C2). De stand van 3da55c3 zou een 7 tot 8 zijn. |
| Zou ik het kopen op basis hiervan? | 4 | een ontbrekende rechterschouder op het voorbeeldfiguur D |
| Zou Thijs er trots op zijn? | 4 | idem |

## Moet (blokkeert akkoord)
1. **Geen gewricht van D mag verdwijnen** (A1, hoog): Right shoulder van D wordt overgeslagen met de kraag van 8abbf526. Repareer en laat de meetrun D 9 en G 8 gewrichten zien.
2. **De kegel van A mag de borst en kraag niet wegsnijden** (A2/C2, hoog): bij de nek van D zakte A naar 35,75 graden tot 17,6 mm. Kies bijvoorbeeld een lagere KRAAG_A_MAX, of val terug op de bolnaad als de rand alleen met een steile kegel lukt, of laat kraag_r de huid van de nek volgen in plaats van de grootste straal met kraag en haar. Toon het met een nieuwe render (buiten en doorsnede) en tel de losse stukken per deel.
3. **Pro-e2e moet draaien voor de kraag live gaat** (A11, hoog): stappen 11 tot 15 (geen terugval, een lid 0,93, tenen 6 %, figuurpresets, Figure from rig) zijn met de kraag nooit gedraaid; ze draaien ook op main niet groen (4.2.23 `_Stil`-fout, 5.x stap 11). Eerst main groen, dan deze tak met een bijgewerkte GEKEURD-lijst (hoofdchat) en de uitslag hier noemen.
4. **Afstandsregels volgen de kraag** (A6, A7, hoog op logica): `maat.te_dicht` zijwaarts tot kraag_r (zoals voor 14 dec) en het oude gewricht met cj_kraag_r; `betaald/afstand.py` kogel_reik/kom_reik met de reik van de spleet (kraag_reik, en zijwaarts kraag_r). Met een toets: twee kogels naast elkaar.

## Kan (mag later)
- A5: kraag_r meten over de hele hoogte van de spleet, niet alleen bij het snijvlak; en cj_buig_graden van de nek tegen de stand leggen.
- A10: kern/snede.py en de scad de kraag laten volgen, of in de kern de kraag uit zetten met een zin in de docs.
- B3: gewricht.py onder 400 regels.
- Toets op een figuur (D of een preset met schouders) die het aantal gewrichten met en zonder kraag vergelijkt.

## Over GEKEURD
De stand is **niet** gekeurd: de hoofdchat werkt de GEKEURD-lijst nog niet bij. Na de moet-punten 1, 2 en 4 een
nakeuring; daarna mag GEKEURD naar de vijf bestanden (eigenschappen, gewricht, maat, paneel, vormen) van die stand, en
moet de Pro-e2e (moet 3) groen zijn voor uitbrengen.

---

# Nakeuring moet 3 en 4 (en 1, 2), 15 dec 2026, dezelfde aparte keurder
Wat ik keurde: tak `claude/blender-kraag-naad-2`, HEAD 94488b0a9 (8343d9a, 993f541, merge 25abf70 met main ccb8b3f66).
Gelezen: diff van 993f541 (maat.spleet_afstand, spleet_van, grote_naad, te_dicht; betaald/afstand.py; toetsen_kraag.toets_afstand),
CI-annotaties en de render van meetrun 49413329240.
Akkoord: **ja**, onder de voorwaarde onderaan (Pro-stappen nakijken zodra GEKEURD is bijgewerkt, vóór uitbrengen).

## CI die ik zag (GEZIEN)
- e2e 49413329013 (94488b0a): stap 7 groen op 4.2.23, 5.2.3 en 5.3.0. Stap 9 rood op alle drie, alleen `[cj-zips]` GEKEURD:
  eigenschappen.py, gewricht.py, maat.py, paneel.py, vormen.py. Stappen 11 tot 15 en 23 overgeslagen.
- Meetrun 49413329240 (94488b0a), Figure from rig met de Pro-zip, 5.3.0:
  - D voor 9, na **9** gewrichten; G voor 8, na 8 (nek in beide overgeslagen). Moet 1 opgelost.
  - D rechterschouder: kogel 11, nek 6,66 naar 8,8 mm, vrije steel 12,11 naar 3,22, wand 1,814, kegels 20,75/2,75, rand A 1,506.
  - D linkerschouder: kogel 10,5, nek 7,06 naar 8,38, vrije steel 10,85 naar 3,19, wand 1,793, kegels 21,75/1,75, rand A 1,637.
  - G schouders: nek 5,66 en 4,78 naar 6,7 en 6,7, vrije steel 8,59 en 10,1 naar 3,09, wand 2,0, rand A 1,78 en 1,9.
  - D nek: geen kraag (terugval), 5,66 mm en vrije steel 14,22 mm, precies als op main.
- Render nek-D-na-buiten (run 9): de nek ziet er weer uit als op main (bolnaad), geen kraagflappen aan het hoofd, geen kegelvormige
  borst. Moet 2 opgelost door de terugval.

## Per moet-punt
| # | Oordeel | Zekerheid |
|---|---|---|
| 1 | Opgelost: D 9 gewrichten, G 8 (GEZIEN). | hoog |
| 2 | Opgelost: kegel A hooguit de hele kraaghoek, B nooit onder het vlak, anders bolnaad. Meetkunde blijft exact: a + b = grens + 3, dus 3 graden vrij na de grens. | hoog |
| 3 | Deels: lokaal toetsen_een_lid (Pro-zip) en toetsen_tenen 0 FOUT volgens de bouwer (niet zelf gezien); de meetrun maakt D en G met Figure from rig van de Pro-zip zonder verloren gewrichten (verloren_stuk zit in die weg, rig.py r. 516). De CI-stappen 11 tot 15 kunnen pas na GEKEURD draaien; dat is een volgorde, geen fout van de bouwer. | midden |
| 4 | Opgelost. `spleet_afstand` rekent juist (afstand tot een draaivorm = afstand in het (straal, hoogte)-vlak; driehoek (0,0), (R,-R tan a), (R,R tan b); binnen = 0). `te_dicht`: snijvlakkant en nieuw gewricht weer kraag_r + 0,4r (zoals voor 14 dec), komkant plus de eis buiten de spleet. `afstand.py`: snijvlakkant kraag_r + 0,4r, komkant minstens \|p-c\| min afstand tot de spleet. Ik heb de vier kerngevallen van `toets_afstand` nagerekend (16 mm opzij in de spleet: spleet loopt daar van -6,06 tot +0,77 mm, dus binnen; 26 mm langs de as: ver buiten). De toetsen kunnen falen (geval 1 en 3 slagen niet met de oude regel). | hoog |

## Wat de hoofdchat moet weten (eerlijk)
- **De nek van D is niet sterker geworden.** Hij valt terug op de bolnaad: 5,66 mm met 14,22 mm vrije steel, dezelfde nek die bij
  de eerste klantprint brak. Dat is het besluit van de hoofdchat (rand van A boven 1,5 mm gaat voor). Beloof de koper dus niet dat
  de nek van D nu sterker is; alleen de schouders (en elk gewricht met genoeg rand) krijgen de korte steel.
- Kern (`kern/snede.py`, `kern/kogel.py`) en de scad volgen de kraag niet (kan-punt blijft).
- Kan-punten van de eerste keuring (A5 kraag_r over de hele hoogte, gewricht.py boven 400 regels, toets op een figuur) blijven kan.

## Voorwaarde: wat de hoofdchat nakijkt na het bijwerken van GEKEURD
GEKEURD mag naar de stand van 94488b0a voor eigenschappen.py, gewricht.py, maat.py, paneel.py en vormen.py (niets anders). Daarna,
vóór uitbrengen van gratis of Pro:
1. e2e op deze tak: stap 9 groen op alle drie de versies (dus ook `[cj-betaald]` zonder fout).
2. Stappen 11 tot 15 groen op 4.2.23 (op main ccb8b3f66 groen, dus elke FOUT daar komt van de kraag).
3. Op 5.2.3 en 5.3.0: in stap 11 alleen de FOUTen die main ccb8b3f66 (run 49402310966) ook heeft (Make watertight, arm_klont);
   elke andere FOUT in 11 tot 15 blokkeert. Let vooral op toetsen_een_lid "volume A+B" (0,93), toetsen_tenen (6 %),
   en "verloren" in Figure from rig (6 %).
4. Stap 25 (beeldvergelijking): verschillen alleen op plaatjes met een kogel van meer dan ±8 mm in een breed lid (kraag); bekijk die
   plaatjes zelf met Read.
Is één hiervan rood door de kraag, dan GEKEURD terug naar de vorige stand en de bouwer repareert; dan opnieuw nakeuren.

---

# Merge main 15 dec (bouwer, 15 dec 2026 12:30)
Merge-commit 73b312f2ee: origin/main (1af97f1bd5, kogelfix gratis 0.1.13 en Pro 1.2.28: klikrand 0,98, schuif Opening,
NEK_EERST en NEK_ONDER_MM 2,5 voor Figure from rig, kies_auto met de vorm van voor 14 dec, tweede snede met rechte steel weg)
in deze tak (9815f45c27). Merge, geen rebase.

## Conflicten en oplossing
- `click_joints/maat.py`, `beste_maat`: kraag-blok (tak) en NEK_EERST-blok (main) allebei gehouden, na elkaar: eerst de
  dikste Good fit met kraag, dan (alleen in Figure from rig) NEK_EERST als de steel nog onder 3 mm zit. Met NEK_EERST kan
  dan een maat zonder kraag (bolnaad) met een dikkere steel gekozen worden; bij Place joint niet.
- `architectuur.md`: alinea "nek sterker" in de versie van main, daarna de kraag-alinea van de tak, plus één zin over het
  samengaan (kan-punt keurder).
- `berichten/hoofdchat.md`: beide regels gehouden.
- Automatisch samengevoegd zonder conflict: gewricht.py, eigenschappen.py, betaald/rig.py, e2e/toets_zips.py en de rest.

## Toetsen lokaal (GEZIEN, Windows, zips uit deze stand, Pro als 1.2.28)
- toetsen_een_lid: gratis 4.2.23, Pro 4.2.23 en Pro 5.3.0 "[cj-lid] KLAAR 0 FOUT" (kogel: volume A+B 54569 bij figuur 55282).
- toetsen_tenen (Human Base Meshes v1.4.1): Pro 4.2.23 en 5.3.0 "[cj-tenen] KLAAR 0 FOUT".
- test_achtergrond (met toetsen_kraag en toets_opening): gratis en Pro op 4.2.23 en 5.3.0 "klaar, fouten: []". Lokaal
  zonder toetsen_teksten: die gebruikt `ctypes.CDLL(None)` en dat werkt niet op Windows (de volledige run stopte daar met
  een uitzondering; mijn lokale kopie wijkt op 2 regels af, de toets zelf is niet aangepast). Onder meer: "kraag rond 24 mm:
  opening 0.980 x kogel, tussen 0,97 en 0,995", "kraag platte nek 16 x 32 mm: kegel A 22.75 + kegel B 0.75", "rand van
  deel A gemeten 1.57 mm", "vrije steel 3.20 mm", "arm 0.1: steel niet dunner dan voor 14 dec (3.35 mm, was 2.93 mm)",
  "afstand: gewricht in de spleet van een kraag heet te dicht".
- test_betaald 4.2.23: "klaar: 3 FOUT": tijdsgrens beweegproef 10.794 s tegen 10 s (drie Blenders tegelijk op de machine)
  en twee keer dezelfde `ctypes.CDLL(None)`-fout (toetsen_scharnier, toetsen_scharnier_afstand). Geen van de drie komt
  aantoonbaar van de merge; CI op Linux moet het bevestigen.
- toets_zips: alleen de bekende GEKEURD-fout (eigenschappen, gewricht, maat, paneel, vormen) en de Pro-versie (ik zette
  1.2.28 in de zip, de toets verwacht PRO_VERSIE). toets_namen: 114 namen, 0 FOUT.

## Opnieuw bekijken
`click_joints/maat.py` (beste_maat) en `architectuur.md` (r20 en r21). GEKEURD moet voor eigenschappen.py, gewricht.py,
maat.py, paneel.py en vormen.py naar de stand van deze merge (niet meer 94488b0a); daarna e2e met de voorwaarden hierboven.

# Keuring merge main in kraag-naad, 15 dec 2026, aparte keurder
Wat ik keurde: merge-commit 73b312f2ee (ouders 9815f45c27 kraag, 1af97f1bd5 main), click_joints, architectuur.md,
hoofdchat.md, en de lokale logs. Akkoord: **ja** (geen moet-punten, mits CI op Linux groen is).
- Niets van een van beide kanten verloren: de +/- regels van merge-base..kraag zijn gelijk aan main..merge, en andersom
  (gesorteerd vergeleken, click_joints). Feit, hoog.
- Kogelfix helemaal aanwezig (KLIK 0,98, NEK_ONDER_MM, NEK_EERST in try/finally in rig.py, _log_maat, Auto-tekst bij Tight,
  steel_recht weg, schuif Opening, manifest 0.1.13). Kraag helemaal aanwezig (zet_kraag, kraag_rand, kraag_profielen,
  spleet_afstand, te_dicht, betaald/afstand.py, schuif kraag). Feit, hoog.
- Oplossing in beste_maat klopt; kies_auto ("oud") en de eerste ronde raken geen van beide blokken. Feit, hoog.
- Met NEK_EERST (alleen Figure from rig) kan een maat zonder kraag gekozen worden: niet erg (geteste bolnaad, dikkere steel,
  wel langere vrije steel). Vermoeden, midden.
- Toetsuitslagen GEZIEN zoals hierboven; test_betaald-fouten komen van Windows en drukte, niet van de merge.
- Regels: geen toets aangepast, geen conflictmarkeringen, geen persoonsgegevens. maat.py 438 regels (tak al 402).
Kan: maat.py splitsen (kraag.py); tijdsgrens 10 s van test_betaald in CI in de gaten houden (twee blokken samen hooguit
24 extra snedes per kogel); in cj_pogingen laten zien of een poging een kraag had.
