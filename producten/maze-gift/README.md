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

Kies wat erin gaat: opgerold briefgeld (36 bij 85 mm binnen), een cadeaukaart (56 bij 90 mm binnen) of een eigen maat. De maten staan in `src/shape/contents.ts`.

De pagina keurt elk doosje voordat je het kunt downloaden (`src/shape/inspect.ts`): allebei de delen dicht en heel, en de deksel houdt de hele weg zijn ruimte. Zakt een doosje, dan staat er waarom en blijft de knop uit. Het doolhofnummer staat in beeld en kun je weer invullen: met dezelfde moeilijkheid, maten en speling krijg je hetzelfde doolhof terug. Al die gegevens staan ook in de bestandsnaam. Andere speling geeft een ander doolhof, dus print dan altijd allebei de delen opnieuw.

`src/shape/fleet.test.ts` maakt 240 willekeurige doosjes en meet aan de driehoeken na: het doolhof is op te lossen, er is precies één uitgang en één route, de pen houdt de hele weg zijn ruimte, en het STL-bestand is dicht. Er is nog niets geprint, dus of een print soepel draait, weten we niet.

Lettertype van de pagina: Bricolage Grotesque, licentie OFL 1.1.
