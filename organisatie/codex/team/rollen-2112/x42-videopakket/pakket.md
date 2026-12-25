# From AI character to a figure you can pose: a plan for your video

**The question your video answers:** can a character from an AI tool become a figure with moving joints, and how well does it pose?

**Please read this first.** We have only tested Click Joints Pro inside Blender. We don't own a printer, so we can't show you a print or tell you how firmly the joints hold. We also haven't yet run a character with an AI tool's own automatic skeleton through Pro. So start with the sample character that we know works, then try your own. Before you film, you can email us your rigged file: we run Pro on it, free, and send you pictures of what it placed and skipped.

## The film in 6 scenes
1. **The promise.** Your AI character on screen: "Can this become a real figure, with knees that bend?"
2. **The safe run.** The sample character goes through Pro. In our tests it got 9 joints.
3. **Your character.** Generate it, let the tool add the skeleton, and click the same button in Blender. Show what Pro places and what it skips.
4. **The printer test.** Print the small test bars, pick the best gap, then print one knee.
5. **The build.** Print all the parts, remove supports, put it together.
6. **The pose test.** Bend every joint, try three poses, give your verdict.

## What you need
- Blender 4.5 or newer (free; in 4.2 our sample got only 2 joints), Click Joints Pro and a printer.
- An AI 3D tool that can add a skeleton ("rig") to a character.
- Time. Pro took about 5 minutes on the sample on our PC; a detailed character can take 10 or more. PrusaSlicer estimated 7.5 hours and 134 g of PLA for our 30 cm sample kit (Prusa MK4, with supports, before a small update on 15 December).

## Scene 2: the safe run
1. Download avatarsample_d.zip (free, CC0) from https://opengameart.org/content/vroid-studio-cc0-models. Unzip it and rename the .vrm file to .glb.
2. Install Pro: Edit > Preferences > Get Extensions > arrow at the top right > Install from Disk. Pick the zip without unzipping it.
3. Delete the cube. File > Import > glTF 2.0, set Bone Dir to Temperance and pick the file.
4. With everything still selected and the mouse over the 3D view, press S, type 0.1857, press Enter. It is now about 30 cm tall. Choose View > Frame Selected to see it.
5. Click the body, press N and open the Click Joints tab. Click **Check mesh**, **Make watertight**, then **Figure from rig**. Blender looks frozen while it works. Let it run.
6. Turn off **Exploded view**, click a lower leg and drag **Bend**. That is your first good shot.

Want a print before you touch Blender? The same character is a free STL kit: https://dortus.com/avatar/free-kit/?utm_source=partner-[NR]&utm_medium=email

## Scene 3: your own AI character
**Pick one that gives the joints room:**
- Arms away from the body, and a clear gap between the legs from the hips to the floor. This matters most.
- Fairly thick arms, legs and neck. Shorts or fitted trousers, no long coat, cape or backpack.
- A-pose or T-pose. Shoulders tilt only about 20° on our sample, so an A-pose should give more natural arms.

**Meshy.** Its help pages say that typing "T-pose" in a text prompt is not reliable. Make a front view image first, use Image to 3D, and turn on the A-Pose or T-Pose switch (paid plans). Then use Auto Rigging, choose Humanoid, and export GLB without an animation. Its bone names follow Mixamo.

**Tripo.** Its auto rigging page lists a Mixamo skeleton: choose that, and export GLB or FBX. We haven't checked its pose settings, so start from an image that already shows the pose.

**An image prompt to start from** (ours, not tested yet):
> Full-body front view of an original cartoon explorer in an A-pose, arms well away from the body, feet shoulder-width apart, clear empty gap between the legs, sturdy arms and legs, visible neck, short jacket ending at the waist, fitted trousers, simple boots, short hair, no cape, no bag, nothing in the hands, plain white background.

**In Blender:** import it as in scene 2, but in step 4 type 0.3 divided by the character's height in meters (press N, Item tab, Dimensions Z). Stay between 25 and 30 cm: at 17 cm our sample dropped from 9 joints to 4. Then click the same three buttons.

**Knees or hips skipped because the legs touch?** Undo, select the skeleton, go to Pose Mode, turn each thigh about 10° outward and each foot back by the same amount. Run the buttons again. On one VRoid character in trousers this took it from 3 joints to 7.

## Scene 4: test bars first, then one joint
- Do this in a new Blender file. In the Click Joints tab, click **Fit test: ball** and **Fit test: hinge**. Each makes five bars with a gap from 0.10 to 0.30 mm. Print them and note the bar that turns without wobble.
- **Fit test: ball opening** makes three more. Pick the one where the ball goes in by hand and stays in.
- Set **Clearance** and **Opening** to your numbers before you click Figure from rig. Later changes don't alter joints that are already cut.
- Save the file, choose STL and click **Export STL**. Print one thigh and shin before the rest.

## What to expect, in numbers
| Character (30 cm, Blender 5.3 unless noted) | Joints placed, out of 9 |
|---|---|
| The sample from scene 2 | 9 |
| Six other VRoid characters | 8, 6, 3, 3, 2 and 0 |
| Our test figure with Mixamo bone names (Blender 5.2) | 7, both hips skipped |
| Eight Meshy characters with a skeleton we added ourselves (November, older version, only 15 cm tall) | 3 at most; three in long clothes got none |

- On the sample, knees bend up to 135° and elbows to about 130°. Legs swing forward about 55°, not back or sideways. The head and shoulders tilt about 20°.
- Fingers don't move. Faces lose detail, and STL has no colour, so plan to paint.
- Some joints may be skipped without a warning. Check every joint before you print.

All results: https://dortus.com/click-joints/docs/?utm_source=partner-[NR]&utm_medium=email#results

## What you can say
Anything you find, good or bad. Show the skipped joints, the failed prints and the loose fits. You don't need our approval, and we don't need to see the video first. We ask three things:
- Call our pictures renders, not prints.
- If your copy of Pro was free, or you use a partner link, tell your viewers.
- If a step goes wrong, send us a screenshot and your Blender version, so we can look at it.
