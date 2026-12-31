# Changelog

Click Joints (free) for Blender. The newest version is on top.
This file feeds the GitHub release and the release notes on extensions.blender.org
(`click-joints-uitgave.yml` takes the section of the version it ships, max 1024 characters).
Write each line from the user's side, at most 5 lines per version.

## 0.1.16 (not released yet)

### Fixed
- Place joint no longer says "Good fit" when a piece broke loose, the ball or pin is stuck, or part of the model went missing. It now cuts cleaner, or tells you why it did not cut.
- Make watertight no longer closes an open shape, such as a cup, where its rim is split, and keeps the shape of tilted parts under a stretched parent.
- Export: parts with the same name no longer overwrite each other (STL and 3MF).
- Convert to mm is no longer thrown off by a single stray point.
- Heavy models: Place joint now needs far less memory on a dense mesh, where it could crash Blender before. If a cut would not fit in your computer's memory, it stops with a message and leaves your model unchanged.

## 0.1.15 (29 Dec 2026)

### Fixed
- Place joint often refused your second joint with "Too close" or "Too thin", even on a good spot. This happened while the parts were shown apart (Exploded view, on by default) or bent (Bend). You no longer have to reset either one: click the part to cut, set the 3D cursor where you see the joint, and click Place joint.

### New
- New "First steps: two knees" at the top of the Click Joints panel: nine steps from a new Blender file to three STL files, with the sample character. It starts closed, so the panel stays short.
- Short tips when you need them: where to click on the sample character, what to do when the start cube hides it, and which part to select before your second cut.

### Changed
- The shape of the joints, the fit and the export are the same as in 0.1.14.

## 0.1.14 (15 Dec 2026)

### New
- Ball joints with a collar gap, like on a ball-jointed doll. Where the part around the joint is wide enough, such as a shoulder, the ball now sits deep in the socket part on a short neck, with a small V-shaped gap between the two parts so the joint can still bend, sometimes with a little less bend (the panel shows the range).
- Where there is not enough room around the joint for that, for example at the neck of some figures, Click Joints keeps the round seam from before, so those joints come out as in 0.1.13.
- New checkbox "Collar gap (short neck)" under Clearance, on by default. Turn it off to get the round seam and the longer neck from before.

## 0.1.13 (15 Dec 2026)

### Changed
- Ball joints are easier to push in. After the first customer print, where the ball would not go into the socket, the rim of the socket now opens to 98% of the ball instead of 85%.
- The neck of a ball joint is thicker at the same ball size where the wall around the socket allows it, sometimes with a little less bend (the panel shows the range), and it now widens a little towards the body.
- New Opening slider (0.90 to 1.00) under Clearance: lower holds the ball tighter, higher pushes in easier.
- Auto still picks the same ball size as before. If the wall around the wider rim comes out under 1.5 mm, Place joint says Tight and tells you Auto kept the size.

## 0.1.12 (14 Dec 2026)

### Fixed
- Place joint said "Too thin" on a plain cylinder or rod that was not at the centre of the scene, even when it was thick enough. It now gives the same fit as at the centre.

## 0.1.11 (13 Dec 2026)

### Changed
- After your first joint with a Good fit, a small "Rate Click Joints" button at the bottom of the panel opens the reviews on Blender Extensions. No pop-up. Click it or the X and it stays away, also in other files.

## 0.1.10 (13 Dec 2026)

### Fixed
- Every joint "Too thin" on an FBX character? Some exports come into Blender about 17 m tall, and Convert to mm made them about 17 mm. Convert to mm now picks the bigger size for a character on a rig, so that export becomes 175 mm instead of 17 mm.

## 0.1.9 (10 Dec 2026)

### Added
- "Load sample character" now sits at the top of the panel, with the next step once the figure is in: Shift + right click on a knee, then Place joint.
- Make watertight takes the whole character: clothes, hair and other meshes on the same rig (or all selected meshes) become one watertight mesh, so a joint cuts the trousers along with the leg.
- After your first export, one quiet line at the bottom asks for a rating on Blender Extensions. No pop-up, no button.
- Before you place a ball joint, the panel says how far past the 3D cursor its centre lands. Large models get a note that a joint can take minutes, and a progress counter shows while it works.

