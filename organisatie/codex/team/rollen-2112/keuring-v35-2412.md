# Keuring V35 · gastartikelen Blendkit en Superhive, en c1 tot c3 · do 24 dec 2026, Claude-keurder, niet de maker
| Stuk | Nu | Na de wissels | Waarom |
|---|---|---|---|
| `blendkit.md` | **NEE, 7** | JA, 8 | Goede uitleg, eerlijk. Beginner loopt vast bij installeren en bij het eigen model; deel 2 stopt voor het exporteren |
| `superhive.md` | **NEE, 6,5** | JA, 8 | Volgorde fout (dichtmaken voor benen openen), Ctrl + Z na de Pro-knop wist alles, titel klopt niet |
| Mailtjes in V33 | JA, 8 | vervallen | Vervangen door de nieuwe c1 en c2 |
| c1 en c2 in `bedrijven.md` | **NEE, 5** | nieuw geschreven | Bieden een idee aan terwijl het stuk af is; te lang, twee of drie vragen tegelijk |
| c3 (JLC3DP) | **JA, 8** | ongewijzigd | Geen fouten in de tekst. Eerlijk dat het nog niet geprint is. Wacht op een ja van Thijs voor een gesponsorde print |

De cijfers na de wissels zijn mijn eigen oordeel. De nieuwe c1 en c2 schreef ik zelf: die moet een ander nog lezen (staan bij Thijs, privemap partners, `bedrijven-klaar.md`; 120 en 117 woorden).
## Als lezer en als redacteur
- **Verder lezen na twee alinea's: ja, bij allebei.** Blendkit begint het best. Je maakt gratis twee knieën, dus je hebt er iets aan zonder te kopen. De tekst klinkt als uitleg; de beelden klinken als reclame (slogan en logo).
- **Tien minuten knippen:** kan bij allebei. Nu ruim 970 woorden, na de wissels ongeveer 1.090 (zonder bijschriften). Knipvoorstel onderaan brengt ze op ongeveer 960. Hun Linux-les heeft ruim 450 woorden (telling V33).
- **Eerlijk: ja.** De grenzen, 9/8/6/3/3/2/0 en "not prints" staan erin. Niets over AI, geen kortingen, nergens gedaan alsof er een print is.
- **Zwakste punt blijft:** geen enkel beeld van de gratis knie, terwijl deel 1 daarover gaat. Schermbeeld A en B uit V33 maken voor 4 januari. Niet verplicht om te mailen.
## Stappen naast docs en gratis pagina (curl, 24 dec)
- Knopnamen, 9 stappen, 1,5 en 0,8 mm, 30 graden, 30 cm, 32 mm, 9 rondes, 3 bestanden, 3 naar 7 gewrichten: **kloppen**.
- Ontbrak: Allow Online Access (GEZIEN in de broncode van Blender), importeren, armature schalen met S, naar beneden scrollen, Opening, Fit test, Export in deel 2 van Blendkit, en dat Pro in 4.2 veel gewrichten kan overslaan.
- Fout in Superhive: docs zeggen benen openen **voor** Make watertight. Figure from rig is in onze code een enkele undo-stap.
- Niet nagespeeld in Blender. Superhive-pagina niet geopend, dus die link is niet gecontroleerd. Pro-pagina op Blendkit: 200, versie 1.2.30, 1.2.12 weg; de waarschuwing bij c1 is dus klaar.
## Beelden (alle zeven bekeken; bijschriften kloppen, twee wissels)
| Beeld | Oordeel |
|---|---|
| 1 drie poses | Houden, uitsnede zonder balk: x 0 tot 1920, y 0 tot 825. Slogan "A new pose every day" en Pro-logo zijn reclame boven een gratis les |
| 2 pick and place | Houden, uitsnede x 692 tot 1305 en 1307 tot 1920 samen (x 692 tot 1920), volle hoogte |
| 3 bend check | **WEG:** oud logo, abstracte buis, vermoedelijk nog de oude kogelvorm |
| 4 rig found | **WEG:** 600 x 402, en beeld 5 toont dezelfde melding groter |
| 5 figure from rig | Houden, uitsnede x 0 tot 1920, y 0 tot 825 |
| 6 check the cuts | Houden, sterkste eerlijke beeld: blinde ogen en happen uit de rok zijn te zien |
| 7 ten parts | Houden, uitsnede x 692 tot 1920. Tien delen geteld |

