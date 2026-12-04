# Regisseur 62: Pro-Short "Want the ankles to bend too?" (More bones, $19), vr 4 dec 2026

Geen open regisseur-issue. Pro-Shorts staan ingepland t/m ma 7 dec; deze is voor di 8 dec, de eerste na de introweek ($19). Nieuw onderwerp: de knop More bones (ankles too) van Pro. Nieuw in het eindbeeld: dortus.com/yt in de gele pil (advies Meter, `organisatie/meten/wat-werkt.md`).

Opgenomen in een cloudsessie: Blender 5.3.0 van download.blender.org met interface onder Xvfb 1080x1920, Click Joints Pro van main (`PRO_VERSIE=1.2.12 bash producten/blender-gewrichten/e2e/maak_zip.sh betaald`), xdotool, mss en python-xlib in /tmp/pylib, echte muis, beeld voor beeld 30 bps (`regisseur-30b/proces8.py`).

- `neem_op.sh` (±8 min): zoals 61, met `CJ8_KNOP="More bones"` (nieuwe knop in `regisseur-30b/verloop8.py`, standaard "Figure from rig", dus oude opnames blijven gelijk), `CJ8_KNIE="Left ankle"`, `CJ8_FIJN=1`.
- `studio/figuur_robot.py`: poseer() laat onderbeen en voet de knie volgen als het onderbeen bij de enkel nog eens gesneden is (dan is deel B van de knie verborgen). Zonder enkels verandert er niets.
- Uitkomst (`film.json`, `opname.log.gz`, GEZIEN): 11 gewrichten, 12 delen; enkel stop 89,96°, bij de stop 89,6°, rood 107,1° (6 vlakken, "+17° past limit"); pose 0 botsingen; vangnet leeg.
- `eindbeeld62.py`: eindbeeld56-r2 ($19) met "dortus.com/yt" in de gele pil.
- `montage62.py` met `plan62.json`: `python3 montage62.py <opnamemap> 623.mp3 uit.mp4 eindbeeld62.jpg` (muziek https://assets.mixkit.co/music/623/623.mp3 met curl).
- Controle (GEZIEN): 521 beelden 30/1, 0 stappen buiten 1/30 s, geluid_check GOED; zelf bekeken: eerste beeld groot, 20+ beelden over de hele film (klik met gele rand, lijst met beide enkels, delen uit elkaar, enkel groen, rood, pose, eindbeeld).
- Kaart: `marketing/wachtrij/yt-short-pro-enkels.md`.

## r2 (vr 4 dec ±03:20 NL, Daan #831 nee 7)
Nieuwe echte opname met de rechterenkel 40° gebogen in de pose (`CJ8_ENKEL_POSE "Right ankle:40"`) en de weergave aan het eind van opzij (`CJ_DX3 -120`, draai -90,8°). Montage met `plan62b.json`: hook dicht op het figuur van opzij, Exploded view vanaf 0,4 s vóór de klik met benen en voeten in beeld, inzoom op de lijst eerder. Controle (GEZIEN): 521 beelden 30/1, 0 stappen buiten 1/30 s, geluid_check GOED (-13,5 dB, piek -1,5 dB), vangnet leeg, enkel stop 89,96°, rood 107,1°, pose 0 botsingen en 0 rode vlakken; zelf bekeken: eerste beeld groot en 25+ beelden over de hele film. Details in `marketing/wachtrij/yt-short-pro-enkels.md`.
