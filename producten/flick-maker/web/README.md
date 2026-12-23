# Flick Maker: het scherm

Kies een vorm, typ een naam, druk op Flick. Alles draait in de browser en past in één bestand: `dist/index.html`.

- `npm install`, daarna `npm run dev` om te bekijken, `npm test` om te controleren, `npm run build` voor het bestand.
- `src/kern/types.ts` is de afspraak met de rekenkern. `src/kern/index.ts` kiest welke kern het scherm gebruikt.
- `src/kern/draft.ts` is een **voorbeeldvorm**. De maten kloppen met elkaar, maar hij is niet geprint en niet bedoeld als eindproduct. Zolang de kern op "draft" staat, zegt het scherm dat ook en krijgt het bestand "preview" in de naam.
- `src/check` controleert of onderdelen dicht zijn en genoeg ruimte hebben, ook tijdens het uitschuiven. Het scherm draait dezelfde controle vlak voor een download.
