# Keuring M6 (gratis hulppagina) en M4 (helmgids), wo 23 dec 2026 06:50 NL, aparte Claude-keurder

Gekeurd op eigen kopieën van site 996fe7e. De zes gewijzigde live bestanden die ik vergeleek zijn gelijk aan die kopie. Beide patches passen schoon. Niets gebouwd, niets geplaatst.
Alles hieronder is GEZIEN, tenzij er GOK staat.

| Patch | Oordeel | Daarna |
|---|---|---|
| A. M6 `/click-joints/free/` | **AFGEKEURD, klein herstel** | Drie moet-punten letterlijk overnemen, dan akkoord zonder nakeuring. Wel eerst in de browser bekijken. |
| B. M4 helmgids | **AFGEKEURD** | Eerst een ja van Thijs voor Click Cuts, dan de moet-punten, een proef in Blender en één nakeuring van stap 4 en 5. |

## A. M6, gratis hulppagina

**Klopt:**
- De zip in de repo heeft dezelfde sha256 als de live 0.1.14 (`00280f68...`). Knoppen in de code: Load sample character, Place joint, Exploded view (staat standaard aan), Export STL (STL is standaard), tab Click Joints.
- Na Place joint blijft het onderbeen actief, dus stap 7 is nodig en klopt. Map `click_joints` naast het bestand klopt. Alle negen stappen passen bij de proef in Blender 4.2.0 en 5.3.0 (`free-hulp-proef-2212.md`): drie STL-bestanden. Ik heb zelf geen Blender gedraaid.
- De tekening klopt met de maten in `voorbeeld.py`: knie op 26 mm van 117 mm, dus ongeveer een kwart hoogte.
- Links 200, de nieuwe pagina nog 404. Ankers `#first-figure` en `#pro-demo` bestaan. Utm `dortus-gratis-hulp` is eigen. HTML sluit, sitemap geldig, titel 59 en beschrijving 145 tekens. Zonder JavaScript staat alle tekst er. Geen "in seconds", geen printclaim.
- De lezer krijgt eerst negen stappen en hulp bij vastlopen, daarna pas Pro.

### Moet
**A1. De nummers 1 tot 9 vallen buiten de tekst.** `styles.css` zet `ol` op padding 0 en heeft geen regel voor `.prose ol`. Op een telefoon komen de nummers in de smalle paginarand, terwijl de tekst naar "steps 6 to 8" verwijst. Andere gidsen lossen dit zelf op. Zet direct na `<link rel="stylesheet" href="/styles.css" />`:
```html
  <style>.prose ol { padding-left: 1.6rem; margin: 0 0 1rem; } .prose ol li { margin-bottom: 0.5rem; }</style>
```
**A2. Eigen figuur: de stap voor een open mesh ontbreekt.** Place joint weigert zo'n mesh ("is not watertight ... Click Make watertight first"). Vervang `scale the character to about 30 cm and click <em>Check mesh</em>. Then do the same round` door:
```html
scale the character to about 30 cm and click <em>Check mesh</em>. If it says the mesh is not watertight, click <em>Make watertight</em>. Then do the same round
```
**A3. Wie via Google komt, kan de gratis versie hier niet vinden.** Vervang in de lede `You have the free Click Joints in Blender. These 9 steps` door:
```html
These 9 steps are for the free Click Joints add-on in Blender 4.2 or newer. Not installed yet? <a href="/click-joints/#install" data-umami-event="naar-gratis" data-umami-event-pagina="gratis-hulp" data-umami-event-plek="lede">Get it here</a>. The steps
```

### Kan
- Hoofdpagina: de nieuwe regel staat tussen de koopknop en "14-day money-back guarantee". Zet hem liever onder de regel met "Compare plans", dan blijft de geruststelling bij de knop, zeker tijdens de kerstactie.
- Beoordelingslink stuurt eerst naar inloggen. Achter de zin: `You need a free Blender ID.`
- Na stap 9: `Next, open the three files in your slicer.`

## B. M4, helmgids

**Moet eerst besloten worden.** Regel 9 van `agentregels.md`: bouwen en campagne voor Click Cuts wachten op een ja van Thijs. Het besluit van 22 dec 08:37 gaf alleen een technische controle vrij, "zonder iets nieuws te bouwen". In `besluiten.md` vond ik geen later ja. Deze pagina met koopknop valt daar volgens mij onder.

