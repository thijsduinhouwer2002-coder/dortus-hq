# V1: antwoord en artikel voor CGDive over Click Bind (23 dec 2026)
CONCEPT, niet gekeurd, niets verstuurd.

## 1. Antwoord aan CGDive

<!-- antwoord-begin -->
Hi,

Thanks for looking at Click Bind. I know you can't answer everyone.

Yes, I'd love to write that article. My idea: "Bone Heat Weighting failed: what to try first". Under 700 words: free Blender fixes, a quick start and the limits.

You should know that Click Bind was built with Claude, an AI assistant, and the article is drafted with it too. Is that OK for your site?

Which format suits you: Google Doc, Markdown, images, a recording? And would you like an affiliate link?

Thijs
<!-- antwoord-eind -->

### Moet de AI-zin in dit antwoord? Advies: ja
- **De regel staat niet in de FAQ.** De FAQ noemt AI nergens (GEZIEN 23 dec, curl). Hij staat op https://addons.cgdive.com/pages/suggest-a-new-tool, letterlijk: "About Gen AI Tools: I do not have a category for Generative AI tools and none is planned at the moment. AI tool submissions will be ignored."
- Die regel gaat over AI-gereedschap als product. Click Bind is dat niet: in de code zit geen AI-model en geen netwerkaanroep (GEZIEN). We overtreden de regel dus niet, maar hij kan er wel gevoelig voor zijn.
- Toch nu melden: hij vraagt een "original article" en zet zijn naam eronder. Hoort hij het pas na plaatsing, dan zijn we hem kwijt. Risico: hij haakt nu af. Dat is goedkoper dan later.
- Zegt hij nee tegen AI-tekst, dan sturen we dit concept niet. Thijs kan dan zelf een korte tekst schrijven, of we vragen alleen om de vermelding.

### Affiliate: eerst een ja van Thijs
- Op Gumroad staat affiliate voor Click Bind UIT. Alleen Click Joints Pro (40%) en Click Cuts (30%) staan aan (stand volgens de hoofdchat, niet zelf nagekeken).
- Zijn FAQ: "If it is a paid addon, I'd highly appreciate it if you could make me an affiliate." De vraag in het antwoord noemt daarom geen percentage.
- Wil Thijs geen affiliate op Click Bind, haal dan "And would you like an affiliate link?" weg voor het versturen.

## 2. Concept-artikel

<!-- artikel-begin -->
# Bone Heat Weighting failed: what to try first

*Disclosure: this article is by the maker of Click Bind, a paid add-on covered below. Both the add-on and this text were made with help from Claude, an AI assistant.*

You parent a character to its armature with Automatic Weights, and Blender says: "Bone Heat Weighting: failed to find solution for one or more bones". You move a bone and the mesh stays put.

## Why it happens

Automatic Weights treats bones as heat sources and spreads that heat across the mesh. A vertex takes heat from its nearest bone only if no other surface blocks the straight line between them.

Layered characters can break this, like a jacket over a shirt or an eyeball inside a head. If no vertex on a disconnected piece can see its nearest bone, that piece gets no heat, and the calculation can fail for the whole object.

## Free things to try first

Work on a copy. We have not measured how often each step fixes the error.

1. **Merge doubles.** In Edit Mode, select all and use Mesh > Merge > By Distance. Unconnected points in the same spot split a surface into pieces.
2. **Recalculate normals.** Select all and press Shift+N. Blender uses normals when it picks the nearest bone.
3. **Apply scale.** In Object Mode, press Ctrl+A > Scale. Good practice, but Blender already works in world space here, so it may not clear the error.
4. **Split off loose parts.** In Edit Mode, press P > By Loose Parts, then bind the main body alone. If that works, one of the other pieces was the problem.
5. **Use a voxel copy as a weight donor.**
   - Duplicate the character and join the copy into one object.
   - Run a Voxel remesh from Object Data properties > Remesh.
   - Bind that copy with Automatic Weights.
   - Parent the original using With Empty Groups.
   - Select the copy, then the original, and enter Weight Paint Mode.
   - Run Weights > Transfer Weights. In the Adjust Last Operation panel, transfer all layers, match them by name and set Vertex Mapping to Nearest Face Interpolated.

If step 5 gives you good weights, you don't need an add-on.

## Where Click Bind fits

Click Bind automates the idea behind step 5. It adds a finer surface around each hand it finds and reports what still has no weight.

**It may help** with layered, anime-style characters such as VRoid avatars, if you already have a rig that fits.

