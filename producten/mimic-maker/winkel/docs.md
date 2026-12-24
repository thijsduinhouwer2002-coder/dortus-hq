# Props That Bite: getting started

## Install (one minute)
1. Download `props_that_bite-1.1.4.zip`. Do not unzip it.
2. Open Blender 4.5 or newer. It works in 4.2 too, but Blender 4.2.0 can close with an error after an export with bones, with or without this add-on.
3. Drag the zip file into the Blender window and click OK.
   No luck? Go to Edit > Preferences > Get Extensions, click the small arrow at the top right, choose Install from Disk, and pick the zip.

## Your first mimic
Try it on the gray cube first. It is there when you open Blender.

1. Click the cube.
2. Keep your mouse over the 3D view and press **N** to open the side panel. Click the **Mimic** tab.
3. Click **Make Mimic**.
4. Keep your mouse over the 3D view and press **Space** to see it move. Press Space again to stop. Under **Clips** you pick another move.
5. Click **Surprise Me** for other teeth, eyes and colors. Or drag the sliders under **Look**: the monster changes while you drag.

## Now with your own prop
A prop is any object you want to turn into a monster, like a chest.

1. Start clean: **File > New > General**, click the gray cube and press **Delete**. It sits on the same spot as your model and would hide it.
2. Bring in your model: **File > Import > glTF 2.0** for a .glb file, or **FBX** for an .fbx file. Do you have a .blend file? Just open it.
3. Click your prop and click **Make Mimic**.

If your model has its own animation, put it in its closed pose first. An open chest becomes an open mimic.

The face is on the wrong side? Not every model looks the same way. Try the four choices under **Front** until the face is where you want it.
A lid or door that is parented to your prop (attached to it in Blender) comes along by itself. Don't want that? Switch off **Include Attached Parts** before you make the mimic.

**Your prop is made of loose objects?** Hold Shift and click to select them all, switch on **Selection Is One Prop**, and click Make Mimic. Got two monsters instead of one? Click Back to the Prop on both and do this.

**Want a room full?** Hold Shift and click several props. The button then says Make 5 Mimics, or how many you picked. Each one gets its own teeth, eyes and colors. Want them all the same? Switch off **Each One Different**.

**Same look for another mimic?** Click the one you like, click **Read Settings From This Mimic**, click the other one, and press the small cube next to Surprise Me.


Your original is never changed. It is only hidden. **Back to the Prop** (the arrow next to Surprise Me) removes the mimic and shows your prop again, in its old place. Changed your mind? Press Ctrl+Z.

## Into your game
1. Click a mimic. Hold Shift and click to pick more than one.
2. Under **To Your Game** choose GLB or FBX. No folder picked? The file lands next to your Blender file, or in Downloads if you did not save it yet.
3. Click **Export Selected Mimics**. Don't see the button? Scroll down in the panel. Every mimic becomes one file with one mesh, one skeleton (the bones) and eight clips (the moves).
4. The file gets the name of the mimic. Exporting again replaces the old file.

| Clip | What it does | Loops |
|---|---|---|
| Disguise | sits still, looks like the normal prop | yes |
| Wake | rattles, bursts open | no |
| Idle | breathes, looks around, blinks | yes |
| Hop | jumps on the spot, for walking around | yes |
| Chomp | leaps forward, bites, goes back | no |
| Hurt | flinches | no |
| Hide | closes up and becomes a prop again | no |
| Death | collapses and stays down | no |

Wake, Hop, Chomp and Hurt end in the first pose of Idle. Hide ends in Disguise. So you can chain them without a jump. In an FBX the eyes can shift a tiny bit after Wake; in a GLB they don't.
Hop stays on the spot: move the mimic from your own code. The bite in Chomp lands at about half the clip.

## Good to know
- In the file every mimic looks the same way, whatever you picked under Front: +Z in a GLB file.
- Works best on props with some body: chests, crates, barrels, furniture, pots, fridges, cars. On very thin things, like a lamp post or a bare tree, the mouth is tiny, or there is no mouth at all. The add-on tells you why.
- A flat plane can't get a mouth.
- Two things inside one mesh: only one gets the mouth, the other stays whole. Want two monsters? Split them first (Edit Mode, P, By Loose Parts).
- Something that hangs next to the mouth, like a sleeve, stays in one piece. The handle of a mug is held at both ends, so it breaks in two, with clean closed ends.
- **One material:** in the file all the new parts share one material with two tiny pictures, one for color and one for glow. So a mimic costs your game one extra draw call. In Blender you still have separate materials to recolor. FBX in Unity: click Extract Textures on the model if the colors are missing.
- Changing a slider builds the mimic again. Changes you made by hand to the mimic are lost then. Turn off **Update While I Drag** once you start editing.
- **Size:** the mouth, teeth, eyes and tongue of a simple prop add about 1,500 to 2,500 triangles on Low, 3,000 to 5,000 on Medium and 11,000 to 17,000 on High. The panel shows the total. Pick it under Look > Detail.
- Heavy models take a while: about 25 seconds for a million triangles on our test computer. Blender is busy then, not stuck. Above 60,000 faces the sliders don't rebuild by themselves: press the small cube next to Surprise Me.
- Blender materials that glTF or FBX can't carry (procedural ones) won't show up in your game. That goes for any export from Blender.
- **Tested in Godot 4.5** with GLB and FBX. We did not test Unity or Unreal, and we tested the add-on on Linux, not on Windows or Mac.
- **Godot does not repeat clips by itself.** Double-click the file in the FileSystem panel, click Idle, set Loop Mode to Linear, do the same for Hop and Disguise, and click Reimport. Or use the ready script `mimic.gd` from the sample game: it does this for you, and it also wakes the mimic up, lets it chase your player and bite.
- The add-on works offline and collects nothing.

## License
The code is GPL-3.0-or-later; the full text is in the zip. What you make with it is yours, also for paid work. The rights to your own props stay as they were.

Questions? thijs@dortus.com
