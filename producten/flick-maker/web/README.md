# Flick Maker: het scherm

Typ een naam, kies een greep, druk op Flick. Alles draait in de browser en past in één bestand: `dist/index.html`.

- `npm install`, daarna `npm run dev` om te bekijken, `npm test` om te controleren, `npm run build` voor het bestand.
- De vorm komt uit de rekenkern in `../kern`. `src/kern/index.ts` koppelt die aan het scherm. Het STL-bestand is precies wat de kern maakt.
- Zes vormen: kling, rond, hart, ster, klaver en zeshoek. Poot, bliksem en boom doen niet mee: hun greep wordt 7 tot 11 cm breed.
- Hart, ster en klaver hebben vier delen in plaats van zes. Anders blijft er van de vorm in het midden alleen een streepje over.
- De ster krijgt een grotere maat en ondiepere letters. Op de standaardmaat lopen de letters in de kuil tussen twee punten door elkaar.
- Grepen: de gladde is de koker zelf, met de naam erop. De andere acht komen uit `../greep`, zijn een los STL-bestand om eromheen te lijmen en dragen dan zelf de naam. Elk bestand gaat langs de keuring van `greep/toets.js`. Zakt hij, dan is er geen download.
- Welke greep bij welke vorm en hand mag, staat in `src/kern/grips.ts` (`gripFits`). Klaver heeft alleen de gladde.
- Bij een kinderhand wordt de kling smaller en korter: vier delen.
- Al het rekenen gebeurt in Workers (`src/ui/calculator.ts` en `make.ts`): eerst het voorbeeld, daarna vast de bestanden. `index.html` bevat al een plaatje van het zwaard, dus het scherm is nooit leeg.
- Een losse greep geeft een zip met kling en greep. Past de naam niet op de greep, dan blijft die leeg en staat dat bij het naamveld.
- Er zijn twee uitvoeringen (`src/flavor`): zwaarden in `dist` en speelgoed (roos, toverstaf) in `dist-toys`. De naam van het speelgoed staat op één plek: `title` in `src/flavor/toys/words.ts`.
- Een code vragen voor de download kan later op twee plekken in `src/ui/app.ts`: `download()` en `makeList()`. Er is nu niets voor betalen gebouwd.
- De plaatjes op de knoppen, het eerste beeld en alles in `beeld` komen uit `node beeld/maak.mjs`. Draai dat opnieuw als een greep of het scherm verandert.
- `src/check` controleert vlak voor elke download of alle delen dicht zijn en genoeg ruimte hebben.
- Alles is berekend. Er is nog niets geprint.