**Klopt:**
- **Meetcijfers zelf nagedaan** met een eigen script en de ongewijzigde `knip.js`: schaal 236 x 298 x 236 mm, wanden 2, 3 en 5 mm. A1 mini 8, Ender 3 4, A1 2 delen, negen keer 0 pennen.
- Click Cuts: 2 delen met 2 pennen bij 2 en 3 mm wand staat in `click-cuts-controle-2212.md`. Prijs $19, wand van 2 mm bij een open oppervlak en hooguit twee blokjes kloppen met winkel en code.
- Toets C klopt bij [Bambu](https://wiki.bambulab.com/en/software/bambu-studio/cut-tool) en [Prusa](https://help.prusa3d.com/article/cut-tool_1779). Voor Orca zag ik alleen onze eigen slicergids. Fill, Clear Inner en Clear Outer bestaan in de [broncode van Bisect](https://raw.githubusercontent.com/blender/blender/v5.2.0/source/blender/editors/mesh/editmesh_bisect.cc).
- Links 200 (nieuwe pagina 404), utm `gids-helmet` goed, JSON-LD en sitemap geldig, titel 46 en beschrijving 150 tekens. De nummering is hier wel opgelost, de tabel schuift op een telefoon. Geen "in seconds", geen printclaim.
- De gratis wegen staan eerst. Dat deel is echt nuttig.

### Moet
**B1. De handmatige Blender-route gaat zo mis.** Vier fouten:
- Bisect rekent in wereldcoördinaten. Verschuift de kopie na Shift D, dan snijden dezelfde getallen op een andere plek.
- Een Boolean die niet is toegepast, zit niet in Edit Mode. Bisect snijdt dan de helm zonder blokje.
- Een STL komt binnen als 1 eenheid = 1 mm. Wie "8 mm" typt in een standaardbestand krijgt een blokje van 0,008.
- Het blokje moet vóór de snede, maar staat pas een stap later.

Vervang de `<p>` "In Blender, with Bisect" en de lijst eronder door:
```html
<p><strong>In Blender, with Bisect.</strong> More work, but you choose every line. Want pins? Read step 5 first, because the blocks go in before the cut. An STL normally opens with 1 Blender unit as 1 mm, so for 8 mm you type 8, without "mm".</p>
<ol>
  <li>Is the helmet a single surface without thickness? Add a Solidify modifier, set Thickness to 3 and apply it.</li>
  <li>In Object Mode, press Shift D and then right-click, so the copy stays in exactly the same place. You need one copy for each side of the cut.</li>
  <li>Click the first copy in the Outliner, the list at the top right. Press Tab for Edit Mode and A to select everything. In the Mesh menu, choose Bisect and drag a line over the helmet.</li>
  <li>In the box at the bottom left, tick Fill and Clear Inner. Write down the Plane Point and Plane Normal. Press Tab to leave Edit Mode.</li>
  <li>Do the same with the second copy: drag any line, type the same Plane Point and Plane Normal, and tick Fill and Clear Outer.</li>
  <li>Select one part and choose File, Export, STL with Selection Only on. Do the same for the other part.</li>
</ol>
```
**B2. Blokjes en gat.** "0.2 mm" betekent in onze producten 0,2 mm rondom: Click Cuts en de gratis knipper maken voor een pen van 3 mm een gat van 3,4 mm. De pagina zegt 3,2. Vervang de lijst in stap 5 door:
```html
<ol>
  <li><strong>Before you cut,</strong> put a small block against the inside of the wall where the cut will run, about 8 mm wide and high and 16 mm long, half on each side of the cut. Sink it a little into the wall, but not through it. Write down its Location.</li>
  <li>Add a second block further along the same cut. With two, the parts cannot turn.</li>
  <li>Join each block to the helmet with a Boolean modifier set to Union. Apply the modifier, then delete the loose block.</li>
  <li>Now cut with Bisect, as in step 4. Type the Location of the first block as Plane Point, so the cut runs through its middle. Each part keeps half of every block.</li>
  <li>For the hole, add a cylinder of 3.4 mm across (Radius 1.7) and 13 mm long. Turn it so it stands straight across the cut, through the middle of the block. Subtract it from both parts with a Boolean set to Difference, apply both, then delete the cylinder.</li>
  <li>For the pin, make a cylinder of 3 mm across (Radius 1.5) and 12 mm long. That leaves 0.2 mm all around. Print one block with its pin first, to see if that suits your printer.</li>
</ol>
```
**B3. De knipper snijdt niet alleen door de langste kant.** Hij deelt langs X, Y en Z tot alles past. Vervang `It cuts straight through the longest side, so you do not choose the line.` door:
```html
It cuts straight along X, Y and Z, so you do not choose the line.
```
**B4. Draw cut is een rechte lijn.** Een vizierrand is vaak gebogen. Vervang `drag a line where you want the seam, like the edge of the visor.` door:
```html
drag a straight line where you want the seam, for example along a straight edge of the visor.
```
En in het bijschrift `On a helmet, that line can be the edge of the visor.` door:
```html
On a helmet, that can be a straight edge of the visor or the brow.
```

### Kan
- **Beeld: cijfer 6.** Beide beelden tonen een paard of een testblok en zijn productreclame. Een render van een eigen helmschaal, heel en in 8 delen, helpt de lezer meer dan nog een alinea.
- `/click-cuts/gids/3d-print-connectors-blender/` (al live) heeft dezelfde fout: 0,20 mm "on the diameter", Radius 2,6 voor een pen van 5 mm. Onze producten maken daar 2,7 van. Aparte kleine correctie.

## Wat de hoofdchat zelf moet nalopen
1. **Browser, A:** `/click-joints/free/` op 390 px en breed: staan de nummers binnen beeld, is de tekening scherp? Op `/click-joints/`: duwt de extra regel de kerstkorting te ver omlaag? Ik mocht geen Chrome gebruiken en beoordeelde alleen de CSS.
2. **Blender 5.x, B:** stap 4 en 5 met de tekst van B1 en B2 op een schaal van 3 mm. Controleer of Fill alleen de wand dichtmaakt en niet de holte, of beide helften op elkaar passen, de gaten doorlopen en de STL op ware grootte uitkomt.
3. **Orca, B:** toets C een keer indrukken.
4. **Na plaatsing:** nieuwe pagina en sitemap 200 met curl. A en B wijzigen allebei `llms.txt` en `sitemap.xml`; B past ook boven op A (`git apply --check` goed).
