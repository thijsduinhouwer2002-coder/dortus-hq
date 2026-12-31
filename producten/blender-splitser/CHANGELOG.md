# Click Cuts changelog

## 1.1.26
- New: Follow the shape, for Draw cut and Free cut. A straight cut leaves a line right across a belt, a collar or a muscle. Switch on Follow the shape, and the seam looks for the grooves of your model near the cut instead, where it shows less. You see the seam as a line on the model before you cut. Pins, magnets, rods and numbers go on the curved face too, and the parts slide straight together at the seam. Off by default: your cuts stay flat until you switch it on.
- Reach, in the Free cut box under More settings, sets how far the seam may go from the cut plane (8 mm to start with). When the full reach does not work, Click Cuts tries again closer to the plane, and says so.
- Good to know: a curved cut face can't lie flat on the bed, so these parts often need supports where a flat cut needs none. A note under the result says which cut. Choose a flat cut when easy printing matters more than a hidden seam.
- Good to know: it follows one body part at a time, the one at the middle of the cut. It can only follow a groove that is there: on a smooth arm or neck the seam wanders a bit and is no better than a flat cut. When the seam can't work, for example because something hangs over it or a tail joins the body right there, you get the reason and nothing is cut. A thin wall, like a helmet, gets no inner bosses on a curved face: glue that joint, or cut it flat. Split to fit still makes flat cuts.
- Fixed: when you moved one cut and pressed Split to fit again, a cut you had not touched could leave an extra loose slice, like a slice of an elephant's trunk with its own number. Now such a slice stays on its part when that cut separated nothing in the first split. A cut you moved can still leave loose bits with their own number: move it a little to avoid that.
- Fixed: the order to put the parts together. The panel and README.txt said to glue the parts in number order. With cuts in two or three directions that often can't work: a part with pins on two sides can't slide onto both neighbors at once. Now you get a list of steps, for example 1 + 2, then 3 + 4, then those two halves. In every step all pins point the same way, so the two halves can slide straight onto each other. Put everything together once without glue first. When Click Cuts finds no good order, for example on a model with many parts that hook around each other, it shows no steps and tells you to try the fit. The numbers and the pins stay the same.
- Fixed: a part with a pin in an inner boss could turn red with "wall 0.0" while the wall was fine. We saw it on a flower pot. The check now skips triangles that have no width. A wall that is really too thin still turns red.
- Fixed: small text errors, like "1 pins" where it should say "1 pin".
- Faster: in Blender 4.2 to 4.4, looking for a cut beside the head takes about half the time on a model of separate shapes that overlap. The parts come out the same.

## 1.1.25
- New: a warning when shape gets lost. A model that is not watertight first gets a closed copy, and very thin things, like a cape, loose hair or the sails of a ship, can disappear in that copy. Until now the panel could still show a green check. Click Cuts now compares the copy with your own model. When about half a percent of the surface or more is gone, it says so above the result, with the percentage. It does not warn about a flat surface without thickness that stays in the parts. It does not bring the lost parts back: give them some thickness first (a Solidify modifier) or print them separately.
- Fixed: when a cut only just touched the model, a speck too small to print (under 0.3 mm) could become a part with its own number. Such a speck is now left out.
- Fixed: the memory line in the panel was too low since Clean cuts came (1.1.23). A solid model of 3 million faces needs about 8 GB, and the panel now warns you before you click.

## 1.1.24
- Better: Clean cuts now tries to keep cuts out of a figure's head. When a cut would go through it, Click Cuts looks for another plan: it moves all the cuts together, or uses one more (for example at both shoulders), and looks for places where your pins, magnets or rods fit. It cuts the best plans as a trial first. If a big part would lose all its pins, or crumbs would come off, it keeps the old plan. It looks at the shape only: a compact lump on a neck or on wide shoulders, with the model standing upright. You need no rig. Models without a cut through the head keep the plan they had.
- Good to know: it does not always work. A cut can still go through the head, for example when the head is bigger than your bed or when every other plan costs too many pins. An arm is thinner than a chest, so you can get fewer pins, a few more parts, or a part, like an arm, that hangs on glue only; a note says which one. Looking for the better plan can take a minute or two on a detailed model, and longer in Blender 4.2 to 4.4. Look at the cuts before you print, and move one if you like.
- Better: a thin wall that leans a little, up to about 14 degrees, now gets pins too. Think of a joint above the ears of a helmet. A straight boss came too close to the outside there, so that joint had to be glued. Now the boss gets a foot that follows the wall on the inside. On our test helmet with a wall of 2 to 6 mm, all 12 joints get 2 pins (in 1.1.23: 8 of 12 with a wall of 2 or 3 mm). A wall that leans more, like the top of the helmet, or one with a hollow bend, like a nose, can still need glue; a note says which joint. The bosses stand up to about 9 mm into the helmet, so check that your head still fits. Pins only, not magnets or rods.

