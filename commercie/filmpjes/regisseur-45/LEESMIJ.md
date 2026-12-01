# Regisseur 45: YouTube Short Click Cuts "Assemble clip" (issue #747)

Lokaal opgenomen in een cloudsessie (di 1 dec 2026 ±18:30 NL): Blender 5.3.0 met interface onder Xvfb 1080x1920, Click Cuts 1.1.15 van main (`producten/blender-splitser/e2e/maak_zip.sh`, sha256 93dc7e32...), Horse Statue 01 (Poly Haven, CC0).

- `split45.py`: `regisseur-39/split39.py` tot en met Split to fit, daarna: More settings openklikken, met het wiel in het paneel naar stap 4 tot tesseract "Assemble clip" ziet, klik, muis in de weergave, echte toetsen N, numpad 0, Home en spatie. Na de spatie zet het script het afspelen van Blender stil en loopt de clip beeld voor beeld op de filmklok (24 bps clip, 30 bps film), zodat er niets overgeslagen wordt. Vangnet controleert elke stap (leeg in opname 2).
- `neem_op.sh`: het commando (±7 min). `montage45.py`: kopie van montage39 met nieuwe zinnen en eindbeeld zonder prijs, met dortus.com/click-cuts. `python3 montage45.py <opnamemap> 623.mp3 175.9 uit.mp4 poppins`.
- Opname 1 (proef): de knop stond onder More settings, tesseract vond hem niet, vangnet riep hem aan. Niet gebruikt. Opname 2: echte klik, 611 beelden, vangnet leeg (`film.json`, `opname.log.gz`).
- Controle (GEZIEN): 22,37 s, 671 beelden, 1080x1920, 30/1, 0 tijdstempels buiten 1/30 s, geluid_check GOED (-13,4 dB, piek -2,1 dB). 16 beelden in `strook.jpg` en het eerste beeld groot bekeken.
- Uitkomst: `marketing/wachtrij/yt-short-cuts-assemble-clip.mp4` en `.md`.
