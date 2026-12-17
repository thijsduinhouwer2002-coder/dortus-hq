# TEAM-BIND-SCHOEN: schoen bij diepe kniebuiging (Click Bind 0.2.3)

Opdracht van Codex, 17 dec. Geen productwijziging: `producten/` is niet aangeraakt.

## Eerder herstelwerk
Niet eerder opgelost. Het scheuren staat sinds 15 dec als bekende grens in `producten/bind-to-rig/LEESMIJ.md` (regel 190, 196),
`keuring/2026-12-15-v01.md` C2, `keuring/2026-12-16-v022.md` A4 en winkelbeeld 5 ("Limit: shoe and knee deform").
De posecontrole waarschuwt er niet voor (LEESMIJ regel 80). Hier opnieuw bevestigd: `pose_waarschuwingen` is leeg.

## Proef (één commando, uit deze map)
```
"C:/Users/thijs/Tools/blender/blender-5.3.0-windows-x64/blender.exe" -b --factory-startup -P schoen.py -- C:/Users/thijs/Projects/dortus-uitgaven/click-bind-modellen/D.glb uit C:/Users/thijs/Projects/dortus-hq/producten/bind-to-rig huidig
```
Voor de werkkopie: laatste twee argumenten `<deze map>/werkkopie werk`. Duur GEZIEN: 2 min 37 s voor D.
Pose vast: rechter dij 60 graden naar voren, rechter knie 85 graden naar achteren (zelfde hoeken als winkelbeeld 5).
Schoen = punten die in de eigen VRoid-gewichten voor minstens 50% aan voet plus tenen hangen (D: 480 punten, 1067 randen).
Maten: randrek van schoenranden in % van de rustlengte, verplaatsing t.o.v. de eigen gewichten in % van de modelhoogte.

## Uitslag (GEZIEN, Blender 5.3.0, `uit/*.json`)
| model | versie | rek max | rek p99 | afw max | afw p95 | voetgewicht gem |
|---|---|---|---|---|---|---|
| VRoid D | eigen gewichten | 0,0% | 0,0% | 0 | 0 | 0,97 |
| VRoid D | Click Bind 0.2.3 | 322,1% | 172,1% | 7,0% | 6,14% | 0,889 |
| VRoid D | werkkopie voeten stijf | 0,0% | 0,0% | 0,0% | 0,0% | 1,0 |
| Knight (controle) | eigen gewichten | 32,3% | 9,3% | 0 | 0 | 0,864 |
| Knight (controle) | Click Bind 0.2.3 | 21,5% | 11,5% | 0,29% | 0,19% | 0,82 |
| Knight (controle) | werkkopie voeten stijf | 3,5% | 0,0% | 0,72% | 0,61% | 0,828 |

Reproduceerbaar: ja, sterk. Beelden: `uit/D-eigen-huidig-werk.png` en `uit/Knight-eigen-huidig-werk.png` (links eigen, midden 0.2.3, rechts werkkopie).

## Wat het beeld laat zien
- Oorzaak (GEZIEN in het middenbeeld): de gebogen schoen wordt naar de **staande** schoen getrokken. Het is geen voet die te zwak aan de voet hangt, maar gewicht van het andere been (of de dij) op de schoenpunten. Diagnose per bot is niet gedraaid (tijd), dat is de volgende stap.
- Werkkopie: de schoen zelf blijft heel, maar er komt een **nieuwe naad net boven de schoen** (enkel/kous): die punten hangen niet voor 50% aan de voet en houden het lekgewicht. Mijn maat ziet die naad niet, want hij meet alleen schoenpunten. De patch is dus een halve oplossing en zo niet klaar voor het product.
- Controle Knight: schoenrek gaat omlaag (21,5 naar 3,5%), maar de afwijking van Knights eigen gewichten stijgt (0,29 naar 0,72% van de hoogte), omdat Knight zelf zijn dij laat meetrekken aan de schoen. Niet kapot, wel anders.

## Patch
`voeten-stijf.patch` (git diff tegen `producten/bind-to-rig/click_bind/kern.py`): na `beperk` houden punten met voet plus tenen >= 0,5 alleen gewicht van voet, tenen en onderbeen. Toepassen met `git apply --ignore-whitespace` (CRLF-bestand).

## Waar ik ben en wat de betere correctie is (GOK)
Niet af binnen 28 minuten. Betere correctie: aan de bron het lek tussen de benen dichten, dus voor elk punt dat aan het rechterbeen hangt alle gewicht van de linker beenketen wegzetten (en andersom), en dan pas de voet stijf. Daarna een extra maat voor de enkelnaad (randrek van punten met onderbeengewicht >= 0,5 onder de knie). Gedaan: proef, meting, beelden, eerste patch. Niet gedaan: diagnose per bot, tweede correctie, E en F.
