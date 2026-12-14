# Keuring VRoid-gids "No 3D model yet? Start in VRoid Studio", 14 dec 2026, aparte keurder (agent)
Wat ik keurde: dortus-site/click-joints/vroid/index.html (nog niet live, wordt https://dortus.com/click-joints/vroid/), plus de ongecommitte diff in dortus-site (docs, gids-index, llms.txt, sitemap.xml) en de schermafdruk desk.png (1280 breed).
Akkoord: nee

Alles nagelopen met curl op 14 dec: Steam 1486350, extensions.blender.org/add-ons/vrm/, vrm-addon-for-blender.info import-pagina, het VRoid FAQ-artikel en de zoekpagina van vroid.pixiv.help (gaven 200, geen 403), dortus.com/click-joints/ en /click-joints/docs/, download.blender.org/release/. Beelden met Read bekeken.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Titel, h1 en og zeggen "No 3D model yet? Start in VRoid Studio"; title en description bevatten "VRoid figure" en "VRoid Studio to 3D print". De droomzin staat direct onder de h1. Vindbaarheid zoals gevraagd. | feit | hoog | |
| A2 | VRoid Studio gratis, Windows 10/11 en macOS 11, presets, sliders, haar met de pen tool, tekenen op textures, ontwikkelaar pixiv Inc.: klopt met de Steam-pagina (Free To Play, "picking preset items and playing around with the parameters' sliders", "draw hair bundles with the pen tool", "draw on both the UV mapped textures and your 3D model"). | feit | hoog | |
| A3 | "Click Export VRM at the top right" met als bron het FAQ-artikel "How do I export a model as VRM?". Dat artikel gaat over de **dress-up feature** (XAvatar/XRoid): "This article explains how to export avatars edited with VRoid Studio's dress-up feature". In de gewone editor is het volgens het artikel "I want to learn more about the VRM export feature": "go to the export icon at the top right and select "Export VRM"". De zin op de pagina slaat dus een stap over en de bron past niet bij de gewone route. | feit | hoog | zoekresultaten https://vroid.pixiv.help/hc/en-us/search?query=export+as+VRM+camera |
| A4 | VRM Add-on for Blender: gratis, GPL 3+ (en MIT), op Blender Extensions, voegt File > Import > VRM (.vrm) toe: klopt met beide bronnen. Compatibiliteit Blender 4.2 tot en met 5.3, "Unsupported 5.4 and above". Nieuwste Blender nu 5.3, dus nu in orde. | feit | hoog | bij Blender 5.4 werkt deze route niet meer tot de add-on bijwerkt |
| A5 | glTF-route (.vrm hernoemen naar .glb, File > Import > glTF 2.0, Bone Dir Temperance) is echt getest met Click Joints: `e2e/toetsen_reis_vroid.py` volgt de gids letterlijk (architectuur.md, kopersreis VRoid 11 dec) en proeven/vroid-avatarsample-d.md. Zelfde tekst als de live docs. | feit | hoog | |
| A6 | De VRM Add-on-route is **niet** getest met Click Joints (in de proef alleen "zoals de VRM Add-on ook doet, GOK"). De pagina zegt eerlijk "The way we tested" bij glTF, maar zet de add-on ernaast als gelijkwaardig alternatief "so you can open the file as it is", zonder te zeggen dat die niet getest is. Een beginner kiest de makkelijkste weg. | feit (niet getest), vermoeden (dat het misgaat) | hoog / laag | één run van Figure from rig op AvatarSample_D na import met de VRM Add-on |
| A7 | 30 cm, "much smaller, and the elbows are skipped": klopt met de proef (200 mm: ellebogen overgeslagen). Make watertight, Check mesh, Place joint, Figure from rig, Shift + rechtsklik, STL/3MF in mm, 3MF in Bambu Studio, PrusaSlicer en Cura, Convert to mm: klopt met de live docs. | feit | hoog | |
| A8 | Pro "list shows how far each joint bends, in degrees, and why a joint was skipped": klopt (figuur.regel: "Knee · Hinge · 0–135°", docs: "Skipped: with the reason"). Heup "ball joint or a hinge that swings the leg forward" en scharnieren met eindstop: klopt met docs. | feit | hoog | |
| A9 | Beeldonderschrift "AvatarSample_D (CC0) at 30 cm, Make watertight en Figure from rig, Pro 1.2.25: 9 of 9 joints. Renders in Blender, not prints." Zelfde als op de landing. | feit | hoog | |
| A10 | Prijs $19 en Gumroad-link (duinhouwer8, zelfde option-code) kloppen met de landing. | feit | hoog | |
| A11 | Alle ankers bestaan: docs #convert #check #place #from-rig #format #clearance; landing #results #pro-demo #fit-test #pro. /avatar/free-kit/, /avatar/gids/vroid-vrm-to-3d-print/ en beide beelden geven 200. Lokaal 200. | feit | hoog | |
| A12 | De docs zeggen "Pro works best in 4.5 or newer"; de gids noemt alleen 4.2. | feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen v1.3-functies: geen pin als standaard, geen dubbele knie, graden worden alleen getoond (bestaat al), niet ingevuld; geen voorbeeld van de snede, elastiek of wisselgezichten. | feit | hoog | masterplan |
| B2 | Nergens dat wij printten of dat het klikt; "Renders in Blender, not prints"; geen "not print tested". | feit | hoog | regel 5 |
| B3 | Geen AI genoemd, geen AI-beeld. | feit | hoog | regel 5 |
| B4 | Beelden vroid-front.jpg en vroid-exploded.jpg: label "Render" staat erbij; volgens de nep-rok-check (12 dec) zijn media/results/vroid-* "nee". Zelf bekeken: rok en delen eigen kleuren, geen losse rokband. | feit | hoog | nep-rok-check |
| B5 | Geen persoonsgegevens; check.py: OK. | feit | hoog | regel 2 |
| B6 | Geen em dash in het bestand (0 gevonden). | feit | hoog | regel 8 |
| B7 | Links naar buiten naar onze winkels (extensions header en knop, Gumroad) hebben utm_source=vroid-gids met eigen utm_content voor de header. | feit | hoog | meten |
| B8 | Diff in dortus-site: één regel in docs (naar de gids, met umami-event), één in gids-index, één in llms.txt, één in sitemap (lastmod 2026-12-14). Klein en juist. | feit | hoog | |
| B9 | "No Blender experience needed" mag volgens de koers. | feit | hoog | CLAUDE.md |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | De droom ("in your hand ... you can pose") wordt verteld maar niet getoond: beide beelden zijn een stijve T-pose, klein (ongeveer 280 px breed op een scherm van 1280), en de rechterhelft van de kop is leeg. | Een groter beeld in een houding (gebogen elleboog en knie, hoofd gedraaid), label Render, zonder nep-rok. vroid-joints.jpg toont al een gebogen been, maar oogt ook stijf. | midden |
| C2 | De lastigste stap voor een beginner is Bone Dir Temperance: dat veld zit verstopt in het zijpaneel van het importvenster. Geen enkele stap heeft een schermafdruk. | Eén schermafdruk van het glTF-importvenster met Bone Dir omcirkeld; eventueel één van de export-knop in VRoid Studio. | klein tot midden |
| C3 | Doelkoper is o.a. een Japanse VTuber; er is een Japanse pagina (/ja/avatar/) maar geen link. | Kleine link "日本語" naar /ja/avatar/. | klein |
| C4 | De volgorde is goed: droom, 6 stappen, gratis knop, Pro $19, gratis demo, gratis printkit. De tip over lange rokken en dunne armen is eerlijk en nuttig. Tekst is helder en kort. | | |

## Deel C: is het goed genoeg?
Geen hoofdbeeld van een winkel, dus geen blinde test vereist; wel vergeleken met de officiële VRoid-handleidingen (vroid.pixiv.help, elke stap met schermafdruk) en met de eigen gidsen op dortus.com.
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 7 | Net en in de huisstijl, maar twee kleine T-pose-renders en nul schermafdrukken; de VRoid FAQ toont elke stap met beeld. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Als VTuber met printer: ja, ik zou de gratis versie proberen; de weg is duidelijk en eerlijk. |
| Zou Thijs er trots op zijn? | 7 | De droom staat er in woorden, niet in beeld; "droom verkopen" vraagt om een figuur in een houding. |

## Moet (blokkeert akkoord)
1. Stap 2 en bron: "click the export icon at the top right, then Export VRM" en als bron het artikel "I want to learn more about the VRM export feature" (het huidige artikel gaat over de dress-up feature). (A3)
2. VRM Add-on-route eerlijk labelen, bijv. "(not tested with Click Joints yet; if joints are skipped, use the first way)". (A6)
3. De droom zichtbaar maken: kopbeeld groter en minstens één render van de VRoid-figuur in een houding, label Render, zonder nep-rok. (C1)

## Kan (mag later)
1. Schermafdruk van het glTF-importvenster met Bone Dir Temperance. (C2)
2. Link naar de Japanse pagina /ja/avatar/. (C3)
3. "Pro works best in 4.5 or newer" toevoegen, zoals in de docs. (A12)
4. In de gaten houden: de VRM Add-on werkt niet in Blender 5.4 en hoger; bij die release de zin aanpassen. (A4)

Nakeuring: alleen Moet 1 tot 3.

## Nakeuring Moet 1 tot 3, 14 dec 2026, zelfde keurder
Wat ik keurde: dortus-site/click-joints/vroid/index.html na de reparatie, schermafdruk desk3.png.
Akkoord: ja

| # | Moet | Uitslag | Bewijs |
|---|---|---|---|
| 1 | Stap 2 en bron | Opgelost. Stap 2 en JSON-LD: "click the export icon at the top right, then Export VRM". Bron is nu artikel 15760756822297 "I want to learn more about the VRM export feature"; met curl 200 en daar staat letterlijk "go to the export icon at the top right and select "Export VRM"". | curl, regel 48, 111, 158 |
| 2 | VRM Add-on eerlijk labelen | Opgelost: "Not tested with Click Joints yet: if joints are skipped, use the first way." | regel 117 |
| 3 | Droom zichtbaar | Opgelost voor zover eerlijk kan. Kopbeeld nu tot 980 px breed, groot vooraan vroid-joints.jpg met een knie gebogen op zijn scharnier, bijschrift met "Render" en "Large: a knee bent on its hinge". Beeld is "nee" in de nep-rok-check. Zelf bekeken in desk3.png: de gebogen knie is goed te zien, de pagina oogt veel voller. | desk3.png, regel 31, 90, 94 |

Ook verwerkt: Kan 2 (link /ja/avatar/, geeft 200) en Kan 3 (Pro best in 4.5 of nieuwer). Geen em dash, check.py OK.

Cijfers opnieuw: uiterlijk 8 (groot beeld met een bewegend gewricht, rustige opbouw), kopen 8, trots 8.

Kan (blijft, mag later):
1. Een render in een echte figuurhouding (armen omlaag, hoofd gedraaid, elleboog en knie gebogen) zodra die er eerlijk is zonder nep-rok; de armen in het grote beeld staan nog in T-houding.
2. Schermafdruk van het glTF-importvenster met Bone Dir Temperance.
3. Bij Blender 5.4 de zin over de VRM Add-on nakijken.
