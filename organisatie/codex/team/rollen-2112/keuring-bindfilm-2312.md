# Keuring film "Bone Heat Weighting" · wo 23 dec 2026 · aparte keurder
Wat ik keurde: `bone-heat-2312-162051.mp4` (6:24), .srt, YouTube-tekst en miniatuur. **Akkoord: nee. Cijfer 6,5.** Opbouw, beeld en getallen zijn goed. De film slaat stappen over die een beginner niet kan raden, en zegt niet hoe Click Bind het op de andere figuren deed.
Bekeken: een beeld per 3 seconden plus 16 extra (GEZIEN), opnamescript, `opname.json`, M27. Bijna alles hieronder kan in `lang_bind_knippen.json`, zonder nieuwe opname; breedte en leestijd van de zinnen zijn nagerekend.
## Moet (blokkeert)
**A. Overgeslagen stappen.** Na Ctrl+P of Ctrl+Z is de rig actief: Tab opent dan de botten, niet het lijf. Het script klikte steeds eerst op het lijf of wisselde van stand, zonder het te tonen. Nieuwe toetsteksten:
| Tijd | Knip | Wordt |
|---|---|---|
| 0:14 | kijk_tab | `Click the body, Tab` |
| 0:44, 2:11, 3:04 | f1_tab, b_tab, c_tab | `Click the body, Tab, A` |
| 0:52 | f1_los_klik (nu leeg) | `Tab` |
| 1:24 | j_eerste | `Object Mode: click, Shift + click` |
| 1:39 | hand_menu | `Click the part, Shift + click the rig, Ctrl + P` |
| 1:44 | hand_tab | `Click the part, Tab, A` |
| 2:25 | fix2_menu | `Tab, body first, rig last, Ctrl + P` |
| 3:15 | k_schaal_menu | `A, then Ctrl + A` |
| 3:19 | k_klik | `Click the body, Shift + D, Enter` |
| 3:25 | k_paneel (nu leeg) | `Click the original's eye icon` (het script verborg het origineel stil; anders lijkt H bij 3:45 niets te doen) |
| 3:48 | k_weg_menu | `A, then X` (zonder A wist X niets) |
| 4:42 | k_controle_tab | `Click the original, Tab` |

**B. Teksten in beeld** (`/` = nieuwe regel)
- 0:35: `Save a copy. Then press Ctrl+Z / until the parenting is gone.` (het script drukte zes keer)
- 1:39: `Does one small hard part still fail? / Give it to one bone by hand, before you join.` (1:37 toont een mesh, 1:44 weer zes delen)
- 1:47: `Object Data (green triangle) > Vertex Groups: / pick the bone, keep Weight at 1, click Assign.` (het tabblad staat nergens in beeld)
- 3:15: splitsen. 4,1 s de huidige zin, dan 5,8 s: `Several meshes? Shift+D them all, / then join the copies with Ctrl+J.` (de fix is voor figuren met lagen, die stap ontbreekt)
- 3:25: eerste regel `Object Data (green triangle) > Remesh > Voxel.`
- 3:56: `Press Tab and show the original again. / Bind the copy: With Automatic Weights.`
- 5:06: `Automatic Weights failed here too. Fix 1 clears it, / but splits the avatar into 417 parts to bind and rejoin.` Nu staat "Fix 1 clears the warning" 4 s lang naast de grote foutmelding. De tekst van 4:59 wordt alleen `A VRoid avatar, its own weights removed first.`
**C. 2:56 tot 3:04:** de muis wijst "Floor" aan en het vinkje Face Orientation blijft leeg terwijl het figuur rood is. Minstens een kader om die regel (1080p: x 1080 tot 1240, y 750 tot 775 in c_rood). Beter: run `naden` opnieuw met een echte klik.
**D. Eerlijkheid.** Beide voorbeelden zijn winst; de uitslag van 20 is 11 winst, 5 gelijk, 4 verlies. De film zwijgt erover, de beschrijving zegt "some". Knip `r_cb` van 5 naar 11 s: 4,5 s de huidige zin, dan 6,5 s: `We tested 20 characters. Against the best of Automatic / Weights and fix 1: 11 better, 5 about even, 4 worse.`
Beschrijving, vervang "On some other models a free fix did as well or better, so try those first." door: "The knight was measured the same way. Across 20 characters, against the best of Automatic Weights and fix 1, Click Bind was clearly better on 11, about even on 5 and worse on 4. Both examples in this video are among the 11, so try the free fixes first."
## Klopt
19 (19,2), 13 (13,4), 73 (73,3), 0 (0,0) en 417 kloppen met M27 en de opname. Menunamen komen uit echte Blender 5.3. Opening: fout groot in beeld vanaf de eerste seconde. Beide links 200; $14.99 staat op Gumroad en dortus.com, Gumroad noemt 0.2.4. Geen namen, mappaden of Nederlands gezien, ook niet in de bestandsgegevens.
## Kan later
- Inkorten, samen ongeveer 20 s: 1:14 van 9,4 naar 5 s (zelfde beeld als 0:06); 2:46 "Still a good habit" weg (4,6 s); 5:25 van 10,6 naar 6 s; 6:01 van 12,3 naar 9,5 s. Click Bind vult nu 84 s, 22% van de film.
- 0:35 menu licht "New" op, niet "Save Copy". 5:35 toont een andere houding dan de gemeten. De kopie heet ineens "proxy".
- Beschrijving "first two figures" wordt "The plain grey figures": er zijn er drie. dortus.com/click-bind/ noemt nog 0.2.3.
- Miniatuur: 8. FAILED? en FIXED. leesbaar op 168 px, de melding pas vanaf 360 px. Eerlijk: rechts is de gratis fix 1.
## Niet gecontroleerd
De stappen zelf in Blender, de film op echte snelheid, muziek (nog niet aanwezig), andere YouTube-video's over deze fout, en de blinde test van de miniatuur (volgens de keurregels nodig voor akkoord).
