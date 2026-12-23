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
| `src/ui/contract.ts` | wat de pagina van de vorm nodig heeft: de delen en hoe ze opengaan |
| `src/shape` | het doosje met het doolhof |
| `src/export` | STL |
| `src/check` | controles: dicht, raakt niets, genoeg ruimte |

Lettertype van de pagina: Bricolage Grotesque, licentie OFL 1.1.
