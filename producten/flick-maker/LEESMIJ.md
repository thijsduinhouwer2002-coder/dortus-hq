# Flick Maker: rekenkern (proefversie)
Werknaam. Kies een vorm, typ een naam, en je krijgt een STL met losse schalen in elkaar die bij een zwiep uitschuiven. **Nog niets hiervan is geprint. De rekensom klopt, het product is nog niet bewezen.**

## Gebruik
```
cd producten/flick-maker/kern
node test.js                # bouwt en keurt 86 modellen, ongeveer 2,5 minuut
node maak-voorbeelden.js    # schrijft de STL's in ../voorbeelden
```
```js
import { ontwerp, naarSTL } from './index.js';
const o = ontwerp({ vorm: 'hart', naam: 'NOOR ♥', lengte: 770, schalen: 6, wand: 1.2, speling: 0.4, conus: 'auto' });
const bytes = naarSTL(o.delen);
```
- **Vormen:** kling, hart, ster, rond, zeshoek, poot, bliksem, boom, klaver, maan, of `tekening` met eigen punten.
- **Lengte** is uitgeschoven, in mm. **Conus** mag in graden; `auto` rekent hem uit bij lengte, schalen en speling.
- **Bibliotheken: geen.** Alles is eigen code, ook de letters. `index.js` en alles wat hij laadt gebruikt niets van Node; in een echte browser is hij nog niet geopend.
- De losse **dop** ligt naast het model. Zonder dop vallen de schalen er aan de onderkant uit. Hij heeft 0,2 mm ruimte, dus lijmen, nadat het model los is geschoven.

## Waarom hij klemt
Holte en binnendeel lopen even schuin toe: 1 mm op 300 mm hoogte (0,19 graden). De spleet is overal even breed, 0,4 mm. Elke mm uitschuiven maakt hem 1/300 mm smaller, dus na 0,4 x 300 = **120 mm** is hij nul, rondom en over de hele 50 mm die nog in elkaar zit. Terugzakken gaat niet vanzelf: de helling (0,003) is veel kleiner dan de wrijving van kunststof (rond 0,2, aanname).

**Uitgeschoven lengte = hoogte van een deel + (schalen min 1) x speling / helling.** Standaard: 170 + 5 x 120 = 770 mm.

## Hoe gevoelig: 0,1 mm is 30 mm per schaal
| Echte speling | Uitschuiven per deel | Nog in elkaar | Totale lengte |
|---|---|---|---|
| 0,2 mm | 60 mm | 110 mm | 470 mm |
| 0,3 mm | 90 mm | 80 mm | 620 mm |
| **0,4 mm** | **120 mm** | **50 mm** | **770 mm** |
| 0,5 mm | 150 mm | 20 mm | 920 mm |
| 0,55 mm | 165 mm | 5 mm | 995 mm |
| vanaf 0,57 mm | valt eruit | 0 | geen |

Meer schalen helpt een beetje: bij 8 schalen en 770 mm is het 23 mm per 0,1 mm, maar de greep wordt dikker. Daarom eerst de teststukjes (`TESTKAART.md`), daarna de gevonden speling invullen.

## Grens van W3: JA, 10 van 10 vormen (23 dec)
Rond, hart, ster, poot, bliksem, boom, zeshoek, klaver, maan en een eigen tekening, elk bij 0,3, 0,4 en 0,5 mm werkelijke speling: dicht, los van elkaar, binnen 180 mm, 620 tot 920 mm lang, minstens 20 mm in elkaar (eis 15), en ruim binnen 10 seconden gemaakt.

`node test.js` keurt alleen het STL-bestand, los van de code die het maakt. Gedraaid op 23 combinaties en 3 teststukjes, elk ook 0,1 mm krapper en ruimer:
- elk deel dicht, juiste aantal delen, alles staat op het bed;
- delen raken nergens, overal minstens de ingestelde speling (meetgrens 0,001 mm);
- geen deel kan er aan de bovenkant uit, het klemvlak ligt over de hele gekozen overlap aan;
- wand minstens 0,8 mm, overhang hooguit 50 graden (hoogste gemeten: rond 47), dop past;
- acht expres kapotte modellen worden alle acht afgekeurd, zes onmogelijke instellingen geweigerd.

Een tweede programma (trimesh) noemt de zes STL's in `voorbeelden` ook dicht.

**Onderweg gebeurd:** de eerste ronde gaf 3 van 10. Drie ontwerpfouten zijn hersteld (te dunne wand bij scherpe punten, te krappe dop, te groot randje bij dunne wand). In de meetcode zat één echte fout: een hoekpunt viel soms weg uit een doorsnede, waardoor goede modellen zakten. Ook staat de toets "op het bed" nu eerder in de rij. Geen enkele grens is verruimd.

## Pas zeker na een echte print
1. Of de speling uitkomt, en of ruwe laagjes eerder klemmen dan de rekensom.
2. **Of hij blijft staan en niet doorschiet.** Geschat voor de ronde vorm: ongeveer 330 N om een deel door te trekken bij 0,4 mm, maar nog maar 50 N bij 0,5 mm. Dat is een bovengrens met aangenomen stijfheid en wrijving.
3. Of hart, ster en kling even goed klemmen als rond. Vlakke en holle wanden buigen mee, dus waarschijnlijk minder.
4. Of een zwiep genoeg is om alles uit te schuiven, en hoe je hem weer inschuift (tik op tafel).
5. Slijtage, breken na een val, scherpe punten bij kinderen, en of de hoge smalle kern op het bed blijft staan.
6. Scheef uitschuiven: de toets schuift alleen recht omhoog.

**Volgende stap:** drie mensen met verschillende printers doen `TESTKAART.md`, daarna de ronde vorm op volle lengte, dan pas hart en ster.
