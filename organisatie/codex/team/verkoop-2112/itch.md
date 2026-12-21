# PRO-2112-B: Pro-alinea voor de gratis Click Joints-pagina op itch.io

Status: moet-punt uit PRO-2112-B-keuring.md verwerkt (zin over de gratis versie), klaar voor nakeuring van die zin. Niet geplaatst. Plaatsen doet de hoofdchat na keuring.

Pagina: https://thijs-dortus.itch.io/click-joints (gratis versie)
Bron gelezen met curl op 21 dec 2026: de live itch-pagina en https://dortus.com/click-joints/docs/ (sectie `#from-rig`, plus de stap "Bring in your character" voor VRoid).

## Invoegplek

Onder de kop `Want a whole figure that moves?`, na de gif en de alinea met de demo-aanbieding, direct voor de regel `Click Joints Pro: duinhouwer8.gumroad.com/l/click-joints-pro`.

De nieuwe alinea **vervangt** de bestaande alinea "Want your whole character as a poseable figure? ...". Die zegt grotendeels hetzelfde; ernaast zetten geeft twee Pro-uitleggen achter elkaar.

Omliggende live tekst (letterlijk), boven:

> Not sure Pro works on your character? Email your rigged model to thijs@dortus.com with the subject "Pro demo" and we'll send you pictures of Pro on your own figure, free.

Omliggende live tekst (letterlijk), onder (blijft staan):

> Click Joints Pro: duinhouwer8.gumroad.com/l/click-joints-pro
> (link: https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=itch-free&utm_medium=conversie&utm_campaign=pro)

## Oude tekst (wordt vervangen)

> Want your whole character as a poseable figure? Click Joints Pro (paid) does it with one button, Figure from rig: it reads common rigs (Mixamo, VRoid, Rigify, Auto-Rig Pro and more) and puts the joints in at the shoulders, elbows, hips, knees and neck. Knees and elbows become hinges that stop where your rig stops, or at a preset per body part. No Blender experience needed. Everything above is in the free version. In the panel you see what Pro adds, with a lock; click one to read what it does.

## Nieuwe alinea (Engels, zo plaatsen)

> Picture your own character standing on your desk, posed the way you like. Click Joints Pro gets you there with one button, Figure from rig: it reads the rig and places the joints in one click: ball joints at the shoulders and neck, a ball joint or a hinge at the hips, and hinges at the elbows and knees that stop where your rig stops (or at 135° when the rig has no limit). The free version above places ball and pin joints one at a time; the hinges with an end stop are Pro. It reads VRoid avatars (.vrm), Mixamo and VRChat FBX, Rigify, MMD, CATS and Unity humanoid bone names. No Blender experience needed. Results vary by model: check every joint before you print. See exactly how it works: [Figure from rig in the guide](https://dortus.com/click-joints/docs/?utm_source=itch&utm_medium=store-page&utm_campaign=free-to-pro#from-rig)

HTML voor het itch-veld:

```html
<p>Picture your own character standing on your desk, posed the way you like. Click Joints Pro gets you there with one button, Figure from rig: it reads the rig and places the joints in one click: ball joints at the shoulders and neck, a ball joint or a hinge at the hips, and hinges at the elbows and knees that stop where your rig stops (or at 135° when the rig has no limit). The free version above places ball and pin joints one at a time; the hinges with an end stop are Pro. It reads VRoid avatars (.vrm), Mixamo and VRChat FBX, Rigify, MMD, CATS and Unity humanoid bone names. No Blender experience needed. Results vary by model: check every joint before you print. See exactly how it works: <a href="https://dortus.com/click-joints/docs/?utm_source=itch&amp;utm_medium=store-page&amp;utm_campaign=free-to-pro#from-rig">Figure from rig in the guide</a></p>
```

## Elke bewering tegen de gids

| Bewering | Bron in docs |
|---|---|
| Eén knop Figure from rig, "places the joints in one click" (21 dec: was "every main joint at once", claimlijst A1/A3) | `#from-rig`: "Reads the rig and places a joint on each main bone"; gekeurde hero: "places the joints in one click. Results vary by model." |
| Kogel bij schouders en nek, kogel of scharnier bij heupen, scharnier met eindstop bij elleboog en knie | `#from-rig`, zelfde zin |
| Stopt waar de rig stopt, anders 135° | `#from-rig`: Limit Rotation of IK-limiet, "Without a limit in the rig, it uses the preset: 135° for elbows and knees" |
| VRoid (.vrm) | docs, stap "Bring in your character": .vrm hernoemen naar .glb en importeren; plus gids "From VRoid to a poseable figure" |
| Mixamo, VRChat FBX, Rigify, MMD, CATS, Unity humanoid | `#from-rig`: "Rigify, Mixamo, MMD and common names", "Mixamo or VRChat FBX?", "also reads CATS and Unity humanoid bone names" |
| Gratis: kogel en pen, één per keer; scharnieren met eindstop alleen Pro | vergelijkingstabel `#compare-table`, letterlijk: "Ball and pin joints, one at a time, with bend range, fit colour, clearance in mm, Make watertight, STL and 3MF: Free Yes" en "Hinges with an end stop at elbows and knees: Free No, Pro Personal Yes, Studio Yes" |
| "Results vary by model: check every joint before you print." (21 dec: vervangt "skips it and tells you which joint and why", claimlijst A2: een niet herkend bot wordt niet gemeld, Cat Pilot) | claimlijst A2 en `rollen-2112/claims-hero-keuring.md` |
| No Blender experience needed | toegestaan volgens CLAUDE.md, staat al op de live pagina |

Bewust weggelaten: Auto-Rig Pro, Unreal, Character Creator, Biped en Daz. Die staan wel in de docs (samenvatting "What Pro adds" bij de vergelijkingstabel), niet in `#from-rig`; de rij namen is zo al lang genoeg en de gids achter de link noemt ze. Verder weggelaten: "all 9 joints", elke belofte dat alles past of klikt, printclaims, AI.

## Gecontroleerde bestemming

```
curl -sI "https://dortus.com/click-joints/docs/?utm_source=itch&utm_medium=store-page&utm_campaign=free-to-pro#from-rig"
HTTP/1.1 200 OK
curl -L ... -> 200, redirects=0
```

Anker bestaat: `<div class="opt" id="from-rig">` in de live docs (21 dec 2026), direct onder de sectie "Figure from rig and Figure joints PRO" (`id="figure"`).

Meting: `utm_source=itch`, `utm_medium=store-page`, `utm_campaign=free-to-pro`. Deze combinatie komt nog nergens anders voor, dus kliks van deze alinea zijn apart te tellen naast `itch-free` en `itch-free-gif`.

## Geen dubbele oproep

De pagina heeft nu twee koopknoppen naar Gumroad: `utm_source=itch-free-gif` (onder de gif) en `utm_source=itch-free` (regel "Click Joints Pro: ..."). Beide blijven ongewijzigd. De nieuwe alinea voegt geen derde koopknop toe: de enige link gaat naar de uitleg in de gids, niet naar de winkel. Doordat de oude uitlegalinea vervalt, staat er één Pro-uitleg en blijft het aantal koopoproepen twee. Beelden (de gif) blijven onaangeraakt.
