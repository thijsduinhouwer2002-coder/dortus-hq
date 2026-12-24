# 07 · Click Cuts · Superhive
**Pagina:** https://superhivemarket.com/products/click-cuts
**Bewerken:** via het verkopersdashboard (link staat niet in onze documenten)
**Eerst kijken welke zip er staat.** De FAQ noemt nog 1.0.0, de andere winkels hebben 1.1.21. Is het echt 1.0.0: eerst 1.1.21 erin, dan pas deze teksten. Superhive niet met curl lezen; zoek met Ctrl+F.
**Controle:** openbare pagina in Chrome, uitgelogd: Ctrl+F op de nieuwe tekst (1 keer) en op `buyer` (0 keer).
**Terugdraaien:** zet per veld de tekst onder "Zoek" terug en sla op. Een zin over een koper komt nooit terug.

## 1. Nu, eerst

### 7.1 · Blender-versie in de tekst
**Bron:** plaklijst 11.5 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Let op:** Zet in de productinstellingen ook de Blender-versies op 4.5 tot en met 5.3 (nu 4.2 tot 5.3).
**Zoek:**
```
Blender 4.2 and newer. Tested in Blender 4.2 and 5.3 on every change.
```
**Wordt:**
```
Blender 4.5 and newer. Do not use it in Blender 4.2 to 4.4: there it can lose pieces of a model that is made of overlapping parts, and the panel can still say "all fit the bed". The models that lost pieces there came out complete in 4.5 and 5.3. A newer Blender is free and installs next to your old one. Still look at every part before you print. In any version, open surfaces without thickness, such as a cape or a helmet shell, can disappear. On Linux, get Blender from blender.org. The version from Ubuntu's own packages does not cut properly.
```

### 7.2 · Tab FAQ, "Which Blender versions does it work with?"
**Bron:** plaklijst 11.6 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Zoek:**
```
4.2 and newer, as an extension. Tested in Blender 4.2 and 5.3 on every change.
```
**Wordt:**
```
4.5 and newer, as an extension. Do not use it in Blender 4.2 to 4.4: there it can lose pieces of a model that is made of overlapping parts, and the panel can still say "all fit the bed". The models that lost pieces there came out complete in 4.5 and 5.3. A newer Blender is free and installs next to your old one. Still look at every part before you print. In any version, open surfaces without thickness, such as a cape or a helmet shell, can disappear. On Linux, get Blender from blender.org. The version from Ubuntu's own packages does not cut properly. Did you split a model in an older Blender? Split it again in 4.5 or newer before you print.
```

### 7.3 · Punt "Check"
**Bron:** plaklijst 11.3 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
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

### 7.4 · Eerste alinea
**Bron:** plaklijst 11.1 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Zoek:**
```
with pins, pin holes and an engraved part number on the cut faces.
```
**Wordt:**
```
with pins, pin holes and an engraved part number on the cut faces where they fit.
```

### 7.5 · Punt "Split to fit"
**Bron:** plaklijst 11.2 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Zoek:**
```
one button cuts the selected model into parts that fit your printer bed, with pins, pin holes and part numbers.
```
**Wordt:**
```
one button cuts the selected model into parts that fit your printer bed, with pins, pin holes and part numbers where they fit.
```

### 7.6 · Punt "Export"
**Bron:** plaklijst 11.4 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Zoek:**
```
Export all parts and pins as STL or 3MF in millimeters.
```
**Wordt:**
```
Export all parts and pins as STL in millimeters.
```

### 7.7 · Tab FAQ, installeren lukt niet
**Bron:** plaklijst 11.7 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Zoek:**
```
Click Cuts needs Blender 4.2 or newer and does not install in older versions.
```
**Wordt:**
```
Use Blender 4.5 or newer. In versions before 4.2, Click Cuts does not install at all.
```

### 7.8 · Tab FAQ, hoe snel
**Bron:** plaklijst 11.8 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Zoek:**
```
In Blender 4.2 to 4.4 the same scan takes about 3 minutes. Big models show
```
**Wordt:**
```
Big models show
```

### 7.9 · Tab FAQ, hoeveel geheugen
**Bron:** plaklijst 11.9 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Zoek:**
```
need a lot of memory in Blender 4.2 to 4.4: about 9 GB. Blender 5.3 needs about 5 GB. With 8 GB of memory, use Blender 5.3 for models that big.
```
**Wordt:**
```
need a lot of memory: about 5 GB in Blender 5.3.
```

### 7.10 · Tab Documentation, installeren
**Bron:** plaklijst 11.10 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Zoek:**
```
open Blender 4.2 or newer.
```
**Wordt:**
```
open Blender 4.5 or newer.
```

### 7.11 · Tab Documentation, grote modellen
**Bron:** plaklijst 11.11 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Zoek:**
```
In Blender 4.2 to 4.4 the same scan takes about 3 minutes and needs about twice the memory, so for very big scans use a newer Blender.
```
**Wordt:** weghalen, niets ervoor terug.
