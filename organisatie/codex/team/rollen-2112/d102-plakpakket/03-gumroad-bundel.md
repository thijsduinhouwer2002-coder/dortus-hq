# 03 · Pose & Print Bundle · Gumroad
**Pagina:** https://duinhouwer8.gumroad.com/l/pose-and-print-bundle
**Bewerken:** via https://gumroad.com/products (directe bewerklink staat niet in onze documenten)
**3.5 en 3.6 zijn voor 0.2.5: pas plakken als de bundel die zip geeft.** Zelfde wissels in `../v5-bind-025/bundel.txt`. 3.1 tot 3.4 staan sinds 24 dec 08:51 live. Blad voor 0.2.4: `03-gumroad-bundel-024.md`. Terug: `../v5-bind-025/terug-bundel.html`, samen met de oude zip.
**Niet doen** uit de plaklijst: 9.2 (d56 is nieuwer), 9.4 en 9.5 (de droomkop blijft, d65).
**Controle na opslaan** (vanuit deze map): `python -X utf8 controle.py 03`
**Terugdraaien:** zet per veld de tekst onder "Zoek" terug en sla op. Een zin over een koper komt nooit terug.

## 1. Nu, eerst

### 3.1 · "What we tested", na het vette "Click Joints Pro:"
**Bron:** d70 9.1 · **Ja van Thijs:** vraag 1
**Let op:** Zoek op het begin. De alinea eindigt met een zin over een koper: die gaat mee weg. Hele alinea in een keer vervangen. De zin erna ("Some joints may be skipped ...") blijft.
**Zoek:**
```
on one VRoid sample avatar (30 cm, Blender 5.3) it placed 9 of 9 joints, on another 8: it skipped the neck. On one ...
```
**Wordt:**
```
your character in parts you can pose, with up to nine joints from one click. A short skirt or a dress above the knee works best. With a long coat, or trousers whose legs touch, Pro usually skips the knees and hips. One VRoid sample avatar got all 9. Six other VRoid characters got 8, 6, 3, 3, 2 and 0.
```

### 3.2 · "What we tested", na het vette "Click Bind:"
**Bron:** d56 bundel 1 (keuring-d56) · **Ja van Thijs:** vraag 1
**Let op:** "We also tried five characters ..." erna blijft.
**Zoek:**
```
on three VRoid sample avatars where Blender's Automatic Weights failed, every vertex got a weight.
```
**Wordt:**
```
in our test on 98 characters, 45 came out as a usable start, against 40 with a free voxel copy, 30 with the free add-on Surface Heat Diffuse Skinning and 8 with Automatic Weights. On five characters, 90% or more of the vertices stayed without a weight. We used eight of these characters while building Click Bind. On the other 90, it was 37 with Click Bind, 35 with the voxel copy, 26 with Surface Heat and 5 with Automatic Weights.
```

### 3.3 · Zelfde stuk, laatste zin
**Bron:** d56 bundel 2 (keuring-d56) · **Ja van Thijs:** vraag 1
**Zoek:**
```
The other three had small parts that still need a touch-up.
```
**Wordt:**
```
The other three had small parts that still need a touch-up. On another Tripo character, no vertex got a weight.
```

### 3.4 · Alinea onder "Click Bind: when the arm stays put."
**Bron:** d56 bundel 3 (keuring-d56) · **Ja van Thijs:** vraag 1
**Zoek:**
```
That is what Click Bind is made for. It always shows a report, and you may still need to paint some weights by hand.
```
**Wordt:**
```
Click Bind tries another way to bind it, in one click. It always shows a report, and you may still need to paint some weights by hand. Results vary by model, so try the free fixes first.
```

### 3.5 · From a stuck rig to a figure in parts., stap 1
**Bron:** V7, keuring-d107
**Let op:** "Bind." blijft vet.
**Zoek:**
```
Bind. Save a copy of your file first: Click Bind removes the bone weights your meshes already have and doesn't keep a backup. Then select your meshes in Object Mode, Shift-click the armature last, and press Bind to rig.
```
**Wordt:**
```
Bind. Save your file. If your meshes already have bone weights, Click Bind first saves them in a copy of the mesh, in the same file, and then replaces them. Then select your meshes in Object Mode, Shift-click the armature last, and press Bind to rig.
```

### 3.6 · Alinea onder "Click Bind: when the arm stays put.", vlak voor "($14.99 on its own.)"
**Bron:** V7, keuring-d107
**Let op:** "($14.99 on its own.)" blijft staan.
**Zoek:**
```
Click Bind replaces the weights your character has now and doesn't keep a backup, so save a copy first.
```
**Wordt:**
```
Click Bind replaces the weights your character has now and keeps the old ones in a copy of the mesh.
```

## 2. Nu, daarna

### 3.7 · Tab Share, labels
**Bron:** plaklijst deel 14 · **Ja van Thijs:** niet nodig (labels, kleine wijziging)
**Let op:** Eerst Share opslaan, pagina herladen, dan pas Product openen; kijk de titel na. Staan ze er al, overslaan.
**Zoek:** niets, dit veld komt erbij of wordt helemaal overschreven.
**Wordt:**
```
blender, blender addon, 3d printing, action figure, articulated figure, figurine, ball joint, rigging, weight painting, vroid
```
