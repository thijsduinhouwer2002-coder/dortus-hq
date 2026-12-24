# 02 · Click Bind · Gumroad
**Pagina:** https://duinhouwer8.gumroad.com/l/clickbind
**Bewerken:** via https://gumroad.com/products (directe bewerklink staat niet in onze documenten)
**Dit blad is voor 0.2.5. Pas plakken als `click_bind-0.2.5.zip` op Gumroad staat.** Los te plakken: `../v5-bind-025/gumroad.txt`. Blad voor 0.2.4: `02-gumroad-click-bind-024.md`.
2.1 (kop) en 2.2 staan sinds 24 dec 08:47 live. Terug naar 0.2.4: `../v5-bind-025/terug-gumroad.html`, altijd samen met de oude zip.
**Controle na opslaan** (vanuit deze map): `python -X utf8 controle.py 02`
**Terugdraaien:** zet per veld de tekst onder "Zoek" terug en sla op. Een zin over een koper komt nooit terug.

## 1. Nu, eerst

### 2.1 · Description, HELE tekst
**Bron:** d99-gumroad.html met d98-wissels 3 tot 7, V3 en V6 (keuring-d107: JA) · in een keer alles, of los met 2.4 tot 2.9
**Let op:** Open `02-gumroad-click-bind-beschrijving.html` in Chrome, alles kopieren en in Description plakken. Kijk daarna: staan de twee beelden er nog, en is "Save your file." stap 1? Beelden weg: Ctrl+Z, en de tekst om de beelden heen plakken.

### 2.2 · Samenvatting (Summary), heel veld
**Bron:** d56 nr 13 (gekeurd in keuring-d56, bevestigd in keuring-d99) · **Ja van Thijs:** vraag 1
**Let op:** Zit niet in het html-bestand. Zegt nu nog "Tested on VRoid avatars".
**Zoek:**
```
Raise an arm, bend the fingers and pose your character on the rig you already have. A Blender add-on for when Automatic Weights fail with "Bone Heat Weighting: failed to find solution". Tested on VRoid avatars. Results vary by model. Not usable on your character? Full refund within 30 days.
```
**Wordt:**
```
Blender says "Bone Heat Weighting: failed to find solution" and your character stays put? Click Bind tries another way to bind it to the rig you already have, in one click, and reports what still needs work. Results vary by model. Not usable on your character? Full refund within 30 days.
```

### Los te plakken in plaats van 2.1: 2.4 tot 2.9

### 2.4 · Three steps to your first pose, stap 1
**Bron:** keuring-d107
**Let op:** "Save your file." blijft vet, net als "Save a copy" nu.
**Zoek:**
```
Save a copy of your file first: Click Bind removes the bone weights your meshes already have and doesn't keep a backup. Then select
```
**Wordt:**
```
Save your file. If your meshes already have bone weights, Click Bind first saves them in a copy of the mesh, in the same file, and then replaces them. Then select
```

### 2.5 · Will it work on your character?, regel "Blender:"
**Bron:** keuring-d107
**Let op:** "4.2 or newer." ervoor blijft staan.
**Zoek:**
```
We tested it on 4.2 LTS, 4.3 and 5.3.
```
**Wordt:**
```
We tested version 0.2.5 on 4.2 LTS and 5.3.
```

### 2.6 · The full test on 98 characters, eerste alinea
**Bron:** keuring-d107
**Zoek:**
```
compared one pose with the original weights.
```
**Wordt:**
```
compared one pose with the original weights. We ran this test with version 0.2.4; for characters without old weights, 0.2.5 calculates the same weights.
```

### 2.7 · Before you buy: What happens to the weights I have now?
**Bron:** keuring-d107
**Let op:** De hele alinea onder de vette vraag.
**Zoek:**
```
Click Bind replaces them and doesn't keep a backup, so save a copy of your file first. Helper bones it leaves out lose their weights too. Ctrl+Z puts your old weights back until you close the file.
```
**Wordt:**
```
Click Bind first saves them in a copy of the mesh, in the same file, and then replaces them. Helper bones it leaves out lose their weights too; a loose prop weighted fully to a socket bone, such as a sword, stays there. Ctrl+Z puts them back until you close the file. After that, pick the mesh with "before Click Bind" in its name in the Data tab. You get the whole mesh as it was before the bind, so other changes you made to it since then go back too.
```

### 2.8 · Before you buy: When does it refuse?
**Bron:** keuring-d107
**Let op:** Alleen het begin van de zin; "has a Mirror modifier ..." erna blijft.
**Zoek:**
```
If a mesh shares its data with another object,
```
**Wordt:**
```
If a mesh is linked from another file, shares its data with another object, also follows a second rig that has only some of the same bone names,
```

### 2.9 · Laatste regel
**Bron:** keuring-d107
**Zoek:**
```
Version 0.2.4
```
**Wordt:**
```
Version 0.2.5
```

## 2. Nu, daarna

### 2.3 · Tab Share, labels
**Bron:** plaklijst deel 14 · **Ja van Thijs:** niet nodig (labels, kleine wijziging)
**Let op:** Eerst Share opslaan, pagina herladen, dan pas Product openen; kijk de titel na. Staan ze er al, overslaan.
**Zoek:** niets, dit veld komt erbij of wordt helemaal overschreven.
**Wordt:**
```
blender, blender addon, blender 3d, rigging, skinning, weight painting, weight paint, auto weights, armature, vroid
```
