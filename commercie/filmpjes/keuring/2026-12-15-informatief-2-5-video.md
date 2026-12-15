# Keuring video's informatief 2 tot 5, 15 dec 2026, keurder-shorts-2-5 (aparte Claude)

# informatief-5 (dunne pen liggend, R Y 90)
Wat ik keurde: `commercie/filmpjes/informatief-5/informatief-5.mp4` (niet gecommit), `contactblad.jpg`, `script.json`, `voorlees.md`, `opname.py`, `monteer.py`, `tijdlijn.json`. Lat: `voorbeeld-blendervitals/elke-seconde.jpg` + `LEESMIJ.md` en `informatief-1b/contactblad.jpg`, alle drie met Read naast elkaar bekeken. Losse beelden uit de mp4 op 0,2 / 3 / 6 / 9,5 / 11 / 11,5 / 12,5 / 14,5 / 18,5 s met ffmpeg bekeken. Hubs "Vertical pins" en de Slant 3D-Short (oembed) met curl gelezen, 15 dec 18:00 UTC.
Akkoord: **nee**

**Zou een kijker denken dat dit hetzelfde soort kanaal is als het voorbeeld (BlenderVitals)?** Ja, wat de look betreft: echte Blender 5.3-viewport met menubalk, grijs Solid-model, raster, grote witte toetsknoppen bovenin, één woord wit met zwarte rand in het midden. Naast informatief-1b is het hetzelfde sjabloon. Nee, wat het ritme betreft: BlenderVitals laat elke seconde de vorm veranderen en doet drie trucs in 18 s; deze Short toont 10,6 s lang dezelfde staande pen terwijl de stem uitlegt, en doet daarna één truc. Het voelt meer als een uitleg met een plaatje dan als een sneltoets-Short.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | 1080x1920, 30 fps, AAC mono 48 kHz, 18,60 s (ffprobe). Stem `stem-kort.wav` 18,56 s, ElevenLabs-bron 22,20 s (pauzes eruit). silencedetect (-40 dB, 0,25 s): geen stilte. | feit | hoog | ffprobe |
| A2 | Geluid: mean -15,8 dB, max -1,5 dB (volumedetect); geïntegreerd -16,2 LUFS (ebur128), terwijl monteer.py op -14 mikt. Stem zelf niet gehoord. | feit | hoog | luisteren door hoofdchat |
| A3 | Woorden op de stem: alle 19 contactbladbeelden tonen het woord dat volgens tijdlijn.json op dat moment klinkt (o.a. 3 s ACROSS op 2,92; 12 s 90 op 11,36; 18 s ENJOY op 17,98). | feit | hoog | tijdlijn.json naast contactblad |
| A4 | **De getallen 5 en 3 komen nooit in beeld.** In tijdlijn.json hebben "5" en "mm," dezelfde tijd (5,76), net als "3" en "mm" (16,46). monteer.py toont steeds het laatste woord, dus je ziet 1,4 s "MM" en 0,7 s "MM", nooit "5" of "3". Precies de twee getallen waar het om draait. | feit | hoog | contactblad 6, 7 en 17 s: "MM" |
| A5 | **10,6 s geen vormverandering.** Van 0 tot 10,64 s staat dezelfde pen rechtop; alleen de camera schuift iets, het zijpaneel springt aan op 5,6 s en de rode ring komt op 9,1 s. In het voorbeeld verandert de vorm elke seconde; in de keuring van 1b werd 3 s stilstand al afgekeurd (A6 daar). | feit | hoog | contactblad rij 1, beelden 0 tot 10 |
| A6 | Eén truc (R Y 90) in 18,6 s, en die duurt ±1 s. Het voorbeeld: drie trucs van ±5 s. | feit | hoog | LEESMIJ formule regel 6 |
| A7 | Toetsen: R en Y verschijnen op 10,59 s en blijven tot 13,78 s, goed. Maar 9 en 0 worden nergens als toets getoond, alleen als woord "90". Wie het nadoet ziet niet dat je 9 0 typt. | feit | hoog | beeld 11,5 en 12,5 s |
| A8 | Na het kantelen staat het deel klein links in beeld met veel leeg grijs eromheen (beeld 12,5 en 18,5 s); het model beslaat ±40% van de breedte. Formule: groot in het midden, helemaal in beeld. | feit | midden | beeld 12,5 / 18,5 s |
| A9 | Eind (liggend) sluit niet aan op het begin (staand), dus geen naadloze lus. | feit | hoog | beeld 0,2 en 18,5 s |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Hubs, deel "Vertical pins" (curl): "Smaller diameter pins (less than 5mm diameter) can be made up of only perimeter prints with no infill. This creates a discontinuity between the rest of the print and the pin, resulting in a weak connection susceptible to breaking." De stem "Under 5 mm, guides warn a peg has a weak joint to the part, and can snap off." past daarbij, en de rode ring zit nu op de voet van de pen. M5.1 en M5.2 uit de scriptkeuring zijn opgelost. | feit | hoog | 5 |
| B2 | "guides" (meervoud) rust op één gids (Hubs); Slant 3D zegt liggend is beter, niet dat het breekt. Klein. | feit | hoog | 5 (Kan) |
| B3 | Slant 3D-bron bestaat: oembed geeft "Why printing 3D pins horizontally works better", Slant 3D. "3 mm" = `NEK_MIN_MM = 3.0` in `click_joints/maat.py` regel 43, eigen regel, gebracht als "Keep pegs at least", goed. Pen in beeld is 3 x 3 x 10 mm (zijpaneel op 9,5 s) en dus onder 5 mm, klopt. | feit | hoog | 5 |
| B4 | **Laagjes overdreven dik**: opname.py tekent platen van 0,3 mm met 0,1 mm groef, elke 0,4 mm. 0,4 mm is een bestaande (grove) laaghoogte, alleen de groeven zijn dieper dan echt. Er wordt geen laaghoogte genoemd en de stem zegt "tiny discs". Eerlijk genoeg gebracht; geen bijschrift nodig. De platen staan vast in de wereld, dus na het kantelen lopen de lagen echt over de lengte van de pen, natuurkundig juist. | feit | hoog | 5 (in orde) |
| B5 | **De liggende pen hangt in de lucht.** Na R Y 90 staat het blok op zijn kant (onderkant op 0, opname.py `blok.location = (0, 0, 0.4 * a)`); de pen zit op 4 mm hoogte, de onderkant van de pen dus ±2,5 mm boven het bed, 10 mm vrij uitstekend (beeld 14,5 s). Zo geprint heeft die pen support nodig of hij zakt door. Een kijker die print ziet dat meteen; het beeld belooft een werkwijze die zo niet zonder meer lukt. | feit (geometrie), vermoeden (uitkomst print) | hoog / midden | 5 Beloof niet meer dan getest |
| B6 | Geen merknaam, geen prijs, geen "we printed", geen AI-beeld. UI toont alleen "Collection, Part/Peg" en versie 5.3. | feit | hoog | 2, 5 |