### Fixed
- Make watertight no longer shrinks a model with a small hole (common in STL files from model sites) into a lump, and no longer runs Blender out of memory on a large model.

## 0.1.8 (10 Dec 2026)

### Added
- "Load sample character" in step 1 adds a small watertight figure (117 mm tall) at the 3D cursor, so you can try Place joint without a model of your own: Shift + right click on an arm or leg, then click Place joint.
- The sample character is built by the add-on itself, so there is no extra model file. Made by Dortus, same license as the add-on (GPL-3.0-or-later).

## 0.1.7 (9 Dec 2026)

### Fixed
- A character that is in real size in meters, like a Mixamo FBX of 1.65 m: Convert to mm now makes it 165 mm instead of 16.5 mm, so joints are no longer refused as "Too thin".
- A model in mm stays in mm with Convert to mm (a 32 mm part stays 32 mm).
- Make watertight on a model under a scaled rig (like Mixamo, scale 0.01) uses the voxel size you set, not 100 times finer.
- When the whole mesh is smaller than 50 mm, "Too thin" also says how big the mesh is and how to change Unit Scale.

## 0.1.6 (8 Dec 2026)

### Added
- After your first joint with a Good fit, a small "Rate Click Joints" button at the bottom of the panel opens the reviews on Blender Extensions. Click it or the X and it does not ask again. No popups.

### Changed
- The Website button in Preferences opens dortus.com/click-joints without a tracking tag.

## 0.1.5 (7 Dec 2026)

### Changed
- The line asking for a rating after a Good fit is gone. The panel now ends with "Report a problem" only.

## 0.1.4 (2026-12-03)

### Added
- Shift + right click on the skin of a limb and click Place joint: the joint now moves to the middle of that limb and lines up with it, also from an angle.
- The rating line from 0.1.4 is gone.

## 0.1.4 (1 Dec 2026)

### Added
- Shift + right click on the skin of a limb and click Place joint: the joint now moves to the middle of that limb and lines up with it, also from an angle.
- After your first joint with a Good fit, one small line at the bottom of the panel links to the reviews on Blender Extensions. Click the link or the X and it does not ask again. No popups.

### Changed
- The Website button in Preferences opens dortus.com/click-joints with a tag that shows the visit came from Blender. Nothing is sent by the add-on itself.

## 0.1.3 (2026-11-30)

### Fixed
- A knee joint on a figure with separate toes (for example Blender's Human Base Meshes) no longer leaves small loose pieces of the toes in the body part. The whole foot stays with the lower leg.

## 0.1.2 (2026-11-26)

### Added
- "Report a problem" at the bottom of the Click Joints tab opens a bug report on GitHub with your Click Joints, Blender and system versions already filled in. Nothing is sent until you submit it yourself.
- After a Good fit and an export, one small line at the bottom of the panel links to the reviews on Blender Extensions. Click the link or the X and it does not ask again. No popups.

### Fixed
- On some figures, a knee joint could leave the sole of the foot as a loose piece. The foot now stays with the leg.

## 0.1.1 (2026-11-16)

### Fixed
- On a one-piece figure, a joint in one knee no longer cuts through the other leg. Only the limb at the 3D cursor is cut; the rest stays whole.
- If another part touches that limb (for example two feet joined on one base), Click Joints now refuses with a clear message instead of making a broken cut.

## 0.1.0 (2026-11-10)

First release.

### New
- Set the 3D cursor, click Place joint, and the mesh is cut into two watertight parts with a ball and socket or a pin, sized with your clearance in millimetres.
- Range of motion: every ball joint shows its measured bend in degrees before you print, and turns red where the parts would collide.
- A ring on the cut shows the fit (green good, yellow tight, red too thin), and the panel says why.
- Export as STL or 3MF, one file per part, in millimetres.
