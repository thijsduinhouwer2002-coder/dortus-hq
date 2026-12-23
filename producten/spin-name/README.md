# Spin Name

Typ een naam en je krijgt een rij tandwielen met op elk een letter. Draai één wiel een hele slag en de naam staat recht. Alles gebeurt in de browser, er is geen server nodig.

**Nog nooit geprint.** Alle controles hieronder gaan over de vorm in de computer. Of een print echt draait, moet een testprint uitwijzen. Beweer het tot die tijd nergens.

```
npm install
npm run dev      # pagina openen tijdens het bouwen
npm test         # tests, de hele draai per naam duurt lang
npm run build    # maakt dist/index.html, één bestand dat je kunt dubbelklikken
```

| Map | Wat |
|---|---|
| `src/shape/index.ts` | de indeling (`plan`, `place`) en de vorm van tandwielen, letters en lijst |
| `src/shape/inspect.ts` | keurt een naam zoals hij in het bestand komt; de pagina geeft pas een STL na deze keuring |
| `src/shape/every-name.test.ts` | loopt alle indelingen van 2 tot 10 letters na en draait elk stel tandwielen per kwart graad |
| `src/check` | controles: dicht, raakt niets, genoeg ruimte |
| `src/export` | STL |
| `src/ui` | de pagina en het 3D-voorbeeld. `worker.ts` rekent en keurt naast de pagina |

Grenzen: 12 letters op een bed van 256 mm, 9 op een bed van 180 mm. Bij lange namen kunnen de buitenste letters door de speling scheef zakken; boven 25 graden staat dat op de pagina.
