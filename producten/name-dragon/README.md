# Name Dragon

Typ een naam en je krijgt een lange draak met die naam in de schakels en een gewricht achter elke letter. Alles gebeurt in de browser, er is geen server nodig.

```
npm install
npm run dev      # pagina openen tijdens het bouwen
npm test         # tests
npm run build    # maakt dist/index.html, één bestand dat je kunt dubbelklikken
```

Zonder pagina, voor één of meer namen tegelijk:

```
node cli/name-dragon.mjs Emma "Zoë" --size 100 --out map
```

Staat `node_modules` er niet, zet dan `MANIFOLD_DIR` op een uitgepakte map van manifold-3d 4.0.0.

## Keuring van elk bestand

De pagina en de opdrachtregel geven een STL pas mee als `src/shape/inspect.ts` de bytes zelf heeft teruggelezen en goedgekeurd: elk deel dicht en los, precies zoveel losse delen als er schakels zijn, plat op het bed, wanden van minstens 0,8 mm, de ingestelde speling, minstens 0,25 mm ruimte om de 5 graden buigen, en elke schakel zit vast aan zijn buurman.

Dit is rekenwerk. Er is nog niets geprint, dus of een print beweegt is niet bewezen. Zeg dat ook nergens.

| Map | Wat |
|---|---|
| `src/model.ts` | de afspraak: onderdelen, schuiven en downloads, in millimeter met Z omhoog |
| `src/shape` | de vorm van de draak, de letters en hoe de schakels bewegen |
| `src/check` | controles: dicht, raakt niets, genoeg ruimte |
| `src/export` | STL schrijven en teruglezen, bestandsnaam |
| `cli` | bestanden maken zonder pagina |
| `src/ui` | de pagina, het 3D-voorbeeld en de beweging. `worker.ts` rekent de draak uit naast de pagina |
