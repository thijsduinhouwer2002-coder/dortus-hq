# Vindbaar: VRoid-figuur (rol 3 Bereik, ma 21 dec 14:10 NL)

Zoektermen: "VRoid figure 3D print", "VRoid 3D print", "VTuber figure STL". Niets gecommit, niets live gezet. Patch: `vindbaar-vroid.patch` naast dit bestand.

## Welke pagina
Uit https://dortus.com/sitemap.xml (curl 21 dec) vijf Engelse kandidaten bekeken (curl, title, description, h1, eerste alinea):

| Pagina | Title | Past bij de zoekterm? |
|---|---|---|
| /avatar/vroid-figure/ | VRoid figure that moves: 3D print your VRoid avatar · Dortus | **beste**: "VRoid figure" en "3D print" in title, h1 en eerste alinea; linkt 2x naar /avatar/free-kit/ en 4x naar Pro |
| /avatar/ | VRoid or VRChat avatar to poseable 3D print figure · Click Joints | breed (VRoid plus VRChat), hoofdpagina, niet aanraken |
| /click-joints/vroid/ | No 3D model yet? Make your VRoid figure, from VRoid Studio to 3D print · Dortus | voor wie nog geen model heeft |
| /avatar/gids/vtuber-model-3d-print/ | How to 3D print your VTuber model (VRM to figure) · Dortus | gids, vangt VTuber al |
| /avatar/gids/vroid-vrm-to-3d-print/ | How to 3D print your VRoid or VRM avatar · Dortus | gids (hoe), geen koopintentie |

Keuze: **/avatar/vroid-figure/**. Live is gelijk aan HEAD van dortus-site (cmp GEZIEN); het bestand staat niet bij de ongecommitte wijzigingen van anderen.

## Huidige tekst (curl 21 dec 14:09 NL)
- Title: `VRoid figure that moves: 3D print your VRoid avatar · Dortus`
- Description: `Your VRoid Studio avatar as a 3D printed figure with knees, elbows, shoulders and neck that move. Print it at home or at a print service. Free to try, Pro $19.`
- H1: `Your VRoid avatar, as a figure that moves. On your desk.`
- Eerste alinea: `You made them in VRoid Studio. Now pick them up. Bend the knees, swing an arm, tilt the head, and leave them on your desk in the pose that is so them. Click Joints turns your VRoid avatar into a figure you can 3D print, with hinges at the hips, knees and elbows and ball joints at the shoulders and neck. Print it at home or at a print service. No Blender experience needed.`

Oordeel: eerlijk (komt overeen met docs en Superhive: kogels nek en schouders, scharnieren heupen, knieën, ellebogen; "No Blender experience needed" mag volgens CLAUDE.md). "VRoid figure" en "3D print" staan erin. Wat mist: **STL** en **VTuber** komen niet voor in title, description of eerste alinea (wel verderop: "Click Joints exports every part as STL or 3MF"). De gratis kit staat niet in de description.

## Voorstel (Engels, droom eerst), herzien na keuring (vindbaar-vroid-keuring.md: moet 1 en mag 1 tot 4)
- Title (62 tekens, nageteld met python): `Your VRoid avatar as a poseable 3D print figure (STL) · Dortus`
- Description (156 tekens, nageteld): `Your VRoid or VRM VTuber avatar on your desk, in the pose you pick. Click Joints Pro turns it into jointed STL parts. Free sample figure STL to print first.`
- Eerste zin van de eerste alinea: `You made them in VRoid Studio. Now pick them up: a 3D printed figure of your avatar, as STL parts ready to print.` (de rest van de alinea blijft gelijk, ook "Print it at home or at a print service.")
- FAQ "free tegen Pro" (zichtbaar r229 en JSON-LD r88, allebei): `places all the main joints in one click with Figure from rig, including hinges with an end stop at the elbows and knees.` wordt `tries the main joints in one click with Figure from rig, including hinges with an end stop at the elbows and knees. Results vary by model: check every joint before you print.` Geen belofte over een Skipped-lijst: een bot dat Pro niet herkent komt daar nooit in (claims-hero-keuring.md, Cat Pilot zonder schouder en zonder melding).

Wat er veranderde na de keuring:
- moet 1: "as STL parts you print yourself" werd "as STL parts ready to print" (de pagina noemt ook een printservice).
- mag 1: "in any pose" werd "in the pose you pick" (gewrichten hebben eindstops).
- mag 2: "VRoid or VTuber" werd "VRoid or VRM VTuber" (een Live2D-VTuber is 2D).
- mag 3: "Free sample figure to try" werd "Free sample figure STL to print first".
- mag 4: FAQ en JSON-LD eerlijk gemaakt, zie hierboven. Tweede ronde (hoofdchat, na Lotte bij claims-hero): de zin over de lijst die zegt waarom eruit, "Results vary by model: check every joint before you print." erin.
- Om onder 160 tekens te blijven: "cuts it into STL parts with hinges and ball joints" werd "turns it into jointed STL parts" (de eerste versie met alle mag-punten was 175 tekens).

H1 blijft. Prijs uit de description: tijdens de actie op Superhive zou "$19" naast 30% korting verwarren; de prijs staat op de pagina zelf.

## Patch
`organisatie/codex/team/rollen-2112/vindbaar-vroid.patch` (diff -u, pad `avatar/vroid-figure/index.html`, 5 regels gewijzigd: title, description, JSON-LD FAQ, lede, zichtbare FAQ).
- Patch opnieuw gemaakt op een verse curl-kopie van 21 dec 14:16 NL: `git apply --check` OK op een aparte kopie van dezelfde curl. JSON-LD na de patch is geldige JSON (json.loads).
- `git apply --check` in dortus-site (alleen controle, niets toegepast): OK.

Na plaatsen: curl de pagina en controleer title, description, lede en beide FAQ-teksten; meten via Search Console op deze URL (vertoningen en klikken voor "vroid figure", "vroid 3d print", "vtuber figure stl"), nulmeting is de week vóór plaatsen.
