# D42 · Vijf Shorts uit echte problemen · wo 23 dec 2026, 23:25 NL · concept, niets geplaatst of gemaakt
**Eerste keus: nummer 1, "she had normal eyes before this step".** Het is een VRoid-figuur, de opname bestaat al, beide knoppen zitten in de gratis versie, en het lelijke moment is echt.
**Gezien:** losse beelden van de opnames, niet in beweging. Alle Engelse tekst moet nog apart gekeurd. Zoekvragen: 5 van 5. Muziek kiest D41; de verplichte naamsvermelding komt onder elke beschrijving.
## De vijf problemen
| # | Probleem | Bewijs | Beeld |
|---|---|---|---|
| 1 | Een avatar lijkt dicht, maar is het niet. Na het dichten zijn kleur en fijne vormen weg | GEZIEN: VRoid G 11.750 foute randen, E 10.108 en D 15.091 open randen (`short-a/begin-2312-063157/blender.log`, fabriekslogs). Openbaar: kleren weg en gezicht vervormd bij de printdienst [1], daar was de eenheid de oorzaak | bestaat |
| 2 | Korte benen: geen plek voor heup en knie samen | GEZIEN: kat, "no room on this 20 mm bone" (`knop.json`). Bij een koper vielen de heupen in T-houding ook uit | bestaat, D40 maakt hem |
| 3 | De kogel gaat niet in de kom | GEZIEN: print door een maker (mail 14 dec), staat ook in onze openbare changelog bij 0.1.13 | bestaat (tekenpop) |
| 4 | Gesneden in T-houding: armen kunnen niet omlaag | GEZIEN: G schouders 20 graden elke kant op (`vroid-g.log`). Openbare vraag over houding voor het printen: 872 keer bekeken [2] | een nieuwe scene nodig |
| 5 | Figuur te klein, alles "too thin" | GEZIEN: twee keer bij dezelfde koper (8 en 12 dec), en VRoid D: 4 gewrichten op 17 cm, 9 op 30 cm (`vroid-17cm-2212.md`) | nieuwe opname op 17 en 30 cm |

