# Regisseur 57: Pro-Short "Which joint gap fits YOUR printer?" (Fit test strip, dan Figure from rig), do 3 dec 2026

Geen open regisseur-issue. Koerswijziging hoofdchat 3 dec 07:55: minstens elke tweede nieuwe Short is Pro. In de wachtrij stond nog maar één Pro-Short die niet online is (elleboog, 56); de Fit test strip kwam nog nooit openbaar in een Short (fit-hook-a en -b van 23 nov werden nooit openbaar, Meter #697). Recept van de Meter: korte vraag over één probleem vóór het printen, Pro-functie in beeld.

Lokaal opgenomen in een cloudsessie (do 3 dec ±12:40 NL): Blender 5.3.0 van download.blender.org met interface onder Xvfb 1080x1920, Click Joints Pro van main (`PRO_VERSIE=1.2.12 bash e2e/maak_zip.sh betaald`), echte muis en toetsen met xdotool, beeld voor beeld 30 bps.

- `proces9.py`: proces8.py van regisseur-30b, maar met `verloop9.py`.
- `verloop9.py` maak je met `python3 maak9.py`: verloop8.py plus `fit_stuk.py` vooraan (langs Clearance, echte klik op Fit test: ball, numpad 7, inzoomen met het wiel tot staaf 0.20 ±190 px breed is, klik in Clearance, ctrl+a, 0.15 typen, Enter, numpad 1, Home), de knie-demo uit (`CJ9_GEEN_KNIE=1`). Instellingen: use_zoom_to_mouse aan, smooth_view 0, cavity aan en de bereikwaaier (toon_bereik) uit tijdens het bovenaanzicht.
- `neem_op.sh` (±11 min). Proeven: 1 hele strip in beeld, getallen te klein, en 0.25 getypt gaf maar 5 gewrichten (bij 0.20 en 0.15: 9); 2 inzoomen op staaf 0.20 en 0.15 getypt, maar de witte waaier liep over de getallen; 3 = deze opname.
- Uitkomst (`film.json`, GEZIEN): strip 10 delen (Fit 0.10 A/B tot 0.30 A/B), staaf 198 px, speling 0.2 naar 0.15, Figure from rig 9 gewrichten en 10 delen, pose 0 botsingen, vangnet leeg.
- `montage57.py` met `plan57.json` (kopie van montage56.py): `python3 montage57.py <opnamemap> 623.mp3 uit.mp4 ../regisseur-56/eindbeeld56-r2.jpg`. Muziek Mixkit 623 (https://assets.mixkit.co/music/623/623.mp3, met curl) vanaf 175,9 s, -4 dB. Tijdlijn in `tijdlijn.json`.
- Kaart en controle: `marketing/wachtrij/yt-short-pro-fittest.md`.