**Skip it** if Automatic Weights already works: on our clean test models it did no better. It doesn't build a rig, and it isn't meant for scanned statues.

## Quick start (version 0.2.3, Blender 4.2 or newer)

1. **Install.** Go to Edit > Preferences > Get Extensions, open the menu at the top right and choose Install from Disk. Pick the zip without unpacking it.
2. **Select.** Save a copy of your file. In Object Mode, select your meshes and the armature.
3. **Check.** Press N and open the Click Bind tab. Leave Separate parts on Auto.
4. **Bind.** Click Bind to rig. This replaces existing weights for deform bones.
5. **Read and pose.** The report lists vertices without weight and bones that got nothing. Test an arm and a knee. Ctrl+Z undoes the bind.

It refuses, and tells you why, if a mesh shares its data with another object, has a Mirror modifier, or has a locked vertex group for a deform bone.

## What we measured

We imported a VRoid sample avatar into Blender 5.3 and removed its weights. Automatic Weights left most of the vertices without weights. Click Bind gave all 25,152 a weight, and the arms and fingers followed the rig.

These are our own tests. We also tried five characters with a Mixamo skeleton: two followed the rig, two needed touch-ups on small parts, and on one a jacket flap still stretched a little.

## Limits

A weight on every vertex doesn't guarantee a good pose. The avatar's shoe still tore in a deep knee bend. An arm can pull the torso along, and clothing can follow the wrong bone. Check shoulders, fingers, skirts and shoes, and expect some weight painting.

Click Bind costs $14.99 before tax: https://duinhouwer8.gumroad.com/l/clickbind
<!-- artikel-eind -->

### Nagekeken
| Bewering | Bron |
|---|---|
| Oorzaak, zichtlijn, normalen | Blender-broncode `meshlaplacian.cc` (main, 23 dec): `heat_ray_source_visible`, `heat_source_distance`, foutmelding op regel 794. "Can fail for the whole object" is onze lezing van die code, geen proef. |
| Schaal | `armature_skinning.cc`: punten en botten gaan eerst naar wereldmaat. De bekende tip "schaal toepassen" helpt daarom waarschijnlijk niet vanzelf; het artikel zegt dat eerlijk. |
| Merge, Shift+N, Apply Scale, By Loose Parts, Voxel, Empty Groups, Transfer Weights, Install from Disk | Blender 5.3-handleiding, met curl gelezen. Die raadt een voxelmesh af als mesh die zelf vervormt; hier geeft hij alleen gewichten door. |
| Snelle start en weigeringen | `click_bind/__init__.py` en `controle.py`, versie 0.2.3 |
| Metingen en grenzen | live Gumroad-pagina en dortus.com/click-bind/, 23 dec |

**Niet getest:** de vijf gratis stappen zijn niet in Blender nagelopen (deze ronde mocht geen Blender draaien). Laat stap 5 voor inzending een keer echt uitvoeren, vooral de menunamen bij Transfer Weights.
**Weten we wel, staat niet op de live pagina:** de proef met de VRoid gebruikte botimport TEMPERANCE. Met de standaardimport gaf de posecontrole bij twee van de drie VRoid-figuren een kniewaarschuwing (LEESMIJ, 16 dec). Vraagt hij door, dan eerlijk noemen.

## 3. Beelden (alle vier bekeken, bestaan al)
Map: `C:/Users/thijs/Projects/dortus-uitgaven/winkelset-2212/gumroad-rest/winkel/`

1. `bind-3-meting-en-1920x1080.jpg`, bij "What we measured": "The same VRoid sample avatar and rig, bound with Automatic Weights and with Click Bind. The gold lines show the arm bones. 3D render."
2. `bind-4-handen-en-1920x1080.jpg`, bij "Where Click Bind fits": "Fingers bent in Pose Mode after binding with Fine hands on. 3D render."
3. `bind-5-grenzen-en-1920x1080.jpg`, bij "Limits": "Left: the shoe deforms in a deep knee bend. Right: on a clean mesh, Automatic Weights and Click Bind both work. CesiumMan by Cesium, CC BY 4.0. 3D render."
4. Reserve: `bind-hoofd-en-1920x1080.jpg`: "Before and after on the same rig. 3D render." Oogt het meest als reclame, dus alleen als hij een kopbeeld vraagt.

De beelden dragen ons logo en een kop. Vraagt hij neutrale beelden, dan staan er kale renders in `gumroad-rest/renders/bind-voor.png` en `bind-na.png` (die twee niet bekeken).
