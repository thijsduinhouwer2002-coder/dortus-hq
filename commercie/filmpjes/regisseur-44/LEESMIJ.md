# Regisseur 44: hook-variant b van de TikTok van 1 dec (issue #704)

Wat: dezelfde film als v8c (Click Joints Pro, van rig naar figuur), met een nieuw begin volgens patroon 2 uit `marketing/hooks-onderzoek.md` (eindresultaat eerst, dan "this is how") en de 4 punten van de hoofdchat in #704.

- Opname: echt, opnieuw opgenomen op 1 dec ±01:30 NL in deze sessie: Blender 5.3.0 met interface onder Xvfb 1080x1920, Pro van main, `regisseur-30b/proces8.py` (zelfde verloop als v8c), echte muis met xdotool, beeld voor beeld 30 bps. Alleen `CJ_DX3=40`: de laatste draai is korter, zodat het gekleurde figuur in pose van voren en van opzij in beeld komt. Commando: `neem_op.sh`; log `opname-hook-b.log.gz`; delen `film-hook-b.json` (vangnet leeg).
- Montage: `hook_v8c.py` met `plan.json`. Begin (2,6 s): het gekleurde figuur van voren, dat gaat poseren, ingezoomd. Dan klik op Figure from rig, delen in kleur, knie met eindstop, rood voorbij de stop, telkens ingezoomd op wat telt. Tekst wisselt per moment. Slot: de studio-render uit v8c (5,5 s, al gekeurd).
- Nu: stille versie met de muziek van v8c (Mixkit, al gekeurd). Met stem: voorleestekst in `stem.txt`; zodra `tiktok-rig-hook-b-elevenlabs.mp3` hier staat, opnieuw opnemen (`neem_op.sh`, ±7 min) en `python3 hook_v8c.py /tmp/opn <v8c.mp4> uit.mp4 tiktok-rig-hook-b-elevenlabs.mp3`, daarna de tijden in plan.json op de zinnen zetten.
- Controle (GEZIEN 1 dec): 15,37 s, 461 beelden, 30/1, 0 tijdstempels buiten 1/30 s, geluid_check GOED (gemiddeld -13,5 dB, piek -2,5 dB). mpdecimate laat 43 bijna gelijke beelden vallen: dat zijn echte rustmomenten (muis staat stil voor de klik en naast de schuif), de gekeurde v8c heeft er 47.
- Blinde test: set `blindtest-set-hook-b.json` staat klaar; na 09:00 NL naar `organisatie/blindtest/sets/` (Gemini-quotum, zie #711).

## Ronde 2 (b2), 1 dec ±02:35 NL, na Daan nee 7,5 (#718)
- Opnieuw echt opgenomen (Blender 5.3.0, Pro van main, `neem_op.sh`), nu met `CJ_N_KLEUR=1`: bij het begin van de kleur drukt de muis in de weergave de echte toets N, de zijbalk gaat dicht. De hook (kleur en pose) staat zo zonder paneel in beeld: geen tekst over knoppen, geen 'No joint yet', geen map. Werkmap is `/home/maker/Documents/Prints/robot` (geen /tmp meer in de statusregel).
- Hook begint 0,35 s later in de pose (van_plus 1,85, 2,3 s), zodat de draai eerder in beeld komt.
- Shot 'Every joint gets a hinge or a ball': uitsnede 1000 breed, het hele figuur van kop tot voet in beeld (was 760, afgesneden).
- Tekst in de Blender-shots kleiner (76) en links van het paneel (midden x 370), en lager dan de kop: 'Figure from rig' ligt niet meer over het hoofd.
- Controle (GEZIEN): 14,73 s, 442 beelden, 30/1, 0 tijdstempels buiten 1/30 s, geluid_check GOED (-13,4 dB, piek -2,5 dB), vangnet leeg, 0 botsingen in de pose; mpdecimate 37 bijna gelijke beelden (rust voor de klik). 14 beelden in `strook-hook-b2.jpg` en het eerste beeld groot bekeken.
- Blinde test: `blindtest-set-hook-b2.json`, na 09:00 NL naar `organisatie/blindtest/sets/`.