## 1.1.23
- New: Clean cuts. The bed often leaves room to choose where a cut goes. Split to fit now moves each cut to a narrow place with a short seam, instead of always cutting at equal distances. It prefers places where your pins, magnets or rods fit. Switch off Clean cuts in step 2 under More settings to get the equal distances back.
- New: One solid part per number. A straight cut can also clip the tip of an ear or cut through four legs at once. Until now such loose chunks shared one number and Check showed green. Now a chunk stays on its neighbor when the two fit the bed together and can still be put together, or it becomes a part with its own number. So you often get fewer parts. Switch it off in step 2.
- Cuts you moved or added stay where you put them, also when the model needed a watertight copy first. If a part gets too big that way, Check turns it red. Only when you give the model another size, or pick a printer the parts no longer fit, Split to fit plans the cuts again, and a note says so.
- Fixed: in Blender 4.2 to 4.4, a model with parts that pass through each other (like eyes in a head) could lose some of them without a word. Click Cuts now measures the volume after cutting, joins the overlapping parts first when something is missing, and refuses with a reason when that does not work.
- In Blender 4.5 and later, a model made of separate shapes pushed into each other is joined into one skin first when that works, so pins can also go where the shapes overlap.
- Fixed: two legs or arms less than a millimeter apart on a cut are now looked at one by one. One of them could get no pin, without a note.
- Fixed: on a solid model, a number is no longer engraved where the part is too thin and it would come out on the other side. You get a note instead.
- A part that touches no other part (it was already loose in your model) now gets a note.
- Good to know: a joint without room for a pin, magnet or rod still needs glue; a note says which one. Splitting a solid model often takes longer than before, in our tests mostly 1.4 to 2 times as long.
- Good to know: a model with a closed hollow inside, or with a part that is inside out (mirrored parts can be), is cut as before: at equal distances, with one number per cell. So is a model of separate shapes that cannot be joined, and in Blender 4.2 to 4.4 every model of separate shapes that overlap.

## 1.1.22
- Fixed: Draw cut and Add free cut on a thin wall, like a helmet or a mask. Click Cuts said the pins sit in inner bosses, but the bosses were never added: the pin holes ended up beside the wall and both parts turned red. Now the bosses are there, half on each part, and they stay clear of holes the part already has. The result line counts them. Where a boss does not fit, you get the note to glue the joint, as before.

## 1.1.21
- New: thin walls get pins too. A helmet, mask or armor shell with a thin wall (we tested 2 and 3 mm) used to get no pins at all: the cut through the wall is too narrow for a hole. Now Click Cuts adds a small round boss on the inside of the wall at each such cut, half on each part, with the pin hole in the middle. Two per cut where they fit, so the parts line up and cannot turn. The outside of your model stays exactly as it was. The result line says it, like "8 pins (8 in inner bosses)". Thick parts get their pins as before. Bosses are for pins only: with magnets or rods a thin wall still gets the note to glue it. Don't want them? Switch off Thin walls: add inner bosses in step 3 under More settings.

## 1.1.20
- New: Rods as a third joint, next to Pins and Magnets (step 3, Joint). Each cut gets a hole on both sides for a rod you buy: a metal rod, a wooden dowel or a carbon tube. Set the rod diameter and length; each hole is half the rod plus 0.3 mm deep for glue, and the clearance goes on the diameter. Handy for long props like swords and staffs, where a printed pin is the weak spot. No pin plate to print; the panel, the result line and README.txt say how many rods of which size you need (rods not included). A face too small for the rod gets a note that says why, like with magnets.

## 1.1.19
- New: Export now writes a README.txt next to your parts. It lists every part file with its size and the parts it joins (after Split to fit in glue order), the pins (or magnet holes) and their size, the clearance and the printer you split for. Share or sell the parts and the person who prints them knows which file is which. Switch it off under More settings > Write README.txt. Already have your own README.txt in that folder? It stays as it is, and Click Cuts writes README_Click_Cuts.txt instead.

