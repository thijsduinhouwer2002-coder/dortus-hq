# Regisseur 66: Pro-Short "How far will this dog's knee bend?" (houten hond, achterknie, vr 4 dec 2026), IN NAKEURING (Daan #863, r2 na #857 nee)

Geen open regisseur-issue. Pro-Shorts staan klaar t/m vr 11 dec (65, Daan ja #854). Deze is voor de Pro-plek za 12 dec, $19.
Waarom: de buigvraag is ons best lopende format (knie-Shorts 1.076 en 1.325 weergaven, GEZIEN scorebord 4 dec), nu op de hond die Daan een nieuw beeld vond. Effect: GOK.
Kaart: `marketing/wachtrij/yt-short-pro-hond-knie.md`, film `marketing/wachtrij/yt-short-pro-hond-knie.mp4`.

## Opname (GEZIEN)
Zoals 65 (Blender 5.3.0 met interface onder Xvfb, echte muis, Pro van main 1.2.12, `regisseur-30b/proces8.py`). Anders:
- `neem_op.sh`: CJ8_KNIE="Right knee", CJ_STOP_KNIE=110, CJ_POSE=hond_knie (nieuw in `regisseur-29/poses7.py`: draf-stap, rechterachterknie 80°), CJ_PAN +300 (eerste opname met -160: label en rode pil liepen links uit beeld, `/tmp` weggegooid).
- `film.json`: 9 gewrichten, 10 delen, stop 110,04 uit de rig, bij de stop 109,6, rood 127,1 (262 vlakken), pose 0 botsingen, vangnet leeg.
- Montage: `python3 montage66.py <opnamemap> 623.mp3 uit.mp4 ../regisseur-62/eindbeeld62.jpg`. Kan-punt 1 Daan #854: bij de klik meteen ingezoomd op de knop.

## Eigen controle (GEZIEN)
16,80 s, 504 beelden 30/1, 0 stappen buiten 1/30 s, geluid_check GOED (-13,5 dB, piek -1,5 dB). 16 beelden zelf bekeken, eerste groot (`eerste-beeld.jpg`), kniestuk (`kniestuk.jpg`). Label "Right knee 0–110°" en "+17° past limit" heel in beeld. Niet gedaan: kan-punt 2 (dier op het eindbeeld); kan-punt 3 (half grijs half hout rond 10 s) staat er ±1 s, zoals bij 65.

## r2 (vr 4 dec ±16:45, moet 1 Daan #857)
De gele klikrand stond in de montage een rij te laag, op "More bones (ankles too)". De echte klik deed wel Figure from rig (log 9 gewrichten). Ruwe opname stond niet meer in /tmp, dus hersteld in de gekeurde film zelf: `python3 klikrand66.py in.mp4 uit.mp4`. Oude rand weg in beelden 57 tot 63 (pixels uit schoon beeld 55 van dezelfde opname, zoom staat daar stil), nieuwe rand om Figure from rig (bron [711,158,1027,207], klikpunt (881,183) in het midden) in beelden 58 tot 64; de echte muis staat er vanaf beeld 61 op, klik tussen 64 en 66. Muispijl blijft boven de rand.
Controle (GEZIEN): 16,80 s, 504 beelden 30/1, 0 stappen buiten 1/30 s, geluid_check GOED (-13,5 dB, piek -1,5 dB), beelden 54 tot 67 zelf bekeken (`klikrand-r2.jpg` = 2,0 s). Kan-punt 1 (naam Dog_A_A...) staat bij Pro als #858; niet in de film opgelost.
