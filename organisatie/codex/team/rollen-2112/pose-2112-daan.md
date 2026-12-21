# Keuring POSE-2112, bewegende cover Click Joints Pro, ma 21 dec 2026 23:05 NL, Daan (aparte keurder)
Wat ik keurde: `organisatie/codex/winkelbeelden/pose-2112/` (Dortus-Pose.mov, Dortus-Pose.png, LEESMIJ.md), commit 0e01afeb8c
Akkoord: nee

Kort: de tekst en de opbouw zijn beter dan op onze live cover, de figuur zelf is minder. De film hoort op geen van beide winkels op plek 1. Laat de live cover staan tot de drie moet-punten klaar zijn.

Vergeleken met: onze [live cover](https://public-files.gumroad.com/g8krspw3yh9xnjuh0hbkoj30tqks) en [Cleave](https://public-files.gumroad.com/pzicqk6vp8tfimzqkzg2ef72jemg), beide met curl opgehaald en bekeken op volle maat, 390 px en 320 px. Alle 68 frames bekeken in overzichten, zeven frames van begin, midden en eind uitvergroot.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De film laat geen pose veranderen. De kop zegt "Pose your 3D prints.", maar armen en benen houden dezelfde stand. De figuur draait iets, valt uit elkaar en komt terug. | feit | hoog | frame 1, 25, 35 en 50 naast elkaar |
| 2 | De still (frame 1) laat het verkoopargument niet zien. De kogels zitten verstopt; schouderkogel, nekkogel en heupkoppeling zie je pas rond frame 25 tot 50. | feit | hoog | frame 1 naast frame 35 |
| 3 | De uit elkaar gehaalde stand staat ongeveer 0,2 seconde stil (frame 35 tot 39 van 68, bij 20 beelden per seconde). Te kort om de gewrichten te bekijken. | feit | hoog | beeldverschil per frame gemeten |
| 4 | Gezicht zonder ogen. Op 1280 px een blinde etalagepop, op 390 en 320 px een leeg vlak. De live cover en Cleave hebben wel een gezicht dat je aankijkt. | feit | hoog | n.v.t. |
| 5 | Haar en kraag: lichte trapjes langs haar en vingers, alleen bij vergroting te zien. De kraag gaat met het hoofd mee omhoog en heeft een rafelige rand; de strik blijft op de romp. | feit | hoog | frame 25 en 35 |
| 6 | Mouwen zijn hoekige turquoise blokken en de onderarm hangt aan een dun puntje. In de rokzoom zitten happen bij beide benen, ook op frame 1. | feit | hoog | PNG op volle maat |
| 7 | Rond frame 25 tot 50 lopen de twee oranje schenen in elkaar over. Dat is overlap in beeld; dat de delen echt door elkaar snijden zag ik niet. | feit / vermoeden | hoog / midden | render vanaf de zijkant |
| 8 | Lus: het laatste en eerste frame sluiten netjes aan, geen sprong. | feit | hoog | frame 68 naast frame 1 |
| 9 | Tekst op telefoonmaat is goed: kop, onderregel, "Blender add-on" en "Render" blijven leesbaar op 390 en 320 px. Rustiger en scherper dan de live cover. | feit | hoog | n.v.t. |
| 10 | Vierkant uit het midden gaat mis: "e your / rints." en de arm rechts valt weg. De live cover en Cleave hebben hetzelfde probleem. Op Gumroad geen blokkade: Discover, profiel en bibliotheek gebruiken een los vierkant thumbnailbeeld, en dat hebben we al ingesteld. | feit | hoog | hulppagina, `thumbnail_url` in onze paginadata |

## Techniek en winkels
| # | Bevinding | Bron |
|---|---|---|
| 1 | 1280x720, H.264 High, yuv420p, 20 beelden per seconde, 3,4 s, 68 frames, geen geluid, 376.301 bytes. | GEZIEN, ffprobe |
| 2 | Gumroad neemt PNG, JPEG, MOV en GIF als cover. De MOV mag dus, en de maat klopt met hun advies van 1280x720. | DERDEN, https://gumroad.com/help/article/60-adding-a-cover-image |
| 3 | Gumroad raadt een video op plek 1 zelf af: "We recommend using an image as your first cover". De bolletjes die tonen dat er meer beelden zijn, verdwijnen zolang een video in beeld is. Wij hebben 7 covers. | DERDEN, zelfde pagina; aantal GEZIEN in de paginadata |
| 4 | Een bezoeker ziet eerst een stilstaand beeld uit de video met een bedieningsbalk. De speler start niet vanzelf en heeft geen lus. Lukt het stilstaande beeld niet, dan is het vlak zwart. Veel bezoekers zien de beweging dus nooit. | DERDEN, broncode van Gumroad: https://github.com/antiwork/gumroad `app/javascript/utils/videoPlayer.ts`, `components/Product/Covers/Video.tsx`, `app/models/asset_preview.rb`. Niet op onze eigen pagina in een browser getest |
| 5 | Superhive: de galerij neemt alleen beelden in 2:1, 1200 px of breder; video alleen via YouTube. De MOV kan er niet in. Snijd je de PNG naar 2:1, dan valt de sokkel onderaan weg en wordt "Render" bovenaan geraakt. | GEZIEN eerder door de hoofdchat, `commercie/plaatsrij/2026-12-12-droom-winkelgalerij.md` r25; de uitsnede zelf gemaakt en bekeken |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Alle vijf teksten in beeld door `claimzinnen.json` en `claimscan.py`: 0 treffers. | feit | hoog | claimlijst A1 tot C5 |
| 2 | Geen belofte over klikken, passen, vasthouden, elk gewricht of de hele figuur in één klik. "Add hinges and ball joints" noemt geen aantal. | feit | hoog | A1, A3, A5, C3 |
| 3 | "Render" staat rechtsboven op elk frame, 36 px hoog, goed contrast (ongeveer 9,6 op 1), leesbaar op 320 px. In een vierkante uitsnede valt het weg. | feit | hoog | harde regel 5 |
| 4 | De LEESMIJ zegt eerlijk dat kleur, afstand en sokkel illustratief zijn. Er staat niet in of de getoonde stand binnen de eindstops van de gewrichten valt. | feit / open vraag | midden | C5; de maker kan de hoeken naast de Pro-uitvoer leggen |
| 5 | Blinde test GESLAAGD, twee keer plek 1. Hij woog alleen de PNG en er was maar één rechter: Mistral gaf een foutmelding. De film is dus nooit blind getest. | feit | hoog | uitslag 2026-12-21-2250 |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 6 | Letters en licht zijn netjes. Naast Cleave is het leeg: daar vult de figuur met vleugels ongeveer een derde van de breedte, met detail, een gezicht en een echte werkbank. Bij ons een smalle pop van ongeveer 17% van de breedte. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 7 | Ik snap sneller wat het doet dan bij de live cover. Ik wil de figuur alleen niet hebben, en dat gevoel geeft de live cover wel. |
| Zou Thijs er trots op zijn? | 6 | Een pop zonder ogen met happen uit de rok, terwijl de live cover dezelfde soort figuur mooi in kleur toont. |

Losse cijfers: tekst op telefoon 9, eerlijkheid 9, lus 8, figuur 5, beweging 6.

**Beter dan de live cover als eerste beeld? Nee.** Hij legt beter uit, maar maakt minder hebberig en oogt minder af. Dit wijkt af van de blinde test; die telt als toegangseis, en het formulier vraagt daarnaast minstens een 8 op elke vraag.

**Still of film op plek 1? Op beide winkels een still.** Gumroad: beeld op plek 1, beweging op plek 2. Superhive: alleen een still in 2:1.

## Moet (blokkeert akkoord)
1. **Geef de figuur haar gezicht en kleuren terug.** Render dezelfde tien onderdelen met de originele VRoid D-texturen (ogen, haar, trui, rok, kousen), zoals op de live cover. Houd de gewrichten zelf in oranje of turquoise zodat ze opvallen. Werk de happen in de rokzoom uit het zicht met een andere camerahoek of beenstand, zonder het model mooier te maken dan de Pro-uitvoer. Maak de figuur minstens een kwart van de beeldbreedte.
2. **Maak een nieuwe still voor plek 1 waarop je de gewrichten ziet.** Neem de open stand (nu rond frame 35), met schouderkogel en knie zichtbaar en de schenen los van elkaar. Lever 1920x1080 voor Gumroad en een apart opgemaakte 2400x1200 voor Superhive, met "Render" en de sokkel volledig in beeld. Daarna een nieuwe blinde test, want het beeld is anders.
3. **Zet de film niet op plek 1.** Lever hem met de nieuwe figuur als GIF voor plek 2 op Gumroad: die telt daar als beeld, dus speelt vanzelf en de bolletjes blijven. Houd de open stand minstens 1 seconde stil en laat daarna één arm of knie echt van stand veranderen, binnen de eindstops, zodat de kop klopt.

## Kan (mag later)
- Houd kop, onderregel en kleuren van de tekst: die zijn beter dan op de live cover.
- Zet in de LEESMIJ welke hoeken de getoonde stand heeft.
- Een los vierkant beeld maken als de Gumroad-thumbnail ook mee moet.

## Nakeuring kleurversie
Ma 21 dec 2026 23:20 NL, Daan. Wat ik keurde: `organisatie/codex/winkelbeelden/pose-2112-kleur/` (Gumroad.jpg 1920x1080, Superhive.jpg 2400x1200, LEESMIJ.md), commit 0fd7280078.

| Formaat | Beter voor de verkoop dan wat nu live staat? | Akkoord nu |
|---|---|---|
| Gumroad | **ja** | **nee**, nog onder de lat van 8 en de blinde test is nog niet binnen |
| Superhive | **ja** | **nee**, zelfde twee redenen |

Geen moet-punten: niets waar een koper op afhaakt en niets oneerlijks. Het nee komt alleen uit twee vaste regels van het formulier: elk cijfer onder 8 is nee, en zonder GESLAAGD is het nee. Kan-punt 1 tot 3 hieronder brengen hem volgens mij naar 8.

Vergeleken met: live Gumroad-cover (og:image vandaag met curl gezien), Cleave, en voor Superhive ons eigen bestand `2026-12-12-eerste-2x1-en-2400x1200.jpg`. Superhive gaf curl een 403, niet omzeild. Dat dit bestand daar het hoofdbeeld is, komt uit `commercie/geplaatst.md` r643 (12 dec). Bekeken op volle maat, 390 px, 320 px, vierkant en uitvergroot.

### Waarom beter dan live
- **Je ziet nu wat je koopt.** Oranje kogels bij de schouders en vorken bij de knieën vallen op 390 en 320 px meteen op. Op de live cover is het op die maat gewoon een poppetje op een bureau.
- **De figuur trekt aandacht.** Ogen kijken je aan, een arm zwaait. Met armen vult ze ongeveer 40% van de breedte op Gumroad en 35% op Superhive (eerste versie 17%).
- **De tekst is rustiger en scherper** dan de letters met dikke rand op de live cover.
- **Wat live beter doet:** de droom. Een af figuur op een echt bureau maakt hebberig, en "No Blender experience needed" staat erop. Houd dat beeld daarom als tweede in de galerij.

### Wat ik moest nakijken
| # | Vraag | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|---|
| 1 | Is het witte haar echt? | **Nee, fout in de overname.** In het bronmodel (`dortus-uitgaven/werk-droomvideo/avatar_d.glb`) is de haartextuur grijswit en hoort daar een donkerblauwe materiaalkleur overheen: baseColorFactor 0,098 / 0,141 / 0,220. Die stap is overgeslagen. De live cover heeft wel blauw haar. "Bronkleuren" in de LEESMIJ klopt dus niet voor het haar. | feit | hoog |
| 2 | Ogen | Goed. Donker roodbruin, zoals in de textuur, en zichtbaar op 390 px. | feit | hoog |
| 3 | Blauwe waas op de mouwen | Zit echt in de textuur van het model: de mouw is wit met blauw geschilderde schaduw. Geen fout, maar op volle maat oogt het als een vlek. Op de live cover zijn de mouwen in dat licht wit. | feit | hoog |
| 4 | Rok | De happen in de zoom zijn er nog en vallen in de open stand meer op. Het is de echte uitvoer en staat ook op de live cover, dus eerlijk. | feit | hoog |
| 5 | Gele vlakken op de bovenbenen | Bovenaan en bij de knie wijzen ze de verbinding aan. De lange strook langs de buitenkant is geen verbinding en leest als een verffout. | feit / oordeel | hoog / midden |
| 6 | Gewrichten of kapot? | Gewrichten. Alles staat netjes uit elkaar op de goede plek, de kleur is steeds dezelfde en de onderregel noemt "hinges and ball joints". Alleen de bovenbenen met de rok kunnen heel even kapot lijken. | oordeel | midden |
| 7 | Vierkante uitsnede | Zelfde beeld als eerst: de kop breekt af en een arm valt weg. Live en Cleave hebben dat ook. Gumroad gebruikt een los thumbnailbeeld, dus geen bezwaar. | feit | hoog |
| 8 | Eerlijkheid | Zelfde teksten als de eerste versie (toen 0 treffers), "Render" leesbaar op 320 px, geen aantal en geen belofte over passen of klikken. | feit | hoog |

### Cijfers
| Vraag | Gumroad | Superhive | Waarom |
|---|---|---|---|
| Top uit, niveau van de beste in de winkel? | 7 | 7 | Van 6 naar 7. Letters en opbouw zijn er, maar Cleave is rijker en netter afgewerkt; bij ons storen bovenbenen, mouwen en rok op volle maat. |
| Zelf kopen of bekijken? | 8 | 8 | Ik snap het in één blik en wil doorklikken. |
| Zou Thijs er trots op zijn? | 7 | 7 | Op de telefoon ja. Op volle maat ziet Thijs de verkeerde haarkleur en de strook op het been. |

Stand eerste moet-punten: 1 grotendeels klaar (gezicht en kleur terug, haar niet), 2 klaar op de blinde test na, 3 volgt met de GIF.

### Moet
Geen.

### Kan (1 tot 3 in één nieuwe render, dan verwacht ik een 8)
1. **Haarkleur:** vermenigvuldig de haartextuur met de materiaalkleur uit het model, voor de materialen HairBack_00_HAIR en Hair_00_HAIR_01. Donkerblauw haar valt weg tegen de paarse achtergrond, dus geef het een lichte rand van achteren of maak de achtergrond daar lichter. Zo is het ook dezelfde figuur als op onze andere beelden.
2. **Bovenbenen:** kleur alleen de verbinding zelf oranje. De lange strook langs de buitenkant krijgt de huidkleur.
3. **Mouwen:** meer licht van voren, zodat het wit overheerst en het blauw als schaduw leest.
4. Naast de kin zit een lichtpaarse vlek bij de kraag, alleen op volle maat te zien.
5. Superhive: "Blender add-on" zegt daar weinig, want alles is er voor Blender. "No Blender experience needed" verkoopt meer.

Een nieuwe render is een nieuw beeld en vraagt een nieuwe blinde test. Wil de hoofdchat deze versie toch al plaatsen als de lopende test GESLAAGD geeft, dan is dat een vooruitgang ten opzichte van live, maar wel een afwijking van de lat van 8. Die keuze maak ik niet.

## Nakeuring R2
Ma 21 dec 2026 23:45 NL, Daan. Wat ik keurde: `organisatie/codex/winkelbeelden/pose-2112-kleur/` Gumroad-r2.jpg en Superhive-r2.jpg (commit 00f8c7562c), Beweging-r2.gif (commit b2d9a68765).

| Onderdeel | Akkoord | Voorwaarde |
|---|---|---|
| 1. Gumroad-r2.jpg, plek 1 op Gumroad | **ja** | blinde test van R2 GESLAAGD |
| 2. Superhive-r2.jpg, plek 1 op Superhive | **ja** | blinde test van R2 GESLAAGD |
| 3. Beweging-r2.gif, plek 2 op Gumroad | **nee, zoals hij nu is** | wordt **ja** zodra hij eindeloos herhaalt met dezelfde beelden; daar is geen nieuwe keuring voor nodig |

Wordt een test NIET GESLAAGD, dan vervalt het ja voor dat formaat.

### Cijfers
| Vraag | Gumroad-r2 | Superhive-r2 | GIF nu | GIF met herhaling |
|---|---|---|---|---|
| Top uit, niveau van de beste in de winkel? | 8 | 8 | 8 | 8 |
| Zelf kopen of bekijken? | 8 | 8 | 6 | 8 |
| Zou Thijs er trots op zijn? | 8 | 8 | 7 | 8 |

De achten voor de stills zijn krap. Cleave heeft een rijkere figuur en scène; wij winnen op leesbaarheid en op meteen zien wat het product doet. Ik heb ze ook bekeken op 1005 px, de breedte waarop Gumroad een cover hoogstens toont. Daar oogt het beeld af.

### De drie punten van vorige keer
| # | Punt | Bevinding | Zekerheid |
|---|---|---|---|
| 1 | Haarkleur | Klopt: weer blauw, dezelfde figuur als op de live cover. Door het randlicht blijft het haar los van de achtergrond, ook op 320 px. | hoog |
| 2 | Bovenbenen | Klopt: de lange oranje strook is weg, alleen de verbindingen zijn oranje. Links zit bovenaan nog een klein oranje blokje. | hoog |
| 3 | Mouwen | Beter, niet weg. Lichter en meer wit, op volle maat nog een blauwe onderkant. Dat zit in de textuur van het model. | hoog |

### Nieuw stukgegaan
- **De haarspeld is bruin geworden.** Die was oranje en hoort dat te zijn: in het bronmodel heeft hij een eigen materiaal (Hair_00_HAIR_02) zonder donkerblauwe factor. De factor is dus ook over de speld gegaan. Uitvergroot lijkt het een korstje op het voorhoofd. Op 1005 px is het een klein donker vlekje, op 390 en 320 px zie je het niet. Daarom een kan-punt.
- Verder niets nieuws: tekst, "Render", rok, knieën en kogels zijn gelijk gebleven.

### De GIF
| # | Vraag | Bevinding | Zekerheid |
|---|---|---|---|
| 1 | Open stand lang genoeg? | Ja, 1,26 s stil (gemeten). Bij herhaling zie je hem elke ronde. | hoog |
| 2 | Zie je het gewricht draaien op 390 en 320 px? | Ja. De onderarm gaat van omhoog naar bijna gestrekt en terug. De oranje scharnier zelf is op die maat amper te zien, de buiging wel. De kop "Pose" klopt nu met het beeld. | hoog |
| 3 | Eenmalig of herhalen? | **Herhalen.** De GIF heeft nu geen lus. Op plek 2 staat hij buiten beeld naast de eerste cover, dus hij kan al klaar zijn voordat iemand doorklikt. Dan zie je alleen een stilstaande pop. Dat hij te vroeg start is niet in een browser getest; dat hij na één keer stopt wel gemeten. De GIF die nu al in onze Gumroad-galerij staat, herhaalt ook. | hoog / midden |
| 4 | Techniek | 1280x720, 43 beelden, 5,27 s, 948 kB. Gumroad neemt GIF als cover. | hoog |
| 5 | Overgang bij herhaling | Springt van dicht naar open. Na 1 s stilstand leest dat als een nieuwe ronde, niet als een fout. | midden |

### Moet
1. GIF: zet de lus op oneindig, zonder opnieuw te renderen: `ffmpeg -threads 2 -i Beweging-r2.gif -c copy -loop 0 Beweging-r2-lus.gif`. In mijn kladmap getest: herhaalt eindeloos, alle 43 beelden en tijden gelijk aan het origineel.

Voor de stills: geen.

### Kan
1. Haarspeld weer oranje bij de eerstvolgende render, in de stills en de GIF. Niet op wachten met plaatsen.
2. Volgorde op Gumroad: 1 Gumroad-r2, 2 de GIF met herhaling, 3 de huidige live cover ("Your avatar. In your hand."), zodat de droom vooraan blijft.
3. Superhive: "No Blender experience needed" in plaats van "Blender add-on", bij een volgende versie.
