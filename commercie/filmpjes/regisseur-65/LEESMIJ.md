# Regisseur 65: Pro-Short "Can this dog become a poseable print?" (houten speelgoedhond, vr 4 dec 2026), IN KEURING (Daan #854)

Geen open regisseur-issue. Pro-Shorts staan klaar t/m do 10 dec (64, Daan ja #845). Deze is voor de Pro-plek vr 11 dec, $19.
Waarom een hond: na acht Shorts met een mensfiguur (robot, tekenpop) een nieuw beeld, met dezelfde knop. Effect op weergaven: GOK.
Kaart: `marketing/wachtrij/yt-short-pro-hond.md`, film `marketing/wachtrij/yt-short-pro-hond.mp4`.

## Opname (GEZIEN)
Opgenomen in een cloudsessie: Blender 5.3.0 van download.blender.org met interface onder Xvfb 1080x1920, Click Joints Pro van main (`PRO_VERSIE=1.2.12 bash producten/blender-gewrichten/e2e/maak_zip.sh betaald`), xdotool en dmz-cursor-theme via apt, mss en python-xlib in /tmp/pylib, echte muis, beeld voor beeld 30 bps (`regisseur-30b/proces8.py`).
- `../studio/figuur_hond.py`: gestileerde hond, door ons gemaakt met ovale vormen, eigen rig, Limit Rotation 0 tot 120 graden op de onderpoten.
- `neem_op.sh`: CJ_FIGUUR=hond, CJ_VULLING 0.55 (nieuw in verloop8.py: de hond is breed, met 0,71 viel de neus buiten het eindbeeld), CJ_PAN -160 (echte shift-middelmuis, anders liep het label "Right elbow 0–120°" onder het paneel).
- `film.json`: 9 gewrichten, 10 delen, rechterelleboog (voorpoot) stop 120,0 uit de rig, bij de stop 119,8, rood 137,3 (11 vlakken), vangnet leeg. Pose: hond_poot (schouder -60, elleboog 100) botste, de botsingscheck koos een kandidaat met 0 botsingen (een stap met de voorpoot naar voren).
- Kleur: hout en messing zoals de tekenpop (`verloop8.py`).
- Montage: `python3 montage65.py <opnamemap> 623.mp3 uit.mp4 ../regisseur-62/eindbeeld62.jpg` (muziek https://assets.mixkit.co/music/623/623.mp3 met curl). Uitsnedes in `plan65.json` voor de brede hond.

## Eigen controle (GEZIEN)
16,97 s, 509 beelden 30/1, 0 stappen buiten 1/30 s, geluid_check GOED (-13,5 dB, piek -1,5 dB). 24 beelden zelf bekeken, eerste groot (`eerste-beeld.jpg`), elleboogstuk (`elleboogstuk.jpg`). Label nergens afgesneden, kop in beeld.
