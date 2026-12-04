# Regisseur 63: Pro-Short "Want to 3D print a poseable mannequin?" (houten tekenpop, $19), vr 4 dec 2026

Geen open regisseur-issue. Pro-Shorts staan ingepland t/m di 8 dec; deze is voor de Pro-plek wo 9 dec 21:00. Nieuw: een ander figuur dan de robot van 56 tot 62 (Daan kan #770: na een reeks met hetzelfde figuur een ander), de houten tekenpop (`studio/figuur_tekenpop.py`, eigen werk, rig met Mixamo-namen, eindstop knie 120 en elleboog 140 in de rig).

Opgenomen in een cloudsessie: Blender 5.3.0 van download.blender.org met interface onder Xvfb 1080x1920, Click Joints Pro van main (`PRO_VERSIE=1.2.12 bash producten/blender-gewrichten/e2e/maak_zip.sh betaald`), xdotool, mss en python-xlib in /tmp/pylib, echte muis, beeld voor beeld 30 bps (`regisseur-30b/proces8.py`).

- `neem_op.sh` (±6 min): zoals 62 zonder enkels, met `CJ_FIGUUR=tekenpop` (nieuw in `regisseur-14/opname.py`, standaard robot) en `CJ_NAAM=Mannequin`. In `regisseur-30b/verloop8.py` krijgt de tekenpop hout en messing (`figuur_tekenpop.materialen`) in plaats van de robotkleuren; zonder `CJ_FIGUUR` verandert er niets.
- Uitkomst (`film.json`, `opname.log.gz`, GEZIEN): 9 gewrichten, 10 delen; linkerknie stop 119,96°, bij de stop 119,8°, rood 137,3° (7 vlakken, "+17° past limit"); pose g_zwaai_achter_loop met 0 botsingen en 0 rode vlakken; vangnet leeg. De "write to closed file" aan het eind van het log staat ook in het log van 62 (bij het afsluiten, na het laatste beeld).
- `montage63.py` met `plan63.json`: `python3 montage63.py <opnamemap> 623.mp3 uit.mp4 ../regisseur-62/eindbeeld62.jpg` (muziek https://assets.mixkit.co/music/623/623.mp3 met curl). Eindbeeld = dat van 62 ($19, dortus.com/yt).
- Controle (GEZIEN): 527 beelden 30/1, 17,57 s, 0 stappen buiten 1/30 s, geluid_check GOED (-13,4 dB, piek -1,5 dB); zelf bekeken: eerste beeld groot en 25 beelden over de hele film. Rood label eerst half buiten beeld, zoom van het knieshot naar links geschoven, nu heel "+17° past limit" leesbaar (9,5 s).
- Kaart: `marketing/wachtrij/yt-short-pro-tekenpop.md`.
