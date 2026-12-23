# Printgenerator

Webprogramma dat in de browser een printbestand maakt. Er is geen server nodig.

```
npm install
npm run dev      # pagina openen tijdens het bouwen
npm test         # tests
npm run build    # maakt dist/index.html, één bestand dat je kunt dubbelklikken
```

| Map | Wat |
|---|---|
| `src/model.ts` | de afspraak: hoe een model, een schuif en een downloadknop eruitzien |
| `src/registry.ts` | de lijst met modellen en downloadknoppen op de pagina |
| `src/ui` | de pagina en het 3D-voorbeeld |
| `src/export` | STL en 3MF |
| `src/check` | controles: dicht, raakt niets, genoeg ruimte |
| `src/joints` | kogelgewricht en scharnier |
