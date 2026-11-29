# Regisseur 37: lange Click Cuts-video zonder stem (#527)

Liggend 1920x1080, 88,9 s, geen stem. Zelfde echte opname als de zoekvideo met stem (`regisseur-32/cuts_lang.py`), maar de tijdlijn komt uit `tekst.md` in plaats van uit de stem van Max. #332 (met stem) blijft daarnaast bestaan.

- `tekst.md`: 24 regels tekst in beeld, met dezelfde nummers en hoofdstukken als `regisseur-32/voorlees.md`, zodat de opname bij elke regel dezelfde knop klikt. Hooguit 6 woorden per regel, " / " is een nieuwe regel, [s] is de minimale tijd voor de muis.
- `tijden_stil.py <map>`: maakt `tijden.json` (leestijd 0,85 s + 0,27 s per woord, of de minimale tijd) en een stille `stem-lang.wav`.
- `monteer_stil.py <opname> <tijden> <muziek.mp3> <uit.mp4>`: bouwstenen van `regisseur-32/monteer_lang.py`; tekst groot (Poppins ExtraBold 58 px) onderin het 3D-venster, links van het N-paneel, zodat elke knop zichtbaar blijft; muziek Mixkit 623 vanaf 128 s plus een zacht tikje per echte klik; loudnorm -16 LUFS.
- Workflow `.github/workflows/regisseur-37.yml` draait alles in Actions (tak `regisseur-37-stil` of met de hand) en zet film, beelden en controles in release `regisseur-37`.
- `film.json`, `tijden.json`, `opname.log.gz`, `strook.jpg` (16 beelden) horen bij `marketing/wachtrij/2026-12-01-yt-lang-cuts-split-stil.mp4` (run 46262095956, 29 nov 2026).

Uitslag r1 (GEZIEN): 2666 beelden op 30 bps, 0 tijdstempels buiten 1/30 s, geluid_check GOED (-16,8 dB, piek -4,5 dB), 10 echte kliks elk binnen hun regel, vangnet leeg, 12 delen, 48 pennen, 14 STL-bestanden. 10 beelden zelf bekeken (1, 11, 27, 39, 43, 57, 67, 76, 81, 86 s).
