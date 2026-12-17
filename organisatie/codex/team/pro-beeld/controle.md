# Pro-omslag TEAM-PRO-BEELD, zelfcontrole (do 17 dec 2026, 11:23 NL)

Bestanden: `pro-omslag-1280x720.png`, `pro-omslag-390.png` (390x219), bron `render_pro.py` (Blender 5.3, EEVEE, `blender -b`) en `maak_omslag.py` (opmaak en tekst met PIL). Nog niet blind getest, niet gekeurd, niet geplaatst.

Bron: AvatarSample_F uit de openbare kit (release voorbeeldfiguur-F, ZIP sha256 `794e3eba…d9085f`, GEZIEN), de 9 Body_*.stl zonder bewerking. Pose: functie `pose()` en `angles()` letterlijk uit `../../droombeelden/controle-f/standen.py`, t = 1.0. GEZIEN in de Blender-uitvoer: ellebogen 86 en 85, schouder -7 en 17, heup 29, knie 93; dat is stand 32 uit `standen.csv` met 0 snijdende vlakparen.

Opnieuw maken:
```sh
blender -b --factory-startup --python-exit-code 1 --python render_pro.py -- <map met Body_*.stl> <rendermap>
python maak_omslag.py <rendermap> .
```

| Eis uit de keuring van 17 dec | Gehaald? | Hoe, met bewijs |
|---|---|---|
| Moet 1: gewrichten zichtbaar op 390 px, inzet met kogel plus kom | ja | Uitsnede rechterschouder (kogel op de romp, kom in de bovenarm, arm 55 graden gedraaid zodat de kom naar de camera kijkt). Vak 520x350 op 1280, GEZIEN 158x106 px op 390 (eis minstens 80 px). Kogel en kom met eigen ogen herkend in pro-omslag-390.png. |
| Moet 2: geen "Poseable." naast een T-pose | ja | Het woord staat er niet. Wel dezelfde figuur in de gecontroleerde digitale pose, met "Same figure, posed" en "Blender render". |
| Moet 3a: droom terug, figuur uit de T-pose | ja | Zwaaiende F met gebogen knie (93) en ellebogen (86, 85) als grootste figuur. |
| Moet 3b: figuur met gezicht in kleur via materiaal | nee, bewust | De STL heeft geen ogen (die zaten alleen in de textuur; beelddag-README: "Er zijn geen ogen bijgetekend"). Ogen tekenen zou een STL tonen die de koper niet krijgt (regel 5). De vormen van het gezicht in de STL zijn wel zichtbaar door de 3/4-kijkhoek. Beslissing aan Codex. |
| Moet 3c: geen vitrine-indruk, rendervermelding groter, "colors and characters for illustration" | ja | Geen plank, boeken of sokkels. Onderbalk "Blender render · colors and character for illustration", letter 38 px op 1280 = 11,6 px op 390 (GEZIEN, berekend uit de fontmaat); hoogte van "Blender render" 29 px = 8,8 px op 390. |
| Opdracht Codex: dezelfde F in pose EN in onderdelen | ja | Rechts dezelfde 9 delen in rustpose uit elkaar geschoven, label "9 STL parts" (GEZIEN: 9 Body_*.stl in de kit). |
| Echte Blender-render, geen AI-beeld | ja | Alle drie figuurbeelden uit render_pro.py; alleen achtergrond, kader en tekst komen uit PIL. |
| Geen fysieke claim (geprint, klikt, poseerbaar) | ja | Tekst: "Your avatar, as jointed STL parts", "Click Joints Pro · Blender add-on", labels en vermelding. Geen print, klik of stevigheid beweerd. |
| Kan: figuur groter, minder lege ruimte (B) | deels | Geposeerde figuur 575 van 720 px hoog. De uit elkaar geschoven delen blijven klein (400 px breed op 1280, 122 px op 390); daarom de uitsnede. |
| Kan: drie korte voordelen zoals Cleave | nee | Weggelaten om de 390-versie rustig te houden. |

Zwakke punten (eerlijk): de delen rechts zijn op 390 klein; de torso is bleek tegen de donkere achtergrond; geen gezicht in kleur; de uitsnede toont alleen het schoudergewricht uit één kijkhoek, geen scharnier van knie of elleboog. Kleuren zijn Blender-materialen, geen printkleur.
