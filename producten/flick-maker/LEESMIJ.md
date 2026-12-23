# Flick Maker: rekenkern (proefversie)
Werknaam. Kies een vorm, typ een naam, en je krijgt een STL met losse schalen in elkaar die bij een zwiep uitschuiven. **Nog niets hiervan is geprint. De rekensom klopt, het product is nog niet bewezen.**

## Gebruik
```
cd producten/flick-maker/kern
node test.js                # bouwt en keurt 115 modellen, ongeveer 5 minuten
node maak-voorbeelden.js    # schrijft de STL's in ../voorbeelden
```
```js
import { ontwerp, naarSTL } from './index.js';
const o = ontwerp({ vorm: 'hart', naam: 'NOOR ♥', lengte: 770, schalen: 6, wand: 1.2, speling: 0.4, conus: 'auto' });
const bytes = naarSTL(o.delen);
```
- **Vormen:** kling, hart, ster, rond, zeshoek, poot, bliksem, boom, klaver, maan, of `tekening` met eigen punten.
- **Lengte** is uitgeschoven, in mm. **Conus** op `auto` geeft de vaste stop. Een getal in graden geeft de oude gladde kegel zonder stop (de teststukjes gebruiken dat); daar staat een waarschuwing bij.
- **Maat** op `auto` groeit tot de zwakste plek rekenkundig 25 N aan de punt houdt (`maten.breekKracht`, alleen om te vergelijken). Een eigen maat onder 15 N geeft een waarschuwing.
- **Bibliotheken: geen.** Alles is eigen code, ook de letters. `index.js` en alles wat hij laadt gebruikt niets van Node; in een echte browser is hij nog niet geopend.
- De losse **dop** ligt naast het model en klikt met vier lippen in een groef in de greep. Druk hem erin nadat het model los is geschoven. Zonder dop vallen de schalen er aan de onderkant uit.

## Waarom hij vastloopt: een vaste stop
Onderaan elk deel zit een rand die 0,58 mm dikker is, bovenaan in de holte eromheen een hals die 0,58 mm nauwer is. Allebei lopen ze over 32 mm schuin, 1 mm op 50. De wand ertussen is bijna recht en raakt onderweg niets. Ver genoeg uitgeschoven ligt de rand rondom tegen de hals, over 25 mm hoogte. Terugzakken gaat niet vanzelf: de helling (0,02) is kleiner dan de wrijving van kunststof (rond 0,2, aanname).

**Uitgeschoven lengte = hoogte van een deel + (schalen min 1) x (hoogte min overlap).** Standaard: 149 + 5 x 124 = 770 mm. De hoogte hangt niet meer van de speling af, dus elke speling vanaf 0,15 mm past onder 180 mm.

## Hoe gevoelig: 0,1 mm is 5 mm per schaal (was 30)
| Echte speling | Uitschuiven per deel | Nog in elkaar | Totale lengte | Lengte vroeger |
|---|---|---|---|---|
| 0,2 mm | 93 mm | 56 mm | 616 mm | 470 mm |
| 0,3 mm | 119 mm | 30 mm | 745 mm | 620 mm |
| **0,4 mm** | **124 mm** | **25 mm** | **770 mm** | 770 mm |
| 0,5 mm | 129 mm | 20 mm | 795 mm | 920 mm |
| 0,7 mm | 139 mm | 10 mm | 845 mm | valt eruit |
| vanaf 0,9 mm | valt eruit | 0 | geen | valt eruit |

Print iemand meer dan 0,15 mm te krap, dan klemt hij al op de wand voor hij de stop haalt (regel 0,2). Daarom blijft het passtuk (`TESTKAART.md`) verstandig.

## Punt
De kern loopt over de bovenste 40 mm spits toe naar een bolle top van 2 tot 3 mm. Elke laag is kleiner dan de vorige, dus zonder steun. `maten.spits` zegt of het een echte punt is: **ja** bij kling, ster, rond, zeshoek, boom en maan, **nee** bij hart, poot, bliksem en klaver. Daar steekt een versmalde punt door de holle zijkant heen en raakt hij de koker eromheen; die krijgen een afgeronde top.

## Aansluitmaat voor een losse stootplaat of handgreep
Vast vanaf nu, uit `ontwerp(...).aansluiting` (en `AANSLUITING` in `index.js`):
- **De onderste 34 mm van de greepkoker is glad**, zonder naam of uitstulping, mits `vrij` waar is. Met een lange naam op de koker is `vrij` onwaar: zet de naam dan op de handgreep.
- **`omtrek`**: de buitenlijn in mm, in dezelfde stand als de STL. Dit is de grootste maat; de koker wijkt er over die 34 mm hooguit 0,1 mm naar binnen van af.
- Houd zelf 0,2 mm ruimte rondom aan. Onderaan zit een schuin randje van 0,3 mm.
- De dop heeft dezelfde buitenlijn en een voet van 3 mm. Sluit de handgreep de onderkant zelf, zet dan `dop: false`; de koker wordt dan 0,5 mm dunner, dus neem altijd `omtrek` uit hetzelfde ontwerp.

## Toetsen (23 dec)
`node test.js` keurt alleen het STL-bestand, los van de code die het maakt: 115 modellen, 0 fout, 10 van 10 vormen.
- elk deel dicht, juiste aantal delen, alles op het bed, delen raken nergens, overal minstens de ingestelde speling;
- **nieuw: geen deel loopt door zichzelf heen.** Dit keurde de oude ster met naam EMMA af (600 en 770 mm). Oorzaak: letters over een krappe holle hoek. De naam mijdt die nu;
- **nieuw: bij 0,3 mm ruimer** blijft bij alle elf vormen minstens 8 mm in elkaar;
- **nieuw: speling 0,20 tot 0,28** op de standaardmaat;
- **nieuw: de dop** heeft minstens drie lippen en grijpt minstens 0,1 mm achter de rand;
- klemvlak ligt over de hele overlap aan, wand minstens 0,8 mm, overhang hooguit 50 graden;
- tien expres kapotte modellen worden alle tien afgekeurd, zes onmogelijke instellingen geweigerd.

Geen grens is verruimd. Drie toetsen zijn wel aangeraakt: het model dat expres te ruim is staat op 0,6 in plaats van 0,4 mm (bij 0,4 houdt hij nu gewoon), de dikte van de kern wordt fijner gemeten (het grove raster zag een scherpe hoek als los stuk), en bij de proef van 0,3 mm telt de ruimte rond de pen van de dop niet mee (de lippen wel).

## Pas zeker na een echte print
1. Of de speling uitkomt, en of ruwe laagjes eerder klemmen dan de rekensom.
2. **Of hij blijft staan en niet doorschiet.** Geschat voor de ronde vorm: 330 N om een deel door te trekken bij 0,4 mm, 210 N bij 0,5 mm (was 50 N) en 50 N bij 0,7 mm. Dat is een bovengrens met aangenomen stijfheid en wrijving.
3. Of hart, ster en kling even goed klemmen als rond. Vlakke en holle wanden buigen mee, dus waarschijnlijk minder.
4. Of een zwiep genoeg is om alles uit te schuiven, en hoe je hem weer inschuift (tik op tafel).
5. Slijtage, breken na een val, scherpe punten bij kinderen, en of de hoge smalle kern op het bed blijft staan.
6. Scheef uitschuiven: de toets schuift alleen recht omhoog.
7. Of de kliklippen van de dop houden en na vaker openen niet breken.

**Volgende stap:** drie mensen met verschillende printers doen `TESTKAART.md`, daarna de ronde vorm op volle lengte, dan pas hart en ster.
