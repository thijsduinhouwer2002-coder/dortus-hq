**Afgekeken:** Blendkit-nieuws is kort en warm: de add-onlijst van sept 2026 geeft elke add-on een kop "Naam by Maker", een alinea, een beeld en de knop "Get add-on". Een maker schreef er in 2021 zelf over zijn add-on (ruim 300 woorden, 2 beelden, 1 video); hun Linux-les (ruim 450 woorden) heeft per stap een kop en een eigen deel "Debugging"; het interview van nov 2026 is ongeveer 1.400 woorden met 6 beelden, dus lang mag. BlenderNation: een les is 1 of 2 alinea's met links onderaan, een makersverhaal grofweg 1.500 tot 2.700 woorden met rond 30 beelden.
**Nog te keuren:** beide artikelen, beide mailtjes en de bijschriften (aparte keurder, daarna de hoofdchat). Alle stappen en cijfers komen uit onze docs, gratis pagina en productpagina van 24 dec; zelf niets in Blender nagespeeld.
**Zwak:** geen beeld van de gratis knie zelf (twee schermbeelden ontbreken, zie onder), beeld 3 heeft ons oude logo, beeld 4 is klein (600 x 402), en ongeveer 980 woorden is langer dan de meeste lessen bij Blendkit: reken op inkorten.

# V33 · Gastartikel Blendkit en Superhive · do 24 dec 2026 · CONCEPT, niets verstuurd
Kale teksten en beelden: `C:/Users/thijs/Projects/dortus-uitgaven/gastartikel-2412/` (`blendkit.md`, `superhive.md`, 7 beelden).
**Niet gekeken:** het blog van Superhive en van CG Cookie (403 voor curl, gestopt). De Superhive-versie is dus niet op hun stijl afgestemd: eerst twee stukken daar lezen in Chrome.
**Twee echte versies:** andere titel, opbouw en zinnen, zodat geen van beide een kopie krijgt. Zegt een van de twee ja en vraagt om exclusief, stuur de ander dan niets.
**Vraagt iemand of AI is gebruikt:** niet zelf antwoorden, eerst Thijs. Blendkit schrijft bij modellen "Say no to AI" (V30).
**Meten:** `utm_source=blendkit-article` en `utm_source=superhive-article`; Pro op Blendkit heeft geen utm, daar de verkopen tellen.
**Volgorde:** eerst de nieuwe Pro-tekst op Blendkit live (V30, deel B), anders landt de lezer op de oude pagina.

## Beelden (zelf bekeken, zelfde nummers in beide versies)
| # | Bestand, herkomst | Bijschrift (EN) | Alt-tekst (EN) |
|---|---|---|---|
| 1 | `1-three-poses.jpg`, winkelset 3-en | 3D render: a VRoid sample avatar in three poses. On this one, Pro placed eight of nine joints and skipped the neck. The STL files have no color. | Three 3D renders of the same anime-style avatar: waving, hand on her hip, and standing on one leg with a knee bent. |
| 2 | `2-pick-and-place.jpg`, winkelset F2 | 3D render: pick a spot, then place a joint. Shown on a shoulder; a knee works the same way. | 3D render in two steps: a robot with its shoulder circled, then the same robot with a ball joint and the arm pulled apart. |
| 3 | `3-bend-check.jpg`, productpagina | The bend check in Blender on a test shape. Left: within its 20 degrees. Right: 8 degrees too far, so it turns red. | Two Blender views of a ball joint in a tube, bent 15 degrees with a white protractor and 28 degrees with a red wedge. |
| 4 | `4-rig-found.png`, Quick Start | Screenshot: a VRoid sample avatar after import. The panel has found the rig. | Blender with an avatar in a school uniform and the Click Joints panel reading Rig found: Armature, above the button Figure from rig. |
| 5 | `5-figure-from-rig.jpg`, winkelset 6-en | Stills from a Blender recording: our sample robot before and after Figure from rig. | A robot with its rig next to the Figure from rig button, then the same robot in ten colored parts. |
| 6 | `6-check-the-cuts.jpg`, docs, testresultaten | 3D render: all nine joints placed on the avatar from the screenshot. Look closely: blank eyes, and notches in the skirt at the hips. | 3D render of an avatar pulled apart at the neck, shoulders and hips, each part in its own color, with notches in the skirt hem. |
| 7 | `7-ten-parts.jpg`, winkelset 7-en | 3D render: our sample robot in one piece, and as ten parts. Colors are for the picture only. | 3D render of a gray robot next to the same robot in color, pulled apart into ten parts. |

