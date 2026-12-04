# Regisseur 63: Pro-Short "Want to 3D print a poseable mannequin?" (houten tekenpop, $19), vr 4 dec 2026

Geen open regisseur-issue. Pro-Shorts staan ingepland t/m di 8 dec; deze is voor de Pro-plek wo 9 dec 21:00. Nieuw: een ander figuur dan de robot van 56 tot 62 (Daan kan #770: na een reeks met hetzelfde figuur een ander), de houten tekenpop (`studio/figuur_tekenpop.py`, eigen werk, rig met Mixamo-namen, eindstop knie 120 en elleboog 140 in de rig).

Opgenomen in een cloudsessie: Blender 5.3.0 van download.blender.org met interface onder Xvfb 1080x1920, Click Joints Pro van main (`PRO_VERSIE=1.2.12 bash producten/blender-gewrichten/e2e/maak_zip.sh betaald`), xdotool, mss en python-xlib in /tmp/pylib, echte muis, beeld voor beeld 30 bps (`regisseur-30b/proces8.py`).

- `neem_op.sh` (±6 min): zoals 62 zonder enkels, met `CJ_FIGUUR=tekenpop` (nieuw in `regisseur-14/opname.py`, standaard robot) en `CJ_NAAM=Mannequin`. In `regisseur-30b/verloop8.py` krijgt de tekenpop hout en messing (`figuur_tekenpop.materialen`) in plaats van de robotkleuren; zonder `CJ_FIGUUR` verandert er niets.
- Uitkomst (`film.json`, `opname.log.gz`, GEZIEN): 9 gewrichten, 10 delen; linkerknie stop 119,96°, bij de stop 119,8°, rood 137,3° (7 vlakken, "+17° past limit"); pose g_zwaai_achter_loop met 0 botsingen en 0 rode vlakken; vangnet leeg. De "write to closed file" aan het eind van het log staat ook in het log van 62 (bij het afsluiten, na het laatste beeld).
- `montage63.py` met `plan63.json`: `python3 montage63.py <opnamemap> 623.mp3 uit.mp4 ../regisseur-62/eindbeeld62.jpg` (muziek https://assets.mixkit.co/music/623/623.mp3 met curl). Eindbeeld = dat van 62 ($19, dortus.com/yt).
- Controle (GEZIEN): 527 beelden 30/1, 17,57 s, 0 stappen buiten 1/30 s, geluid_check GOED (-13,4 dB, piek -1,5 dB); zelf bekeken: eerste beeld groot en 25 beelden over de hele film. Rood label eerst half buiten beeld, zoom van het knieshot naar links geschoven, nu heel "+17° past limit" leesbaar (9,5 s).
- Kaart: `marketing/wachtrij/yt-short-pro-tekenpop.md`.

## r2 (vr 4 dec ±06:40) na Daan #838 nee 7
- Moet: kniestuk van opzij. Oorzaak gemeten: 1 px sleep met de middelste muisknop draait de weergave -0,285 graden (draai_1: 230 px gaf -65,6). In 63 was de som CJ8_EXPL_RONDE 260 + CJ_DX2 -680 = -420 px, dus de weergave stond bij de knie op ±14 graden (van voren). 59 had -50 px, dus -91 graden (van opzij).
- `neem_op_r2.sh`: rechterknie, CJ_DX2 -310 (som -50 px, zoals 59) en CJ_DX3 -260 (eindhoek gelijk aan 63, dus het goedgekeurde eerste beeld blijft). Nieuwe meting `draai_knie` in `regisseur-30b/verloop8.py`.
- Uitkomst (GEZIEN, `film.json`): draai_knie -91,3, 9 gewrichten, 10 delen, stop 119,96, bij de stop 119,8, rood 137,3 (7 vlakken), pose 0 botsingen, vangnet leeg, draai_eind -91,3.
- `plan63r2.json`: kniestuk begint 0,6 s later (na de klik op het onderbeen), zodat "Right hip ±30°" er niet meer staat (kan); rood ±0,8 s vast (kan); kader op de knie van opzij.
- Controle (GEZIEN): 509 beelden 30/1, 16,97 s, 0 stappen buiten 1/30 s, geluid_check GOED (-13,5 dB, piek -1,5 dB). Zelf bekeken: eerste beeld groot, 16 beelden over de film en 7 in het kniestuk (`kniestuk-r2.jpg`). Map in het paneel is ~/Documents/Prints/mannequin (een eerste proef met /tmp/... in beeld weggegooid).
- Niet gedaan (kan): kerflijntjes in het hout op het eerste beeld (klein op telefoon).
