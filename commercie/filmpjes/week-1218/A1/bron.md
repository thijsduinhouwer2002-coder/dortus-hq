# A1: bron

**Model:** VRoid AvatarSample_D (CC0, VRoid Studio sample model, DERDEN: https://opengameart.org/content/vroid-studio-cc0-models)

**Hoe opgenomen (GEZIEN, 17 dec 2026):**
- Blender 5.3.0, Click Joints Pro 1.2.30 (de verkochte zip). Model als glTF ingelezen, geschaald naar 300 mm hoog, Make watertight, dan Figure from rig: {'FINISHED'}, 264 s, 10 delen.
- Gewrichten volgens Pro: Left elbow / Hinge / 0–135° / preset; Right elbow / Hinge / 0–135° / preset; Left knee / Hinge / 0–135° / preset; Right knee / Hinge / 0–135° / preset; Neck / Ball / ±20° / preset; Left shoulder / Ball / ±20° / preset; Right shoulder / Ball / ±20° / preset; Left hip / Hinge / 0–56° / preset; Right hip / Hinge / 0–60° / preset.
- Ellebogen: het paneel noemt de preset 0-135, maar het gemeten bereik is 129,8 graden (opgave hoofdchat 17 dec); daarom zegt de stem "about 130" en buigt de elleboog in beeld hooguit 125 tot 128 graden. Knieën 135 (preset en bereik 135,0, GEZIEN in bouw.json).
- Beeld: echte Blender-viewport (Solid, verzadigde kleur per deel, overlays uit, geen interface), Viewport Render op 1080x1920 met doorzichtige achtergrond, in de montage op een donkere gradiënt gezet; de donkere sokkel is alleen decor. Opgenomen op 15 beelden per seconde (elk beeld twee keer), camera en bewegingen gescript (week-1218 opname_a.py in dortus-lokaal). Bewegingen blijven binnen het bereik van elk gewricht (hooguit 1 graad eronder; heupen hooguit 30 graden). Geen AI-beelden; niets geprint.
- Stem: Kokoro-82M (am_michael), AI tekst naar spraak (besluit 8 dec). Lengte 18.2 s. Ondertitels: elk woord groot op de woordtijd (faster-whisper), kop groot vanaf beeld 1.

**Stemtekst:**
1. Nine joints. Here's where they go.
2. A neck ball, so her head can tilt.
3. Two shoulder balls for the arms.
4. Two elbow hinges, about 130 degrees.
5. Two hip hinges for the legs.
6. Two knees that stop at 135.
7. Ten parts. Now she can pose.

**Keuring:** zie onder.

## Keuring
- Keuring 1 (keuring.md): afgekeurd, hook 6/10 (elleboog niet zichtbaar, schouderkogel niet te zien, hook stil).
- Opnieuw opgenomen in de huisstijl (kleur per deel, donkere gradiënt, sokkel, geen interface).
- Nakeuring (keuring-2.md): de drie moet-punten zijn opgelost, hook 7/10. Er bleef één moet-punt: 1,73 s stilstand in het elleboogshot. Dat is opgelost met een langzame inzoom van 8,4 tot 10,6 s. Gemeten met ffmpeg freezedetect (1080x1500, zonder ondertitels): geen stilstand meer langer dan 1,4 s (GEZIEN). Daarna is er niet opnieuw gekeurd; de nakeuring was de laatste.
