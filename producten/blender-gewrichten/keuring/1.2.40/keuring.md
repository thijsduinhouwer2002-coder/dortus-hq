# Keuring Click Joints Pro 1.2.40 (testversie, 2 jan 2027)

Alleen een testversie, niet uitgebracht. Oordeel van de aparte keurder: 4 van 10 nieuwe figuren lukten (doel 7). Twee figuren met een groot hoofd kwamen er kapot uit, zonder melding. Dat is het eerste wat 1.2.41 oplost.

Nieuw:
- `betaald/korte_arm.py`: schouder en elleboog samen op een korte, dikke arm. De afstandsregel rekent met een bol, de echte snede ligt aan één kant. Na de snede meet de code of de elleboog nog even ver buigt, anders alles terug. Toets: `e2e/toetsen_korte_arm.py`.
- Knie die aan kleding vastzit: eerst lager, dan net boven de knie (scheenplaat), dan net onder een rokzoom (tot 60 graden, anders gaat er een hap uit de rok).
- Heup als scharnier ook bij andere skeletten als er geen kogel past.
- Minder zinloze pogingen met kleinere kogels.

Lokaal in 5.3.0: korte_arm, rig_omhoog, rig_armen, rig en benen_vast, alle vijf 0 fout. Oude figuren: geen gewricht verloren.
Niet gecontroleerd: een echte print, Windows, Mac, Blender 4.2 en 5.2 (de grote test op GitHub moet nog).
