# Regisseur 61: Pro-Short introweek "Want your rig as a poseable print?" ($12 t/m zo 6 dec), do 3 dec 2026

Geen open regisseur-issue. Introprijs Pro $12 t/m zo 6 dec 23:59 NL (besluiten 3 dec 19:21), maar alle ingeplande Pro-Shorts (4 t/m 7 dec) eindigen op $19. Deze Short draagt de introprijs, als tweede Short van vr 4 of za 5 dec (visie: 2 Shorts per dag). Alleen plaatsen t/m zo 6 dec.

Opgenomen in een cloudsessie: Blender 5.3.0 met interface onder Xvfb 1080x1920, Click Joints Pro van main (`PRO_VERSIE=1.2.12 bash producten/blender-gewrichten/e2e/maak_zip.sh betaald`), xdotool, mss en python-xlib in /tmp/pylib, echte muis, beeld voor beeld 30 bps (`regisseur-30b/proces8.py`).

- `neem_op.sh`: Figure from rig en Exploded view zoals 60, maar de rechterelleboog tot de stop en rood voorbij (knoppen van 56), zodat hij anders is dan 60.
- Uitkomst (`film.json`, `opname.log.gz`, GEZIEN): 9 gewrichten, 10 delen; elleboog stop 140,08°, bij de stop 140,3°, rood 150,0° (23 vlakken, "+10° past limit"); pose 0 botsingen; vangnet leeg.
- `eindbeeld61.py`: eindbeeld56-r2 met sticker "$12" (doorgestreepte $19) en "INTRO PRICE UNTIL SUN 6 DEC".
- `montage61.py` met `plan61.json`: `python3 montage61.py <opnamemap> 623.mp3 uit.mp4 eindbeeld61.jpg` (muziek https://assets.mixkit.co/music/623/623.mp3 met curl).
- Kaart: `marketing/wachtrij/yt-short-pro-intro12.md`.