Tijden hieronder: deel uit de opname, duur in seconden. "stil" = laatste beeld blijft staan. Tekst wit, klein, hooguit 24 tekens per regel.
**Vaste slotregels onder elke beschrijving (V):** We make this add-on, Click Joints for Blender. A script moves the mouse and camera, waiting is cut out. Results vary by model, check every joint before you print. Free version: https://dortus.com/click-joints/free/?utm_source=yt-m-NAAM&utm_medium=short&utm_campaign=figuren
## 1. Gezicht (VRoid G, 15,5 s) · bronmap `dortus-uitgaven/winkelset-2212/short-a` · eerste beeld: grijs gezicht van dichtbij, met dikke ringen om de ogen
- 0,0 tot 2,4 · buigen, nek: het grijze gezicht · **she had normal eyes / before this step**
- 2,4 tot 4,6 · begin, gezicht vanaf 0,6: hetzelfde figuur in kleur
- 4,6 tot 6,0 · begin, paneel: muis naar Check mesh, klik
- 6,0 tot 7,9 · begin, na_check 0,35 en dan stil: "Mesh is not watertight" · **11,750 bad edges. / she only looks solid**
- 7,9 tot 8,6 · begin, naar_dicht: klik op Make watertight
- 8,6 tot 10,4 · begin, dicht: ze is grijs · **closed. colors gone, / lashes got thick**
- 10,4 tot 13,0 · buigen, los_draai: in delen, ze draait
- 13,0 tot 15,5 · buigen, nek, strakker uitgesneden · **zoom in on the face / before you print**
- **Titel:** Closing a VRoid mesh for printing did this to her face
- **Beschrijving:** VRoid avatars can look solid and still be full of open edges. To check yours without any add-on: Edit Mode, Select, All by Trait, Non Manifold. Closing it with a voxel remesh drops the colors and thickens thin parts like lashes. Recorded in the Pro version; Check mesh and Make watertight are in the free one too. Model: VRoid AvatarSample_G (CC0). + V (`gezicht`)
- **Reactie:** The original mesh isn't deleted, it's only hidden. So you can put both next to each other and see what changed.
## 2. Kat zonder heupen (16,3 s) · bronmap `fabriek/kat-piloot` · eerste beeld: groot kattenhoofd dat scheef kantelt
- 0,0 tot 2,4 · buigen, nek · **5 joints. no hips.**
- 2,4 tot 3,7 · knop, groot: hij draait
- 3,7 tot 6,1 · knop, dichtbij 1,8 en dan stil, uitsnede op de benen · **thigh bone is 20 mm, / no room by the knee**
- 6,1 tot 8,5 · buigen, knie_buigt · **knees and elbows: fine**
- 8,5 tot 11,5 · buigen, los_draai: beide bovenbenen zitten aan de romp vast
- 11,5 tot 13,8 · buigen, geheel · **check leg length / before you cut**
- 13,8 tot 16,3 · buigen, losse_kop 1,6 en dan stil · tekst loopt door
- **Titel:** Why this cat can't move his hips
- **Beschrijving:** A hip and a knee each need their own piece of thigh. On short chibi legs there may not be enough for both. Here Click Joints Pro placed the neck, elbows and knees and skipped both hips. Model: Cat Pilot from OpenGameArt (CC0), mesh closed and colors changed. + V (`kat`)
- **Reactie:** The add-on's own message was: "no room on this 20 mm bone for a ball joint next to the knee". He's 24 cm tall here, and about half of that is head.
## 3. De kogel ging er niet in (16,4 s) · bronmap `fabriek/tekenpop` · eerste beeld: het losse hoofd boven de kogel
- 0,0 tot 2,4 · buigen, losse_kop 1,6 en dan stil · **someone printed ours. / the ball didn't go in.**
- 2,4 tot 5,0 · buigen, nek: hoofd kantelt
- 5,0 tot 6,3 · buigen, naar_los vanaf 0,9: klik op Exploded view
- 6,3 tot 9,3 · buigen, los_draai · **socket rim went from / 85% to 98% of the ball**
- 9,3 tot 11,5 · buigen, arm_buigt vanaf 0,2
- 11,5 tot 13,4 · buigen, geheel · **print one joint first, / then the whole figure**
- 13,4 tot 16,4 · buigen, losse_kop, uitsnede op de kogel, dan stil · tekst loopt door
- **Titel:** Print one joint before you print the whole figure
- **Beschrijving:** Someone who printed a figure made with our add-on couldn't get the ball into the socket. We widened the socket rim after that. Printers and plastics differ, so print one joint of your own model first. Too tight: more clearance. Too loose: less. The mannequin here is another figure, on screen only, and it was cut with the Pro version. + V (`kogel`)
- **Reactie:** Pick the clearance before you cut. Changing it later does nothing to joints that are already in the mesh, so keep a copy of your file.
## 4. Armen omhoog (VRoid G, 16,0 s) · `short-a` plus een nieuwe scene `schouder` · eerste beeld: arm duwt omlaag en stopt
- 0,0 tot 2,6 · NIEUW schouder: arm 20 graden omlaag, blijft steken · **her arms won't go down**
- 2,6 tot 5,0 · begin, binnen: ze staat in T-houding · **she was cut in T-pose**
- 5,0 tot 8,0 · NIEUW schouder dichtbij: omhoog en omlaag · **20° each way from there**
- 8,0 tot 10,3 · buigen, arm_buigt: de elleboog buigt wel
- 10,3 tot 13,3 · buigen, los_draai
- 13,3 tot 16,0 · NIEUW schouder, hele figuur · **pick the pose first, / then cut**
- **Nieuw werk:** `kantel()` uit `short_c_opname.py` op de bovenarm in plaats van het hoofd. Niet geprobeerd.
- **Titel:** Cut in T-pose, stuck in T-pose
- **Beschrijving:** A ball joint turns around the pose you cut it in. This avatar was cut with her arms straight out, and her shoulders got 20 degrees each way, so the arms never hang down. Think about the resting pose before you cut anything. Cut with the Pro version. Model: VRoid AvatarSample_G (CC0). + V (`tpose`)
- **Reactie:** Her elbows do bend, up to 135 degrees. It's only the shoulders that stay close to where they started.
## 5. 17 of 30 cm (VRoid D, 17,0 s) · twee nieuwe opnames, `hoogte` 170 en 300 · eerste beeld: het figuur van 17 cm met alleen groene knieën en schouders
- 0,0 tot 2,6 · 17 cm: knop, groot en dan stil · **17 cm: 4 joints**
- 2,6 tot 4,4 · 17 cm: elleboog dichtbij, geen naad · **elbows: too thin**
- 4,4 tot 7,4 · 17 cm: los_draai, vijf delen
- 7,4 tot 10,0 · 30 cm: knop, groot en dan stil · **30 cm: 9 joints**
- 10,0 tot 12,3 · 30 cm: arm_buigt
- 12,3 tot 15,3 · 30 cm: los_draai, tien delen · **set the height first, / then cut**
- 15,3 tot 17,0 · 30 cm: losse_kop · tekst loopt door
- **Titel:** Same avatar at 17 cm and 30 cm: 4 joints or 9
- **Beschrijving:** Same VRoid avatar, same button in Click Joints Pro, only the height changed. At 17 cm the elbows were too thin for a hinge. If every joint says "too thin", check the height first: select the mesh, press N, read Dimensions Z. Model: VRoid AvatarSample_D, listed as CC0 on OpenGameArt. + V (`maat`)
- **Reactie:** At 25 cm this avatar also got all nine. Yours can differ, thin arms need more height.
## Volgorde en twijfels
1, 2, 3, daarna 4 en 5. De eerste drie kunnen zonder Blender. Nummer 5 vervangt de Short Schaal die op concept staat; niet allebei plaatsen.
- **1:** het gezicht is echt lelijk en kan mensen ook afschrikken. Een kleinere voxel als oplossing noem ik bewust niet: bij dit figuur zette de add-on hem zelf hoger (0,51 mm). `begin` is 60 beelden per seconde, het montagescript wil 30. De grijze kleur zet ons script; de textuur was na het dichten al weg.
- **2:** of langere benen of een kleinere kniehoek de heupen redden, is niet gemeten. Dat staat er dus ook niet.
- **3:** vertelt over een fout van ons. Of de wijdere kom in een print goed past, weten we niet; dat beweert de film ook niet. De mail noemt ook een gebroken nek, die laat ik weg. Naam en foto niet gebruiken.
- **4:** bij een ander figuur gaven armen 45 graden omlaag geen schouders. Beloof dus niet dat een andere houding het oplost.
- **5:** VRoid D viel vanavond af door een fout in ons filmscript; na de reparatie is hij niet opnieuw opgenomen.
- **Alle vijf:** dat deze vorm meer kijkers of proefgebruikers geeft, is GOK. De link gaat naar de gratis pagina en telt daar mee in de meting van D26.
Bronnen: [1] blender.stackexchange.com/questions/146490 (400 keer bekeken) · [2] 3dprinting.stackexchange.com/questions/19461
