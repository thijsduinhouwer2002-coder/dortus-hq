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

## Voorstel (Engels, droom eerst)
- Title (62 tekens): `Your VRoid avatar as a poseable 3D print figure (STL) · Dortus`
- Description (150 tekens): `Your VRoid or VTuber avatar on your desk, in any pose. Click Joints Pro cuts it into STL parts with hinges and ball joints. Free sample figure to try.`
- Eerste zin van de eerste alinea: `You made them in VRoid Studio. Now pick them up: a 3D printed figure of your avatar, as STL parts you print yourself.` (de rest van de alinea blijft gelijk)

H1 blijft. Prijs uit de description: tijdens de actie op Superhive zou "$19" naast 30% korting verwarren; de prijs staat op de pagina zelf. Geen nieuwe claims: STL-export staat al op de pagina en in de docs, scharnieren en kogels ook, de gratis voorbeeldfiguur is /avatar/free-kit/ (al gelinkt). "VTuber avatar": de site heeft al een VTuber-gids voor .vrm; wel "results differ per model" (docs), daarom geen belofte over aantallen gewrichten.

## Patch
`organisatie/codex/team/rollen-2112/vindbaar-vroid.patch` (diff -u, pad `avatar/vroid-figure/index.html`, 3 regels).
- `git apply --check` op een verse curl-kopie in een lege map (21 dec 14:10 NL): OK.
- `git apply --check` in dortus-site (alleen controle, niets toegepast): OK.

Na plaatsen: curl de pagina en controleer title, description en lede; meten via Search Console op deze URL (vertoningen en klikken voor "vroid figure", "vroid 3d print", "vtuber figure stl"), nulmeting is de week vóór plaatsen.
