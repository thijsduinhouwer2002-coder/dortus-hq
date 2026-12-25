# X82 · Nagespeeld: VRoid-model een houding geven · za 26 dec 2026, 00:10 tot 00:35 NL
Blender 5.3.0, AvatarSample_G (wijde jurk, lang haar, 166 botten) en D (korte rok, kort haar, 139 botten). Alles GEZIEN.
**Echt:** klikken op botten en toetsen (Ctrl Tab, Ctrl Numpad 1, R + as + getal + Enter, H, Alt H, A, Alt R) in een Blender-venster. **Via dezelfde operator, niet via het menu:** importeren, Select Pattern, Convert, Apply Pose as Rest Pose, Pivot en In Front. Het venster van Select Pattern is wel bekeken (Extend staat standaard aan).

| Stap | Gezien en gemeten (G en D gelijk, tenzij anders vermeld) |
|---|---|
| 1 Bone Dir | Standaard: botten zijn bolletjes, armbotten staan 90 tot 93 graden van de arm af; elleboog R Z Z -25 gaat opzij in plaats van naar voren. Temperance: 3 tot 5 graden, maar In Front staat dan uit |
| 2 Botten | Met alle botten zichtbaar pakte een klik bij G 7 van de 9 keer het verkeerde bot (haar, rok, duim, `Position`). Na `J_Bip*` en Shift H: 64 over, 14 van 14 goed bij beide |
| 3 Voorkant | Numpad 1 toont de rug, Ctrl Numpad 1 het gezicht |
| 3 Armen | R 60 links en R -60 rechts: hand 226 mm naar binnen, 369 mm omlaag |
| 3 Hoe ver | Arm door kleding: G 0 vlakparen bij 60, 24 bij 65, 73 bij 70. D 0 bij 75, 463 bij 80 |
| 4 Elleboog | R Z Z -25 links: hand 89 mm naar voren. Rechts tegengesteld teken |
| 4 Zwaaien | Rechts Y 80 en Z 120, links -80 en -120: handen op 1 mm na gespiegeld |
| 5 Vingers | 12 van 12 raak met Shift-klik van opzij, links en rechts. R X X negatief sluit beide handen. Vanaf de voorkant pakte de klik op de hand een duimbot |
| 5 Duim, hoofd | Duim Z 15 gaat naar de wijsvinger. Hoofd: Y draait, Z kantelt, X -10 kijkt omlaag |
| 6 Been | X 30 brengt de voet 418 mm naar voren (D 387). Knie X -40 buigt goed |
| 6 Rok | Voorste rokbotten hangen aan het bovenbeen. Been door rok: 0 tot en met 45 graden; bij 60 alleen D (14); bij 90 beide (60 en 84). Rokbot X -20: punt 45 mm (G) en 30 mm (D) terug |
| 6 Haar | Hoofd 20 graden: G van 30 naar 290 snijdende vlakparen haar met lijf, D 0 |
| 7 Bewaren | Uit bewaard bestand: 0,0 mm verschil. Convert: 0,0 mm verschil, ook met gezichtsstand aan; bot bewegen doet daarna niets |
| 7 Opnieuw | Alt H, A, Alt R: 0,0 mm verschil met de T-pose |
| Fouten | Apply Pose as Rest Pose: terug in T-pose. Apply op het gezicht: "Modifier cannot be applied to a mesh with shape keys". Gespiegeld plakken: rechts beweegt 0 mm, links verandert |

**Niet nagespeeld**
- De VRM-add-on zelf. De download op GitHub staat voor bots dicht in robots.txt. Menunaam, "geen Bone Dir" en de knop Symmetrize komen uit de broncode (v4.10.8, raw.githubusercontent.com); Get Extensions uit hun README. De gids zegt eerlijk dat wij de andere weg namen.
- Haarbotten met de hand verzetten, rechterbeen met knie, een nieuwere VRoid-export, Blender 4.2.
- De renders gebruiken kleinere hoeken (been 14, knie -24, vingers -15 en -6). Dat van het been staat onder het derde beeld.
