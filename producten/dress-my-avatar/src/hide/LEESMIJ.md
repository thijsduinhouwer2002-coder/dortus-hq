# Huid onder kleding weglaten

Zoekt welke huid je onder kleding nooit hoort te zien en laat die weg. Zo prikt er ook niets meer doorheen.

```ts
const worn = [
  { surfaces: eigenKledingDieBlijft, materials: avatar.materials },
  { surfaces: fitted.surfaces, materials: outfit.materials },
];
const hidden = await hide(avatar, worn);
const show = without(avatar.surfaces, hidden);                      // voor het scherm
const file = save(bytes, avatar, outfit, fitted, leaveOut, hidden); // voor het bestand
```

Los te gebruiken op een VRM die zijn kleding al aan heeft: `hide(avatar, [ownClothes(avatar)])`, en daarna opslaan met `fitted.surfaces` leeg.

**Hoe:** tien houdingen. Van elk punt en elk midden van een driehoek gaan er stralen naar buiten. Raken ze allemaal stof, dan is de plek bedekt. Zo niet, dan kijken we of er vlak onder de huid stof van hetzelfde lichaamsdeel ligt: dan steekt de huid erdoor. Is een plek in een houding gewoon te zien, dan blijft hij altijd staan, met 1,5 cm huid eromheen onder zoom, mouw en kraag. Het gezicht en alles aan het hoofd blijft altijd staan.

**Duurt** 4 tot 13 seconden per avatar, dus in een worker draaien.

## Gecontroleerd

Opgeslagen bestand met en zonder de huid, 18 combinaties, 13 houdingen, 24 kijkrichtingen:

- Gaten: 0 beeldpunten in 17 combinaties, 4 beeldpunten samen bij Sakurada_Fumiriya in de eigen kleding.
- `beeld/huid-hurken.jpg`: echt geval. In hurkzit stak huid door de eigen broek, na afloop niet meer.
- `beeld/huid-handschoen.jpg`: **nagemaakt geval**, met een handschoen die we expres te krap maakten. In de zes proefavatars vonden we geen vingers of tenen die door hun eigen kleding staken.

## Wat het niet doet

- Randjes van nagels blijven staan. Die steken echt voorbij de stof uit.
- Huid die in de ene houding erdoorheen prikt en in een andere gewoon te zien is, blijft staan.
- Stof waarvan we het plaatje niet kunnen lezen telt niet mee. De huid eronder blijft, met een waarschuwing.
- De punten blijven in het bestand, alleen de driehoeken gaan weg. Het bestand wordt dus niet kleiner.
- Het cijfer van `src/measure` staat hier los van en telt de volledige huid.
