# Maze Gift

Webprogramma dat in de browser een cadeaudoosje maakt met een doolhof als slot. Er is geen server nodig.

```
npm install
npm run dev      # pagina openen tijdens het bouwen
npm test         # tests
npm run build    # maakt dist/index.html, één bestand dat je kunt dubbelklikken
```

| Map | Wat |
|---|---|
| `src/ui` | de pagina en het 3D-voorbeeld |
| `src/ui/worker.ts` | rekent het doosje uit buiten de pagina om, zodat die niet hapert |
| `src/shape` | het doosje met het doolhof |
| `src/export` | STL |
| `src/check` | controles: dicht, raakt niets, genoeg ruimte |

Lettertype van de pagina: Bricolage Grotesque, licentie OFL 1.1.
