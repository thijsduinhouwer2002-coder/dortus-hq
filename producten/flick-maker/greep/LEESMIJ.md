# Grepen voor Flick Maker (D13, wo 23 dec 2026)
Acht eigen grepen, elk in een stuk met stootplaat en knop, met de naam groot op voor- en achterkant. **Alles is berekend, niets is geprint.** Overzicht: `overzicht.png`.

```js
import { ontwerp, naarSTL } from '../kern/index.js';
import { maakGreep, kokerUit } from './index.js';
const zwaard = ontwerp({ vorm: 'kling', lengte: 600, schalen: 5, naam: '' }); // naam hoort nu op de greep
const g = maakGreep({ stijl: 'piraat', hand: 'kind', naam: 'FINN', koker: kokerUit(zwaard) });
const stl = naarSTL(g.delen);   // staat al in printstand
```
- **Stijlen:** ridder, katana, piraat, elf, hart, bot, kristal, raket. `GREPEN[stijl]` geeft ook `en` (Engelse naam) en een kleur voor het scherm.
- **Raket:** de kling is de vlam. Print de schalen in geel, oranje en rood.
- **Hand:** `kind` (72 mm lang, ongeveer 80 tot 92 mm rond) of `volwassen` (80 tot 90 mm lang, 95 tot 112 mm rond; katana langer). Deze maten zijn GOK, meet ze na bij echte handen. Voor kind een kleinere kling nemen: `lengte: 450, schalen: 4`.
- **Passing:** 0,25 mm per kant, instelbaar. Zit hij te strak of te los, verander `passing`, schaal nooit.
- **Naam:** letters 13,8 tot 20 mm hoog bij korte namen, minstens 6,5 mm. Past hij niet, dan volgt een duidelijke fout.
- `cel: 0.5` is de echte kwaliteit, `cel: 1` is een snel voorbeeld voor het scherm. Zet het rekenen in de browser in een Worker.

## In elkaar zetten
Eerst de dop in de koker klikken, dan koker met dop in de greep schuiven en lijmen. Hij zit er 34 mm in (kind 30), volgens de `aansluiting` van kern. De hand houdt dus de greep vast en niet de koker; daardoor blijft de koker als kling zichtbaar.

## Printen
Ridder, katana, piraat en raket liggen met de stootplaat op het bed, de andere vier staan op hun knop. Geen steun. Die laatste vier zijn hoog en smal: gebruik een rand (brim).

## Hoe het werkt
`basis.js` bouwstenen, `grepen.js` de acht vormen, `index.js` bus, naam en maten, `net.js` maakt er een gesloten net van. Elke laag krijgt genoeg materiaal onder de volgende, dus de buitenkant blijft vanzelf onder 45 graden. Een nieuwe vorm kan nog wel in de lucht beginnen of te dun zijn: altijd de toets draaien.

## Toets
`node test.js` (alles), `node test.js snel` (grover) of `node test.js hart bot`. `toets.js` keurt alleen de STL: dicht, een stuk, op het bed, overhang, niets dat in de lucht begint, wand minstens 1,2 mm, de echte koker uit kern past, handmaat. Meetruis: 2 graden. Steiler mag alleen in vlekjes onder 1,5 mm2 of stroken smaller dan 0,7 mm, dunner alleen onder 1 mm2 (puntjes).

**Uitslag 23 dec, 12:48:** 32 van 32 goed (8 grepen, kling voor volwassene en kind, rond, hart), 14 van 14 expres kapotte of verkeerde modellen afgekeurd, 6 van 6 onmogelijke keuzes geweigerd. Kristal en elf zijn na een laatste aanpassing apart opnieuw gekeurd. Rekentijd 15 tot 60 seconden per greep op een drukke HP, bestand 1 tot 3 MB.

## Pas zeker na een echte print
Of de bus past en de lijm een zwiep houdt, of de beugel van de piraat en de scherven van het kristal een val overleven, of de greep lekker vasthoudt, en of het hoge model op het bed blijft staan. De scherven en bladeren hebben smalle punten: niet voor kleine kinderen.
Brede vormen (poot, bliksem, boom, maan) zijn niet getoetst.
