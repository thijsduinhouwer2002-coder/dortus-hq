# Keuring zoekpagina VRChat-avatar printen, 5 dec 2026, Daan
Wat ik keurde: repo dortus, tak `vindbaar-vrchat`, commit 965b528, `avatar/gids/vrchat-avatar-3d-print/index.html` (+ link in VRoid-gids en sitemap). Issue #925.
Akkoord: nee (één klein moet-punt, verder klaar)

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | **Shape keys: "right click in the shape key list and choose New Shape from Mix" klopt niet in de Blender waar Pro op getest is.** In Blender 5.3 (bpy 5.3.0, broncode `bl_ui/properties_data_mesh.py`, GEZIEN) geeft rechtsklik in de lijst een menu zonder die knop (Make Basis, Apply to Basis, Duplicate, Move). Het pijltjesmenu naast de lijst heeft "New Combined" (de oude "New Shape from Mix") en "Apply All" (houdt de huidige mix, haalt alle shape keys weg). Een koper die de stap volgt, vindt de knop niet, en zonder het weghalen van shape keys lukt "apply the Armature modifier" in stap 4a ook niet. | feit | hoog | menu zelf openen in 5.3 |
| A2 | Productzinnen gelijk aan de live Gumroad-pagina 1.2.15 (curl 5 dec 14:00): hinge elleboog/knie met eindstop, kogel schouders/heupen/nek, kleding en haar mee gesneden, botnamen, presets met 3D-cursor, Blender 4.2 of nieuwer, gratis versie zonder Figure from rig. | feit | hoog | curl Gumroad |
| A3 | "Automatic Bone Orientation" bestaat in de FBX-import (bpy 5.3, GEZIEN). Unity "Show in Explorer" / "Reveal in Finder" klopt (kennis, niet zelf in Unity bekeken). "100 times too big or too small" staat als "can", geen getal als feit: goed. | feit / vermoeden (Unity) | hoog / midden | Unity openen |
| A4 | Bijschrift beeld woordelijk gelijk aan de live VRoid-gids (curl), beeld laadt (200). Link `#fit-test` bestaat op /click-joints/ (curl). Koopknop: `utm_source=dortus-vrchat&utm_medium=avatar`, zelfde `option` als de live gids: telt voor de zet. | feit | hoog | |

## Deel B: regels
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen claim dat wij printten of dat het klikt; "tested on a VRoid sample avatar, not yet on every BOOTH avatar" is eerlijk. Geen AI-woorden. Licentie-alinea vooraan: goed. | feit | hoog | eerlijk |
| B2 | Geen persoonsgegevens, geen gedachtestreepjes in de tekst. | feit | hoog | |

## Deel C: zou een koper het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Tekst zegt "a ball joint at the shoulders, hips and neck", het bijschrift "since 1.2.15 the hips get a hinge". Voor een VRoid-lezer verwarrend. | Kan: "(on VRoid avatars the hips get a hinge)" achter de zin. | klein |
| C2 | Sterk: begint bij de echte vraag ("VRChat never gives you a file"), daarna precies waar het bestand staat. Dat lost de grootste drempel van deze zoeker op en leidt logisch naar Pro. | | |

Bekeken op 390 en 1366 breed (Playwright, lokaal op 965b528): geen horizontale scroll (390/1366), 0 consolefouten, beeld scherp, leest rustig.

| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit? | 8 | Zelfde stijl en beeld als onze goedgekeurde VRoid-gids; beter dan de gangbare forumuitleg (losse Reddit- en VRChat-forumdraadjes zonder stappen, GOK uit kennis), die stopt bij "rip it" of "ask the creator". |
| Zou ik het kopen op basis hiervan? | 8 | Ja, de stap naar Figure from rig is logisch en eerlijk over wat getest is. |
| Zou Thijs er trots op zijn? | 7 | Nog niet zolang de belangrijkste opruimstap naar een knop wijst die niet bestaat; na A1 een 8. |

## Moet
- **M1 (A1):** shape-key-zin vervangen, bijvoorbeeld: "Pick the face and body you want, then click the small arrow menu next to the shape key list and choose *Apply All*: that keeps this face and removes the shape keys. (In Blender 4.2 the same menu has *New Shape from Mix*; use that and delete the others.)" Liefst zelf even in 4.2 nakijken hoe die knop daar heet.

## Kan
- K1: C1 (hips bij VRoid).

Nakeuring: alleen M1, mag door Lotte of mij. Daarna klaar om te plaatsen.

Webpagina's lees je met curl in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.