**Ontbreekt, nog te maken (geen van beide nodig om te versturen, wel sterker):**
- **A, bij stap 5.** Blender 5.3, gratis 0.1.14, vooraanzicht. Sample character schermvullend, startkubus verborgen, 3D-cursor op een knie op een kwart van de hoogte. Zijbalk open op Click Joints, `Place joint` in beeld. Minstens 1600 x 900. Bijschrift: "Screenshot: the 3D cursor on the first knee."
- **B, na stap 9.** Zelfde venster, beide knieën gesneden, Exploded view aan, een onderbeen gekozen. In het paneel `Good fit`, de regel `Bends` en `Export STL` in beeld. Bijschrift: "Screenshot: two knees cut, both pulled apart to show the joints."

## Versie 1: Blendkit
<!--BLENDKIT-->
# From a rigged character to a figure you can print and pose

*By Dortus, maker of the Click Joints add-ons*

Your character can already wave, sit and kick on screen. This tutorial takes it one step further: separate parts with real joints, ready for a 3D printer.

We start small, with two knees on a free sample character. All you need for that is Blender 4.2 or newer and our free add-on. After that, you can try your own character.

[IMAGE 1]

## Why a rig is not enough

On screen, a bone bends the mesh like rubber. Plastic can't do that. A printed knee needs four things:

- two separate, closed parts
- a ball and socket, or a hinge, between them
- a small gap, so the parts can move
- enough material around the joint, so it doesn't snap

You can model all of that by hand. An add-on saves you the repetition, but those four things still decide whether a joint works.

## Part 1: two moving knees, for free

In Blender, open **Edit > Preferences > Get Extensions**, search for "joints" and install **Click Joints**. Then:

1. Choose **File > New > General**. Click the gray start cube and press **H** to hide it.
2. Save the file in a new folder. Your STL files will end up next to it.
3. With the mouse over the 3D view, press **N**. Open the **Click Joints** tab and click **Load sample character**.
4. Choose **View > Frame Selected**, then **View > Viewpoint > Front**.
5. Hold **Shift** and right-click on a knee, about a quarter of the way up the figure. Click **Place joint**.
6. Turn off **Exploded view**, so both parts are back in place.
7. The lower leg is still active. Click the chest to select the body instead.
8. **Shift + right-click** on the other knee and click **Place joint** again.
9. Click **Export STL**. The new folder **click_joints** now holds three files: two lower legs and the rest of the figure.

[IMAGE 2]

Now select a lower leg and look at step 3 in the panel. **Good fit** means the thinnest wall around the joint is at least 1.5 mm. Drag **Bend** to see how far the knee goes. Past its limit, the parts that collide turn red.

These are ball joints, so they tilt up to 30 degrees at most. That's enough for a relaxed stance, but not for kneeling. For that you need a hinge, which comes in part 2.

[IMAGE 3]

## When it goes wrong

**"Too thin here for a ball joint."** The joint goes where the 3D cursor is, and a normal click doesn't move it. Use **Shift + right-click**. Is the cursor in the right place? Then your model is probably too small. Make it about 30 cm tall.

**The second knee is refused.** You probably still have the first lower leg selected. Turn off **Exploded view**, set **Bend** to 0, click the chest and try again.

**The mesh is not watertight.** The surface has holes, so there is no clear inside to cut. Click **Check mesh**, then **Make watertight**. You get a closed copy, and your original is kept, hidden. On a detailed model, Blender can look frozen for minutes.

**"This limb is joined to another part."** Something touches the leg, such as a coat or the other leg. Pick a spot where the limb is free all around.

## Now your own character

Save a copy of your file first. Scale the character to about 30 cm: select the mesh and read **Dimensions Z** in the **Item** tab. Then click **Check mesh** and repeat the same round for each joint.

A whole figure takes nine rounds: the neck, two shoulders, two elbows, two hips and two knees. You can stop after any of them and export what you have.

## Part 2: let the rig place the joints

