# Shorts informatief-2 tot -5, 15 dec 2026 (formaat van informatief-1b)

Zelfde werkwijze als de goedgekeurde Short 1b (Thijs: "prima zo"): schermafdrukken van het echte Blender 5.3-venster per beeld (`opname.py`, gedeeld kader `informatief-2/kader.py`), grote witte toetsen bovenin op het woord, één woord tegelijk op whisper-tijden (`tijden.py`, `monteer.py`), N-paneel met de maat in beeld.
Stem: ElevenLabs (Max, Eleven v4, gemaakt door de hoofdchat), `stem-elevenlabs.mp3`; stiltes ingekort en 1,06x (`stem-kort.wav`). **Bij plaatsen: AI-stem melden** (YouTube "Altered or synthetic content" aan, TikTok AI-label aan). Niet in titel of tekst.
Geen merknaam, geen prijs, nergens dat wij printten. Geen link in de video of beschrijving. Niets in Metricool gezet.
Scripts (met bronnen per getal): `commercie/filmpjes/informatief-N/script.json`. Keuring: `commercie/filmpjes/keuring/2026-12-15-informatief-2-5-video.md`.

## informatief-2: watertight
STATUS: GEKEURD (keuring nee 7/7/7, nakeuring ja 8/8/8)
- Bestand: `commercie/filmpjes/informatief-2/informatief-2.mp4`, contactblad `informatief-2/contactblad.jpg`.
- Titel: `Is your model watertight? Check it in Blender before you print`
- Beschrijving: `Edit Mode, Select, All by Trait, Non Manifold shows every open edge. A voxel Remesh at 0.5 mm closes the shell. Menu path and terms from the Blender manual (glossary: manifold, Select All by Trait). #blender #3dprinting #b3d`
- Getallen: Suzanne 150 mm breed, voxel 0,5 mm = 300 voxels (rekensom; eigen keuze in gesloten.py). Open randen voor 42, na Remesh 0 (GEZIEN, geteld in Blender bij de opname).

## informatief-3: ball or hinge
STATUS: GEKEURD (ja 8/8/8; kanaalvraag: ja, qua ritme het dichtst bij het voorbeeld)
- Bestand: `commercie/filmpjes/informatief-3/informatief-3.mp4`, contactblad `informatief-3/contactblad.jpg`.
- Titel: `Ball joint or hinge? Lock a knee from 0 to 135 degrees in Blender`
- Beschrijving: `Knees and elbows fold in one plane, hips and shoulders turn every way. Angles from Wikipedia (Elbow: active flexion limited to 145°; Knee: flexion 120 to 150°). A Limit Rotation constraint on X keeps the hinge between 0 and 135. #blender #3dprinting #articulated`

## informatief-4: wall around a ball joint
STATUS: GEKEURD (keuring nee 7/7/7, nakeuring ja 8/8/8)
- Bestand: `commercie/filmpjes/informatief-4/informatief-4.mp4`, contactblad `informatief-4/contactblad.jpg`.
- Titel: `How thick should the wall around a printed ball joint be?`
- Beschrijving: `A 10 mm ball in an 11.6 mm cube leaves 0.8 mm of wall. Protolabs Network (Hubs) design guide: walls above 0.8 mm are printable. Aim for 1.5 mm or more; if there is no room, make the ball smaller. #blender #3dprinting #balljoint`

## informatief-5: thin pegs lying down
STATUS: GEKEURD (keuring nee 6/6/6, nakeuring ja 8/8/8; kanaalvraag: zelfde look als het voorbeeld)
- Bestand: `commercie/filmpjes/informatief-5/informatief-5.mp4`, contactblad `informatief-5/contactblad.jpg`.
- Titel: `Why thin pegs snap: print them lying down`
- Beschrijving: `Standing up, a thin peg is a stack of tiny layers. Protolabs Network (Hubs) warns that pins under 5 mm can have a weak connection to the rest of the part; Slant 3D shows pins printed horizontally. Layers drawn extra thick for clarity. #blender #3dprinting #tips`
