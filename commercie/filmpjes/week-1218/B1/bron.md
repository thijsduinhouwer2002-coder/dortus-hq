# B1: My Knight Came Out 5.6 mm Tall, So I Fixed Blender's Units

Reeks B (Blender-tips voor wie een figuur wil printen), week 18 dec 2026. Gemaakt do 17 dec 2026.

- **Beeld:** echte Blender 5.3.0-viewport (venster 586 x 1042, opgeschaald naar 1080 x 1920), scènestanden gescript in
  `../B-werk/neem_b.py`; de handelingen zijn echte operators (geen nagemaakt beeld). Toetsen en grote woorden zijn
  er in de montage bovenop gezet (`../B-werk/maak_b.py`). Geen AI-beelden.
- **Model:** Knight (Quaternius, CC0).
- **Stem:** Kokoro-82M v1.0, stem af_heart (Apache-2.0), AI text to speech. Ondertitels op de woordtijden van faster-whisper.
- **Lengte:** 24.74 s (GEZIEN, tijdlijn.json).
- **Eerlijk:** niets geprint door ons; geen claim dat iets klikt. De slotzin noemt alleen Figure from rig (Pro 1.2.x).
- Grote bronbeelden staan buiten git in `dortus-lokaal/ (lokaal bij Thijs) week-1218/b/B1/`.

## Tijdlijn
| Start (s) | Zin | Toets in beeld |
|---|---|---|
| 0.00 | Don't export your knight like this. |  |
| 1.81 | Blender counts in meters. Your slicer reads millimeters. |  |
| 5.50 | So this 5.6 meter knight prints 5.6 millimeters tall. | 5.6 m  =  5.6 mm |
| 9.92 | Open Scene properties, then Units. | Properties > Scene > Units |
| 12.13 | Unit Scale: 0.001. | Unit Scale  0.001 |
| 15.08 | Length: Millimeters. | Length  Millimeters |
| 16.70 | Now Blender shows what your slicer will see. | Z  5.597 mm |
| 19.20 | Or let Click Joints Pro cut a rigged figure into jointed parts with one button. |  |