Your rig already knows where the knees are. [Click Joints Pro](https://www.blendkit.com/asset-gallery-detail/aaa840a4-2f22-4ee1-932f-9ec8439f4ee2/), our paid version, reads it and tries up to nine joints in one click. It adds hinges with an end stop at the elbows and knees. We recommend Blender 4.5 or newer.

1. Import your character and scale the armature until the mesh is about 30 cm tall. For VRoid, rename the .vrm file to .glb, import it as glTF 2.0 and set **Bone Dir** to **Temperance**.
2. Click the body, then **Check mesh** and, if needed, **Make watertight**.
3. Click **Figure from rig**. This takes a few minutes, or ten and more on a detailed model.
4. Select each joint and drag **Bend**.

[IMAGE 4]

[IMAGE 5]

**It doesn't work on every character.** We tried seven VRoid characters at 30 cm. One sample avatar in a skirt got all nine joints. The others got 8, 6, 3, 3, 2 and 0.

Clothes make the biggest difference. A short skirt, with a clear gap between the legs, works best. With a long coat, or trousers whose legs touch, Pro usually skips the knees and hips. Opening the legs a little before **Make watertight** can help: one character in trousers went from three joints to seven.

So look at every cut, even without a warning. Eyes on VRoid models come out blank, hair can get ragged, and a hip joint can tear the hem of a skirt.

[IMAGE 6]

## Before you print

Print one joint first, not the whole figure. Every printer is different. Stuck? Go back to your saved copy, raise **Clearance** and place the joint again. Too loose? Lower it.

STL files carry no color, so plan to paint your figure. And if someone else made the character, check its license before you print it.

[IMAGE 7]

The pictures here are 3D renders and Blender screenshots, not prints. What comes off your printer depends on your model, printer and material.

Start with those two knees. Once you have seen one joint bend, the rest is the same round again.

- [Get the free version and the nine steps](https://dortus.com/click-joints/free/?utm_source=blendkit-article)
- [See Click Joints Pro on Blendkit](https://www.blendkit.com/asset-gallery-detail/aaa840a4-2f22-4ee1-932f-9ec8439f4ee2/)
- [Read what every button does](https://dortus.com/click-joints/docs/?utm_source=blendkit-article)
<!--/BLENDKIT-->

**Mailtje Blendkit (ma 4 jan)**
<!--MAIL1-->
Subject: A finished tutorial for Blendkit News

Hi Blendkit team,

I wrote a tutorial for your news page: "From a rigged character to a figure you can print and pose". It's finished, with seven images, captions and alt texts.

Readers start with our free add-on and make two moving knees on a sample character. Click Joints Pro, which is on Blendkit, comes in the second half, including the characters it doesn't work on.

Feel free to shorten or edit it. It's free to use, images included.

Would it suit your readers?

Thijs
Dortus
<!--/MAIL1-->

## Versie 2: Superhive
<!--SUPERHIVE-->
# Will your character survive the 3D printer? Give it joints first

*By Dortus, maker of Click Joints*

A rigged character is halfway to being an action figure. The skeleton already says where the elbows and knees are. What's missing is everything plastic needs: separate parts, joints that hold them together, and room to move.

This guide covers that second half in Blender. You practice on a free sample, get your own character ready, and then choose: place the joints one at a time, or let the rig do it.

[IMAGE 1]

## 1. Practice on two knees

You don't need a character or a paid add-on for this. In Blender 4.2 or newer, go to **Edit > Preferences > Get Extensions**, search for "joints" and install the free **Click Joints**.

**Set up the scene.** Start a new General file, click the gray cube and press **H** to hide it. Save the file in a new folder. Press **N** over the 3D view, open the **Click Joints** tab and click **Load sample character**. Then use **View > Frame Selected** and **View > Viewpoint > Front**.

**Cut the first knee.** Hold **Shift** and right-click on a knee, about a quarter of the way up. That puts the 3D cursor there. Click **Place joint**. The lower leg comes loose, with a ball on one part and a socket in the other.

**Cut the second knee.** This is where most mistakes happen, because the loose leg is still selected. Turn off **Exploded view**, click the chest, and only then **Shift + right-click** on the other knee. Click **Place joint** again.

**Export.** Click **Export STL**. In the folder **click_joints**, next to your Blender file, you find two lower legs and the rest of the figure.

[IMAGE 2]

## 2. Learn to read a joint

Select a lower leg and look at step 3 of the panel. It gives you one of these answers:

- **Good fit:** the wall around the joint is at least 1.5 mm.
- **Tight:** the wall is between 0.8 and 1.5 mm. The joint is cut, but a thicker spot is safer.
- **Too thin:** nothing was cut. A red wire ball marks the spot you tried.

Then drag **Bend**. When parts run into each other, they turn red. A ball joint tilts 20 to 30 degrees, so these knees can relax but not kneel. For a deep bend you need a hinge, and those are in the Pro version.

[IMAGE 3]

## 3. Get your own character ready

Most failed joints start here, before the first cut.

**Size.** Aim for about 30 cm. Select the mesh and check **Dimensions Z** in the **Item** tab. A 32 mm tabletop miniature is too small for these joints.

**Closed surface.** Click **Check mesh**. If the mesh has holes, click **Make watertight**. It makes a closed copy and hides the original. Fine details get softer, and Blender can look frozen for minutes on a heavy model.

**Free limbs.** A joint needs space all around the limb. Legs that touch, long hair and coats get in the way. If you can still change the outfit or open the legs a little, do it now.

**A saved copy.** Joints you have cut don't change when you adjust a setting later. Keep a copy from before the first cut.

**Permission.** Did someone else make the character? Check whether its license lets you print it.

## 4. Place the joints: by hand or from the rig

**By hand, free.** Repeat what you did with the knees: cursor, **Place joint**, **Exploded view** off, select the next part. A full figure takes nine rounds: neck, shoulders, elbows, hips and knees.

**From the rig, with Pro.** [Click Joints Pro](https://superhivemarket.com/products/click-joints-pro?utm_source=superhive-article) reads the skeleton and tries those nine joints in one click. It puts hinges with an end stop at the elbows and knees. Use Blender 4.5 or newer if you can.

1. Import your character. For VRoid, rename the .vrm file to .glb, import it as glTF 2.0 and set **Bone Dir** to **Temperance**.
2. Scale the armature until the mesh is about 30 cm tall.
3. Click the body, then **Check mesh** and, if needed, **Make watertight**.
4. Click **Figure from rig** and give it time. A detailed character can take ten minutes or more.

[IMAGE 4]

[IMAGE 5]

## 5. Look at every cut

One click is not a guarantee. On seven VRoid characters at 30 cm, Pro placed 9, 8, 6, 3, 3, 2 and 0 of the nine joints. The best one wore a skirt. Long coats, and trousers whose legs touch, usually cost you the knees and hips.

Check the figure as if you had to put it together tomorrow:

- Which joints are missing? A skipped joint simply stays one solid piece.
- Does every joint bend the right way, without red?
- Is the outfit still whole? A hip joint can tear the hem of a skirt.
- How is the face? On VRoid models the eyes come out blank, and hair can get ragged edges.

[IMAGE 6]

If a cut is wrong, press **Ctrl + Z** right away and try a slightly different spot.

## 6. Print one joint, then the rest

Every printer is different, so print one joint from your own model first. If it sticks, go back to your saved copy and raise **Clearance**. If it wobbles, lower it. Then place the joints again.

Happy with the fit? Export the whole figure. You get one STL per part, in millimeters and without color, so keep some paint ready.

[IMAGE 7]

The pictures in this guide are 3D renders and Blender screenshots, not prints. Your result depends on your model, printer and material.

## Where to start

Do the two knees first. They cost nothing, and they show you what a good joint looks like. If nine rounds by hand sounds like too many, see whether your rig can do the work.

- [Free version, with the two knees step by step](https://dortus.com/click-joints/free/?utm_source=superhive-article)
- [Click Joints Pro on Superhive](https://superhivemarket.com/products/click-joints-pro?utm_source=superhive-article)
- [Docs: every button and message](https://dortus.com/click-joints/docs/?utm_source=superhive-article)
<!--/SUPERHIVE-->

**Mailtje Superhive (di 5 jan, via contact in ons dashboard)**
<!--MAIL2-->
Subject: A finished guide for your blog

Hi Superhive team,

I sell Click Joints Pro on Superhive, and I wrote a guide for your blog: "Will your character survive the 3D printer? Give it joints first".

It's finished, with seven images, captions and alt texts. The first part works with our free add-on, so readers get something out of it without buying. It also says plainly which characters give poor results.

Please shorten or change it as you like. The text and images are free for you to use.

Shall I send it over?

Thijs
Dortus
<!--/MAIL2-->