## Deel C: zou een kijker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | De eerste 10 s zijn praten over een stilstaand model; dat is waar een Short-kijker wegveegt. Het voorbeeld laat in die tijd al twee trucs zien. | de uitleg korter (zin 2 en 3 samen ±5 s) en in die tijd iets laten gebeuren: inzoomen op één laagje dat oplicht, de ring die rood knippert op "snap" | midden |
| C2 | De beloning (lijnen lopen nu over de pen) is wel goed te zien op 14,5 s, maar klein en links in beeld. | camera dichter op de liggende pen, pen groot in het midden | klein |
| C3 | Na R Y 90 gebeurt er 5 s niets meer met de vorm. | iets laten zien: bv. de pen een andere dikte geven (S) bij "at least 3 mm", met 3 mm in het zijpaneel | midden |
| C4 | Geen klein logo onderin (formule regel 7); 1b heeft het ook niet. | bij alle Shorts gelijk trekken | klein |

| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste? | 6 | Look gelijk aan 1b en BlenderVitals ([a1OIIMqWC6M](https://www.youtube.com/shorts/a1OIIMqWC6M)), maar 10,6 s geen vormverandering tegen elke seconde iets nieuws daar; model klein na het kantelen. |
| Zou ik het zelf bekijken op basis van dit? | 6 | Het onderwerp is goed (Slant 3D haalde er 22.958 views mee), maar de truc komt pas na 10,6 s. |
| Zou Thijs er trots op zijn? | 6 | Een printer ziet de zwevende pen en de getallen 5 en 3 staan nooit in beeld. |

## Moet (blokkeert akkoord)
- **M5.3 (A4)** De getallen in beeld: "5 MM" en "3 MM" als één ondertitel tonen (of "5" en "3" eerst). Nu ziet niemand ooit 5 of 3.
- **M5.4 (A5, A6)** Stilstand 0 tot 10,6 s weg: in die tijd moet het beeld minstens elke 2 s iets anders laten zien (bv. zin 1 tot 3 inkorten zodat R Y 90 voor 6 s valt, of laagjes en ring in stappen laten verschijnen). Doel zoals het voorbeeld: elke seconde verandert er iets.
- **M5.5 (B5)** De liggende pen mag niet in de lucht hangen zonder dat te zeggen. Of het model zo maken dat de pen op het bed ligt (bv. pen aan de rand van het blok, zodat hij na kantelen het bed raakt), of de stem eerlijk laten zijn ("lay the part on its side, with support under the peg"). Liefst het eerste.
- **M5.6 (A7)** Toetsen 9 en 0 tonen bij "90", zoals R en Y.

## Kan (mag later)
- K5.1 (A8, C2) Camera na het kantelen dichterbij; deel groot in het midden.
- K5.2 (B2) "guides warn" wordt "design guides warn" of "one guide warns"; nu één bron.
- K5.3 (A2) Loudnorm haalt -16,2 in plaats van -14 LUFS; nakijken of dat bij 1b ook zo is, dan maakt het niet uit.
- K5.4 (A9) Eind terug laten lopen naar de staande pen voor een lus.
- K5.5 (C4) Klein logo onderin, bij alle Shorts tegelijk.

## Nakeuring informatief-5 (alleen de Moet-punten), 15 dec ±19:15, keurder-shorts-2-5
Wat ik keurde: nieuwe `informatief-5.mp4` (18,60 s, -16,2 LUFS) en `contactblad.jpg`; losse beelden op 2,5 / 3,5 / 4,9 / 6,5 / 8 / 9,9 / 11,5 / 12,6 / 14,5 / 17 s met ffmpeg bekeken; `opname.py` regels 29 en 66 tot 68 gelezen.
Akkoord: **ja**

| Moet | Opgelost? | Bewijs |
|---|---|---|
| M5.3 getallen in beeld | ja | contactblad 6 en 7 s "5 MM", 17 s "3 MM"; los beeld 6,5 en 17 s. tijdlijn.json heeft nog steeds 5 en mm op dezelfde tijd, monteer.py voegt ze nu samen. |
| M5.4 stilstand 0 tot 10,6 s | ja | elke seconde iets anders: 2,5 s lagen bouwen op vanaf het bed, 3,5 s een stompje pen, 4,9 s schijfjes uit elkaar, 6 tot 8 s camera draait om de pen met zijpaneel 3 x 3 x 10 mm, 9 s rode ring, 10 s ring knippert. Alleen 0 tot 2,2 s (de hook) staat de pen stil, binnen de grens van 2 s plus een tel. |
| M5.5 pen in de lucht | ja | opname.py: pen op x = 2,5 mm met straal 1,5 mm, dus de rand van de pen valt gelijk met de rand van het blok (4 mm); na R Y 90 staat het blok op 0 tot 8 mm en ligt die rand op z = 0. Beeld 12,6 en 14,5 s: onderkant pen en blok op één lijn op het bed. |
| M5.6 toetsen 9 en 0 | ja | beeld 11,5 / 12,6 s: R Y bovenin, 9 0 eronder, net als Shift Z in het voorbeeld. |

Nieuw gezien, geen Moet: na het kantelen staat de vorm van ±14 tot 18,6 s stil (alleen camera en zijpaneel); het deel staat nog steeds klein links in beeld. Blijft Kan (K5.1, C3). Geluid nog -16,2 LUFS (K5.3).

| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste? | 8 | naast elke-seconde.jpg en 1b: zelfde look, nu ook elke seconde beweging tot 14 s, toetsen compleet. Eén truc in plaats van drie, en het staartje staat stil. |
| Zou ik het zelf bekijken op basis van dit? | 8 | hook en beeld van de bouwende laagjes trekken; de getallen staan nu in beeld. |
| Zou Thijs er trots op zijn? | 8 | geen zwevende pen meer, alles met bron, lijkt op het voorbeeld. |

# informatief-2 (is je model waterdicht, Suzanne, Remesh 0,5 mm)
Wat ik keurde: `informatief-2/informatief-2.mp4` (21,30 s, 1080x1920, -16,2 LUFS, geen stilte boven 0,3 s), `contactblad.jpg`, `script.json`, `tijdlijn.json`, `opname.py`; losse beelden op 15,6 / 17,2 / 18,6 / 20,5 s. Lat: `elke-seconde.jpg` en `informatief-1b/contactblad.jpg`, naast elkaar met Read. Bronnen met curl, 15 dec ±19:30.
Akkoord: **nee**

**Zou een kijker denken dat dit hetzelfde soort kanaal is als het voorbeeld (BlenderVitals)?** Ja. Zelfde sjabloon als 1b: echte viewport, Suzanne als herkenbare vorm (zoals de kubus en het ei daar), toetsknoppen, één woord tegelijk. Verschil: het eind zoomt zo ver in dat je de vorm kwijt bent, dat doet het voorbeeld nooit.

## Deel A
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Woorden op de stem: contactblad 0 tot 21 s klopt met tijdlijn.json. Getallen staan in beeld: "0.5 MM" (11 tot 12 s), "150 MM" (14 s), "300" (15,6 s). | feit | hoog | contactblad, beeld 15,6 s |
| A2 | Toetsen: Tab, muis bij Select, muis bij Remesh, Ctrl A en muis. Ctrl A in Object Mode opent Object ‣ Apply; daar zit Visual Geometry to Mesh (docs.blender.org, apply, curl), dus Ctrl A plus klik is een echte weg. Het menu zelf zie je niet. | feit | hoog | beeld 17,2 s |
| A3 | **"Check again: nothing lights up" (17 tot 19 s) is niet te zien.** Contactblad 17 en 18 s en los beeld 18,6 s: zo ver ingezoomd dat alleen een stukje gaas beeld vult; je kunt niet zien dat er nergens oranje meer is. Op 19 s ("WATERTIGHT") is het een vlak grijs stuk wang. Dezelfde fout als A7 bij 1b (vorm niet in beeld). Op 20,5 s staat de hele kop weer goed. | feit | hoog | contactblad 17 tot 19 s |
| A4 | 6,2 tot 9,3 s ("edge, hole, closed, shells"): zelfde ingezoomde kop, alleen de camera draait iets. Rond de grens van 2 s. | feit | midden | contactblad 6 tot 9 s |
| A5 | 12 tot 15 s: het geremeshte gaas is zwart en druk (draadmodel op 300 voxels); op een telefoon één donkere vlek. | vermoeden | midden | op telefoon kijken |
| A6 | Remesh-paneel en Apply-menu nooit in beeld, alleen een muis. Zelfde als 1b (Boolean met muis), die Thijs goedkeurde. | feit | hoog | |

## Deel B
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | docs.blender.org all_by_trait (curl): "Mode: Edit Mode, Menu: Select ‣ Select All by Trait ‣ Non Manifold". Klopt met de stem en Tab. | feit | hoog | 5 |
| B2 | 150 mm: N-paneel op 15,6 s toont X 150 mm, Y 93,1 mm, Z 108 mm, schaal 1,000. opname.py: voxel_size 0,05 eenheden bij 1 eenheid = 10 mm, dus 0,5 mm; 150 / 0,5 = 300. Klopt. "This head is 150 mm wide" klopt met X. | feit | hoog | 5 |
| B3 | 42 open randen voor en 0 na: opname.py telt het en schrijft "GEZIEN open randen voor ... na remesh" in de log. De log zelf heb ik niet gezien; het getal 42 komt niet in stem of beeld, dus geen risico. "nothing lights up" rust op die 0. | feit (code), vermoeden (uitkomst) | midden | 5 |
| B4 | "Every orange edge is a hole": bij Suzanne zijn de niet-manifold randen de open randen rond de ogen; in het algemeen kan non-manifold ook iets anders zijn (randen met drie vlakken). Voor dit model klopt het. | feit | midden | 5 (Kan) |
| B5 | Geen merk, prijs, "we printed". Script zegt niet dat een slicer weigert. | feit | hoog | 2, 5 |

## Deel C
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | De sterkste tel (oranje randen rond de ogen) is goed te zien op 5 tot 9 s. | | |
| C2 | De beloning (niets meer oranje) ontbreekt, juist dat moet de kijker zien. | hele kop in Edit Mode, gaas licht, geen oranje | klein |

| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste? | 7 | naast elke-seconde.jpg: goede start, maar 17 tot 19 s is de vorm weg en 12 tot 15 s zwart gaas |
| Zou ik het zelf bekijken? | 7 | nuttige vraag, maar het bewijs aan het eind zie je niet |
| Zou Thijs er trots op zijn? | 7 | de eindtel is precies wat hij bij 1b afkeurde (te ver ingezoomd) |

## Moet
- **M2.1 (A3, C2)** 17 tot 19,9 s: hele kop in beeld, in Edit Mode, zodat je ziet dat er nergens oranje oplicht ("nothing lights up"), en bij "Watertight" de hele kop. Stem hoeft niet te veranderen.

## Kan
- K2.1 (A2) Apply-menu met Visual Geometry to Mesh even laten zien bij Ctrl A.
- K2.2 (A5) Gaas na remesh minder zwart (wireframe-overlay lager of uit in Object Mode).
- K2.3 (A4) Op "hole" één oog dichterbij of laten knipperen, zodat 6 tot 9 s niet stilstaat.

## Nakeuring informatief-2 (alleen M2.1), 15 dec ±20:00, keurder-shorts-2-5
Wat ik keurde: nieuwe `informatief-2.mp4` en `contactblad.jpg`; losse beelden op 17,3 / 18,2 / 19,5 s.
Akkoord: **ja**

| Moet | Opgelost? | Bewijs |
|---|---|---|
| M2.1 hele kop bij "Check again: nothing lights up" en "Watertight" | ja | contactblad 17 tot 20 s en losse beelden 17,3 / 18,2 / 19,5 s: de hele kop staat in beeld, in Edit Mode met dunne lichtgrijze randen en nergens oranje; op 19 s ("WATERTIGHT") de hele kop in Object Mode. Ctrl A en muis blijven bovenin. |

Blijft Kan: zwart gaas 12 tot 15 s (K2.2), Apply-menu niet in beeld (K2.1).

| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste? | 8 | naast elke-seconde.jpg en 1b: de vorm blijft nu tot het eind in beeld, de beloning (geen oranje meer) is te zien |
| Zou ik het zelf bekijken? | 8 | duidelijke vraag, fout (oranje ogen) en bewijs |
| Zou Thijs er trots op zijn? | 8 | geen inzoomfout meer, alle getallen met bron |

# informatief-3 (kogel of scharnier, Limit Rotation 0 tot 135)
Wat ik keurde: `informatief-3/informatief-3.mp4` (22,90 s, -16,1 LUFS, geen stilte), `contactblad.jpg`, `script.json`, `tijdlijn.json`, `opname.py` (regels 47 en 48); losse beelden op 3,5 / 10,3 / 12,8 / 18,5 s.
Akkoord: **ja**

**Zou een kijker denken dat dit hetzelfde soort kanaal is als het voorbeeld (BlenderVitals)?** Ja. Simpel been (bol, staaf, voet) in de viewport, R R, R X en muis als grote toetsen, elke seconde een andere stand. Het dichtst bij het voorbeeld van de drie.

## Deel A
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Woorden op de stem (contactblad naast tijdlijn.json); getallen in beeld: "145 DEGREES", "120", "150", "0", "135". | feit | hoog | contactblad |
| A2 | Elke seconde verandert de stand: R R zwaait de scheen opzij (2 tot 6 s), R X vouwt (7 tot 9 s), buigen naar 145 / 120 / 150, Limit Rotation 0 en 135, R X stopt, heup zwaait. | feit | hoog | contactblad |
| A3 | Het getal in het N-paneel loopt achter op het gesproken getal: bij "145 DEGREES" (10,3 s) staat er 134,26°, bij "150" (12,8 s) 123,39°. Wie het paneel leest ziet een ander getal dan de ondertitel. | feit | hoog | beeld 10,3 en 12,8 s |
| A4 | Bij "Elbows stop near 145" zie je een been, geen arm. | feit | hoog | contactblad 10 en 11 s |
| A5 | Limit Rotation-paneel nooit in beeld, alleen de muis (zoals 1b). | feit | hoog | |

## Deel B
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Wikipedia (curl): Elbow "Active flexion is limited to 145°"; Knee tabel "Maximum movements ... Flexion 120–150°"; Hinge_joint "permit motion only in one plane". Klopt met de stem ("near 145", "120 to 150", "folds in one plane"). | feit | hoog | 5 |
| B2 | opname.py regel 47 en 48: LIMIT_ROTATION, alleen use_limit_x, min 0, max 135°, lokaal. Klopt met "on X, from 0 to 135". Y en Z zijn niet beperkt; "never bends the wrong way" gaat over X (achteruit), dat klopt. Wie daarna R R doet kan de scheen nog opzij draaien. | feit | hoog | 5 (Kan) |
| B3 | 135 = eigen keuze (figuur.py PRESETS), past binnen 145 en 120 tot 150. Niet beweerd dat een figuur zo staat of houdt. Geen merk, prijs, v1.3-functie. | feit | hoog | 5 |

## Deel C
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Fout, eigen lichaam als bewijs, sneltoets, uitkomst: goed te volgen. Eind (heup zwaait) laat de regel zien. | | |
| C2 | Het been staat vrij klein in beeld (±25% van de breedte). | camera iets dichterbij | klein |

| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste? | 8 | naast elke-seconde.jpg: zelfde ritme (elke seconde andere stand), toetsen op tijd; model wat klein |
| Zou ik het zelf bekijken? | 8 | de zwaaiende scheen op 3 tot 5 s is een duidelijke fout die je wilt zien opgelost |
| Zou Thijs er trots op zijn? | 8 | alle getallen met bron, geen productbeeld, lijkt op 1b |

## Moet
Geen.

## Kan
- K3.1 (A3) Het been eerder op de gesproken hoek laten staan, zodat het paneel 145 toont bij "145" en 150 bij "150".
- K3.2 (B2) Ook Y en Z vastzetten in de Limit Rotation (0 tot 0), dan is het echt een scharnier; stem blijft kloppen.
- K3.3 (C2) Camera dichter op het been.

# informatief-4 (wand rond de kogel, 0,8 tegen 1,5 mm)
Wat ik keurde: `informatief-4/informatief-4.mp4` (20,20 s, -16,3 LUFS, geen stilte), `contactblad.jpg`, `script.json`, `tijdlijn.json`; losse beelden op 9,5 en 11,2 s.
Akkoord: **nee**

**Zou een kijker denken dat dit hetzelfde soort kanaal is als het voorbeeld (BlenderVitals)?** Ja qua look (kogel in een kubus, Alt Z, S, maten in het N-paneel). Qua ritme minder: van ±4 tot 9 s blijft hetzelfde beeld staan terwijl de stem getallen opnoemt.

## Deel A
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Woorden op de stem; getallen in beeld: "10 MM", "11.6", "1.5", "8 MM". "0.8" en "1.8" vallen tussen de beelden (6,14 en 18,2 s), los niet nagekeken. | feit | midden | beeld 6,2 en 18,3 s |
| A2 | N-paneel klopt met de stem: bal 10 mm, kubus 11,6 x 11,6 x 9 mm; bij "1.5" kubus 13 x 13 mm (schaal 1,121); na "No room?" weer 11,6; na S 0,8 bal 8 mm (schaal 0,800). | feit | hoog | beeld 11,2 s, contactblad 11 tot 18 s |
| A3 | **Stilstand ±4 tot 9 s**: contactblad 4 tot 8 s (10 MM, 11.6, 11.6, OF, DESIGN) toont vijf keer bijna hetzelfde beeld; alleen de selectie wisselt van bal naar kubus. Dezelfde fout als M5.4. | feit | hoog | contactblad rij 1, beeld 4 tot 8 |
| A4 | **De wand van 0,8 mm zie je nergens.** Waar de stem "0.8 mm of wall" en "the thinnest printable wall" zegt, zie je een bal in een kubus van bovenaf, en op 9 tot 10 s zo ver ingezoomd dat de bal het beeld vult en de kubusrand half buiten beeld valt (los beeld 9,5 s). Het verschil tussen 0,8 en 1,8 mm, de kern van de Short, is niet te zien. | feit | hoog | beeld 9,5 s |
| A5 | Eind (19 s, "ENJOY") springt naar een kleine kubus ver weg. | feit | hoog | contactblad 19 s |

## Deel B
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Hubs key-design (curl): "All 3D printers can successfully print components with wall thicknesses greater than 0.8 mm." Stem: "Design guides call that the thinnest printable wall." Past (M4.1 uit de scriptkeuring is opgelost). "Design guides" is meervoud op één bron. | feit | hoog | 5 (Kan) |
| B2 | 1,5 mm = eigen grens (passing.py GRENS_ORANJE_MM), gebracht als "Aim for"; kleinere kogel = eigen werkwijze (KAART #953, #1137). Rekensommen (11,6 - 10) / 2 = 0,8 en (11,6 - 8) / 2 = 1,8 kloppen en staan in het paneel. | feit | hoog | 5 |
| B3 | Geen merk, prijs, "clicks" of "we printed"; niet gezegd dat het onder 1,5 breekt. | feit | hoog | 2, 5 |

## Deel C
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Het mooiste moment (kubus groeit naar 13 mm, bal krimpt naar 8 mm) werkt, maar je ziet alleen getallen veranderen, niet de wand dikker worden. | doorsnede of bovenaanzicht in X-ray waar de wand een zichtbare rand is | midden |

| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste? | 7 | naast elke-seconde.jpg: 5 s stilstand en 2 s te ver ingezoomd |
| Zou ik het zelf bekijken? | 7 | regel is nuttig, maar je moet het paneel lezen om het te snappen |
| Zou Thijs er trots op zijn? | 7 | de kern (dunne tegen dikke wand) zie je niet |

## Moet
- **M4.1 (A3, A4)** Van ±3 tot 10,6 s de wand zelf laten zien en laten bewegen, met de hele kubus in beeld: bv. camera naar een zijaanzicht in X-ray waar de wand tussen bal en kubus als dunne rand te zien is, die rand oplicht op "0.8 mm of wall", en bij "1.5" en bij S 0,8 zichtbaar dikker wordt. Niet zo ver inzoomen dat de vorm buiten beeld valt. Stem hoeft niet te veranderen.

## Kan
- K4.1 (A5) Eindbeeld niet uitzoomen naar een klein blokje; terug naar het beginbeeld voor een lus.
- K4.2 (B1) "Design guides" rust op één gids; mag blijven (stem kan niet opnieuw).

## Nakeuring informatief-4 (alleen M4.1), 15 dec ±20:00, keurder-shorts-2-5
Wat ik keurde: nieuwe `informatief-4.mp4` en `contactblad.jpg`; losse beelden op 5 / 6,5 / 8,5 / 9,8 / 11,3 / 18,5 s.
Akkoord: **ja**

| Moet | Opgelost? | Bewijs |
|---|---|---|
| M4.1 wand zichtbaar, beweging, hele kubus in beeld | ja | vanaf 1 s zijaanzicht in X-ray; de hele kubus staat in elk beeld van 1 tot 18 s (contactblad). De wand is de grijze strook tussen de oranje kogelrand en de kubusrand: bij "0.8 MM" (6,5 s) zijn beide oranje, de strook is smal. Bij "1.5" (11,3 s) is de kubus 13 mm en de strook zichtbaar breder; na S 0,8 (18,5 s) kogel 8 mm en duidelijk de breedste strook. Van 4 tot 10 s wisselt de selectie (kogel, kubus, beide), zoomt en zwenkt de camera licht; elke 1 tot 2 s iets anders. |

Nieuw gezien, geen Moet: 4 tot 10 s blijft het rustigste stuk (zelfde aanzicht, alleen selectie en camera); de strook van 0,8 mm is op een telefoon smal. Kan: de wand zelf een kleur geven of laten oplichten. Eindbeeld zoomt nog uit (K4.1).

| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste? | 8 | naast elke-seconde.jpg: kern (dun tegen dik) nu te zien, vorm steeds helemaal in beeld; middenstuk rustiger dan het voorbeeld |
| Zou ik het zelf bekijken? | 8 | je ziet de wand groeien bij 1.5 en bij S 0,8 |
| Zou Thijs er trots op zijn? | 8 | getallen in het paneel kloppen met de stem, met bron |