## 1.1.18
- New: Load web tool settings (More settings, step 1). Split a model with the free split tool on dortus.com first? Pick the zip it gave you (or the click_cuts_settings.json inside it) and Click Cuts fills in the same printer, bed, margin, clearance and pin size, and scales your model to the size you used there. Then press Split to fit and go on with engraved numbers, magnets and your own cuts. The file only holds those numbers, never the name of your model.
- Good to know: the part count can differ from the web tool. Click Cuts plans one grid of straight cuts through the whole model, the web tool cuts part by part. Our example sword (1030 mm) gives 5 parts in both on a Bambu Lab A1. On an A1 mini the cross guard (237 mm) needs a cut along its width; in the grid that cut also runs down the blade, so Click Cuts makes 12 parts where the web tool makes 7.

## 1.1.17
- Fixed: glTF and GLB files come in split at every texture seam, and some OBJ or FBX exports do too, so Click Cuts took a closed model for an open one and split a rougher voxel copy. Split to fit now joins those seams first and says "Seams joined, the model keeps its detail": every face of your model stays.
- Fixed: a model that is one layer of faces with openings, like many game helmets, became a skin of about one voxel thin (0.9 mm on our test helmet) and Check still showed green. Split to fit now first gives such a surface a 2 mm wall on the inside, then makes the closed copy, and says "Open surface made 2 mm thick".
- Fixed: Cut piece gave a Python error when the cut box caught nothing of the part. It now refuses with a message.
- Better: each note under More settings shows once, instead of the same line for every spot on a cut.

## 1.1.16
- New: the Click Cuts panel speaks Japanese when Blender is set to Japanese (Edit > Preferences > Interface > Language): every button, heading, tooltip and message. In any other language it stays in English.

## 1.1.15
- New: with 3MF chosen, Export now writes one file with every part and pin plate laid out on the bed of your printer, a few millimeters apart and turned where that saves room. When they do not all fit, a next bed starts beside the first. In your slicer, the parts of the next beds lie beside the first plate: move them to a plate of their own. One file to drag into your slicer instead of one per part. The message after Export says how many beds you need, like "8 parts and 2 pin plates on 2 beds". A part that fits no empty bed is never left out: the message names it and it gets a bed of its own. Want one file per part, as before? Switch off One file, laid out on beds under More settings.

## 1.1.14
- New: an Assemble clip button under Check and export. One click after a split and every part flies in to its place, one after the other in glue order, while a camera with a light moves in on the finished model. The scene is set to 9:16 (1080 x 1920) at 24 fps, 6 to 10 seconds depending on the number of parts: press Space to watch it, Ctrl+F12 to render the video for a Short or a Reel. Your export always uses the real position of the parts, on any frame. Switch Exploded view on and off to take the motion away again; the camera, the light and the 9:16 setting stay, Ctrl+Z right after the click undoes everything.

## 1.1.13
- Better: where a cut face only has room for one pin, like an arm, a neck or a leg, that pin is now a D-pin: round with one flat side, in a hole of the same shape on both parts. It lines up one way only, so the part cannot spin around the pin while the glue sets. Faces with two or more pins keep round pins. The fit test block now has D-holes and D-pins too, so the clearance you pick there is the one your parts get.

## 1.1.12
- New: a Print size (mm) field right under your model shows its longest side in millimeters. Type the size you want to print, like 300, and the model scales evenly to it. No unit settings or scale maths, also for a model that came in 1,000 times too big. If you change the size after a split, the panel says: press Split to fit again.

## 1.1.11
- New: after your third export without a red part, a small window asks if you would like to rate Click Cuts. Rate opens the page in your browser, Later asks again after three more exports, and Don't ask again means it never comes back, also in other files. It never shows up in the middle of your work.

## 1.1.10
- New: a small film button after Draw cut and Cut piece opens a short video that shows how to draw your own cut. It only opens your browser when you click it.
- Better: an open model (like Suzanne with her open eyes) is now closed by filling only its holes, so it keeps all its detail: sharp edges, letters and fingers stay as they were. Only when that is not enough (a broken mesh) does Click Cuts make a voxel copy, as before. The panel says which way it went, like "4 holes closed, the model keeps its detail".

## 1.1.9
- Better: if you click a text, curve or other object that is not a mesh (like a name sign or a logo), the panel now says so, like "This is text, not a mesh", and gives a Convert to mesh button. Before, Split to fit stayed grey and the panel said "Click your model in the viewport" while you had just clicked it.

