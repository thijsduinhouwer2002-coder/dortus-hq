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
