STATUS: VOOR THIJS (hij kijkt eerst; niets plannen in Metricool)

# Informatieve pilot 1: "Why printed ball joints fuse (and how much gap they need)", 15 dec 2026

Waarom: Thijs keurde op 15 dec de geplande clips af ("ziet eruit als een ad", "ik hoor geen stem", "statisch en sloom").
Eerst afgekeken bij 19 korte video's met veel views; de formule staat in `commercie/filmpjes/formule-informatief.md`.
Dit is één pilot volgens die formule. Geen merknaam, geen product, geen prijs in beeld of stem.

## Video
- Bestand: `commercie/filmpjes/informatief-1/informatief-1.mp4` (1080x1920, 30 bps, ±30,3 s, H.264 + AAC, stem op -14 LUFS).
- Contactblad: `commercie/filmpjes/informatief-1/contactblad.jpg`.
- Maken: `informatief-1/maak_stem.py` (stem), `monteer.py tijdlijn` (tijden en woorden), `beelden.py` (Blender 5.3,
  Workbench), `monteer.py film` (ondertitels, chips, label Render, geluid). Script met bronnen: `informatief-1/script.json`.

## Wat er gezegd wordt (Engels, Kokoro-stem af_heart, snelheid 1,06)
1. Don't ever model a printed ball joint like this.
2. With zero gap, the ball prints fused to the socket.
3. Instead, cut the socket with a sphere that's slightly bigger than the ball.
4. How much bigger? Makers use between 0.2 and 0.4 mm.
5. Printing it in place? Go to the bigger end.
6. The bottom layers of the ball print in mid-air and can stick to the socket.
7. Keep the opening narrower than the ball, so it stays in.
8. Then print a quick gap test. Your printer decides, not the model.
9. Get it right, and the ball turns instead of fusing.

Bronnen voor de getallen (DERDEN, zelf uitgeschreven met whisper):
- 0,2 mm vrij en 0,15 mm vastgesmolten op zijn printer: Maker's Muse, https://www.youtube.com/watch?v=XnJBpCWf9Mc (±2:56 tot 3:10).
- 0,4 mm spleet bij een kogel die in de kom wordt geprint, "the first few layers of the ball ... will still be ever so slightly
  attached to the bottom of the socket": Engineer3D, https://www.youtube.com/watch?v=9vAkUrdSFvo (±1:34 tot 1:50).

## Eerlijkheid
- Elk beeld is een render uit Blender en draagt het label Render. Geen print getoond, nergens "we printed" of "it clicks".
- Shot 6 tekent wat Engineer3D beschrijft: de onderste lagen hangen in de lucht en kunnen aan de kom blijven zitten (ook bij 0,4 mm "ever so slightly attached"); daarom staat er bij 0,4 mm "more room", niet "free".
- Het vastgesmolten gewricht (begin) en het vrij draaiende gewricht (eind) zijn tekeningen in Blender, geen print.
- **AI-stem:** Kokoro-82M (Apache 2.0). Bij plaatsen melden als AI: YouTube Studio "Altered or synthetic content" aan,
  TikTok het AI-label aan. Niet in titel of tekst (besluit 19 nov / 24 nov).
- Geen AI-beelden, geen personen.

## Voorstel voor plaatsen (pas na een ja van Thijs)
- Titel (YouTube Shorts): `Why printed ball joints fuse (and how much gap they need)`
- Beschrijving: `Gap numbers from makers who test this: Maker's Muse (0.2 mm free on his printer) and Engineer3D (0.4 mm for print-in-place). Print a gap test on your own printer first. #3dprinting #blender #balljoint`
- Geen link in de video. De link naar de add-on staat al in het profiel van het kanaal.
- Meten: views, kijkduur en "viewed vs swiped away" na 48 uur, naast de oude clips.

## Keuring
Volledig: `commercie/filmpjes/keuring/2026-12-15-informatief-pilot.md` (aparte keurder, keuring en de ene nakeuring).
- Keuring: akkoord **nee** (5/5/5). Vier moet-punten: fout niet zichtbaar in de hook, niets beweegt, zin 6 strenger dan de bron, ondertitel 2 tot 22 px te ver rechts.
- Nakeuring: akkoord **nee** (7/7/7). Moet 2, 3 en 4 opgelost, moet 1 grotendeels. Nog open: (1) begin met iets herkenbaars (arm, knie of poppenheup) en zoom dan naar het gewricht; (2) het onderwerp op 0 tot 2,8 s groter, zodat de onderste derde niet leeg is.
- Na de nakeuring zelf nog gedaan, **niet meer gekeurd**: hook 0 tot 2,8 s ingezoomd en hoger in beeld (kogel en rode lijn vullen nu het midden, de ondertitel staat eronder), en het eindshot zwaait 13 graden in plaats van 20, zodat de hals niet door de rand van de kom gaat (kan-punt). Moet 1 uit de nakeuring (iets herkenbaars eerst) is **niet** gedaan.
- Oordeel voor Thijs: stem, tempo, geen merk en getallen met bron zijn in orde. Het blijft een grijs-oranje doorsnede zonder figuur; dat is het zwakke punt.
