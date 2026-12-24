# 11 · Click Cuts · itch.io
**Pagina:** https://thijs-dortus.itch.io/click-cuts
**Bewerken:** https://itch.io/game/edit/5515705 (staat in onze documenten)
**Controle na opslaan** (vanuit deze map): `python -X utf8 controle.py 11`
**Terugdraaien:** zet per veld de tekst onder "Zoek" terug en sla op. Een zin over een koper komt nooit terug.

## 1. Nu, eerst

### 11.1 · Blender-versie
**Bron:** plaklijst 12.7 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Zoek:**
```
Blender 4.2 and newer. Tested in Blender 4.2 and 5.3 on every change.
```
**Wordt:**
```
Blender 4.5 and newer. Do not use it in Blender 4.2 to 4.4: there it can lose pieces of a model that is made of overlapping parts, and the panel can still say "all fit the bed". The models that lost pieces there came out complete in 4.5 and 5.3. A newer Blender is free and installs next to your old one. Still look at every part before you print. In any version, open surfaces without thickness, such as a cape or a helmet shell, can disappear. On Linux, get Blender from blender.org. The version from Ubuntu's own packages does not cut properly.
```

### 11.2 · Japans stuk, Blender-versie
**Bron:** plaklijst 12.9 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Zoek:**
```
Blender 4.2以降。変更のたびに Blender 4.2 と 5.3 でテストしています。
```
**Wordt:**
```
Blender 4.5以降で使ってください。Blender 4.2～4.4 にもインストールできますが、使わないでください。パーツどうしが重なり合ったモデルでは一部が失われることがあり、それでもパネルに「すべてベッドに収まります」と表示される場合があります。そこで一部が失われたモデルも、Blender 4.5 と 5.3 ではすべて残りました。新しい Blender は無料で、古いバージョンと並べてインストールできます。ただし、どのバージョンでも、マントやヘルメットのような厚みのない開いた面は消えることがあります。プリントの前に、各パーツを確認してください。Linux では blender.org の Blender を使ってください。Ubuntu のパッケージ版では正しく切断できません。
```

### 11.3 · Punt "Check"
**Bron:** plaklijst 12.3 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Let op:** "Check:" blijft vet.
**Zoek:**
```
Check: every part is green (fits, watertight, enough wall around the holes), orange or red, with the reason.
```
**Wordt:**
```
Check: every part is green (fits, watertight, enough wall around the holes), orange or red, with the reason. Look at each part yourself, too: on 15 of our 23 test models at least one part came out as two or more loose bits, and Click Cuts does not warn about this.
```

## 2. Nu, daarna

### 11.4 · Eerste alinea
**Bron:** plaklijst 12.1 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Zoek:**
```
with pins, pin holes and an engraved part number on the cut faces.
```
**Wordt:**
```
with pins, pin holes and an engraved part number on the cut faces where they fit.
```

### 11.5 · Punt "Split to fit"
**Bron:** plaklijst 12.2 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Zoek:**
```
one button cuts the selected model into parts that fit your printer bed, with pins, pin holes and part numbers.
```
**Wordt:**
```
one button cuts the selected model into parts that fit your printer bed, with pins, pin holes and part numbers where they fit.
```

### 11.6 · Punt "Export"
**Bron:** plaklijst 12.4 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Zoek:**
```
Export all parts and pins as STL or 3MF in millimeters.
```
**Wordt:**
```
Export all parts and pins as STL in millimeters.
```

### 11.7 · Zin bovenaan over dunne wanden
**Bron:** plaklijst 12.5 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Zoek:**
```
New in 1.1.21, for helmets, masks and armor: thin walls get pins too.
```
**Wordt:**
```
For helmets, masks and armor: thin walls get pins too, where there is room.
```

### 11.8 · Japans stuk onderaan
**Bron:** plaklijst 12.6 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Zoek:**
```
切断面にピン、ピン穴、刻印されたパーツ番号が付きます
```
**Wordt:**
```
切断面には、入る所にピン、ピン穴、刻印されたパーツ番号が付きます
```

### 11.9 · Vraag "How fast is it?"
**Bron:** plaklijst 12.8 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Zoek:**
```
In Blender 4.2 to 4.4 the same scan takes about 3 minutes. Big models show
```
**Wordt:**
```
Big models show
```
