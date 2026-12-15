# Keuring informatief-1b (Short kogelgewricht met speling, versie 2), 2026-12-15, keurder-informatief-1b
Wat ik keurde: `commercie/filmpjes/informatief-1b/informatief-1b.mp4` (niet gecommit), contactblad, script.json, tijdlijn.json, opname.py
Akkoord: nee

**Zou een kijker denken dat dit van hetzelfde soort kanaal is als het voorbeeld?** Ja. Echte Blender 5.3-viewport (menubalk, Object Mode, raster, gizmo), grijs Solid-model, grote witte toetsknoppen bovenin op het moment van gebruik, één woord tegelijk wit met zwarte rand, vaste plek. Naast `elke-seconde.jpg` leest het als hetzelfde genre. Verschil: wij tonen meer UI (hele werkbalk links, kop, "User Perspective"); het voorbeeld is donkerder en kaler. Dat is geen breekpunt.

Akkoord toch nee om drie moet-punten hieronder (maat klopt niet met wat je ziet, 3 s stilstand, inzoomen aan het eind).

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Formaat 1080x1920, h264 30 fps, AAC-geluid, 21,40 s (ffprobe). Binnen 15 tot 25 s. | Feit | hoog | ffprobe |
| A2 | Geluid is er: gemiddeld -16,1 dB, piek -1,5 dB; silencedetect (-35 dB, 0,4 s) vindt geen enkele stilte. Stem zonder pauzes. Klank zelf niet gehoord. | Feit | hoog | luisteren door hoofdchat |
| A3 | Ondertitel per seconde vergeleken met de whisper-tijden in tijdlijn.json: alle 22 beelden van het contactblad tonen het woord dat op dat moment klinkt (o.a. 9 s "0.2" op 8,80; 17 s "ALL" op 16,84; 20 s "ROOM" op 19,90). | Feit | hoog | tijdlijn.json naast contactblad |
| A4 | Toetsen kloppen met de stem: Shift A, Shift D, S, muis bij Boolean, H, Alt Z, R. Groot, wit, bovenin. | Feit | hoog | beelden 4,5 / 13,5 / 15,2 / 17 / 19,8 s |
| A5 | Geen intro, geen merknaam, geen prijs, eindigt op "ENJOY". | Feit | hoog | contactblad, voorlees.md |
| A6 | **Stilstand 7 tot 10 s**: vier contactbladbeelden (0.3, GAP, 0.2, 0.4) tonen dezelfde bol, alleen iets dichterbij. Eis "elke seconde verandert iets" niet gehaald; in het voorbeeld verandert de vorm elke seconde. | Feit | hoog | contactblad rij 1, beeld 8 tot 11; los beeld 9 s |
| A7 | **Vorm niet helemaal in beeld vanaf ±16 s**: bij Alt Z, "prints fused", R en ENJOY loopt de kubus links en rechts uit beeld (beelden 17, 18,6, 19,8, 21,2 s). Precies de klacht van Thijs over versie 1 ("heel erg ingezoomd"). | Feit | hoog | losse beelden 17 / 18,6 / 21,2 s |
| A8 | De beloning is nauwelijks zichtbaar: bij Alt Z (17 s) zijn de twee cirkels bijna één lijn; de spleet "all around" zie je op telefoonformaat amper. Bij R (19,8 s) draait een gladde bol, je ziet niet dat hij draait. | Feit (beeld), vermoeden (telefoon) | midden | beeld 17 s op telefoon bekijken |
| A9 | Bij 6 naar 7 s springt de bol groter in beeld (camera). Na "S, 1.03" kan een kijker denken dat de schaal dat deed. | Vermoeden | midden | contactblad beeld 7 en 8 |
| A10 | Boolean, difference: alleen een muisicoon, geen modifierpaneel of menu. Wie meedoet ziet niet waar het zit. Het voorbeeld laat elke handeling zien. | Feit | midden | beeld 13,5 s |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | **Maat klopt niet met wat je ziet.** opname.py regel 23 en 25: `primitive_uv_sphere_add(radius=1.0)`, de standaardbol van 1 m straal. De stem zegt "S 1.03, that's 0.3 mm of gap", maar dat geldt alleen voor een kogel van 20 mm doorsnede, en dat zegt of toont de video nergens. Wie het nadoet met Shift A krijgt een bol van 2 m (3 cm speling), of na export als STL in mm een kogel van 2 mm met 0,03 mm speling: die print vast. De som zelf klopt (straal 10 mm x 1,03 = 10,3 mm, dus 0,3 mm rondom), maar alleen met die maat erbij. | Feit | hoog | 5 Eerlijk, beloof niet meer dan getest |
| B2 | Bronnen voor 0,2 tot 0,4 mm staan in script.json (Maker's Muse, Engineer3D, DERDEN). "Makers use 0.2 to 0.4" is netjes als derden gebracht. | Feit | hoog | 5 Eerlijk |
| B3 | Nergens staat dat wij printten of dat het klikt. "Zero gap prints fused" is een algemene regel, geen bewering over onze print. | Feit | hoog | 5 Eerlijk, geheugen geen-printer |
| B4 | Geen merknaam, geen prijs, geen persoonsgegevens in beeld (Blender-UI toont alleen "Collection, Sphere/Cube", versie 5.3). | Feit | hoog | 2 Openbaar |
| B5 | Stem volgens voorlees.md door ElevenLabs (`stem-elevenlabs.mp3`); niet zelf gehoord. | Feit (bestand), vermoeden (klank) | midden | besluit stem 8 dec |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | 0 tot 7 s gaat lekker: lege viewport, bol ploft erin, kopie, S. Daarna 3 s praten over getallen zonder beeldverandering: daar swipet men. | Op "0.2" en "0.4" iets laten gebeuren: snijbol even naar 1.02 en 1.04 schalen met de getallen als toets of in het N-paneel, of al de kubus erbij laten ploffen. | midden |
| C2 | De clou (de spleet) is zo dun dat je hem niet ziet. | Inzoomen op de rand in Alt Z, of de snijbol even rood/oranje laten oplichten in de spleet. Wel met de hele vorm in beeld beginnen en eindigen. | klein |
| C3 | "Room to turn" toont een draaiende gladde bol: je ziet niets draaien. | Een staafje of nop op de bol (een arm), zodat R zichtbaar kantelt. | midden |
| C4 | Het voorbeeld loopt naadloos terug naar het begin; ons eind (kubus van dichtbij) sluit niet aan op de lege viewport van 0 s. | Laatste seconde terug uitzoomen naar het beginbeeld. | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Naast BlenderVitals (https://www.youtube.com/shorts/a1OIIMqWC6M, `elke-seconde.jpg`): zelfde soort beeld, scherper zelfs. Min: meer UI-rommel, vanaf 16 s te ver ingezoomd. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 7 | De eerste 7 s houden vast; 7 tot 10 s staat stil en de beloning (spleet, draaien) zie je niet. Het voorbeeld laat elke seconde de vorm groeien. |
| Zou Thijs er trots op zijn? | 7 | Grote stap ten opzichte van versie 1 en het lijkt nu echt op Blender. Maar hij zei al dat het niet zo ingezoomd moet, en de 0,3 mm klopt niet voor wie het nadoet. |

## Moet (blokkeert akkoord)
1. **Maat van de kogel erbij** (B1): zeg en toon dat het een kogel van 20 mm is (stem: "add a 20 millimeter sphere", plus in beeld de straal 10 mm in het Shift A-paneel of N-paneel), of zeg de speling als regel ("3 percent on a 20 mm ball"). Zonder dat leert de video iets dat verkeerd uitpakt.
2. **Geen stilstand 7 tot 10 s** (A6): elke seconde moet de vorm of het beeld echt veranderen, niet alleen een klein beetje camera.
3. **Vorm helemaal in beeld 16 tot 21 s** (A7): kubus niet laten uitlopen buiten beeld; camera iets terug zoals bij 13,5 en 15,2 s.

## Kan (mag later)
- Spleet zichtbaar maken bij Alt Z (C2) en draaien zichtbaar maken met een arm op de bol (C3).
- Boolean-modifier kort in beeld (A10).
- Minder UI zoals het voorbeeld: alleen een strookje menubalk, werkbalk links weg.
- Laatste seconde terug naar het beginbeeld voor de lus (C4).
- Sprong in camera bij 6 naar 7 s wegnemen, zodat "1.03" niet groot lijkt (A9).

---

# Nakeuring informatief-1b, 2026-12-15, keurder-informatief-1b
Wat ik keurde: nieuwe lokale `informatief-1b.mp4` (22,20 s, 1080x1920, geluid, geen stilte langer dan 0,4 s), nieuw contactblad, losse beelden op 1, 2,5, 7, 8, 9,5, 10,5, 16,5, 17,5, 20 en 22 s, woordtijden uit de nieuwe tijdlijn.json.
Akkoord: ja

**Kanaalvraag: nog steeds ja.** Het N-paneel (Transform, Dimensions) is gewoon Blender en past bij het genre. Toetsknoppen en woorden staan zoals in het voorbeeld (`elke-seconde.jpg`).

| Moet-punt | Opgelost? | Wat ik zag |
|---|---|---|
| 1 Maat gezegd en zichtbaar | ja | Stem: "add a sphere, 20 mm across" (woorden op 1,40 en 1,92 s). N-paneel bij 2,5 s: Dimensions 20 mm. Bij 7 s: Scale 1.030, 20,6 mm. Bij 9,5 s: 1.020, 20,4 mm. Bij 10,5 s: 1.040, 20,8 mm. Som klopt: (20,6 - 20) / 2 = 0,3 mm rondom, 0,2 en 0,4 ook. Eenheden in mm, dus wie het nadoet krijgt dezelfde getallen. |
| 2 Geen stilstand 7 tot 10 s | ja, net | Snijbol als oranje draad vanaf 6,8 s, camera draait mee, schaal en Dimensions springen op "0.2" en "0.4" mee. De bol zelf verandert weinig, de getallen en de draad wel. |
| 3 Vorm heel in beeld 16 tot 22 s | ja | Bij 16,5, 17,5, 20 en 22 s staat de hele kubus in beeld met ruimte rondom. Bij R draait de draad op de kogel zichtbaar; einde iets uitgezoomd. |

| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste? | 8 | Echte Blender, scherp, kubus en kogel helemaal in beeld; net zo leesbaar als BlenderVitals. |
| Zou ik het zelf bekijken? | 8 | Nu een echte bruikbare les (20 mm, 20,6 mm in beeld). Het midden leunt op getallen, maar elke seconde verandert er iets. |
| Zou Thijs er trots op zijn? | 8 | De drie klachten (maat, stilstand, ingezoomd) zijn weg; lijkt op Blender zelf. |

## Kan (mag later, blokkeert niet)
- Bij 0 tot 3 s staat de toets "A" over het N-paneel (Location X onleesbaar). Toetsen iets naar links, of het paneel pas na Shift A openen.
- Van 7 tot 11 s staat de bol links van het midden, omdat het N-paneel rechts in beeld staat. Het voorbeeld zet de vorm precies in het midden.
- De spleet bij Alt Z (17,5 s) is nog een dubbele lijn; even inzoomen op de rand maakt de clou sterker.
