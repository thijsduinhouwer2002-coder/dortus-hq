# Persmap Click Bind · CONCEPT, eerst keuren · stand 0.2.4, 24 dec 2026
Klaar om te plakken. Na 0.3: alle getallen, beeld 1, beeld 3 en de clip vervangen (LEESMIJ punt 3).

## Beelden en clip
| Wat | Bestand | Bijschrift (altijd meesturen) |
|---|---|---|
| Beeld 1, 2400x1200 | `ontwerp/winkelset/bind-hoofdbeeld/hoofd-1-losse-delen.jpg` | Same character, rig and pose in Blender 5.3. Left: loose parts separated without merging doubles, then Automatic Weights. Right: Click Bind 0.2.4. One of the good results, on a character we used while building the add-on. Only the background was colored. |
| Beeld 2, 2400x1200 | `ontwerp/winkelset/bind-hoofdbeeld/hoofd-3-vroid-dichtbij.jpg` | 3D render. The same VRoid sample avatar and rig. Left: Automatic Weights failed, so the arms stay put; the gold bars show the arm bones. Right: Click Bind 0.2.3. This avatar bound well. Of 13 VRoid and anime avatars in our test, 4 were a usable start. |
| Beeld 3, 1460x821 | `beeld-3-verslag.jpg` (deze map) | Screenshot from Blender 5.3. The Click Bind panel after one click, with the report. |
| Clip, 11,9 s, 1280x720, geen geluid | maken met `clip.py` | Screen recording in Blender 5.3. First: loose parts separated without merging doubles, then Automatic Weights. Then one click on Bind to rig, and the same pose. This is one of the good results, on a character we used while building the add-on. The 3.6-second wait is cut out and the mouse pointer was drawn in later. For free, switching off Deform on the control bones also kept this hand whole, but the collar, shoulder and hip were still out of place. |

Alle drie zelf bekeken op 24 dec. De clip heeft nog geen adres: na keuring op de perskit van dortus.com zetten.

## Kort (32 woorden)
> Click Bind is a Blender add-on for characters that tear or stay put when you pose them. One click tries another way to bind the mesh to the rig it already has.

## Lang
> You raise the arm bone, and the hand tears apart or the arm stays put. Sometimes Blender adds "Bone Heat Weighting: failed to find solution for one or more bones".
>
> Click Bind is for that moment. Select your meshes and the rig you already have, and click Bind to rig. It builds a temporary closed surface around the character, lets Blender weight that, and moves the weights back to your own meshes. A report shows which vertices still have no weight.
>
> It doesn't save every model. We tested 98 characters, eight of which we had used while building it. On the other 90, Click Bind gave a usable start on 37. The free voxel copy route gave 35 (a script did the steps in our test), and the free add-on Surface Heat Diffuse Skinning 26. So try the free routes first. What you pay for is the voxel route in one click, plus the report.
>
> Click Bind costs $14.99 once, for Blender 4.2 or newer. Not usable on your character? Full refund within 30 days.

## Zin voor de FAQ op Superhive, vraag "Can I fix the error for free?"
Achter `then separate the loose parts (P, By Loose Parts).`:
> If your rig has IK targets or other control bones, select each one and untick Deform in its Bone properties.

## Feiten met bron
| Feit | Bron |
|---|---|
| Bruikbaar op 98: Click Bind 45, voxelkopie 40, Surface Heat 30, Automatic Weights 8. Op de andere 90: 37, 35, 26, 5 | nagerekend door D56 en D64 uit 98 ruwe metingen; openbaar op https://dortus.com/click-bind/ (GEZIEN) |
| Bruikbaar = hooguit 1% punten zonder gewicht, 25% verkeerd en 10% van de hoogte extra rek | `keuring-d56-2412.md`, `d56-gumroad-2412.txt` nr 8 |
| Dichter bij het origineel: Surface Heat op 49, Click Bind op 44, gelijk op 5 | zelfde |
| 90% of meer zonder gewicht op 5 figuren, waarvan 2 VRoid | zelfde |
| Ridder, foute punten van de 100: losse delen 73, eerst samenvoegen 64, ook stuurbotten uit 37, Click Bind 0 | `dortus-uitgaven/bindmeting-gratis-eerlijk-2412/tabel-kaykit.md` (GEZIEN) |
| Prijs $14.99, Blender 4.2 of nieuwer, getest op 4.2 LTS, 4.3 en 5.3, GPL-3.0, paneel Engels | perskit dortus.com (GEZIEN 24 dec) |
| Op Superhive sinds | [DATUM invullen op dag 0] |

**Niet zeggen:** beter dan gratis, werkt op elk figuur, sneller dan Surface Heat, 0.3 voordat hij in de winkel staat, macOS.

## Links per ontvanger
S = `https://superhivemarket.com/products/click-bind` (adres pas zeker als hij live is). P = `https://dortus.com/click-joints/press/`
| Ontvanger | Achter S of P plakken |
|---|---|
| blendereverything en NewCgi | `?utm_source=blendereverything&utm_medium=video&utm_campaign=bind-start` |
| askNK | `?utm_source=asknk&utm_medium=video&utm_campaign=bind-start` |
| InspirationTuts en CG Vortex | `?utm_source=inspirationtuts&utm_medium=video&utm_campaign=bind-start` |
| Wie er zelf om vraagt | `?utm_source=pers-[naam]&utm_medium=pers&utm_campaign=bind-start` |
| Onze site naar Superhive | `?utm_source=dortus-com&utm_medium=click-bind&utm_campaign=bind-start` |
| Film van 25 dec naar Superhive | `?utm_source=youtube-bone-heat&utm_medium=video&utm_campaign=bind-start` |

## Licenties en gebruik
- **Knight** (beeld 1, 3 en clip): Kay Lousberg, KayKit Adventurers Character Pack, [CC0](https://raw.githubusercontent.com/KayKit-Game-Assets/KayKit-Character-Pack-Adventures-1.0/main/LICENSE.txt) (GEZIEN). Naam noemen hoeft niet, doen we wel.
- **AvatarSample_D** (beeld 2): VRoid Project, staat als CC0 op [OpenGameArt](https://opengameart.org/content/vroid-studio-cc0-models).
- Onze beelden en teksten: `You may use everything on this page in articles and videos about Click Bind.` (zelfde afspraak als op de perskit)

## Contact
Thijs, Dortus. Het openbare adres staat onderaan de perskit (P). Vraagt iemand hoe het gemaakt is: eerst Thijs.
