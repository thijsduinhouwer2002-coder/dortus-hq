# V1c: definitief artikel voor CGDive (23 dec 2026, aparte keurder als eindredacteur)
Uitslag: v1b AFGEKEURD op lengte en op zinnen die de proef niet steunt. De tekst hieronder (738 woorden) is GOEDGEKEURD. Niets verstuurd.

<!-- artikel-begin -->
# Bone Heat Weighting failed: what to try first

*Disclosure: this article is by the maker of Click Bind, a paid add-on covered below. The free steps come first and don't need it.*

You parent a character to its armature with Automatic Weights, and Blender says: "Bone Heat Weighting: failed to find solution for one or more bones". You move a bone and the mesh stays put.

## Why it happens

Automatic Weights spreads heat from the bones across the mesh. A vertex takes heat from its nearest bone only if no other surface blocks the way. Think of a button floating in front of a shirt: the chest blocks its view of the spine. A few loose pieces like that can make the whole object fail.

## Three free fixes

We tried these on two simple test figures that gave the error, in Blender 4.2 and 5.3. Work on a copy.

**1. Merge doubles.** In Edit Mode, select all and use Mesh > Merge > By Distance. This fixed the figure with split seams, not the one with truly loose pieces.

**2. Split the loose parts, then bind them all.** This fixed both figures.

- In Edit Mode, select all and press P > By Loose Parts.
- In Object Mode, select all the parts, then the armature, and press Ctrl+P > With Automatic Weights.
- Rejoin the parts with Ctrl+J if you like. The weights stay.

**3. Use a voxel copy as a weight donor.** More work, but it also fixed both.

- Duplicate the character's meshes, join the copies with Ctrl+J and apply their scale.
- In Object Data properties > Remesh, choose Voxel. Try a Voxel Size of 0.01 m on a human-sized character, then click Voxel Remesh. The default 0.1 m is coarse. Our figures had no fingers, so check those.
- In Edit Mode, delete loose pieces with no bone inside. Leaving one in gave us a few vertices without weight.
- Bind the copy with Automatic Weights. Then select the original meshes and the armature, and use Ctrl+P > With Empty Groups.
- For each original: select the copy, then the original, enter Weight Paint Mode and run Weights > Transfer Weights. In the Adjust Last Operation panel, set Source Layers Selection to By Name, Destination Layers Matching to All Layers and Vertex Mapping to Nearest Face Interpolated.

Recalculating normals and applying scale did not clear the error on either figure, though flipped normals did give us bad weights without any error.

## Add-ons for the same problem

CGDive's directory covers several:

