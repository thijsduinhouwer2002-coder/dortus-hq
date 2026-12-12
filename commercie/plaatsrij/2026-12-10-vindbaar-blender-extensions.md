STATUS: GEPLAATST 12 dec door hoofdchat (Updated successfully, curl GEZIEN). Was: GEKEURD (aparte keurder-agent, keuring plus nakeuring 10 dec 2026, keuring-2026-12-10-vindbaar-winkels.md)

# Vindbaar extensions.blender.org: gratis Click Joints (do 10 dec 2026, vindbaarheids-agent)

Bewerkpagina: extensions.blender.org, Click Joints, Edit (veld Description). Naam, tagline en tags komen uit `blender_manifest.toml` en veranderen alleen met een nieuwe versie: die laat deze kaart staan.
Vaste regel (6.1 en 6.3, `organisatie/kapiteins/clickjoints.md`): geen Pro-reclame in de UI van de extensie. Een verwijzing naar Pro mag alleen in de beschrijving op het platform, en die staat er al. Deze kaart raakt alleen die beschrijving.
Plak alleen de tekst tussen de backticks. Na plaatsen: curl op https://extensions.blender.org/add-ons/click-joints/.

## Waar we nu staan (GEZIEN, curl op `extensions.blender.org/search/?q=`, do 10 dec ±18:35 NL)
| Zoekwoord | Wij | Uitslagen | Top 3 |
|---|---|---|---|
| ball joint | 1 | 1 | wij |
| joints | 1 | 16 | wij, better-ragdoll, linkforge |
| figure | 1 | 16 | wij, reference-scale, gp-select |
| poseable | 1 | 1 | wij |
| action figure | 1 | 2 | wij, gp-select |
| articulated | 3 | 4 | linkforge, smear, wij |
| hinge | 5 | 7 | easy-pivot, windowgen-lite, papercraft-pro |
| 3d print | **14** | 16 | bake-shape-keys, snapsplit, easy-print |
| vroid | **niet** | 3 | moveset, retarget, bulletproof-retarget |
| bjd | niet | 0 | |

855 downloads, versie 0.1.8 (GEZIEN). Op de figuurwoorden zijn we al de enige; daar valt niets te winnen. Bij "3d print" staan de splitters met duizenden downloads boven ons (downloads wegen, GOK); dat verandert tekst niet. Het gat is "vroid": wie een VRoid-avatar wil printen, vindt ons hier niet.

## Huidige tekst (GEZIEN, curl do 10 dec ±18:35 NL)
- Tagline (manifest): `Articulated, poseable 3D print figures: ball joints, bend range.`
- Tags (manifest): Modeling, Mesh, Sculpt
- Beschrijving, eerste 2 zinnen: `Turn a sculpt into an articulated, poseable figure for 3D printing, such as an action figure, a toy, a doll or a figurine. Set the 3D cursor where the joint goes, click Place joint, and Click Joints cuts the mesh into two watertight parts with a ball and socket or a pin, sized with the clearance your printer needs, in millimetres.`
- Alinea Pro: `Want the whole figure at once? Click Joints Pro takes your rigged figure and, with one button, cuts it into printable parts with joints at the shoulders, elbows, hips and knees. Knees and elbows get hinges that stop where your rig stops. It also makes a Fit test strip, so you can find the clearance your printer needs.`

## Nieuwe tekst
| # | Veld | Nieuw |
|---|---|---|
| 1 | Beschrijving, eerste zin (vervangt de huidige eerste zin; de tweede blijft letterlijk) | `Make your own character move, for free: Click Joints turns a sculpt or character into an articulated, poseable figure for 3D printing, such as an action figure, a toy, a doll or a figurine.` |
| 2 | Beschrijving, nieuwe zin direct na de tweede | `No model yet? Load sample character adds a small figure to try it on, and you only need Shift + right click and one button per joint.` |
| 3 | Alinea Pro, eerste zin (rest blijft letterlijk) | `Want the whole figure at once, straight from a VRoid avatar, a VRChat avatar or a Mixamo character? Click Joints Pro takes your rigged figure and, with one button, cuts it into printable parts with joints at the shoulders, elbows, hips and knees.` |

## Waarom, per zoekwoord
| Zoekwoord | Wat het doet | Zeker? |
|---|---|---|
| vroid (niet) | "VRoid" komt in de beschrijving, in de alinea over Pro, waar het waar is (VRoid-avatars zijn een Pro-functie). De gratis versie belooft het niet. | GOK of de zoek de beschrijving leest; retarget-tools komen er wel op zonder "VRoid" in de naam |
| joints, figure, poseable, action figure, ball joint (1) | Woorden blijven; de tagline blijft ongemoeid. | |
| articulated (3), hinge (5) | Blijven in de tekst; geen winst te halen met tekst. | |
| 3d print (14) | Geen tekstwinst: we hebben het woord al, downloads wegen. | GOK |

Droom: de eerste zin opent met "Make your own character move". Zin 2 noemt "Load sample character" (in 0.1.8 sinds vandaag, GEZIEN in What's New) en geeft de beginner de weg zonder eigen model. Geen Pro-knop of upgrade-tekst in de add-on zelf; alleen de beschrijving, zoals regel 6.1 toestaat. Mixamo- en VRChat-rigs leest Pro (`producten/blender-gewrichten/architectuur.md`, #526 en #1152).

## Later, bij de volgende versie (niet nu)
Tags in het manifest: `Import-Export` erbij (we exporteren STL en 3MF; Cleave en Split 3D Print staan op Superhive ook in Import & Export, GEZIEN 26 nov). Effect GOK; laag risico. Tagline laten staan: hij geeft ons plek 1 op vijf woorden.

## Terugval
Niets om te verliezen op de figuurwoorden (tagline en naam veranderen niet). Zakt er toch iets: eerste zin terug (staat hierboven letterlijk).
