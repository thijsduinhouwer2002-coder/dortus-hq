# Regisseur 45: YouTube Short Click Cuts "Assemble clip" (issue #747)

Lokaal opgenomen in een cloudsessie (di 1 dec 2026 ±18:30 NL): Blender 5.3.0 met interface onder Xvfb 1080x1920, Click Cuts 1.1.15 van main (`producten/blender-splitser/e2e/maak_zip.sh`, sha256 93dc7e32...), Horse Statue 01 (Poly Haven, CC0).

- `split45.py`: `regisseur-39/split39.py` tot en met Split to fit, daarna: More settings openklikken, met het wiel in het paneel naar stap 4 tot tesseract "Assemble clip" ziet, klik, muis in de weergave, echte toetsen N, numpad 0, Home en spatie. Na de spatie zet het script het afspelen van Blender stil en loopt de clip beeld voor beeld op de filmklok (24 bps clip, 30 bps film), zodat er niets overgeslagen wordt. Vangnet controleert elke stap (leeg in opname 2).
- `neem_op.sh`: het commando (±7 min). `montage45.py`: kopie van montage39 met nieuwe zinnen en eindbeeld zonder prijs, met dortus.com/click-cuts. `python3 montage45.py <opnamemap> 623.mp3 175.9 uit.mp4 poppins`.
- Opname 1 (proef): de knop stond onder More settings, tesseract vond hem niet, vangnet riep hem aan. Niet gebruikt. Opname 2: echte klik, 611 beelden, vangnet leeg (`film.json`, `opname.log.gz`).
- Controle (GEZIEN): 22,37 s, 671 beelden, 1080x1920, 30/1, 0 tijdstempels buiten 1/30 s, geluid_check GOED (-13,4 dB, piek -2,1 dB). 16 beelden in `strook.jpg` en het eerste beeld groot bekeken.
- Uitkomst: `marketing/wachtrij/yt-short-cuts-assemble-clip.mp4` en `.md`.

## r2 na Daan #759 (moet 1), di 1 dec ±20:30 NL
- Opnieuw echt opgenomen in een nieuwe sessie met `neem_op.sh` (Blender 5.3.0, Click Cuts van main): zelfde uitkomst, 12 stukken, 12 groen, 51 pennen, echte klik op Assemble clip, vangnet leeg. `split45.py` zet alleen een extra merk `wiel_klaar` na het scrollen.
- `montage45b.py`: harde knip van 0,40 s na de klik op More settings (5,53 s) naar `wiel_klaar` (7,30 s): 1,77 s scrollen weg. Daarna 1,9x ingezoomd op de knop Assemble clip (in 0,25 s), gele ring op de echte klik, 0,45 s na de klik in 0,30 s weer uit. Paneel na de knip ±1,4 s in beeld. De beloning begint op 6,2 s (was 10,2 s). `python3 montage45b.py <opnamemap> 623.mp3 175.9 uit.mp4 poppins`.
- Controle (GEZIEN): 20,60 s, 618 beelden, 1080x1920, 30/1, 0 tijdstempels buiten 1/30 s, geluid_check GOED (-13,4 dB, piek -2,1 dB). Eerste beeld wijkt 0,07 % af van `eerste-beeld.jpg` (blinde test geldt). Bekeken: `strook.jpg` (16 beelden), `knip-r2.jpg` (12 beelden rond de knip), eerste beeld groot.
