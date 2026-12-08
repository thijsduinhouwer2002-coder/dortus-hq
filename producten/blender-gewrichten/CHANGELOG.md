# Changelog

Click Joints (free) for Blender. The newest version is on top.
This file feeds the GitHub release and the release notes on extensions.blender.org
(`click-joints-uitgave.yml` takes the section of the version it ships, max 1024 characters).
Write each line from the user's side, at most 5 lines per version.

## Next (not released yet)

### Added
- Make watertight now takes the whole character: clothes, hair and other meshes on the same rig (or all selected meshes, without a rig) become one watertight mesh (one mesh, one colour), so a joint cuts the trousers along with the leg. Open parts like trouser legs and sleeves are closed first. Step 1 shows how many parts join before you click, and which ones are left out and why.

### Fixed
- Figure from rig on a VRoid avatar with hair and clothes no longer runs Blender out of memory: on the CC0 AvatarSample_D at 300 mm all 9 joints are placed in Blender 5.2 and 5.3 (in 4.2 LTS one or more joints, like the neck, a shoulder or the hips, can be skipped, with the reason in the list), and the bangs and strands keep their shape. A skirt thinner than the voxel is left out, and the message after Figure from rig now tells you so.
- Make watertight on a model with a small hole (common in STL files from model sites) no longer turns it into a shrunken lump: holes are closed first, and if the copy still comes out much smaller than your model, it says so and keeps your model as it was.
- Make watertight on a large model (like a life-size character) no longer runs Blender out of memory, also in Blender 4.2 LTS: the voxel size grows to fit, and the message says which size it used.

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
