# 09 · Click Joints Pro · itch.io
**Pagina:** https://thijs-dortus.itch.io/click-joints-pro
**Bewerken:** https://itch.io/game/edit/5510885 (nummer uit de live pagina; vorm als bij Click Cuts, niet geprobeerd)
**Controle na opslaan** (vanuit deze map): `python -X utf8 controle.py 09`
**Terugdraaien:** zet per veld de tekst onder "Zoek" terug en sla op. Een zin over een koper komt nooit terug.

## 1. Nu, eerst

### 9.1 · Alinea onder "Your character, in parts that move."
**Bron:** d70 3.1; "Check the outfit first." uit keuring-d88 · **Ja van Thijs:** vraag 1
**Let op:** Zoek op het begin. De alinea eindigt met een zin over een koper: die gaat mee weg. Hele alinea in een keer vervangen. Vet: "Check the outfit first." Link op "free version": dezelfde als "Try it free". Bij variant B vervalt de vierde alinea.
**Zoek:**
```
Pro reads the rig and places the joints in one click. On one VRoid sample avatar (30 cm, Blender 5.3) it placed 9 of 9 joints and made ten parts. On ...
```
**Wordt:**
```
Picture your own character on your desk, one knee up, an elbow bent. Click once, and Pro reads the rig and cuts your character into parts with up to nine joints: neck, shoulders, elbows, hips and knees.

Made it in VRoid? Check the outfit first. A short skirt or a dress above the knee, with a clear gap between the legs, works best. A long coat, or trousers whose legs touch, turns both legs into one piece, and then Pro usually skips the knees and hips.

Our tests at 30 cm in Blender 5.3: a VRoid sample avatar in a skirt got all 9 joints. Two other VRoid characters, in a dress and a short skirt, got 8 and 6, with both knees and both hips. Four in trousers or a long coat got 3, 3, 2 and 0. The neck and shoulders were often skipped too. With an earlier Pro version, our own test figure with a Mixamo rig got 7, without the hips. Other Mixamo models can get far fewer.

Want to try first? The free version puts joints in your own character one at a time. And if Pro doesn't work for you, you have 14 days to get your money back.
```

## 2. Nu, daarna

### 9.2 · Antwoord op "Will the face look as sharp as on screen?"
**Bron:** plaklijst 3.2 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Zoek:**
```
No. VRoid models are open meshes, so Click Joints rebuilds them in steps of about 0.5 mm. Faces, eyes and hair tips come out coarser, and small details can disappear.
```
**Wordt:**
```
No. VRoid models are open meshes, so Click Joints rebuilds them in steps of about 0.5 mm. Faces lose detail. On VRoid models the eyes are part of the color picture, so they come out blank, and hair can get gaps and ragged edges. Plan to paint the eyes after printing.
```

### 9.3 · Punt "Yes", eerste zinnen
**Bron:** plaklijst 3.3 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Zoek:**
```
Yes: two arms, two legs and a rig. VRoid, Mixamo, Rigify, Daz and more. About 25 cm or taller.
```
**Wordt:**
```
Yes: two arms, two legs and a rig with bone names Pro knows: VRoid, Mixamo, Rigify, Daz and more. About 25 cm or taller.
```

### 9.4 · Punt "Check first", laatste zin
**Bron:** plaklijst 3.4 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Zoek:**
```
A long skirt or coat over the hips can leave no room for hip joints.
```
**Wordt:**
```
A long skirt or coat over the hips can leave no room for hip joints. Where a hip joint does cut through a skirt, the hem can tear.
```

### 9.5 · Antwoord naast "No rig?"
**Bron:** plaklijst 3.5 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Zoek:**
```
Place joints yourself with the body-part buttons.
```
**Wordt:**
```
Place each joint by hand with the body-part buttons. Expect trial and error: on six test characters without their rig, knees usually worked, elbows and necks about half the time. Hips mostly failed: we never got both on one figure. Look at every cut, even when the add-on shows green.
```

## Variant B: alleen na een ja op vraag 2 (gratis proefdemo weg). Bij nee (variant A) blijft dit staan

### 9.6 · Zin onder "Try it free"
**Bron:** keuring-d65 deel 3 · **Ja van Thijs:** vraag 2
**Zoek:**
```
Not sure it works on your character? Email us your model first and see it with joints, free. And you have 14 days to get your money back.
```
**Wordt:**
```
Not sure it works on your character? Try the free version on it first. And you have 14 days to get your money back.
```

### 9.7 · Kop en alinea
**Bron:** keuring-d65 deel 3 · **Ja van Thijs:** vraag 2
**Let op:** "Try your own character first." wordt de kop. Haal daarna de vierde alinea van 9.1 weg ("Want to try first? ...").
**Zoek:**
```
See your own character first.
Email your rigged model (FBX, GLB, .blend or VRM) to thijs@dortus.com, subject "Pro demo". You get pictures with the joints Pro placed, and an honest note on what it skipped. Free, and your model stays yours.
```
**Wordt:**
```
Try your own character first.
Get the free version, scale your character to about 30 cm, click Make watertight and place one joint. You see the cut and how far it bends before you pay. It can't tell you how many joints Pro will place, but you have 14 days to get your money back.
```
