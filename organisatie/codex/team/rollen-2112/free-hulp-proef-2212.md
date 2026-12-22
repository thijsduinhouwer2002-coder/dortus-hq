# Free 0.1.14 | van de startkubus naar twee knieën

**Besluit voor 0.1.15** · Ja als kleine hulpupdate na de lopende actie. De tweede snede is een reproduceerbaar struikelpunt. De downloadteller meet geen vastlopers. Geen wijziging aan sneden, passing, export of Pro. Eerst de tips onafhankelijk testen op het daadwerkelijke pakket, daarna de bestaande eindkeuring. Geen uitgave gestart.

## B · correcties op [de gekeurde tekst](free-hulp-2212.md)

Behoud de kop, stappen 1 t/m 6, 8 en 9. Vervang stap 7 en de twee slotregels door de volgende drie regels op hun bestaande plek.

```
7. The lower leg is still selected. Left-click the chest to select the body instead.
Too close or too thin at the second knee? Repeat steps 6 to 8. Skip step 6 if Exploded view is already off.
Made a cut in the wrong place? Press Ctrl + Z immediately, then set the 3D cursor again. Do not undo a refused cut.
```

B hoort in de bestaande hulp. Een los bestand diep in de zip is lastig te vinden. Geen nieuwe knop die naar een andere editor schakelt.

## C · paneel

* **C1 ja, alleen Free.** Toon de tip bij de eerste twee zichtbare delen met dezelfde bron en een actief deel van dat paar. Alleen twee zichtbare delen tellen is onvoldoende bij verborgen delen of meerdere modellen. Bij het voorbeeld met Exploded view aan eerst “Turn off Exploded view.” en vervolgens “For the other knee, click the chest.” Bij uit alleen de tweede aanwijzing. Bij eigen modellen de algemene selectietip van C1. Laat de selectie zelf ongemoeid.
* **C2 aanpassen.** Een omhullende doos bewijst geen blokkade. Een open frame kan het hele figuur omsluiten en de knieën vrijlaten. Geef bij het laden een voorwaardelijke tip bij het voorbeeld, zonder objectnaam of automatische ingreep. “Can’t see the sample? Select the object in front and press H. Then select the sample.” Geen waarschuwing op basis van alleen afmetingen, geen doorlopende scènecontrole.

## Controle in Blender

Linux, officiële Free 0.1.14 uit de repo, SHA256 `00280f6862d0847597abbfc20efaa12147f676ff31bea774411d66e1716f6f6c`. Schoon fabrieksprofiel per keer, standaard General met kubus, opgeslagen in lege map. In een echt 3D-venster met virtueel scherm en gesimuleerde muis en toetsen. Opslaan, voorbeeld, beeldkader, vooraanzicht, Exploded view, plaatsen en export via Blender-operators of instelling. Geen handmatige controle van elke menuklik of de scrollafstand.

* 5.3.0, beide volgordes. H verbergt kubus, N opent zijbalk. Na Frame Selected en Front kwamen Shift + rechtsklikken op een kwart hoogte uit op Z 29,42 mm. Beide keren na de eerste snede onderbeen A actief, Exploded view aan. Na uitzetten en linksklik midden op borst (Z 65 mm) was B actief. Vier keer Good fit. Per profiel drie binaire STL’s in `click_joints/` naast het bestand. Lengtes en aantallen driehoeken gecontroleerd. Twee onderbenen tot Z 40,2 mm en een romp tot 117 mm. Ctrl + Z na export herstelde twee zichtbare delen in de scène.
* Negatieve controle in 5.3.0 zonder stap 6 en 7 gaf bij knie twee “Too thin here” ondanks operatorstatus FINISHED. Ctrl + Z liet twee zichtbare delen staan. Zie ook [de eerdere proef](free-begin-2212.md) voor Too close. Geen fysieke print, geen garantie bij afwijkende klikpunten.
* 4.2.0, beide volgordes, dezelfde twee sneden en export, dezelfde hoogtes, ook na Ctrl + Z twee zichtbare delen. Bij 1280 × 950 met Click Joints open bedekte de zijbalk het uiteinde van een arm. Borst en beide knieën bleven vrij. Export STL stond vóór de eerste snede in beeld en na de tweede onder de beeldrand. Behoud “Scroll down” in stap 9. Geen maximale afwijking van het klikpunt bepaald.
