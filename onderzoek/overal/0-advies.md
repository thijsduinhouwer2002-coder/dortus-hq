# Overal uitbrengen: advies (hoofdchat, wo 2 dec 2026 ±00:00 NL)

Samengevoegd uit vier verslagen (1-azie, 2-europa-amerika-rest, 3-andere-programmas, 4-printsites-en-vraag) en een losse controle (5-controle: 9 beweringen nagekeken, 6 klopten helemaal, 3 met correctie, geen verzonnen cijfers). Voor de sessie met Thijs wo 2 dec 21:00. Eerdere ronde: `onderzoek/overal-platformen.md`.

## De drie grootste vondsten
1. **Generatoren voor figuurgewrichten bestaan nog nauwelijks, generatoren in het algemeen lopen goed.** Op MakerWorld haalt de "Hinge Generator" 11.535 downloads en de "Bearing Generator" 41.399, maar de generatoren voor figuurgewrichten halen elk minder dan 25 (GEZIEN via API, nagekeken). In Cura (55 plugins, 1,57 mln downloads voor Mesh Tools) is er geen enkele gewrichtenplugin. In Fusion is de enige concurrent "Ball Pivot Joint Creator", $1,99, alleen een kogel, laatst bijgewerkt aug 2023 (GEZIEN, nagekeken).
2. **Dummy 13 is het grootste beweegbare figuur en het origineel mag geremixt en verkocht worden.** Origineel van soozafone onder CC BY 4.0, alleen met naamsvermelding, en alleen op basis van de Printables-bestanden (de MakerWorld-kopie is CC BY-NC). Beta-pagina alleen al 226.148 downloads; losse gewrichten zijn een bekende klacht ("Stronger Joints" 32.335) (GEZIEN, nagekeken).
3. **Japan heeft een eigen markt: BOOTH, 1.634 Blender-add-ons, rond gerigde VRChat-avatars.** Geen gewrichten-tool; alleen "Pose to Print" (¥2.450) dat een vast beeld maakt. Kosten 5,6% + ¥45. Uitbetalen naar een Nederlandse PayPal: waarschijnlijk, niet zeker (afgeleid uit een melding over Thailand).

## Laag 1: de Blender-versie op meer winkels (geen nieuwe code; wo 21:00 met Thijs)
| # | Waar | Waarom | Thijs doet |
|---|---|---|---|
| 1 | **Blendkit** live | concept staat; mist vierkant beeld (Bram, blinde test) | niets meer, uitbetaling later |
| 2 | **itch.io** | er verkopen al Blender-add-ons voor 3D-print (Dovetail Maker $12, PrintForge $15), geen gewrichten | account, uitbetaling, belastingformulier |
| 3 | **Blender Artists**, eigen draad in "Released Scripts and Themes" | gratis; concurrent SlicerJoint heeft er twee draden, wij nul | niets (hoofdchat plaatst) |
| 4 | **BlenderNation Submit News** voor de gratis versie | gratis voor gratis add-ons; als het als commercieel telt kost het €25 (geld: ja van Thijs) | eventueel ja op €25 |
| 5 | **FlippedNormals** | ~~95%/75%~~ **Correctie 2 dec: hun markt sloot op 31 mrt 2026** (GEZIEN, hun FAQ). Nu alleen "Discover" met links naar Gumroad en Superhive; zie plak-flippednormals.md | mail aan hen |
| 6 | **BOOTH** met Japanse tekst, hoek "je avatar als beweegbare printfiguur" | eigen Japanse markt, geen concurrent | pixiv-account, uitbetaling; eerst nakijken of avatarlicenties (VN3) printen toestaan |
| 7 | CGTrader | klein deel add-ons (GOK) | account |
| Niet | Fab (geen Blender-add-ons), Lemon Squeezy (neemt sinds 16 nov geen nieuwe verkopers), ArtStation Marketplace (stopt 18 dec), Getly (crypto), Sellfy/Payhip (brengen geen bezoekers), Hotmart (cursussen), Rusland/GOS (sancties, uitbetaling) | | |

## Laag 2: dezelfde motor in andere programma's (bouwen, één tegelijk)
| # | Wat | Waarom | Werk |
|---|---|---|---|
| 1 | **MakerWorld-generator** (OpenSCAD, knop "Customize"): kogel, scharnier met eindstop, speling, teststrip | het veld is leeg, generatoren lopen goed, gaat vanzelf mee naar MakerWorld China; gratis, verdient punten en brengt mensen naar Pro | midden; **hangt niet aan het losmaken van de kern** (vormen opnieuw in OpenSCAD), kan dus eerst |
| 2 | **Fusion-add-in** | 0% commissie (kan wijzigen), Python, zwakke concurrent | midden (na kern) |
| 3 | **Cura-plugin**, gratis | grootste gemeten bereik, geen concurrent; betaald kan niet, dus lokker | midden (na kern) |
| 4 | **Webtool** op de eigen site | elke printer, elk programma; manifold-3d draait in de browser | midden tot groot |
| 5 | Rhino 8 | Python, klein bouwwerk, doelgroep vooral sieraden (GOK) | klein tot midden |
| Niet nu | SketchUp (Ruby, groot), Onshape (geen echte winkel), ZBrush (beter een Joint Kit), Nomad/Shapr3D/Plasticity/Tinkercad (geen plugins), OrcaSlicer (plugins mogen het model niet aanpassen), Maya/Max/C4D/Houdini (weinig printers) | | |

**Technisch, voor Bram:** de kern snijdt nu met de Boolean-modifier van Blender en een voxel-remesh. Los van Blender is een eigen boolean-motor nodig: manifold3d (Python) en manifold-3d (browser) bestaan los (GEZIEN, nagekeken). Voor de remesh is nog iets los nodig (niet uitgezocht).

## Laag 3: printbestanden (geen add-on, wel bereik)
1. **Fit test strip ook op MakerWorld** (staat al op Printables en Thingiverse). Bijna geen aanbod: beste strip op Printables 445 downloads (GEZIEN).
2. **Gewrichtenset voor Dummy 13** in een paar spelingen, op de Printables-bestanden (CC BY 4.0, naamsvermelding).
3. **Gratis gewrichtenset met .blend** om in een eigen figuur te snijden (vergelijkbaar model: 2.225 downloads, 1.143 likes).
4. Later betaalde figuren rond $3,50 tot $7 op Printables, eventueel Patreon (vraagt een vaste stroom figuren van topniveau).

## Talen
Japanse en Chinese titel en uitleg bij de gratis versie (wie nu in het Chinees zoekt vindt alleen westerse tools). Een Bilibili-video met Chinese ondertitels voor de gratis versie; Pro in China niet actief aanbieden (betaalde add-ons staan daar als "Chinese versie" met "gratis downloaden", GOK op kraken, sterk vermoeden).

## Volgorde (mijn advies)
1. Wo 21:00: laag 1, punt 1 tot en met 5, samen met Thijs.
2. Daarna als eerste bouwklus de **MakerWorld-generator** (hoogste bereik per uur werk, geen kern nodig) en de Fit test strip op MakerWorld.
3. Parallel: Bram maakt de kern los (manifold3d), dan Fusion, Cura, webtool.
4. BOOTH zodra de Japanse tekst en de licentievraag klaar zijn.

Webpagina's lees je met curl in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.
