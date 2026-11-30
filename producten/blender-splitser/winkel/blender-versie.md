# Click Cuts: Blender-versie naast de koopknop op Gumroad (#670)

Productbouwer, ma 30 nov 2026 ±18:50 NL. Plakken door de hoofdchat na het ja van Daan. Kan samen met de introprijs (`introprijs.md`, #608) en los van plakkaart deel 6.

## Waarom
Op https://duinhouwer8.gumroad.com/l/click-cuts staat de Blender-versie pas diep in de lijst ("Blender 4.2 and newer. Tested in Blender 4.2 and 5.3 on every change.") en het vak met extra gegevens is leeg (`"attributes":[]`, GEZIEN, curl 30 nov ±18:40). Cleave zet "Blender Version 4.2 - 5.2" en "Extension Compatible Yes" in een vast vak naast de koopknop (DERDEN, https://superhivemarket.com/products/cleave, gezien door Iris #670). Wie Blender 4.1 of ouder heeft, moet dat vóór het kopen zien.

## Wat klopt (GEZIEN)
- Laagste versie: `blender_version_min = "4.2.0"` in `split_joints/blender_manifest.toml`, en de add-on weigert STL-export onder 4.2.
- Getest: e2e op main 46454055579 (11a17c4, 30 nov) groen in Blender 4.2.23 en 5.3.0. Daarin per model export naar STL en naar 3MF, teruggelezen, maat gelijk en 3MF in mm (`e2e/test_kern.py`, `toets_export`).
- Extensie: manifest `type = "add-on"`, installeren door de zip in het Blender-venster te slepen (Docs-tab, gekeurd #254).
- Geen max-versie in het manifest; "to 5.3" is de nieuwste die wij testen, net als Cleave het doet. Komt Blender 5.4 uit en is de e2e daar groen, dan dit getal ophogen.

Niet erin: "any slicer" (niet door ons getest, dus weggelaten), aantal verkopen (nu 0), versienummer van de add-on (verandert bij elke update).

## Plakken (Gumroad, Edit product, tab Product)

**1. Additional details** (het vak met naam en waarde, "Add detail"), drie regels:

| Naam | Waarde |
|---|---|
| Blender | 4.2 to 5.3 |
| Extension | Yes, drag the zip into Blender |
| Exports | STL or 3MF, in mm |

**2. Description:** zet aan het eind van de eerste alinea (de alinea die begint met "Press Split to fit and Click Cuts plans every cut for you", en eindigt met "so pins are not loose or stuck.") deze zin erachter, met een spatie ervoor:

> Works in Blender 4.2 to 5.3.

**3. Summary** (het korte vak): zet aan het eind, met een spatie ervoor:

> For Blender 4.2 to 5.3.

**4. Description, verderop (kan-punt Daan #674):** vervang de regel "Blender 4.2 and newer. Tested in Blender 4.2 and 5.3 on every change." door:

> Tested in Blender 4.2 and 5.3 on every change.

Zo staat "4.2" niet vier keer op de pagina. Verder niets aanpassen.

**Stand:** Daan ja 8 (#674, ma 30 nov). Klaar om te plakken.

## Controle na het plakken
```
curl -s https://duinhouwer8.gumroad.com/l/click-cuts | grep -c "4.2 to 5.3"
```
Moet 2 of meer geven (beschrijving en samenvatting), en `"attributes":[]` mag er niet meer in staan.
