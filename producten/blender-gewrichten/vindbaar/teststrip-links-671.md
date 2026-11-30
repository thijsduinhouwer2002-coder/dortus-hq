# Teststrip: Pro-link met voorkeuze en utm (#671)

Bram, ma 30 nov ±22:20 NL. Plakbestand voor de hoofdchat. Alleen de Pro-regel onder "Make your own joints" verandert; de rest van de tekst blijft zoals hij live staat.

## 1. Printables, model 1929497

Pagina: https://www.printables.com/model/1929497 (Edit, beschrijving, kopje "Make your own joints", tweede punt).

Vervang het tweede punt door (de link zelf als link, het zichtbare deel mag de korte link zijn):

```
Click Joints Pro (paid add-on): builds a figure from your rig and sets that clearance in every joint at once, and adds hinges for knees and elbows with an end stop. https://duinhouwer8.gumroad.com/l/click-joints-pro?option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D&utm_source=printables&utm_medium=teststrip
```

## 2. Thingiverse, thing:7441890

Pagina: https://www.thingiverse.com/thing:7441890 (Edit Thing, beschrijving). Zelfde zin, andere bron:

```
Click Joints Pro (paid add-on): builds a figure from your rig and sets that clearance in every joint at once, and adds hinges for knees and elbows with an end stop. https://duinhouwer8.gumroad.com/l/click-joints-pro?option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D&utm_source=thingiverse&utm_medium=teststrip
```

## 3. Gumroad Pro, extra gegevens (vak "Additional details" in de product-editor)

Nu leeg (`"attributes":[]`, GEZIEN curl 22:15). Zet erin:

| Naam | Waarde |
|---|---|
| Blender | 4.2 LTS, 5.2 LTS, 5.3 |
| Output | STL and 3MF, in millimetres |

Bron "Blender": de versies waarop de e2e van Click Joints elke push draait (`.github/workflows/blender-gewrichten-e2e.yml` r. 31: 4.2.23, 5.2.3, 5.3.0; GEZIEN). "Output" staat al in de beschrijving van Pro en de gratis versie.

## Wat ik controleerde (GEZIEN, ma 30 nov ±22:15 NL)

- Beide nieuwe links: curl geeft 200, geen omleiding.
- Chromium op 390 px breed: met de nieuwe links zegt de knop meteen "I want this!" (2 keer op de pagina). Met de huidige link (`?utm_source=printables`) staat er "Choose an option".
- `1mHrvgaPRTHFGYM4QWZSCA==` is in de paginadata de optie "Personal", "License for one person.", prijsverschil 0.
- Geen prijs of saleregel in de zin: klopt ook na 1 december. "(paid add-on)" zoals bij het testblok van Click Cuts (#449).

## Waarom

Iris (#659): wie vanaf de strip doorklikt, moet eerst zelf een versie kiezen. Met Personal voorgekozen is het één klik minder, en de koopknop staat er meteen. `utm_medium=teststrip` scheidt in de Meter de strip van de gratis add-on op Printables, die ook `utm_source=printables` heeft.
