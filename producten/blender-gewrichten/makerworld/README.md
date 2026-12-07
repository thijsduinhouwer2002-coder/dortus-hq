# MakerWorld: Figure Joint Generator (Bram, ma 7 dec 2026, #1009)
`figure_joint_generator.scad`: kogelgewricht of scharnier met eindstop (90 tot 150 graden), speling 0,10 tot 0,40 mm, en twee teststrips met vijf spelingen (0,10 tot 0,30, getal erin gegraveerd). Gewone OpenSCAD 2021.01+, geen bibliotheken, lettertype Liberation Sans Bold; zelfde maatregels als Pro (`maat.py`, `scharnier_vorm.py`, `scharnier_neus.py`).
Alle delen staan rechtop en printen zonder steun (deel B van het scharnier ondersteboven, gewricht boven).
Getest (GEZIEN, OpenSCAD 2021.01): STL's kogel 0,15 en 0,30, scharnier 0,15 en 0,30 bij 90 en 135, beide strips: elk deel gesloten (trimesh en admesh, 0 fouten).
Beweegproef (`beweegproef.py`, overlap A en B in werkstand): scharnier 90 vrij tot 89,5 en stop voor 90,5; scharnier 135 (s 0,30) vrij tot 134,6, stop voor 135,4; kogel 30 vrij tot 30,0, kogel 20 (s 0,30) vrij tot 20,0 (GEZIEN).
Rekentijd OpenSCAD 2021 (CGAL): los paar 7 tot 12 s, strip 55 tot 65 s (GEZIEN); MakerWorld draait een nieuwere versie, tijd daar onbekend.
Beelden in `beelden/` (renders uit OpenSCAD, geen foto's). Plakkaart: `../winkel/plak-makerworld-generator.md`.
