# A2: bron

**Model:** VRoid AvatarSample_E (CC0, VRoid Studio sample model, DERDEN: https://opengameart.org/content/vroid-studio-cc0-models)

**Hoe opgenomen (GEZIEN, 17 dec 2026):**
- Blender 5.3.0, Click Joints Pro 1.2.30 (de verkochte zip). Model als glTF ingelezen, geschaald naar 300 mm hoog, Make watertight, dan Figure from rig: {'FINISHED'}, 695 s, 10 delen.
- Gewrichten volgens Pro: Left elbow / Hinge / 0–135° / preset; Right elbow / Hinge / 0–135° / preset; Left knee / Hinge / 0–135° / preset; Right knee / Hinge / 0–135° / preset; Neck / Ball / ±30° / preset; Left shoulder / Ball / ±20° / preset; Right shoulder / Ball / ±25° / preset; Left hip / Hinge / 0–58° / preset; Right hip / Hinge / 0–58° / preset.
- Ellebogen: het paneel noemt de preset 0-135, maar het gemeten bereik is 129,8 graden (opgave hoofdchat 17 dec); daarom zegt de stem "about 130" en buigt de elleboog in beeld hooguit 125 tot 128 graden. Knieën 135 (preset en bereik 135,0, GEZIEN in bouw.json).
- Beeld: echte Blender-viewport (Solid, verzadigde kleur per deel, overlays uit, geen interface), Viewport Render op 1080x1920 met doorzichtige achtergrond, in de montage op een donkere gradiënt gezet; de donkere sokkel is alleen decor. Opgenomen op 15 beelden per seconde (elk beeld twee keer), camera en bewegingen gescript (week-1218 opname_a.py in dortus-lokaal). Bewegingen blijven binnen het bereik van elk gewricht (hooguit 1 graad eronder; heupen hooguit 30 graden). Geen AI-beelden; niets geprint.
- Stem: Kokoro-82M (am_michael), AI tekst naar spraak (besluit 8 dec). Lengte 17.3 s. Ondertitels: elk woord groot op de woordtijd (faster-whisper), kop groot vanaf beeld 1.

**Stemtekst:**
1. Stop cutting figures by hand.
2. This VRoid avatar is 30 centimeters tall.
3. Every big bend becomes a joint.
4. The shoulders get a ball.
5. The knees get a hinge that stops.
6. The elbows bend to about 130.
7. Ten parts. Now she poses.

**Keuring:** zie onder.

## Keuring
- Keuring 1 (keuring.md): afgekeurd, hook 5/10 (schouderkogel niet zichtbaar, "a joint at each bone", stilstaande grijze T-pose, stille hook).
- Opnieuw opgenomen in de huisstijl (kleur per deel, donkere gradiënt, sokkel, geen interface) met een nieuw script.
- Nakeuring (keuring-2.md): de vier punten uit keuring 1 zijn opgelost, hook 7/10. Er bleef één moet-punt: de elleboog verdween achter de rok. Daarom is het elleboogshot (11,9 tot 14,7 s) opnieuw gerenderd met de camera boven de arm. De onderarm is nu de hele zin in beeld en buigt naar ongeveer 125 graden (GEZIEN, contactblad), met een langzame inzoom tegen stilstand. Daarna is er niet opnieuw gekeurd; de nakeuring was de laatste.
