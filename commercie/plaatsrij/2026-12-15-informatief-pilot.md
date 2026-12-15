STATUS: GEPLAND als YouTube Short wo 16 dec 16:00 NL (beste uur volgens Metricool), Metricool 469857353, versie 2 (informatief-1b.mp4, media https://dortus.com/click-joints/media/clips/informatief-1b-ball-joint-gap.mp4), AI-content ja, niet voor kinderen, alleen YouTube. Goedgekeurd door Thijs 15 dec ("prima zo, we kijken wel wat hij doet").

## Versie 2 (15 dec 18:19): precies volgens het BlenderVitals-voorbeeld
- Bestand: `commercie/filmpjes/informatief-1b/informatief-1b.mp4` (1080x1920, 30 bps, 22,2 s, H.264 + AAC, loudnorm -14 LUFS). Contactblad: `informatief-1b/contactblad.jpg` (één beeld per seconde, leg naast `voorbeeld-blendervitals/elke-seconde.jpg`).
- Beeld: schermafdrukken van het echte Blender 5.3-venster (staand, menubalk, kop, gereedschapsbalk, raster, Solid-grijs, oranje selectie), per beeld gemaakt door `opname.py`; geen render. N-paneel toont de maat: kogel 20 mm, snijbol 20,6 mm (S 1.03 = 0,3 mm rondom), bij "0.2 to 0.4" 20,4 en 20,8 mm.
- Toetsen groot en wit bovenin op het woord: Shift A, Shift D, S, muis (Boolean), H, Alt Z, R. Eén woord tegelijk, wit met zwarte rand, op whisper-tijden van de stem (`tijden.py`, `monteer.py`).
- Stem: ElevenLabs (Max, Eleven v4, gemaakt door de hoofdchat), `stem-elevenlabs-2.mp3`; stiltes ingekort en 1,06x (ffmpeg silenceremove stop_duration 0,14 en atempo 1,06, geeft stem-kort.wav). Tekst: `informatief-1b/voorlees.md`. Bij plaatsen: Altered content aan (AI-stem).
- Les en bronnen gelijk aan versie 1 (Maker's Muse 0,2 mm, Engineer3D 0,4 mm, in `informatief-1b/script.json`). Geen merknaam, geen prijs, nergens dat wij printten.
- Keuring `commercie/filmpjes/keuring/2026-12-15-informatief-1b.md`: keuring nee (8/7/7; maat niet genoemd, stilstand 7 tot 10 s, kubus uit beeld aan het eind), nakeuring **ja 8/8/8**. Kanaalvraag "zou een kijker denken dat dit hetzelfde soort kanaal is?": ja, beide keren.
- Wijkt nog af van het voorbeeld: meer Blender-UI in beeld (hele gereedschapsbalk, N-paneel), één les in plaats van drie trucs, spleet bij Alt Z dun, bol staat bij 7 tot 11 s links van het midden, eind loopt niet naadloos terug naar het begin.

Versie 1 hieronder is achterhaald.

# Informatieve pilot 1: "Why printed ball joints fuse (and how much gap they need)", 15 dec 2026

Waarom: Thijs keurde op 15 dec de geplande clips af ("ziet eruit als een ad", "ik hoor geen stem", "statisch en sloom").
Eerst afgekeken bij 19 korte video's met veel views; de formule staat in `commercie/filmpjes/formule-informatief.md`.
Dit is één pilot volgens die formule. Geen merknaam, geen product, geen prijs in beeld of stem.

## Video
- Bestand: `commercie/filmpjes/informatief-1/informatief-1.mp4` (1080x1920, 30 bps, ±30,3 s, H.264 + AAC, loudnorm met doel -14 LUFS, gemeten -16,0 LUFS integrated).
- Contactblad: `commercie/filmpjes/informatief-1/contactblad.jpg`.
- Maken: `informatief-1/maak_stem.py` (stem), `monteer.py tijdlijn` (tijden en woorden), `beelden.py` (Blender 5.3,
  Workbench), `monteer.py film` (ondertitels, chips, label Render, geluid). Script met bronnen: `informatief-1/script.json`.

## Ronde 2 (opdracht hoofdchat 15 dec ±16:45: "te abstract")
- Hook (0 tot 1,4 s): de figuur AvatarSample_G zoals Click Joints Pro hem in delen maakte (de STL's uit release
  `voorbeeldfiguur-G`; VRoid-voorbeeld, CC0, geen AI-beeld), de rechterarm oranje, een rode ring en "FUSED" op de
  schouder; de camera duikt in 1,4 s naar de schouder, daarna de doorsnede die als één stuk kantelt.
- Slot (26,3 s tot eind): dezelfde figuur met de armen langs het lijf; de rechterarm zwaait vrij om de schouder (±16 graden,
  binnen de ±20 graden die Pro voor die kogel meldt). Label Render blijft staan.
- Beeld vullen: de brede shots dichterbij; achtergrond een zacht verloop (koel boven, warm onder) in plaats van effen grijs.
- Testpennen: getallen wit op een donkere voorkant, groter, camera dichterbij.
- Geluid: heel zacht bed (A-majeur, ±-28 dB onder de stem), een zoef op elke nieuwe zin, een tik op de andere sneden.
  Alles zelf met code gemaakt in `commercie/filmpjes/geluid/geluid.py` (sinus en ruis, functies `bed_joints`, `zoef`, `tik`);
  geen muziek of geluid van een ander, dus geen rechten van derden.
- Eerlijk: de figuur in de hook zit niet echt vast; het is een tekening van de fout ("don't ever model it like this").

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
- Oordeel na ronde 1 (achterhaald): het bleef een grijs-oranje doorsnede zonder figuur.
- Ronde 2 (figuur, verloop, geluid, leesbare pennen): akkoord **nee** (7/8/7). Drie moet-punten: lege oogkassen en Render-label op het gezicht, een ruisvlek over de opening (2,4 tot 2,8 en 8,3 tot 9,4 s), hook-doorsnede lager en groter.
- Ronde 2, nakeuring: akkoord **ja** (8/8/8). Alle drie opgelost; oorzaak van de vlek was een scriptfout (kom 2,2 mm te hoog), gerepareerd en alles opnieuw gerenderd. Naast WiseFrog gelijk of beter in tempo en stem; WiseFrog is mooier van materiaal en heeft meer wow in het slot. Kan-punten: ogen effen donker (0,6 tot 0,9 s nog klein te zien), onderkant leeg bij de testpennen (5,8 tot 7,7 en 22,6 tot 26,3 s), matcap in plaats van grijs, slot 0,5 s korter.
- 15 dec 19:34 NL Roep: beschrijving aangepast via updateScheduledPost (gratis kit, fit_ball_0_20, link dortus.com/avatar/free-kit/ utm_source=yt_short_ball_fit). Nieuw Metricool-id 469949000 (uuid gelijk). getScheduledPosts GEZIEN: wo 16 dec 16:00 NL, geen concept, video, titel, AI-content ja en niet voor kinderen ongewijzigd.
- 15 dec 19:44 NL Roep: YouTube Short informatief-1b (wo 16 dec 16:00 NL) beschrijving naar 0,30 mm: "open fit_test and print both fit_ball_0_30 files", geen klikbare meetlink meer (Shorts-beschrijving). Kitzip GEZIEN: fit_test/fit_ball_0_30_A.stl en _B.stl aanwezig. Metricool-id nu 469964214 (was 469949000, uuid gelijk); getScheduledPosts GEZIEN: datum, geen concept, video, titel, AI-content ja, niet voor kinderen ongewijzigd.
