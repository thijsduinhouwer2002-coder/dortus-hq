# Regisseur 60: Pro-Short "Can your rig become a poseable print?", do 3 dec 2026

Geen open regisseur-issue; 59 is gekeurd (Daan ja 8, #812) en ingepland op zo 6 dec. Pro-plek ma 7 dec was nog leeg. Onderwerp uit `organisatie/meten/wat-werkt.md`: rig naar poseerbaar figuur loopt het best (1.282 en 1.265 weergaven, GEZIEN daar).

Lokaal opgenomen in een cloudsessie (do 3 dec avond): Blender 5.3.0 van download.blender.org met interface onder Xvfb 1080x1920, Click Joints Pro van main (`PRO_VERSIE=1.2.12 bash producten/blender-gewrichten/e2e/maak_zip.sh betaald`), xdotool via apt, mss en python-xlib in /tmp/pylib, echte muis, beeld voor beeld 30 bps (`regisseur-30b/proces8.py`).

- `neem_op.sh` (±10 min): zoals 59, plus twee nieuwe knoppen in `regisseur-30b/verloop8.py` (standaard onveranderd): `CJ8_EXPL_RONDE=260` en `CJ8_EXPL_DUUR=1.7` (Exploded view langer in beeld, met een extra echte draai; `CJ_DX2=-310` zodat de eindhoek gelijk blijft aan 59), `CJ8_ROOD_TIKS=27` (rood 0,9 s vast in plaats van 0,4 s, Daan kan #812). Nieuwe merktijden `expl` en `expl_eind` in film.json.
- Uitkomst (`film.json`, `opname.log.gz`, GEZIEN): 9 gewrichten, 10 delen; knie stop 119,96°, bij de stop 119,8°, rood 137,3° (11 vlakken); pose 0 botsingen; vangnet leeg.
- `montage60.py` met `plan60.json`: `python3 montage60.py <opnamemap> 623.mp3 uit.mp4 ../regisseur-56/eindbeeld56-r2.jpg` (muziek: https://assets.mixkit.co/music/623/623.mp3 met curl).
- Kaart: `marketing/wachtrij/yt-short-pro-rig-print.md`.
