# Regisseur 35: Short Click Cuts "Test fit first" zonder stem (#457)

Lokaal opgenomen (cloudsessie, 29 nov 2026 ±01:50 NL): Blender 5.3.0 met interface onder Xvfb 1080x1920, Click Cuts van main (`producten/blender-splitser/e2e/maak_zip.sh`), Horse Statue 01 (Poly Haven, CC0).
- `fittest.py`: motor van `regisseur-33/cuts9.py` (klok 1/30 s, echte X-muis, kliks en toetsen met XTest, scherm met mss). In beeld: paard boven het kader van de A1, Split to fit, More settings, Make fit test, echte draai naar boven, klik blok, Shift + klik pennen (Shift eerst 2 tikken vast, anders ziet Blender de klik zonder Shift), numpad /, numpad 1 en 3 x numpad 8, wiel, muis langs de getallen, Export fit test.
  `xvfb-run -a --server-args="-screen 0 1080x1920x24 -noreset" blender --gpu-backend opengl -p 0 0 1080 1920 start.blend --python fittest.py -- <map> /tmp/click_cuts.zip <modelmap>` met `LIBGL_ALWAYS_SOFTWARE=1`, `CJ_PYLIB` (mss, python-xlib), eigen `BLENDER_USER_*`. Duurt ±4,5 min.
- Les: een door het script gezette draai terwijl de middelste knop echt vastzit, wordt door Blender overschreven (de echte draai wint). Daarom hier alleen echte draaien en echte numpad-toetsen voor de weergave.
- `montage35.py`: kopie van `regisseur-33/montage9.py`; 0,5 s eerste beeld van de Beeldmaker vooraan, één zin per stap onderin op de tijden uit `film.json` (`ZINNEN`, met `deel+s` voor een verschuiving), eindtekst, muziek Deep Urban (Mixkit 623, vanaf 175,9 s).
  `python3 montage35.py <opnamemap> 623.mp3 175.9 <uit.mp4> poppins ontwerp/cuts-short-fittest/beelden/short-fittest-r1-1080x1920.jpg`
- `film.json`, `opname.log.gz`, `strook.jpg` (1 beeld per seconde) horen bij `marketing/wachtrij/2026-12-01-yt-short-cuts-fittest.mp4` (opname 6; 1 tot 5 waren proeven: blok buiten beeld, draai overschreven, blok te groot ingezoomd, Shift-klik viel weg).
- Workflow `.github/workflows/regisseur-35.yml` doet dezelfde keten in Actions (release `regisseur-35`), als controle dat het ook buiten deze sessie werkt.

## r2 (29 nov ±04:45 NL, na Daan nee 7 in #469)
- M1: na het kiezen van blok en pennen echte N-toets (zijbalk weg), numpad /, numpad 1, 4 x numpad 8, numpad ., twee wieltikken op een berekend punt zodat het blok midden in het volle venster staat (x 110 tot 969); N terug voor Export fit test. Cavity BOTH (valley 2,5, curvature 2,0, ssao-afstand 1 mm): zonder dat zag je in ortho alleen de liggende streepjes van de getallen. Proef: `r2/proef-schaduw.jpg` (links boven is gekozen).
- M2: `montage35.py` kan per zin een hoogte; "Make fit test: one small block" staat bovenin (y 360).
- M3: die zin 3,0 s, de stap van blok gemaakt naar ingezoomd blok sneller (draai 0,6 s, kortere pauzes).
- Les: `ffmpeg -ss` op `scherm-ruw.ts` geeft een verkeerd beeld (mpegts zoekt slecht); kies beelden met `select=eq(n,...)`.
