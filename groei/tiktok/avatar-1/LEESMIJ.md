# TikTok "Your avatar as a poseable figure, Part 1" (Groei, #1076)

- **Film (versie 2, #1135, 8 dec):** `film-stil.mp4`, 1080x1920, 30 bps, 25,6 s, 768 beelden (GEZIEN, ffprobe), opnieuw gemonteerd op de zinnen van de stem (stem 24,8 s, laatste klank 24,7 s): elke ondertitel en elk stuk opname begint op de eigen zin, de klik op Figure from rig valt op 6,6 s met zin 3, het eindbeeld dortus.com/avatar staat 3,6 s (22,0 tot 25,6) onder zin 8. Proef met stem lokaal: geluid_check GOED (gemiddeld -17,3 dB, piek -1,2 dB). Versie 1 was 19,6 s en knipte zin 8 af. Stem van Max komt eronder met workflow `groei-tiktok-stem.yml` zodra `stem-elevenlabs.mp3` hier staat; pas daarna geluid_check GOED.
- **Beeld:** geen nieuwe opname. Hergebruikt de echte opname van de Regisseur (release `regisseur-69-proef`, `opname-ruw.mp4`): Blender 5.3 met interface, Click Joints Pro 1.2.16, echte muis. Metingen uit die run (GEZIEN, `film.json` in de release): 8 gewrichten, 9 delen, knie stopt op 135,2 graden, rood tot 150, pose 0 botsingen.
- **Model:** AvatarSample_D, gratis VRoid-voorbeeldavatar, CC0, bron https://opengameart.org/content/vroid-studio-cc0-models (bestand avatarsample_d_0.zip). Bronregel voor de post: "free VRoid sample avatar from opengameart (CC0)".
- **Opbouw:** 0 tot 1,5 s hook (de avatar al in pose, ingezoomd, laatste beeld vastgehouden, vraag in geel); echte klik Figure from rig; delen in kleur; knie tot de stop en rood voorbij (1,5 keer versneld); pose; eindbeeld dortus.com/avatar (2,6 s).
- **Na keuring #1097:** M2 beeld 0 toont nu de pose (ruwe tijd 19,8 tot 20,63, vastgehouden), M3 ondertitel en zin 7 zonder "colour".
- **Opnieuw maken:** release-bestand `opname-ruw.mp4` in een map, dan `python3 maak_film.py <map>`.
- **Posttekst (voorstel):** `Your VRoid avatar as a figure you can pose? One click on Figure from rig: 9 parts, 8 joints, the knee stops at 135°. Click Joints Pro for Blender: dortus.com/avatar · Part 1. Model: free VRoid sample avatar from opengameart (CC0) #vroid #vrchat #blender #3dprinting #b3d`
- **Meetlink** (waar een klikbare link kan, bijvoorbeeld bio of Linktree): `https://dortus.com/avatar/?utm_source=tiktok&utm_medium=avatar&utm_campaign=avatarreeks`
- **isAigc:** ja zodra de stem van ElevenLabs eronder staat (zelfde regel als de avatar-post van 6 dec).

## Voorleestekst (ElevenLabs, Max), zin voor zin
1. Your avatar as a figure you can pose?
2. This is a free VRoid sample avatar, in Blender.
3. One click on Figure from rig.
4. Nine parts and eight joints, made from her rig.
5. The knee stops at a hundred and thirty-five degrees.
6. Push past it, and red shows where the parts would hit.
7. Pose it before you print.
8. Click Joints Pro for Blender: dortus dot com slash avatar.
