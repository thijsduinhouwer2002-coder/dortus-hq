# Mimic Maker: getting started

## Install (one minute)
1. Download `mimic_maker-1.0.0.zip`. Do not unzip it.
2. Open Blender 4.2 or newer.
3. Drag the zip file into the Blender window and click OK.
   No luck? Go to Edit > Preferences > Get Extensions, click the small arrow at the top right, choose Install from Disk, and pick the zip.

## Your first mimic
1. Click a prop in your scene. No prop at hand? The cube Blender starts with works too.
2. Press **N** to open the side panel and click the **Mimic** tab.
3. Click **Make Mimic**.
4. Press **Space** to see it move. Under **Clips** you pick another move.
5. Click **Surprise Me** for other teeth, eyes and colors. Or drag the sliders under **Look**: the monster changes while you drag.

The face is on the wrong side? Change **Front**.
Your prop is made of separate parts? Select them all and switch on **Selection Is One Prop**.
Want a room full? Select several props and click **Make Mimics**: each one gets its own.

Your original is never changed. It is only hidden. **Back to the Prop** (the arrow next to Surprise Me) brings it back.

## Into your game
1. Select one or more mimics.
2. Under **To Your Game** choose GLB or FBX and a folder.
3. Click **Export Selected Mimics**. Every mimic becomes one file with one mesh, one skeleton and eight clips.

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

Wake, Hop, Chomp and Hurt end in the first pose of Idle. Hide ends in Disguise. So you can chain them without a jump.
Hop stays on the spot: move the mimic from your own code. The bite in Chomp lands at about half the clip.

## Good to know
- In the file every mimic looks the same way, whatever you picked under Front: +Z in a GLB file.
- Works best on props with some body: chests, crates, barrels, furniture, pots, fridges, cars. On very thin things, like a lamp post or a bare tree, the mouth is tiny. The add-on tells you.
- A flat plane can't get a mouth.
- Two things inside one mesh: only the biggest one gets the mouth, the other is cut too. Split them first (Edit Mode, P, By Loose Parts).
- Changing a slider builds the mimic again. Changes you made by hand to the mimic are lost then. Turn off **Update While I Drag** once you start editing.
- **Size:** the mouth, teeth, eyes and tongue of a simple prop come to about 2,500 to 3,500 triangles on Low, 5,000 to 7,500 on Medium and 11,000 to 17,000 on High. The panel shows the total. Pick it under Look > Detail.
- Big models of more than 60,000 faces take a few seconds. Then you press the cube button to rebuild.
- Blender materials that glTF or FBX can't carry (procedural ones) won't show up in your game. That goes for any export from Blender.
- The add-on works offline and collects nothing.

Questions? thijs@dortus.com
