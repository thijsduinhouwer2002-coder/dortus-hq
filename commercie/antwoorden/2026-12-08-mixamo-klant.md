# Antwoord warme koper Click Joints: Mixamo-rig geeft "too thin" (Voorrang bord 8 dec 05:38, issue #1182)

Door de Productbouwer, di 8 dec 2026, versie 2 (±07:55 NL) na keuring Daan #1184. Niets verstuurd. Daan keurt na, daarna eerst Thijs' ja op de tekst (harde regel 4: ondertekend met Thijs, antwoord aan een koper), dan verstuurt de hoofdchat vanaf thijs@dortus.com (mail van 8 dec 04:57, naam en adres staan bij Thijs).

## Wat er mis ging (GEZIEN, pip bpy 5.3.0)
- Fout 1 (gerepareerd op main, b49f7bb): een Mixamo-FBX staat op ware grootte (rig schaal 0,01, 1,7 m). **Convert to mm** koos cm: het figuur werd ±17 mm, dus alles "Too thin". Op de echte Mixamo Y Bot-FBX (three.js r160 `Samba Dancing.fbx`): rig 0,01, oude volgorde gaf 17,5 mm, main geeft 175 mm.
- Fout 2 (gerepareerd op main): Make watertight rekende de voxel 100 keer te fijn onder rig-schaal 0,01; gratis 0.1.5 liep vol in het geheugen.
- **Nieuw, versie 2: ook op de goede maat zijn dunne leden te dun.** Proef op een echt Mixamo-figuur met doorlopende huid: Michelle (Mixamo, three.js r160 `Michelle.glb`, rig schaal 0,01 zoals een Mixamo-FBX). De vier stappen hieronder, **gratis 0.1.5** (zip uit `uitgave/`), Auto aan, plek op de botten van de rig (knie en elleboog op het gewricht, dij en bovenarm halverwege):

| Figuur | Knie | Dij | Elleboog | Bovenarm | Schouder | Nek |
|---|---|---|---|---|---|---|
| 166 mm (Unit Scale 0,1) | Good fit (9,5 mm kogel) | Good fit | Too thin (lid 4,9 mm dik) | Too thin (5,5 mm) | Tight | Too thin (5 tot 6 mm) |
| 250 mm (0,15) | Good fit | Good fit | Good fit (2 mm kogel) | Tight | Good fit | halverwege Too thin; laag bij de schouders Good fit met 2 mm kogel (main, zelfde rekensom) |
| 333 mm (0,2, main) | Good fit | Good fit | Good fit | Good fit | Good fit | laag Good fit |

- Dus: op 166 mm zijn nek en armen van een slank Mixamo-figuur 5 tot 6 mm dik. Een kogel heeft wanden van minstens 0,8 mm nodig; dat past daar niet. Dat is geen fout van de add-on maar van de maat.
- Halverwege de nek van Michelle groeit de bolnaad tot 23 mm, want haar haar hangt tegen de nek en wordt na Make watertight één geheel. Bij zijn figuur kan dat anders zijn (GOK).
- Y Bot zelf is geen eerlijke proef voor nek, knie en elleboog: het lijf bestaat uit 48 losse platen met bollen in de gewrichten (GEZIEN, 48 losse delen in Alpha_Surface). Daar wel: dij Good fit, bovenarm Good fit (175 mm).
- Niet in het antwoord en niet beloofd: een gewricht midden in de borst of de heup. Daar gaf elke maat "Too thin" (platte doorsnede: de trechter komt in de dunne richting buiten de huid). Pro op zijn bestand is ook niet getest.
- Daan zag in #1184 "Too thin" bij elk bot: dat kwam (ook) doordat de FBX-import de staart van elk bot een vaste kant op zet, dus "midden van het bot" lag vaak buiten de mesh (GEZIEN: onderarm-midden raakte in geen enkele richting de huid). Nu: plek op de kop van het bot en richting naar de kop van het volgende bot.

## Antwoord (Engels, voor nakeuring)

Subject: Re: Click Joints and your Mixamo rig

Hi,

