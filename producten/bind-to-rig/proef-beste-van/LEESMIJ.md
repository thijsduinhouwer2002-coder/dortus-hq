# Proef: een paar manieren uitrekenen en zelf de beste houden (E47, 24 dec 2026)
Alleen rekenwerk op bestaande uitslagen, niets in Blender. Uitslag en oordeel: `organisatie/codex/team/rollen-2112/e47-beste-van-2412.md`.
- `kiezer.py`, `extra.py`: de 98 en de 20. Nodig: `E47_PROEF=<map producten/bind-to-rig/proef van tak ct-7f0jvz>`, dan `python -B -X utf8 kiezer.py`.
- `signalen.py`: vier signalen uit de gewichten zelf (ver van het bot, sprongen tussen buren, links tegen rechts, leeg). Eigen code, alleen numpy.
- `proef_signalen.py` en `tel_signalen.py`: kleine proef buiten Blender op 10 figuren, uitslag in `signalen-uitslag.json`. `piek.py` stopt hem boven 300 MB.
Voor de meting op 98: bewaar per manier de gewichten (npz) plus kop en staart van de botten, dan is `signalen()` rechtstreeks te gebruiken.
