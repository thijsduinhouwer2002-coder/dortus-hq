# Sample game for Props That Bite (Godot 4.5)

1. Get Godot 4.5 or newer, it is free: godotengine.org
2. Unzip this folder. Open Godot, click Import and pick `project.godot`.
3. Wait until the files are imported, then press F5.

Walk with the arrow keys or WASD. Find the five coins. Some props bite.

**Use it in your own game:** copy `mimic.gd`. Drag your exported GLB into a scene, right-click it, choose Attach Script, pick `mimic.gd`, and set Target to your player. The script repeats Disguise, Idle and Hop, wakes the mimic up when the player comes close, chases, bites and goes back to sleep. Connect the `bite` signal to take away health.

The scripts are yours to use for anything. The props and the room are KayKit by Kay Lousberg (kaylousberg.com), CC0. The three monsters were made with the add-on.
