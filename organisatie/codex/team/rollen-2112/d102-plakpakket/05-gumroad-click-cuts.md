# 05 · Click Cuts · Gumroad
**Pagina:** https://duinhouwer8.gumroad.com/l/click-cuts
**Bewerken:** via https://gumroad.com/products (directe bewerklink staat niet in onze documenten)
**Niet doen** uit de plaklijst: 10.7 en 10.8 (nieuwe reclame voor een product in de vriezer, d65). Supporter ($29) weg: alleen na ja op vraag 5; test daarna een link met `option=` van dortus.com uitgelogd.
**Controle na opslaan** (vanuit deze map): `python -X utf8 controle.py 05`
**Terugdraaien:** zet per veld de tekst onder "Zoek" terug en sla op. Een zin over een koper komt nooit terug.

## 1. Nu, eerst

### 5.1 · Blender-versie
**Bron:** plaklijst 10.9 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Zoek:**
```
Blender: 4.2 or newer. Tested in 4.2 and 5.3 on every change.
```
**Wordt:**
```
Blender: 4.5 or newer. Do not use it in Blender 4.2 to 4.4: there it can lose pieces of a model that is made of overlapping parts, and the panel can still say "all fit the bed". The models that lost pieces there came out complete in 4.5 and 5.3. A newer Blender is free and installs next to your old one. Still look at every part before you print. In any version, open surfaces without thickness, such as a cape or a helmet shell, can disappear. On Linux, get Blender from blender.org. The version from Ubuntu's own packages does not cut properly.
```

### 5.2 · Japans stuk, Blender-versie
**Bron:** plaklijst 10.12 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Zoek:**
```
Blender 4.2以降。変更のたびに Blender 4.2 と 5.3 でテストしています。
```
**Wordt:**
```
Blender 4.5以降で使ってください。Blender 4.2～4.4 にもインストールできますが、使わないでください。パーツどうしが重なり合ったモデルでは一部が失われることがあり、それでもパネルに「すべてベッドに収まります」と表示される場合があります。そこで一部が失われたモデルも、Blender 4.5 と 5.3 ではすべて残りました。新しい Blender は無料で、古いバージョンと並べてインストールできます。ただし、どのバージョンでも、マントやヘルメットのような厚みのない開いた面は消えることがあります。プリントの前に、各パーツを確認してください。Linux では blender.org の Blender を使ってください。Ubuntu のパッケージ版では正しく切断できません。
```

### 5.3 · Punt "Check first"
**Bron:** plaklijst 10.1 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Let op:** "Check first:" blijft vet.
**Zoek:**
```
Check first: where a cut has no room for a pin, magnet or rod, Click Cuts tells you to glue that joint.
```
**Wordt:**
```
Check first: where a cut has no room for a pin, magnet or rod, Click Cuts tells you to glue that joint. Check every part: on 15 of our 23 test models at least one part came out as two or more loose bits. They stay in one STL, and Click Cuts does not warn about this.
```

## 2. Nu, daarna

### 5.4 · Punt "Thin walls"
**Bron:** plaklijst 10.2 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Zoek:**
```
so the outside stays clean. We tested walls of 2 and 3 mm.
```
**Wordt:**
```
so the outside stays clean. On our 330 mm test helmet, 10 of 12 joints got pins with a 3 mm wall, and 6 of 12 with a 2 mm wall. Magnets and rods did not fit in the 3 mm wall.
```

### 5.5 · Samenvatting (Summary)
**Bron:** plaklijst 10.3 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Zoek:**
```
This Blender add-on plans all the cuts, adds pins, pin holes and part numbers, and checks every part.
```
**Wordt:**
```
This Blender add-on plans all the cuts, adds pins, pin holes and part numbers where they fit, and checks every part.
```

### 5.6 · Tweede zin
**Bron:** plaklijst 10.4 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Zoek:**
```
that splits a big 3D model into parts that fit your printer bed, with pins, pin holes and part numbers.
```
**Wordt:**
```
that splits a big 3D model into parts that fit your printer bed, with pins, pin holes and part numbers where they fit.
```

### 5.7 · Stap "Click Split to fit"
**Bron:** plaklijst 10.5 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Zoek:**
```
Click Cuts plans the cuts and adds pins, pin holes and part numbers.
```
**Wordt:**
```
Click Cuts plans the cuts and adds pins, pin holes and part numbers where they fit.
```

### 5.8 · Japans stuk onderaan
**Bron:** plaklijst 10.6 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Zoek:**
```
切断面にピン、ピン穴、刻印されたパーツ番号が付きます
```
**Wordt:**
```
切断面には、入る所にピン、ピン穴、刻印されたパーツ番号が付きます
```

### 5.9 · Punt "Meshy or Tripo"
**Bron:** plaklijst 10.10 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Zoek:**
```
tested on two Meshy models and one Tripo model, in Blender 4.2 and 5.3.
```
**Wordt:**
```
tested on two Meshy models and one Tripo model, in Blender 5.3.
```

### 5.10 · Vraag "Is it fast on big models?"
**Bron:** plaklijst 10.11 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Zoek:**
```
A scan with 1 million faces took about 40 seconds in Blender 5.3, and about 3 minutes in Blender 4.2 to 4.4. With 3 million faces it needs about 5 GB of memory in Blender 5.3, and about 9 GB in 4.2 to 4.4.
```
**Wordt:**
```
A scan with 1 million faces took about 40 seconds in Blender 5.3. With 3 million faces it needs about 5 GB of memory there.
```
