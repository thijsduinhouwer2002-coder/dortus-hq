# PRO-STEM-1812: Short "eerdere proef met G", ruwe montage (18 dec 2026)

Opdracht: Codex, `organisatie/codex/samenwerking/groei/pro-voorwerk-1812.md`, sectie "Short · eerdere proef met G". Niets geplaatst.

- Video's (niet in git): `C:/Users/thijs/dortus-lokaal/pro-stem-1812/pro-stem-1812-A.mp4` en `-B.mp4`, 1080x1920, ondertitels ingebrand.
- Tijden per zin en aanwijzer: `tijden.json` (GEZIEN, ffprobe en eigen stem). A 13,11 s video, openingszin 1,65 s; B 13,57 s, openingszin 2,12 s.
- Stem: Kokoro-82M lokaal, af_heart, snelheid 1,06 (zoals informatief-1). Zin 2 tot 4 zijn in A en B dezelfde opname.
- Beeld: alleen `w-G/exploded.jpg` uit `dortus-lokaal/kits-eg-2026-12-17` (de exploded view van deze G-kit). Ringen, 7/9-kaart en tekst zijn eigen overlays, geen Blender-scherm.
- Wat ontbrak: geen bewegend beeld of draaiende figuur van deze G-versie, en geen beeld waarin de zeven geplaatste verbindingen los te tellen zijn. Daarom een stilstaand beeld met overlays. Geen ElevenLabs-sleutel op deze machine, dus Kokoro.
- Keuring: `keuring.md` (aparte kijker). Blind terugverteld: nek en linkerschouder, 7/9 = zeven van negen geplaatst. Klopt. Na de keuring de nekring lager en de schouderring naar buiten gezet (A9, A10); de video's en `contactblad.jpg` zijn daarna opnieuw gemaakt. Geen nakeuring.
- Opnieuw maken: `KOKORO_MODEL=.../kokoro-v1.0.onnx KOKORO_VOICES=.../voices-v1.0.bin python monteer.py <exploded.jpg> C:/Users/thijs/dortus-lokaal/pro-stem-1812`
