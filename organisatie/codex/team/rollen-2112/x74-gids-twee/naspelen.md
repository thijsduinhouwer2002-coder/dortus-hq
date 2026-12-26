# X74 · Naspelen in Blender 5.3 vóór de gids live gaat · vr 25 dec 2026
Neem de twee VRoid-voorbeeldfiguren van /touch/ (G en D, .vrm hernoemd naar .glb). Ik heb Blender niet gestart. Menunamen komen uit de broncode van v5.3.0 op GitHub. De nummers staan als `<!-- [NASPELEN n] -->` in de pagina.

**Al eerder in Blender 5.3 opgenomen** (`commercie/filmpjes/touch-lang/stappen-hand-maak1.py` en `maak2.py`): Ctrl Tab met twee skeletten, Add > Empty > Sphere, Bone Constraints > Add Bone Constraint > Inverse Kinematics, Chain Length 2, Target, G, Ctrl P > Object. Sommige tussenstappen gingen daar per script.

| Nr | Doe dit | Goed als |
|---|---|---|
| 1 | Importeren met Bone Dir Temperance. Figuren naast elkaar. Bovenarm omlaag, elleboog licht buigen (R) | Onderarmbot eindigt bij de pols. Probeer IK ook een keer met een kaarsrechte arm: klopt "can get stuck"? |
| 2 | Pose Mode, handbot kiezen, Shift S > Cursor to Selected, Ctrl Tab, Add > Empty > Sphere | Cursor en bol staan op de pols, ook bij het tweede, verschoven figuur |
| 3 | Na stap 3 en 4 van de gids: beide skeletten in Pose Mode, handbot, R Y Y; daarna onderarm, R Y Y, met IK aan | Bot draait om zijn eigen lengte, pols blijft op het bolletje |
| 4 | Pivot op Individual Origins, drie botten van één vinger, R X X en R Z Z | Eén van de twee sluit de vinger netjes. Welke is het bij VRoid? Zet dat dan in de tekst |
| 5 | Boven- en onderarm van beide kiezen, Pose > Apply > Apply Visual Transform to Pose, beide IK-constraints weg | Armen blijven precies staan |
| 6 | View > Frame Selected op het handbot; Viewport Shading > Color > Random (Solid); Alt B om de handen en nog eens Alt B | Handen in twee kleuren, doorsteken zichtbaar, lijven weg en weer terug |
| 7 | Bolletje achter de elleboog als Pole Target, dan Pole Angle | Elleboog volgt het bolletje |

Let ook op, zonder nummer:
- Stap 3: beweegt de arm bijna niet als je Target kiest?
- Fouten: IK op het handbot met Chain Length 2 laat de bovenarm stilstaan (volgt uit de bron, niet gezien).
- Fouten: zonder Temperance springt de arm (staat in `video.md`, niet opnieuw gezien).
- Rigify: IK-handen van een gemaakte rig vanaf stap 4 gebruiken.

Klopt een stap niet, pas de tekst én de HowTo-gegevens bovenin aan. Klopt alles, haal de merktekens weg:
`sed -i '/<!-- \[NASPELEN [0-9]*\] -->/d' touch/gids/holding-hands-blender/index.html`
