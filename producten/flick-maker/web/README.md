# Flick Maker: het scherm

Kies een vorm, typ een naam, druk op Flick. Alles draait in de browser en past in één bestand: `dist/index.html`.

- `npm install`, daarna `npm run dev` om te bekijken, `npm test` om te controleren, `npm run build` voor het bestand.
- De vorm komt uit de rekenkern in `../kern`. `src/kern/index.ts` koppelt die aan het scherm. Het STL-bestand is precies wat de kern maakt.
- Zes vormen: kling, rond, hart, ster, klaver en zeshoek. Poot, bliksem en boom doen niet mee: hun greep wordt 7 tot 11 cm breed.
- Hart, ster en klaver hebben vier delen in plaats van zes. Anders blijft er van de vorm in het midden alleen een streepje over.
- De ster krijgt een grotere maat en ondiepere letters. Op de standaardmaat lopen de letters in de kuil tussen twee punten door elkaar.
- Grepen staan in `src/kern/grips.ts`. Nu is dat alleen de gladde. Een nieuwe komt er als één regel bij zodra de kern hem maakt.
- `src/check` controleert vlak voor elke download of alle delen dicht zijn en genoeg ruimte hebben.
- Alles is berekend. Er is nog niets geprint.
