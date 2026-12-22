# Winkeldocs: Superhive Documentation en Gumroad Quick Start (V2), di 22 dec 2026

Niets geplaatst, niets gecommit. Superhive: oude tekst door de hoofdchat gelezen om 05:00 (curl geeft 403). Gumroad: oude tekst letterlijk uit curl van ongeveer 05:02. Feiten: verkochte zip 1.2.30, de live docs, `docs-redacteur-2212.md` en `vroid-17cm-2212.md`.

## Klopt de plek "at the top of the Pro part, under Print this first"? Nee
In 1.2.30 staan de knoppen in stap 2 van het paneel, onder Clearance, Opening en Collar gap, onder de regel "Not sure? Print a fit test first:" (`betaald/testkaart.py`, `teken_knop`; `betaald/__init__.py` hangt hem in STAP2). "Print this first" staat alleen nog in de tooltip. "Fit test: ball opening" is er alleen als Ball gekozen is; dat is de standaard.

## Superhive, Documentation
### a. Pasproef
**Oud:**
```
Print the Fit test strip first: at the top of the Pro part, under Print this first, click Fit test: ball or Fit test: hinge. You get five joints from 0.10 to 0.30 mm clearance, each with its number, in a collection called Fit test. Print them, pick the one that turns smoothly without wobble, and set Clearance (mm) in step 2 to that number. Then place your joints.
```
**Nieuw:**
```
Print a fit test first: in step 2, below Clearance, click Fit test: ball or Fit test: hinge. You get five joints from 0.10 to 0.30 mm clearance, each with its number. Print them and set Clearance (mm) to the one that turns smoothly without wobble. For ball joints, also click Fit test: ball opening. It makes three ball joints with a socket opening of 96, 98 and 100% of the ball. Set Opening to the one where the ball goes in by hand and stays in (98% is 0.98, the default). Do this before you place joints: changing the values later does not change joints you already cut. Then hide every Fit test collection, or the test pieces are exported with your figure.
```
### b. Met de hand
**Oud:**
```
By hand, on any part: 1 Place: select the mesh, set the 3D cursor, click Check mesh (Make watertight or Convert to mm if it asks). 2 Joint: set Clearance (mm), then Place joint for a ball, or Place hinge, bends up to 90°, 115° or 135°. 3 Fit and export: pick a folder, STL or 3MF, and click Export STL (or Export 3MF).
```
**Nieuw:**
```
By hand, on any part: 1 Place: select the mesh, set the 3D cursor, click Check mesh (and Make watertight if it asks). Use Convert to mm only when the unit is wrong; if the height is already right, skip it. 2 Joint: set Clearance (mm) and, for a ball, Opening. Then click Place joint for a ball, or 90°, 115° or 135° under "Or a hinge that bends up to". 3 Fit and export: pick an empty folder, STL or 3MF, and click Export STL (or Export 3MF).
```
Het paneel van 1.2.30 heeft geen knop "Place hinge": er staat "Or a hinge that bends up to:" met drie knoppen (`betaald/scharnier.py`, `teken_knop`).

### c. Maat
**Oud:** `Figure about 200 mm tall or more, with separate arms and legs.`
**Nieuw:** `Figure about 25 cm tall or more, with separate arms and legs (we test at about 30 cm in Blender).`

### d. Controlelijst
**Oud:** `Fit test strip printed, Clearance (mm) set to the joint that fit (default 0.2 mm).`
**Nieuw:** `Fit tests printed, Clearance (mm) and Opening set to the joints that fit (defaults 0.2 mm and 0.98), before placing joints.`
**Nieuwe regel, direct eronder:** `Every Fit test collection hidden and an empty export folder picked.`

## Gumroad Pro, Quick Start (blijft 7 stappen)
### Stap 2
**Oud:**
```
<p><strong>2. Test your printer:</strong> Print the Fit test strip first: every printer is different. Click Fit test: ball, then Export STL. Set Clearance to the joint that turns without wobble, and hide the Fit test collection (the eye next to it in the Outliner).</p>
```
**Nieuw:**
```
<p><strong>2. Test your printer:</strong> every printer is different, so print eight small test joints first. Save your file, click Fit test: ball and Fit test: ball opening, then Export STL. Set Clearance to the joint that turns without wobble, and Opening to the one where the ball goes in by hand and stays in (98% is 0.98). Then hide every Fit test collection (the eye next to it in the Outliner).</p>
```
### Stap 3
**Oud:**
```
<p><strong>3. Open:</strong> import your VRoid, VRChat or Mixamo character and scale it to about 30 cm.</p>
```
**Nieuw:**
```
<p><strong>3. Open:</strong> in the same file, import your VRoid, VRChat or Mixamo character and scale it to about 30 cm. Convert to mm is only for a wrong unit.</p>
```
### Stap 4
**Oud:** `ball joints at the shoulders and neck; results vary by model.</p>`
**Nieuw:** `ball joints at the shoulders and neck; results vary by model. No rig? Use the body-part buttons under Figure joints.</p>`

### Stap 6
**Oud:**
```
<p><strong>6. Export:</strong> click Export STL. One file per part, in millimetres.</p>
```
**Nieuw:**
```
<p><strong>6. Export:</strong> pick an empty folder and click Export STL. One file per part, in millimetres.</p>
```
"Voor het plaatsen instellen" zit in de volgorde: stap 2 komt voor stap 4. "In the same file" is nodig omdat Clearance en Opening per scene bewaard worden (`eigenschappen.py`). De verwijzing naar de docs onder stap 7 blijft staan.

## Keuring
Aparte keurder, `winkeldocs-2212-keuring.md`: alle acht plekken **ja**, 8/8/8; nakeuring van Superhive a en Gumroad stap 2 en 3 **ja**, 8/8/8. Daarna is in Superhive a alleen nog een dubbele punt een losse zin geworden ("It makes three ball joints"), op voorstel van de keurder.
