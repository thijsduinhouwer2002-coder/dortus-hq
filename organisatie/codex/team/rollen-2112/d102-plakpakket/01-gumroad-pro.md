# 01 · Click Joints Pro · Gumroad
**Pagina:** https://duinhouwer8.gumroad.com/l/click-joints-pro
**Bewerken:** https://gumroad.com/products/click-joints-pro/edit (staat in onze documenten)
**Niet aanraken:** titel, prijs, versies, beelden. **Niet doen** uit de plaklijst: 1.2 en 1.3 (de droomkop blijft) en deel 15 (VRoid uit de titel kost vindbaarheid), volgens d65.
**Controle na opslaan** (vanuit deze map): `python -X utf8 controle.py 01`
**Terugdraaien:** zet per veld de tekst onder "Zoek" terug en sla op. Een zin over een koper komt nooit terug.

## 1. Nu, eerst

### 1.1 · Description, alinea onder "Your character, in parts that move."
**Bron:** d70 1.1; "Check the outfit first." uit keuring-d88 · **Ja van Thijs:** vraag 1
**Let op:** Zoek op het begin. De alinea eindigt met een zin over een koper: die gaat mee weg. Hele alinea in een keer vervangen. Vet: "Check the outfit first." Link op "free version": dezelfde als "Try it free" bovenaan. Bij variant B vervalt de vierde alinea, want 1.16 zegt vlak eronder hetzelfde.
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

### 1.2 · Zin onder "Will it work on yours?"
**Bron:** plaklijst 1.6 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Zoek:**
```
Pro is made for characters with two arms, two legs and a rig, about 25 cm or taller. On the VRoid avatar in the gallery it placed 8 joints. The neck has no joint, so the head stays fixed.
```
**Wordt:**
```
For one click, Pro needs two arms, two legs and a rig with bone names it knows, such as VRoid, Mixamo, Rigify or Daz. It works best from about 25 cm tall. On the VRoid avatar in the gallery it placed 8 joints. The neck has no joint, so the head stays fixed.
```

### 1.3 · Antwoord op "Will the face look as sharp as on screen?"
**Bron:** plaklijst 1.7 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Zoek:**
```
No. VRoid models are open meshes, so Click Joints rebuilds them in steps of about 0.5 mm. Faces, eyes and hair tips come out coarser, and small details can disappear.
```
**Wordt:**
```
No. VRoid models are open meshes, so Click Joints rebuilds them in steps of about 0.5 mm. Faces lose detail. On VRoid models the eyes are part of the color picture, so they come out blank, and hair can get gaps and ragged edges. Plan to paint the eyes after printing.
```

### 1.4 · Punt "Check first", laatste zin
**Bron:** plaklijst 1.8 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Zoek:**
```
A long skirt or coat over the hips can leave no room for hip joints.
```
**Wordt:**
```
A long skirt or coat over the hips can leave no room for hip joints. Where a hip joint does cut through a skirt, the hem can tear.
```

### 1.5 · Punt "Yes", eerste zinnen
**Bron:** plaklijst 1.12 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Let op:** "Yes:" blijft vet. De rest van het punt (VRChat) blijft staan.
**Zoek:**
```
Yes: two arms, two legs and a rig. VRoid, Mixamo, Rigify, Daz and more. About 25 cm or taller.
```
**Wordt:**
```
Yes: two arms, two legs and a rig with bone names Pro knows: VRoid, Mixamo, Rigify, Daz and more. About 25 cm or taller.
```

### 1.6 · Description, nieuwe alinea onder 1.2
**Bron:** plaklijst 1.14 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Let op:** Vet: "No rig, like a sculpt or a plain STL?".
**Zoek:** niets, dit veld komt erbij of wordt helemaal overschreven.
**Wordt:**
```
No rig, like a sculpt or a plain STL? Then it is not one click: you place each joint by hand. Point at it with the 3D cursor and click a button, such as Knee or Elbow. Expect trial and error. On six test characters without their rig, knees usually worked, elbows and necks about half the time. Hips mostly failed: we never got both on one figure. Look at every cut, even when the add-on shows green.
```

