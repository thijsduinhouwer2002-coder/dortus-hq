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

**Knop van de ridder (23 dec, 16:20):** het kruis leek op het IJzeren Kruis en is vervangen door een gladde ronde steen in een rand. Zet er geen kruis, ster of ander teken voor terug.

## In elkaar zetten
Eerst de dop in de koker klikken, dan koker met dop in de greep schuiven en lijmen. Hij zit er 34 mm in (kind 30), volgens de `aansluiting` van kern. De hand houdt dus de greep vast en niet de koker; daardoor blijft de koker als kling zichtbaar.

## Printen
Ridder, katana, piraat en raket liggen met de stootplaat op het bed, de andere vier staan op hun knop. Geen steun. Die laatste vier zijn hoog en smal: gebruik een rand (brim).

## Hoe het werkt
`basis.js` bouwstenen, `grepen.js` de acht vormen, `index.js` bus, naam en maten, `net.js` maakt er een gesloten net van. Elke laag krijgt genoeg materiaal onder de volgende, dus de buitenkant blijft vanzelf onder 45 graden. Een nieuwe vorm kan nog wel in de lucht beginnen of te dun zijn: altijd de toets draaien.

## Toets
`node test.js` (alles), `node test.js snel` (grover) of `node test.js hart bot`. `toets.js` keurt alleen de STL: dicht, een stuk, op het bed, overhang, niets dat in de lucht begint, wand minstens 1,2 mm, de echte koker uit kern past, handmaat. Meetruis: 2 graden. Steiler mag alleen in vlekjes onder 1,5 mm2 of stroken smaller dan 0,7 mm, dunner alleen onder 1 mm2 (puntjes).

**Handmaat anders gemeten (23 dec, 14:00, besluit hoofdchat).** De omtrek volgde elk randje van de letters. Daardoor zakte de ridder met Sem op 116,0 mm, terwijl een hand die randjes niet voelt. Nu meet de toets de bolle omhulling: een touwtje strak om de greep. Ridder met Sem is dan 110,2 mm, zonder naam 108,1 mm. De grenzen zijn niet verruimd: 84 tot 112 mm volwassen, 66 tot 92 mm kind. De meting is wel strenger geworden in hoogte: 29 plekken tussen 15 en 85 procent van het handvat in plaats van 3. De oude maat staat als tweede getal in de uitvoer ("langs elk letterrandje"). `test.js` maakt vier echt te dikke handvatten, vanaf 1,2 mm per kant dikker, en die moeten alleen op de handmaat zakken.

Door de fijnere meting zakte de bot voor kind (97,9 mm, met hartkoker 94,5 mm): de verdikking boven begon al in de handruimte. Dat was echt te dik en is in de vorm hersteld; de kop zit nu hoger.

**Twintig gewone namen op volle kwaliteit** (`node test-namen.js`, kling, 23 dec): 306 van 320 goed, 0 afgekeurd, 14 vooraf geweigerd. Maximiliaan en Anne-Sophie passen op zeven kindergrepen niet leesbaar (letters onder 6,5 mm); de melding zegt: kies een kortere naam of de maat volwassen. Op de katana voor kind passen ze wel.

| Greep | Hand | Goed | Touwtje max mm | Langs letterrand max mm | Zou op oude maat zakken* | Kleinste letter mm | Geweigerd |
|---|---|---|---|---|---|---|---|
| ridder | volwassen | 20 van 20 | 110.2 | 116.0 | 17 | 7.8 | geen |
| ridder | kind | 18 van 20 | 90.6 | 95.5 | 15 | 6.6 | Maximiliaan, Anne-Sophie |
| katana | volwassen | 20 van 20 | 105.9 | 109.1 | 0 | 10.5 | geen |
| katana | kind | 20 van 20 | 87.6 | 89.1 | 0 | 8.3 | geen |
| piraat | volwassen | 20 van 20 | 106.3 | 111.0 | 0 | 7.8 | geen |
| piraat | kind | 18 van 20 | 87.0 | 90.6 | 0 | 6.6 | Maximiliaan, Anne-Sophie |
| elf | volwassen | 20 van 20 | 102.1 | 106.1 | 0 | 7.0 | geen |
| elf | kind | 18 van 20 | 84.4 | 88.1 | 0 | 6.6 | Maximiliaan, Anne-Sophie |
| hart | volwassen | 20 van 20 | 107.3 | 111.9 | 0 | 6.8 | geen |
| hart | kind | 18 van 20 | 87.7 | 91.7 | 0 | 6.6 | Maximiliaan, Anne-Sophie |
| bot | volwassen | 20 van 20 | 101.0 | 105.1 | 0 | 7.8 | geen |
| bot | kind | 18 van 20 | 82.4 | 85.9 | 0 | 6.6 | Maximiliaan, Anne-Sophie |
| kristal | volwassen | 20 van 20 | 100.8 | 105.2 | 0 | 7.5 | geen |
| kristal | kind | 18 van 20 | 83.3 | 87.3 | 0 | 6.6 | Maximiliaan, Anne-Sophie |
| raket | volwassen | 20 van 20 | 104.8 | 110.5 | 0 | 7.3 | geen |
| raket | kind | 18 van 20 | 84.6 | 88.8 | 0 | 6.6 | Maximiliaan, Anne-Sophie |

*Oude maat op dezelfde 29 hoogtes gemeten; op 3 hoogtes waren het er minder. Namen: Bo, Jip, Sem, Mia, Noor, Emma, Daan, Lucas, Fleur, Sanne, Zoë, Chloé, Renée, Björn, Jürgen, Charlotte, Alexander, Christiaan, Maximiliaan, Anne-Sophie.

**Uitslag 23 dec, 12:48 (voor de nieuwe handmaat):** 32 van 32 goed (8 grepen, kling voor volwassene en kind, rond, hart), 14 van 14 expres kapotte of verkeerde modellen afgekeurd, 6 van 6 onmogelijke keuzes geweigerd. Kristal en elf zijn na een laatste aanpassing apart opnieuw gekeurd. **Om 15:00 opnieuw met de nieuwe handmaat:** 32 van 32 goed, de bot na het herstel los gedraaid; ook de vier te dikke handvatten en een leeg bestand worden afgekeurd. Rekentijd 15 tot 60 seconden per greep op een drukke HP, bestand 1 tot 3 MB.

## Pas zeker na een echte print
Of de bus past en de lijm een zwiep houdt, of de beugel van de piraat en de scherven van het kristal een val overleven, of de greep lekker vasthoudt, en of het hoge model op het bed blijft staan. De scherven en bladeren hebben smalle punten: niet voor kleine kinderen.
Brede vormen (poot, bliksem, boom, maan) zijn niet getoetst.