## 1.1.8
- Fixed: a model you scaled or mirrored in Object Mode (like S 0.5 or S X -1) without applying the scale now splits the same as any other model. Before, an open model scaled this way came out as two almost empty parts without pins, and a mirrored model lost its pins.

## 1.1.7
- Better: the part numbers are now a build order. Glue the parts in number order: each next part fits onto one you already have. Before, a hanging part like an arm or a hook could get a low number while it only touched a part with a higher one.

## 1.1.6
- New: click your model, right-click it and choose Split to fit (Click Cuts), or find it at the bottom of the Object menu. It cuts the same parts as the button in the panel and opens the Click Cuts tab in the sidebar, so you no longer need to know about N. With nothing selected the line is grey and says what to do.

## 1.1.5
- Fixed: a printed piece has no top, and in the engraved numbers a 6 upside down looks like a 9. A number that reads as another one upside down now gets a dot after it, like "6-8.", so you never put piece 6 against piece 9.

## 1.1.4
- Fixed: Draw cut only cuts what your line is on. Draw a line across the front leg of a figure and the leg behind it, in the same piece, is no longer cut too. The lit part shows exactly what comes off, and Flip side measures the other part again.

## 1.1.3
- Better: if a part is still red when you export (too big, not watertight, or too little wall at a hole), the export line now names the part and the reason, like "Piece 3 needs attention: too big. Fix it or print at your own risk". Every file is still written.

## 1.1.2
- Fixed: in Blender 4.2 to 4.4, a closed model with parts that pass through each other (like eyes in a head, common in downloaded models) gave "No pieces came out". Split to fit now splits a watertight copy by itself and says so. If even that gives nothing, the panel says what to do instead of "0 pieces, all fit".

## 1.1.1
- Better: when a model is far too big for your bed (like the 2 m default cube), Split to fit now says how big it is, about how many times your bed, and what to do: scale it down (S) or pick a bigger printer. Before, it only said "No plan".
- Better: a model in the wrong unit (a mm model in a meter scene) now shows its size in plain numbers, like "398,500 mm (about 400 m)", says it looks 1,000 times too big and names the button: Convert to mm. Before, it showed "3.985e+05 mm".
- Better: if your .blend is not saved yet, the panel says so right under Export parts, because the files then go to a temporary folder. The quick start now saves before step 4.

## 1.1.0 (after the launch of 1.0.0)
- New: Draw cut. After Split to fit, click a part, press Draw cut and drag a line where you want it cut, for example under the chin or at the shoulder.
- New: before you cut, the part that comes off lights up white with an arrow that says "comes off". Wrong part? Press Flip side.
- New: the clearance starts at a value for your material until you save a fit test: Resin 0.10, PLA 0.20, PETG and ABS / ASA 0.25, TPU 0.30 mm. The fit test block covers that value.
- Better: after Split to fit, the result box names the clearance the parts were cut with, and tells you to split again when you change it.
- New: a ? in the panel header opens the guide on dortus.com/click-cuts/. Right click any Click Cuts button and choose Online Manual to jump to its part of the guide.

## 1.0.0 (candidate, 25 Nov 2026)
First version.
- Split to fit: one button cuts the selected model into parts that fit your printer bed, with pins, pin holes and part numbers.
- Printer list with usable bed size, or your own size.
- Fit test: print one small block with your own pin at four clearances, pick the one that fits, and Click Cuts keeps it for that printer and material.
- Check: every part is green (fits, watertight, enough wall around the holes), orange or red, with the reason.
- Free cut: an extra cut at any angle through one part.
- Color per part in the exploded view.
- Magnets (Joint: Pins / Magnets): holes for disc magnets instead of pins, sizes 5x2, 6x2, 6x3, 8x3 and 10x3 mm (you buy the magnets). Each hole gets your clearance on the diameter and 0.3 mm extra depth for glue. A joint with less than 1.2 mm wall around the hole gets no hole and a message to glue it or pick a smaller magnet.
- Export all parts and pins as STL or 3MF in millimeters.
- Lay parts flat (on by default, in Export): every part is exported lying on a cut face (the largest one that still fits your printer), so it goes on the bed the right way up without supports under that face. A part with no cut face that fits keeps its own way up. Pins are not changed.
- Wrong unit (a millimeter model in a meter scene) is caught at once, with Convert to mm.
- Blender 4.2 and newer, tested in 4.2 and 5.3.