Na de uitsnede valt "3D render" uit beeld: bijschrift dus altijd meesturen. Verwijder 3 en 4 met alt-tekst en bijschrift uit beide stukken.
## Wissels in beide stukken (⏎ is een nieuwe regel; elke WAS komt precies een keer voor, getest op een kopie; [...] is tekst ertussen)
- A1. WAS `The STL files have no color.*` WORDT `Colors are for the picture only: the STL files have none, and VRoid eyes come out blank.*`
- A2. WAS `all nine joints placed on the avatar from the screenshot. Look closely` WORDT `another VRoid sample avatar, with all nine joints placed. Look closely`
## Wissels blendkit.md
- B1. WAS `search for "joints" and install **Click Joints**. Then:` WORDT `search for "joints" and install **Click Joints**. If Blender asks first, click **Allow Online Access**. The add-on is free, and it's on Blendkit too. Then:`
- B2. WAS `press **N**. Open the **Click Joints** tab` WORDT `press **N** if the sidebar is hidden. Open the **Click Joints** tab`
- B3. WAS `up the figure. Click **Place joint**.` WORDT `up the figure. Scroll down in the tab if you need to, and click **Place joint**.`
- B4. WAS `so they tilt up to 30 degrees at most.` WORDT `so they tilt 30 degrees at most.`
- B5. WAS `For that you need a hinge, which comes in part 2.` WORDT `For that you need a hinge, and those are only in the paid version (part 2).`
- B6. WAS `set **Bend** to 0, click the chest and try again.` WORDT `set **Bend** to 0 and click the chest. Then set the 3D cursor on the other knee again and click **Place joint**.`
- B7. WAS `**The mesh is not watertight.** The surface has holes, so th [...] etailed model, Blender can look frozen for minutes. ⏎⏎ ` WORDT (weg, staat nu bij het eigen model)
- B8. WAS `Save a copy of your file first. Scale the character to about [...] *Check mesh** and repeat the same round for each joint.` WORDT `Import it with **File > Import** and scale it to about 30 cm. Does it have a rig? Then select the armature, press **S** and scale that. Select the mesh to read its height: **Dimensions Z** in the **Item** tab. ⏎⏎ Click **Check mesh**. If the surface has holes, click **Make watertight**. You get a closed copy, and your original is kept, hidden. On a detailed model, Blender can look frozen for minutes. Save a copy of your file, then repeat the same round for each joint.`
- B9. WAS `We recommend Blender 4.5 or newer.` WORDT `Use Blender 4.5 or newer: in 4.2, Pro can skip many joints. Enabling Pro turns the free version off for you.`
- B10. WAS `1. Import your character and scale the armature until the me [...] tailed model. ⏎ 4. Select each joint and drag **Bend**.` WORDT `1. Import your character. For VRoid, first rename the .vrm file to .glb, then import it as glTF 2.0 with **Bone Dir** set to **Temperance**. ⏎ 2. Scale the armature until the mesh is about 30 cm tall. ⏎ 3. Click the body, then **Check mesh** and, if needed, **Make watertight**. Save a copy of your file. ⏎ 4. Click **Figure from rig**. This takes a few minutes, or ten or more on a detailed model. Blender can look frozen while it works. ⏎ 5. Select each joint and drag **Bend**. Red means too far. ⏎ 6. Click **Export STL**.`
- B11. WAS `Too loose? Lower it.` WORDT `Too loose? Lower it. If the ball won't go in, or falls out, change **Opening** the same way. Pro also has **Fit test** buttons that make small test pieces.`
## Wissels superhive.md
- S1. WAS `# Will your character survive the 3D printer? Give it joints first` WORDT `# Your character has a skeleton. Now give it real joints`
- S2. WAS `search for "joints" and install the free **Click Joints**.` WORDT `search for "joints" and install the free **Click Joints**. If Blender asks first, click **Allow Online Access**.`
- S3. WAS `Press **N** over the 3D view, open` WORDT `Press **N** over the 3D view if the sidebar is hidden, open`
- S4. WAS `That puts the 3D cursor there. Click **Place joint**.` WORDT `That puts the 3D cursor there. Scroll down in the tab if you need to, and click **Place joint**.`
- S5. WAS `A ball joint tilts 20 to 30 degrees, so` WORDT `A ball joint tilts 30 degrees at most, so`
- S6. WAS `Most failed joints start here, before the first cut.` WORDT `Many joints fail because of the model, not the cut. So go through these in order. ⏎⏎ **Import.** Use **File > Import**. For VRoid, first rename the .vrm file to .glb, then import it as glTF 2.0 with **Bone Dir** set to **Temperance**.`
- S7. WAS `**Size.** Aim for about 30 cm. Select the mesh and check` WORDT `**Size.** Aim for about 30 cm. Press **S** to scale: the armature if there is a rig, otherwise the mesh. Then select the mesh and check`
- S8. WAS `**Closed surface.** Click **Check mesh**. If the mesh has ho [...] change the outfit or open the legs a little, do it now.` WORDT `**Free limbs.** A joint needs space all around the limb. Legs that touch, long hair and coats get in the way. If you can still change the outfit or open the legs a little, do it now, before the next step. ⏎⏎ **Closed surface.** Click the body, then **Check mesh**. If the mesh has holes, click **Make watertight**. It makes a closed copy and hides the original. Fine details get softer, and Blender can look frozen for minutes on a heavy model.`
- S9. WAS `Use Blender 4.5 or newer if you can.` WORDT `Use Blender 4.5 or newer: in 4.2, Pro can skip many joints.`
- S10. WAS `1. Import your character. For VRoid, rename the .vrm file to [...] ime. A detailed character can take ten minutes or more.` WORDT `1. Install Pro: in **Get Extensions**, click the arrow at the top right, choose **Install from Disk** and pick the zip. It turns the free version off for you. ⏎ 2. Click the body of the character you just prepared. The panel should say **Rig found**. ⏎ 3. Click **Figure from rig** and give it time. A detailed character can take ten minutes or more, and Blender can look frozen.`
- S11. WAS `If a cut is wrong, press **Ctrl + Z** right away and try a slightly different spot.` WORDT `Is a cut you placed by hand wrong? Press **Ctrl + Z** right away and try a slightly different spot. After **Figure from rig**, that takes back the whole figure, not one joint.`
- S12. WAS `If it wobbles, lower it. Then place the joints again.` WORDT `If it wobbles, lower it. If the ball won't go in, or falls out, change **Opening**. Then place the joints again. Pro also has **Fit test** buttons that make small test pieces.`
## Als de redacteur korter wil
- Blendkit: weg mogen het kopje "Why a rig is not enough" met inhoud, de alinea "A whole figure takes nine rounds" en de slotalinea "Start with those two knees".
- Superhive: weg mogen de alinea "This guide covers that second half", het lijstje onder "Check the figure as if" en de alinea "Do the two knees first".
## Nog te doen
- Hoofdchat: wissels en uitsneden doorvoeren, c1 en c2 door een ander laten lezen, link naar de gratis pagina op Blendkit controleren (die zag ik niet).
- De bundelvraag aan Superhive staat niet meer in c2. Een vraag per mail; stel hem na hun antwoord, als Thijs ja zegt op een bundel.
- **Fout van mij:** ik vroeg een keer een `/api/`-adres van Blendkit op terwijl hun robots.txt dat uitsluit, in dezelfde opdracht als robots.txt zelf. Antwoord ongelezen gewist, niets ervan gebruikt.