Thanks for writing, and sorry for the trouble. This looks like a bug on our side, not your model.

A Mixamo FBX comes into Blender at real size, about 1.7 m. Click Joints then shows "Convert to mm", and that button picked the wrong unit: it made the figure about 17 mm tall. At that size every joint is too thin, the neck too. I tried a Mixamo FBX here and the button did exactly that.

What works today in the free version (I tested these steps on a Mixamo character, not on your file):

1. Select the body mesh. In the Modifier tab, apply the Armature modifier (this keeps the current pose). If Blender says it can't apply because of shape keys, skip this step.
2. Object > Parent > Clear and Keep Transformation, then Object > Apply > Scale.
3. Don't click Convert to mm. Instead go to Scene Properties > Units and set Unit Scale to 0.15. The panel should now say about 250 mm.
4. Click Make watertight if the panel asks for it, then place your joints as usual.

Why 250 mm and not 170 mm: at 170 mm the arms and neck of a slim figure are only about 5 mm thick. A ball joint needs walls of at least 0.8 mm, so it doesn't fit there. On my test character at 170 mm the knees and thighs gave a Good fit, but the elbows and neck didn't. At about 250 mm the elbows and shoulders fit too. For the neck, place the joint low, close to the shoulders. If hair touches the neck, it can get in the way.

If the figure has more than one mesh (body, eyes, clothes), do steps 1 and 2 for each of them.

Both bugs are fixed in our code now (Convert to mm turns a 1.7 m figure into about 170 mm), and the fix goes into the next free version and Pro.

About Pro: Figure from rig reads Mixamo bone names, and it found all 9 joints on our own Mixamo test rig. I haven't run it on a full-size Mixamo file like yours yet. Before you buy, I'd like to try your FBX with Pro, so you know what you'd get. Is that okay with you?

Thanks again for reporting this.

Thijs
Dortus

## Bronnen per zin
- "looks like a bug on our side, not your model": Y Bot-FBX, Convert to mm in gratis 0.1.5 kiest cm (17,5 mm) (GEZIEN, Daan #1184 en deze run). Zijn bestand niet gezien, daarom "looks like".
- "about 1.7 m", "about 17 mm": Y Bot 1,75 m, Michelle 1,66 m (GEZIEN). Zijn hoogte: GOK.
- Stappen 1 tot 4: gedraaid op Michelle (rustpose) met gratis 0.1.5, `object.modifier_apply`, `parent_clear(CLEAR_KEEP_TRANSFORM)`, `transform_apply(scale)`, `scale_length` 0,15 (GEZIEN, tabel boven). Menupaden: Daan #1184 A6 (GEZIEN).
- "about 250 mm": 0,15 geeft bij Michelle 250 mm (GEZIEN); bij een figuur van 1,7 m ±255 mm.
- Shape keys: Blender weigert Apply op een mesh met shape keys (gedrag van Blender, niet zelf geprobeerd op een Mixamo-bestand: GOK dat zijn figuur shape keys heeft).
- "about 5 mm thick", "0.8 mm": elleboog 4,9, bovenarm 5,5, nek 5,2 mm op 166 mm (GEZIEN, `cj_breedte_mm`); grens rood 0,8 mm (`passing.GRENS_ROOD_MM`).
- "knees and thighs Good fit, elbows and neck didn't", "at about 250 mm elbows and shoulders fit": tabel boven, gratis 0.1.5 (GEZIEN).
- "place the joint low", "hair": nek op 10% van nek naar hoofd Good fit met 2 mm kogel op 250 mm, halverwege niet; naad 23 mm door het haar (GEZIEN, main, zelfde `passing.py` als 0.1.5).
- "more than one mesh": Daan #1184 (kan-punt); Make watertight neemt meshes op dezelfde rig mee (`gesloten.figuur_delen`). Niet zelf geprobeerd met meerdere meshes.
- "fixed in our code": main b49f7bb, `e2e/toetsen_schaal.py` (GEZIEN vorige run en Daan).
- "all 9 joints on our own Mixamo test rig": `producten/blender-gewrichten/KAART.md` (#526, #549), architectuur.md (#1152).
