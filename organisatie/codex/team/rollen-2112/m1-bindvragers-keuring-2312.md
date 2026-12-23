# Keuring M1-antwoorden (YouTube, account Dortusapps), wo 23 dec 2026, aparte keurder
**Uitslag: 0 ongewijzigd goed, 7 AANGEPAST, 1 AFGEKEURD (5). Plaatsen: 1, 4, 3, 2, één per dag. 6, 7 en 8 zijn reserve. Niets geplaatst.**
Gelezen met curl: handleiding 4.5, 5.0 en latest, broncode 4.5 en main. Niet gedaan: Blender gedraaid, YouTube geopend. De vragen ken ik dus alleen uit M1's samenvatting.
## Klopt "P > By Loose Parts en alles opnieuw binden"? Ja, met twee aanvullingen
- **Meerdere delen tegelijk mag.** Eerst alle meshes, armature als laatste (handleiding). Blender rekent per object apart en gaat na een mislukt deel gewoon door (`object_relations.cc`).
- **Waarom het helpt:** de zichtlijn naar het bot wordt alleen getoetst aan de eigen mesh. Een knoop die achter de jas zat, ziet na het splitsen zijn bot vaak wel. Eén onbereikbaar deel kan de som voor de hele mesh onoplosbaar maken; dan krijgt meestal geen enkel bot gewicht (onze lezing van `meshlaplacian.cc` en `linear_solver.cc`).
- **Een deel zonder bereikbaar bot** krijgt ook apart geen gewicht: lege groepen, en het blijft staan als je poseert. Dat moet met de hand. De melding noemt het deel niet. Ontbrak in M1.
- **Eerst M > By Distance.** Modellen met dubbele punten op de UV-naden vallen anders in honderden stukjes uiteen. Ontbrak in 1 en 7. Alles op een kopie.
## Oordeel en definitieve tekst (alleen de tekst tussen de merktekens plaatsen)
**1. AANGEPAST.** By Distance, Object Mode en de achterblijvers toegevoegd.
<!-- m1-1-begin -->AI models are often many loose pieces, and one no bone can reach can break the whole bind. On a copy: Edit Mode, select all, M > By Distance, then P > By Loose Parts. In Object Mode select all parts, armature last, Ctrl+P > With Automatic Weights. Weight leftover parts by hand. I make a paid add-on, Click Bind.<!-- m1-1-eind -->
**2. AANGEPAST.** "Often" was niet bewezen; zegt nu wat je met het foute deel doet.
<!-- m1-2-begin -->It can be one loose bit no bone can reach, like an eye or a button. On a copy: Edit Mode, select all, M > By Distance, bind again. Still failing? P > By Loose Parts, then bind the parts one by one and weight the failing one by hand. Too many parts? I make Click Bind, a paid add-on.<!-- m1-2-eind -->
**3. AANGEPAST.** Toets L toegevoegd, en wat er daarna met het losse deel moet.
<!-- m1-3-begin -->Even when the bones fit inside, every separate piece needs a bone it can reach. On an angel I'd suspect the halo or loose feathers. In Edit Mode hover one, press L, P > Selection, and bind the body alone. If that works, weight the loose piece by hand. If not, I make a paid add-on for that, Click Bind.<!-- m1-3-eind -->
**4. AANGEPAST.** Staat Deform uit, dan is er geen groep in plaats van een blauwe; dat stond verkeerd om.
<!-- m1-4-begin -->Select the mesh and look for an arm bone's name under Object Data > Vertex Groups. Not there? Turn on Deform for that bone and bind again. There, but all blue in Weight Paint? It got no weight: Edit Mode, select all, M > By Distance, bind again. Still blue? I make a paid add-on for that, Click Bind.<!-- m1-4-eind -->
**5. AFGEKEURD.** Oorzaak onbekend, vraag 30 tot 59 dagen oud, al een reactie. Een gok met een betaald product erachter leest als reclame.
**6. AANGEPAST, reserve.** Losse voeten kunnen gewoon niet geselecteerd zijn geweest.
<!-- m1-6-begin -->Are the feet separate objects? Select them too, armature last, bind again. If not, they probably have no weight: in Edit Mode select one foot, pick the foot bone's vertex group, Weight 1, Assign. No such group? Turn on Deform for that bone first. I make Click Bind, a paid add-on that reports bones without weight.<!-- m1-6-eind -->
**7. AANGEPAST, reserve.** Eerst By Distance in plaats van meteen splitsen.
<!-- m1-7-begin -->Select the mesh first, Shift-click the armature last, then Ctrl+P > With Automatic Weights, and test in Pose Mode. If you see "Bone Heat Weighting: failed", your steps were fine and the mesh is the problem. On a copy: Edit Mode, select all, M > By Distance, bind again. I make a paid add-on for that second case, Click Bind.<!-- m1-7-eind -->
**8. AANGEPAST, reserve.** De losse helm bleef in de oude tekst achter.
<!-- m1-8-begin -->Does the mesh have an Armature modifier pointing at your rig? If not: mesh, then rig, Ctrl+P > With Automatic Weights. If so, the weights may be empty. The helmet is often loose: in Edit Mode hover, L, P > Selection. Bind the suit alone, weight the helmet to the head bone. I make a paid add-on, Click Bind.<!-- m1-8-eind -->

## Volgorde (samen met Click Joints hooguit 2 per dag)
| Dag | Tekst | Waarom |
|---|---|---|
| wo 23 dec | 1 | past het best, nog geen reactie |
| do 24 dec | 4 | verste vraag, nog geen reactie |
| vr 25 dec | 3 | onze foutmelding; eerst de 2 reacties lezen |
| za 26 dec | 2 | zelfde video als 1, daarom drie dagen ertussen |

Vooraf: lees de hele vraag. Opgelost, weg of anders dan M1 schreef: overslaan. Vervanger: 7, dan 8, dan 6 (6 niet op de dag van 3).
**Toon:** gratis hulp eerst, geen link, geen belofte, "I make" en "paid" in elke tekst, slotzin wisselt.
