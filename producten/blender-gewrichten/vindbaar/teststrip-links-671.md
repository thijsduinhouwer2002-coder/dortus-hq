# Plakkaart: Pro-link met voorkeuze en utm op Printables en Thingiverse (#671)

Bram, ma 30 nov ±22:20 NL, plakkaart met oud en nieuw per plek di 1 dec 10:15 NL. Voor de hoofdchat. Per plek verandert alleen de Pro-regel; de rest van de tekst blijft zoals hij live staat. Daan ja voor plek 1, 2 en 4 (#701, 8 van 10). Plek 3 is dezelfde link met een andere `utm_medium`, nakeuring bij Daan; plak plek 3 pas na zijn ja.

Voorkeuze: `option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D` = versie "Personal", $19, prijsverschil 0 (paginadata Gumroad, GEZIEN di 1 dec 10:10). Er staat geen prijs of saleregel in de tekst, dus dit klopt ook na wo 2 dec 00:00 (einde CYBER25).

## 1. Printables, teststrip 1929497

Pagina: https://www.printables.com/model/1929497 (Edit, beschrijving, kopje "Make your own joints", tweede punt). Het eerste punt noemt "at the clearance you found" (GEZIEN API 10:10), dus "sets that clearance" leest goed (Daan kan 1).

**Oud (live, GEZIEN Printables-API di 1 dec 10:10):**
```
Click Joints Pro: builds a figure from your rig and sets that clearance in every joint at once, and adds hinges for knees and elbows with an end stop. https://duinhouwer8.gumroad.com/l/click-joints-pro
```
Achter de zichtbare link zit nu `https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=printables`.

**Nieuw:**
```
Click Joints Pro (paid add-on): builds a figure from your rig and sets that clearance in every joint at once, and adds hinges for knees and elbows with an end stop. https://duinhouwer8.gumroad.com/l/click-joints-pro
```
Zichtbare link blijft kort (Daan kan 2). Zet achter de link (link bewerken, veld URL):
```
https://duinhouwer8.gumroad.com/l/click-joints-pro?option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D&utm_source=printables&utm_medium=teststrip
```

## 2. Thingiverse, teststrip thing:7441890

Pagina: https://www.thingiverse.com/thing:7441890 (Edit Thing, beschrijving). Zelfde tekst als Printables bij plaatsen (`commercie/geplaatst.md` r. 113); live zelf niet gezien (curl geeft Cloudflare 403). Kijk bij het plakken of de oude regel er zo staat.

**Oud (volgens geplaatst.md, GOK dat het nog zo staat):**
```
Click Joints Pro: builds a figure from your rig and sets that clearance in every joint at once, and adds hinges for knees and elbows with an end stop. https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=thingiverse
```

**Nieuw:** dezelfde zin als bij plek 1, met "(paid add-on)". Kan het veld een link met korte tekst: zichtbaar `https://duinhouwer8.gumroad.com/l/click-joints-pro`, erachter de lange link. Kan het niet: plak de lange link kaal.
```
https://duinhouwer8.gumroad.com/l/click-joints-pro?option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D&utm_source=thingiverse&utm_medium=teststrip
```

## 3. Printables, gratis add-on 1931596 (nakeuring Daan)

Pagina: https://www.printables.com/model/1931596 (Edit, beschrijving, alinea na "Need knees and elbows that stop?"). Zelfde drempel als de strip: "Choose an option" (GEZIEN). Zelfde bron `printables` als de strip; `utm_medium=addon` houdt ze in de Meter apart.

**Oud (live, GEZIEN Printables-API di 1 dec 10:10):**
```
Click Joints Pro builds a whole figure from your rig in one click and adds click hinges with an end stop. It includes everything in the free version. https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=printables
```

**Nieuw:**
```
Click Joints Pro (paid add-on) builds a whole figure from your rig in one click and adds click hinges with an end stop. It includes everything in the free version. https://duinhouwer8.gumroad.com/l/click-joints-pro
```
Achter de zichtbare link:
```
https://duinhouwer8.gumroad.com/l/click-joints-pro?option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D&utm_source=printables&utm_medium=addon
```
Niet in deze kaart: de regel met `click_joints_direct-0.1.2.zip` in dezelfde tekst. Die hoort bij het nieuwe gratis bestand 0.1.4 (geplaatst.md r. 166: "Printables volgt").

## 4. Gumroad Pro, extra gegevens (vak "Additional details" in de product-editor)

**Oud:** leeg (`"attributes":[]`, GEZIEN curl ma 30 nov 22:15).

**Nieuw:**

| Naam | Waarde |
|---|---|
| Blender | 4.2 LTS, 5.2 LTS, 5.3 |
| Output | STL and 3MF, in millimetres |

Bron "Blender": de versies waarop de e2e van Click Joints elke push draait (`.github/workflows/blender-gewrichten-e2e.yml`: 4.2.23, 5.2.3, 5.3.0; GEZIEN), gelijk aan het versieblok op Gumroad (Daan #701).

## Controle (GEZIEN, di 1 dec 10:10 NL)

- Alle drie nieuwe links: curl 200, geen omleiding.
- Chromium op 390 px: met elke nieuwe link zegt de knop meteen "I want this!" (2 keer op de pagina), prijs $19. Met de huidige link (`?utm_source=printables`) staat er "Choose an option". Schermbeelden: `teststrip-671-met-optie.png`, `teststrip-671-nu.png`, `teststrip-671-addon.png`.
- Na het plakken: Printables-API voor 1929497 en 1931596 moet `utm_medium=teststrip` en `utm_medium=addon` geven en 0 keer `click-joints-pro?utm_source=printables"` (oude link).

## Waarom

Iris (#659) en hoofdmanager (1 dec 09:45): wie vanaf de strip of de gratis add-on doorklikt, moet eerst zelf een versie kiezen. Met Personal voorgekozen staat de koopknop er meteen. `utm_medium` scheidt in de Meter strip, gratis add-on en Thingiverse.
