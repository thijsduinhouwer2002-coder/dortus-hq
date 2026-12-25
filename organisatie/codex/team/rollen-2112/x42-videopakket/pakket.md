# Can you print a character that moves? A plan for your video

**Picture the last shot:** a character that used to live on a screen stands on your desk, and you bend its knees. Your viewers watch you find out if it works, first with a character we know well, then with your own from an AI tool.

**We can't tell you the ending.** We tested Click Joints Pro in Blender only and don't own a printer. Whether the joints fit and hold is what your print will show. That's the story.

- **Our sample character is the star.** It got all 9 joints in our Blender tests.
- **Your AI character is the experiment.** The two we tried got 4 and 5 of 9 joints. Both knees worked in Blender each time; the neck never did.
- **Send us your AI character before you film.** We run Pro on it, free, and send you pictures of every part, so you know what you'll get.

## The film in 6 scenes
1. **The promise.** The sample on screen: "Can this become a figure with knees that bend?"
2. **The safe run.** The sample goes through Pro: 9 joints.
3. **The first knee.** Print the small test bars, pick the best gap, then print one knee. Does it bend?
4. **The build.** Print all the parts, remove the supports, put it together.
5. **The pose test.** Bend every joint, try three poses, give your verdict.
6. **The experiment.** "Now one from an AI tool." Show what Pro places, what it skips and what it cuts badly.

## What you need
- Blender 5.3 (free), the version we got these numbers in. In 4.2 our sample got only 2 joints.
- Click Joints Pro and a 3D printer.
- For scene 6: an AI 3D tool that can add a skeleton ("rig").
- Time for Pro: 4 to 15 minutes per character, longer if your PC is low on free memory. Close other programs first.
- Time to print: PrusaSlicer estimated 7.5 hours and 134 g of PLA for an earlier version of our 30 cm sample kit (Prusa MK4, with supports).

## Scene 2: the safe run
1. Download avatarsample_d.zip (free, CC0) from https://opengameart.org/content/vroid-studio-cc0-models. Unzip it and rename the .vrm file to .glb.
2. Install Pro: Edit > Preferences > Get Extensions > arrow at the top right > Install from Disk. Pick the zip without unzipping it.
3. Delete the cube. File > Import > glTF 2.0, set Bone Dir to Temperance and pick the file.
4. With everything still selected and the mouse over the 3D view, press S, type 0.1857, press Enter. It is now about 30 cm tall.
5. Click the body, press N and open the Click Joints tab. Click **Check mesh**, **Make watertight**, then **Figure from rig**. Blender looks frozen while it works. Let it run.
6. Turn off **Exploded view**, click a lower leg and drag **Bend**.

Want to print before you touch Blender? The same character is a free STL kit: https://dortus.com/avatar/free-kit/?utm_source=partner-[NR]&utm_medium=email

## Scenes 3 and 4: test bars first, then one knee
- In a new Blender file, click **Fit test: ball** and **Fit test: hinge** in the Click Joints tab. Each makes five bars with a gap from 0.10 to 0.30 mm. Print them and note the bar that turns without wobble.
- **Fit test: ball opening** makes three more. Pick the one where the ball goes in by hand and stays in.
- Now do scene 2 again from step 3, with **Clearance** and **Opening** set to your numbers before you click Figure from rig. They don't change joints that are already cut.
- Save the file, choose STL and click **Export STL**. Print one thigh and shin before the rest.

## Scene 6: your own AI character
**Before you export it**
- **Pick a plain character.** Arms away from the body, a clear gap between the legs, a visible neck, fitted clothes. No bag, backpack, jacket, coat or shoulder pads: in our tests, those got in the way. We haven't tested a plainer AI character yet.
- **Make it in an A-pose or T-pose.** Then let the tool add the skeleton. Choose Mixamo bones if you can.
- **Leave the animation out.** Export GLB or FBX without one, because Pro cuts the pose it sees. Already in Blender? Select the skeleton, open its Data tab and click **Rest Position** under Pose.

**In Blender**
- Import it as in scene 2. In step 4, type 0.3 divided by the character's height in meters (press N, Item tab, Dimensions Z). Go for 30 cm.
- After Check mesh, set **Voxel** to 1 mm, then click Make watertight and Figure from rig. At 0.5 mm one character wasn't finished after 15 minutes, so we stopped it.
- **Look at every part, front and back, before you print.** On the Tripo character, Pro sliced the front of the arms and shoulder pads flat, with a piece of the chest.

## What to expect, in numbers
| Character (30 cm, Blender 5.3 unless noted) | Joints placed, out of 9 |
|---|---|
| The sample from scene 2 | 9 |
| Six other VRoid characters | 8, 6, 3, 3, 2 and 0 |
| Our test figure with Mixamo bone names (Blender 5.2) | 7, both hips skipped |
| Meshy character with jacket and backpack | 4: both knees, one elbow, one shoulder |
| Tripo character with shoulder pads | 5: both knees, both elbows, one hip |

- On the sample, knees bend up to 135° and elbows to about 130°. Legs swing forward about 55°, not back or sideways. The head and shoulders tilt about 20°.
- Fingers don't move, faces lose some detail, and STL has no colour, so plan to paint.
- Pro can skip a joint without a warning. Check every joint before you print.

All results: https://dortus.com/click-joints/docs/?utm_source=partner-[NR]&utm_medium=email#results

## What you can say
Anything you find, good or bad. You don't need our approval, and we don't need to see the video first. We ask three things:
- Call our pictures renders, not prints.
- If your copy of Pro was free, or you use a partner link, tell your viewers.
- If a step goes wrong, send us a screenshot and your Blender version, so we can look at it.
