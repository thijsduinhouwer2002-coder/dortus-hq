# Hol 2.0 standaard groter (#687), Olaf 1 dec 2026

Thijs 30 nov 19:40: "het is idd aan de kleine kant, maar die rusty is ook nog een stuk groter toch?"

**Wat er veranderde (tak `hol2-proef`, 81acb01c):** zonder startargument kiest de proef een schaal per 540 schermpx hoogte (`standaard_schaal` in `hol2/hol2.gd`). Op 1920x1080 is dat schaal 2: de strook van 120 spelpx is 240 schermpx hoog en Gloop, helden en kamers worden elk pixel 2x groter (heel getal, scherp). Rusty is ±290 schermpx (GEZIEN, `organisatie/lat/hats.md`). Op 1440 hoog schaal 3 (360 px), op 4K schaal 4 (480 px), tot en met 809 hoog schaal 1 (810 rondt naar 2, Daan #712). Height 168 en 216 passen op elk scherm (toets). Kleiner: startargument `schaal=1` (staat in LEES-MIJ-EERST.txt van de zip).

**Bewijs:**
- `strook-1080-schaal2-240px.png`: echt beeld van de proef op een virtueel scherm van 1920x1080 (Xvfb, film=2, zaad 7, op 30 s). Log: `HOL2 start hoogte=120 schaal=2 spelpixels=960x120 venster=(1920, 240)` (GEZIEN).
- `bureau-1080-schaal2-ware-maat.png`: dezelfde strook op ware maat op een bureaublad (`itch/maak_schermen.py`, x0 = -1). Waar het spel niets tekent (de lucht boven de tuin, in Xvfb zwart) laat ik het bureaublad zien, zoals op Windows met een doorzichtig venster.
- Toetsen lokaal (Linux, Godot 4.3): toets_hol2 0 FOUT met 7 nieuwe regels voor de standaardschaal, en de 11 van main 0 FOUT (GEZIEN). Windows-run 46526889784.
- Blinde test: set `organisatie/blindtest/sets/hats-hol2-687-groter.json`.
- CPU: Windows-run 46526889822 (ronde 3: schaal 1 tegen schaal 2, placebo, main 96), uitslag op tak `schermen`, map `steam-hol2-cpu/`.