### 1.7 · Description, nieuwe alinea onder de belastingzin
**Bron:** plaklijst 1.5 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Let op:** Eerste zin vet.
**Zoek:** niets, dit veld komt erbij of wordt helemaal overschreven.
**Wordt:**
```
Already use the free version? There you place one joint at a time. Pro reads a supported rig and places the joints in one click. It adds hinges with end stops for elbows and knees, and small fit tests for your printer. Results vary by model.
```

### 1.8 · Description, belastingzin, verplaatsen en vervangen
**Bron:** plaklijst 1.4 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Let op:** Oude alinea weg, nieuwe direct onder "Click Joints Pro is a Blender add-on that turns your 3D character into ...".
**Zoek:**
```
Prices exclude tax. Sales tax or VAT is added at checkout where it applies.
```
**Wordt:**
```
Prices exclude tax. VAT or sales tax is added at checkout where it applies, for example 21% in the Netherlands.
```

### 1.9 · Description, nieuw kopje en twee vragen verplaatsen
**Bron:** plaklijst 1.9 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Let op:** Zet dit kopje direct onder "Will it work on yours?" en knip daar de vragen "Can it take any pose?" en "Will the face look as sharp as on screen?" met antwoord onder, uit "Before you buy".
**Zoek:** niets, dit veld komt erbij of wordt helemaal overschreven.
**Wordt:**
```
What to expect from the figure
```

### 1.10 · Description, nieuwe zin onder "Not sure it works on your character? ..."
**Bron:** plaklijst 1.10 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Let op:** Link op "free sample figure": https://dortus.com/avatar/free-kit/?utm_source=gumroad&utm_medium=pro&utm_campaign=kit-boven
**Zoek:** niets, dit veld komt erbij of wordt helemaal overschreven.
**Wordt:**
```
Want to print something first? Our free sample figure (not the one in the gallery) is ready to slice, no Blender needed: 30 cm tall, 10 parts, 9 joints.
```

### 1.11 · Description, vraag "Want to see a result first?" onderaan
**Bron:** plaklijst 1.11 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Let op:** Vraag en antwoord samen weg, pas als 1.10 staat.
**Zoek:**
```
Want to see a result first?
Print our free print kit of another VRoid sample figure, not the one in the gallery (CC0, 10 parts, 9 joints).
```
**Wordt:** weghalen, niets ervoor terug.

### 1.12 · Regel over updates
**Bron:** plaklijst 1.13 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Let op:** De rest van de regel erachter blijft.
**Zoek:**
```
Every 1.x update is included: 18 since November 19.
```
**Wordt:**
```
All 1.x updates are included.
```

## 3. Zo 27 dec, 07:00, niet eerder

### 1.13 · Product > Pricing, en Description, derde alinea
**Bron:** d68 deel 3 punt 1 · **Ja van Thijs:** niet nodig (de actie liep t/m 26 dec)
**Let op:** EERST bij Pricing "Automatically apply discount code" UIT (anders ziet een koper een foutmelding). De code zelf laten bestaan. De belastingzin blijft.
**Zoek:**
```
30% off Personal and Studio through December 26. Already applied at checkout.
```
**Wordt:** weghalen, niets ervoor terug.

## Variant B: alleen na een ja op vraag 2 (gratis proefdemo weg). Bij nee (variant A) blijft dit staan

### 1.14 · Summary, laatste twee zinnen
**Bron:** zin uit d70 1.1; deze plek ontbrak in keuring-d65 · **Ja van Thijs:** vraag 2
**Let op:** De rest van de samenvatting blijft.
**Zoek:**
```
Want to check yours first? Email your rigged model to thijs@dortus.com and get pictures of the joints Pro places, free.
```
**Wordt:**
```
Want to try first? The free version puts joints in your own character one at a time.
```

### 1.15 · Description, zin onder "Try it free"
**Bron:** keuring-d65 deel 3 · **Ja van Thijs:** vraag 2
**Zoek:**
```
Not sure it works on your character? Email us your model first and see it with joints, free. And you have 14 days to get your money back.
```
**Wordt:**
```
Not sure it works on your character? Try the free version on it first. And you have 14 days to get your money back.
```

### 1.16 · Description, kop en alinea
**Bron:** keuring-d65 deel 3 · **Ja van Thijs:** vraag 2
**Let op:** "Try your own character first." wordt de kop. Haal daarna de vierde alinea van 1.1 weg ("Want to try first? ...").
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
