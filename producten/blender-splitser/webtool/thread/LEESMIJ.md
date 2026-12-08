# Tests schroefdraadmaker (dortus.com/tools/thread/, tak webtool-thread van dortus, issue #1245)

Draaien (manifold-3d 3.5.4 tijdelijk installeren met `npm i manifold-3d@3.5.4` in deze map, niet meecommitten):
- `node draai.mjs`: alle ISO-maten, stangen, eigen maat; moer op de bout geeft 0 mm3 overlap, een verdraaide moer raakt wel (controle); fit-test-spelingen tussen 0 en de grens.
- `python3 controle.py`: trimesh, alles dicht, bout en stang één deel, buiten- en kerndiameter, rechtsdraaiend.
- `node pagina.mjs` in kijken/: Chromium op 1366 en 390, ook M3 (speling verlaagd met melding) en drie keer bouwen achter elkaar.

Uitslag 8 dec (GEZIEN): NODE ALLES GOED, TRIMESH ALLES GOED, 0 console-fouten, geen horizontale scroll op 390.
Keuring in de run: keuring/2026-12-08-thread-keurder.md (eerst nee, 2 moet-punten opgelost, nakeuring ja).
Niet getest: een echte print. Of het in het echt goed draait weten we pas van een gebruiker.