- [Adaptive Auto Skinning](https://addons.cgdive.com/tools/adaptive-auto-skinning) (paid): fast, and good with fingers in CGDive's tests.
- [Voxel Heat Diffuse Skinning](https://addons.cgdive.com/tools/voxel-heat-diffuse-skinning) (paid): strong on overlapping meshes, with a Rigify preset.
- [SkinReady](https://addons.cgdive.com/tools/skinready) (free and paid): also works through a voxel copy.
- [Robust Weight Transfer](https://addons.cgdive.com/tools/robust-weight-transfer) (free): can replace the transfer in step 3.

We have not compared Click Bind with any of them.

## Where Click Bind fits

[Click Bind](https://duinhouwer8.gumroad.com/l/clickbind?utm_source=cgdive-article) ($14.99 before tax) automates the idea behind step 3, with a finer surface around the hands.

**It may help** with layered, anime-style characters such as VRoid avatars that already have a rig that fits.

**Skip it** if Automatic Weights or a free step already works: on our clean test models it did no better. It doesn't build a rig, and it isn't meant for scanned statues.

### Quick start (Blender 4.2 or newer)

1. **Install.** Edit > Preferences > Get Extensions > Install from Disk. Keep the zip zipped.
2. **Select.** Save a copy of your file. In Object Mode, select your meshes and the armature.
3. **Open.** Press N and choose the Click Bind tab.
4. **Bind.** Click Bind to rig. This replaces the weights of your deform bones.
5. **Check.** Read the report, then pose an arm and a knee. Ctrl+Z undoes the bind.

It stops and tells you why if a mesh shares its data, has a Mirror modifier or has a locked deform group.

### Results and limits

On a VRoid sample avatar in Blender 5.3, Automatic Weights left most vertices without weight. Click Bind gave all 25,152 a weight, and the arms and fingers followed. The shoe still tore in a deep knee bend.

That avatar was imported with the glTF option Bone Dir set to Temperance. With the default setting, Click Bind warned about stretched knees on two of our three VRoid samples.

Of five characters with a Mixamo skeleton, two followed the rig, two needed small touch-ups and one still stretched at a jacket flap.

Expect some weight painting around shoulders, skirts and shoes.
<!-- artikel-eind -->

## Bewijs per bewering (proef = `v1b-gratisstappen-test.py`, uitvoer b2187zjbq, 5.3.0 en 4.2.23 gelijk van uitslag)
| Bewering | Bewijs |
|---|---|
| Stap 1 helpt bij open naden, niet bij losse stukken | GEZIEN: B 40 punten samengevoegd, 6556/6556; A 0 samengevoegd, fout blijft |
| Stap 2 herstelt beide, gewichten blijven na Ctrl+J | GEZIEN: A 6534/6534, B 6596/6596, 0 foutmeldingen, ook na samenvoegen |
| Stap 3 herstelt beide met 0,01 m; 0,1 m is grof | GEZIEN: verschil met schoon lijf 0,4 en 0,5% tegen 6,9 en 7,2% |
| Los stuk laten zitten gaf lege punten | GEZIEN: A niet opgeruimd 6531/6534, geen foutmelding |
| Velden van Transfer Weights | GEZIEN: precies zo gedraaid vanuit Weight Paint, goed in beide versies |
| Normalen en schaal hielpen niet; omgekeerde normalen geven slechte gewichten | GEZIEN: fout blijft in A en B; C 80,6% verschil zonder melding, na Shift+N 0,2% |
| Uitleg van de oorzaak | broncode (vorige keuring); GEZIEN: 5 losse plaatjes laten alles mislukken, 1 plaatje niet |
| Vier alternatieven | GEZIEN: curl op addons.cgdive.com, 23 dec |
| Prijs, 25.152 punten, vingers, schoen, Mixamo, weigeringen | GEZIEN: live Gumroad-pagina (0.2.3), 23 dec; weigeringen ook in `controle.py` |
| Kniewaarschuwing op twee van drie | GEZIEN: `v023/standaard-import/E.json` en `F.json`, elk 2 waarschuwingen (19 tot 20%), D geen |

Tabel "Hangt af van de proef" afgewerkt: stap 1 afgezwakt, stap 2 en 3 blijven, normalen en schaal in een zin. Weg: "stukken in het lijf geven dezelfde fout", want oogbollen in het hoofd (D) gaven geen fout. Niet beproefd: stap 3 op een echte VRoid en met vingers; dat staat er eerlijk bij.

## Beelden (alle drie bekeken), map `C:/Users/thijs/Projects/dortus-uitgaven/winkelset-2212/gumroad-rest/`
1. `renders/bind-voor.png`, bij "Results and limits": "A VRoid sample avatar bound with Automatic Weights: the arm bones move, the mesh stays. AvatarSample_D by VRoid, CC0. 3D render."
2. `renders/bind-na.png`, ernaast: "The same avatar, rig and pose, bound with Click Bind. 3D render."
3. `winkel/bind-5-grenzen-en-1920x1080.jpg`, eronder (met ons logo): "Left: the shoe and knee deform in a deep knee bend. Right: on a clean mesh, Automatic Weights and Click Bind both work. CesiumMan by Cesium, CC BY 4.0. 3D render."
