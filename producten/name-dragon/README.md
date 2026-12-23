# Name Dragon

Typ een naam en je krijgt een lange, beweegbare draak met die naam in de schakels. Alles gebeurt in de browser, er is geen server nodig.

```
npm install
npm run dev      # pagina openen tijdens het bouwen
npm test         # tests
npm run build    # maakt dist/index.html, één bestand dat je kunt dubbelklikken
```

| Map | Wat |
|---|---|
| `src/model.ts` | de afspraak: onderdelen, schuiven en downloads, in millimeter met Z omhoog |
| `src/shape` | de vorm van de draak, de letters en hoe de schakels bewegen |
| `src/check` | controles: dicht, raakt niets, genoeg ruimte |
| `src/export` | STL |
| `src/ui` | de pagina, het 3D-voorbeeld en de beweging. `worker.ts` rekent de draak uit naast de pagina |
