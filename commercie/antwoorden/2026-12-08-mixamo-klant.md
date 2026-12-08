# Antwoord warme koper Click Joints: Mixamo-rig geeft "too thin" (Voorrang bord 8 dec 05:38, issue #1182)

Door de Productbouwer, di 8 dec 2026 ±06:40 NL. Niets verstuurd. Daan keurt, de hoofdchat verstuurt vanaf thijs@dortus.com (mail van 8 dec 04:57, naam en adres staan bij Thijs).

## Wat er mis ging (GEZIEN, pip bpy 5.3.0, gratis 0.1.5 uit `producten/blender-gewrichten/uitgave/click_joints-0.1.5.zip`)
- Een Mixamo-FBX staat in Blender op ware grootte: rig met schaal 0,01, mesh in cm eronder, 1,65 m hoog. Click Joints meldt dan "Mesh is 1653 mm, expected 5 to 500 mm" met de knop **Convert to mm**.
- Die knop koos de eenheid cm: het figuur werd **16,5 mm**. Op 16,5 mm is elk lid te dun, ook de nek: "Too thin here for a ball joint" bij nek, knie en elleboog (proef: eigen testfiguur 165 cm, rig schaal 0,01 zoals Mixamo; niet zijn bestand, dat staat in de mail).
- Met Unit Scale 0,1 (figuur 165 mm) op dezelfde figuur en dezelfde gratis versie: nek, knie en elleboog alle drie **Good fit** (kogel 5, 5,5 en 2 mm).
- Tweede fout: Make watertight rekende de voxel in de eenheden van de mesh, niet van de scene. Onder een rig met schaal 0,01 werd de voxel 100 keer te fijn; in de gratis 0.1.5 liep het geheugen vol (proces gestopt bij 6 GB). Na loskoppelen (stappen hieronder) gewoon 87.622 vlakken en drie keer Good fit.
- Fix op main (komt in de volgende gratis versie en Pro, niet live): Convert to mm kiest nu de grootste maat binnen 5 tot 500 mm (1,65 m wordt 165 mm), "Too thin" noemt de maat als het hele figuur onder 50 mm is, en de voxel rekent met de schaal van het object. Toets `e2e/toetsen_schaal.py`.
- Onze tekst zegt dat Mixamo werkt: dat klopt voor de botnamen in Pro (Figure from rig, 9 van 9 op onze Mixamo-toets van 150 mm, KAART #526). Ware grootte 1,65 m met rig-schaal 0,01 in Pro heb ik niet getest; daarom belooft het antwoord dat niet.

## Antwoord (Engels, voor keuring)

Subject: Re: Click Joints and your Mixamo rig

Hi,

Thanks for writing, and sorry for the trouble. You found a real bug, and it's on our side, not your model.

A Mixamo FBX comes into Blender at real size, about 1.7 m. Click Joints then shows "Convert to mm", and that button picked the wrong unit: it made your figure about 17 mm tall. At that size every joint is too thin, the neck too. I rebuilt this with a test figure set up like a Mixamo file and got the same message on every joint.

What works today in the free version (tested on that same test figure):

1. Select the body mesh. In the Modifier tab, apply the Armature modifier (this keeps the current pose).
2. Object > Parent > Clear and Keep Transformation, then Object > Apply > Scale.
3. Don't click Convert to mm. Instead go to Scene Properties > Units and set Unit Scale to 0.1. The panel should now say about 170 mm.
4. Click Make watertight if the panel asks for it, then place your joints as usual.

With those steps the neck, knee and elbow on my test figure all gave a Good fit. Steps 1 and 2 matter because the free version can run out of memory on Make watertight while the mesh still sits under the Mixamo rig at scale 0.01. That's the second bug I found.

Both bugs are fixed in our code now (Convert to mm turns a 1.7 m figure into about 170 mm), and the fix goes into the next free version and Pro.

About Pro: Figure from rig reads Mixamo bone names, and it found all 9 joints on our own Mixamo test rig. I haven't run it on a full-size Mixamo file like yours yet. Before you buy, I'd like to try your FBX with Pro, so you know what you'd get. Is that okay with you?

Thanks again for reporting this.

Thijs
Dortus

## Bronnen per zin
- "real size, about 1.7 m", "picked the wrong unit", "about 17 mm", "every joint too thin": proef boven (165 cm testfiguur, gratis 0.1.5, Convert to mm gaf 16,5 mm, drie keer TE_DUN, GEZIEN). Afgerond naar 1,7 m en 17 mm omdat Mixamo-figuren verschillen (GOK op zijn hoogte).
- Stappen 1 tot 4 en "Good fit": proef met ONTKOPPEL=1 en Unit Scale 0,1 op gratis 0.1.5 (GEZIEN 06:34 NL). Stap 1 met een Armature-modifier zonder vervorming in de proef; een echte pose heb ik niet getest (GOK dat Apply de pose houdt: zo werkt Apply in Blender).
- "run out of memory": gratis 0.1.5 met Unit Scale 0,01 en 1,0, proces gestopt door geheugen (GEZIEN, dmesg).
- "fixed in our code": main, deze commit, `e2e/toetsen_schaal.py` 0 FOUT en de proef op main (Convert to mm geeft 165,3 mm, drie keer Good fit, GEZIEN).
- "all 9 joints on our own Mixamo test rig": `producten/blender-gewrichten/KAART.md` (#526, #549) en architectuur.md (#1152: Mixamo 9 van 9).
- Niet in het antwoord: wanneer de nieuwe versie live is (dat beslist de hoofdchat).
