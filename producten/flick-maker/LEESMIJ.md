# Flick Maker: rekenkern (proefversie)
Werknaam. Kies een vorm, typ een naam, en je krijgt een STL met losse schalen in elkaar die bij een zwiep uitschuiven. **Nog niets hiervan is geprint. De rekensom klopt, het product is nog niet bewezen.**

## Gebruik
```
cd producten/flick-maker/kern
node test.js                # bouwt en keurt alles, twee werkers, onder 2 GB
node test.js 2/8            # alleen het tweede van acht stukken
node toets-maten.js kling   # een vorm op elke hele maat tot 110 mm; zonder naam: alle vormen (lang)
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

## Kop: stomp, geen punt
De kern loopt over de bovenste 12 mm bol toe naar een plat vlak: 11,8 x 5,0 mm bij de standaardkling, 11,2 x 5,4 mm bij de testkling (350 mm, maat 45). Elke laag is kleiner dan de vorige, dus zonder steun. `maten.top` geeft breed, diep en de dikte (grootste cirkel die erin past); `maten.spits` bestaat nog en is altijd `false`.
- De toets eist een cirkel van minstens 4,5 mm in de top (3,4 mm bij een zelfgekozen maat), en geen hoek die meer dan 0,8 mm voorbij een cirkel van 1,5 mm steekt. Scherpe hoeken van ster, maan, boom en bliksem worden bovenaan stomper gemaakt.
- Daardoor is de **kleinste maat iets groter**: de testkling kan vanaf 38 mm (was 35), de standaardkling vanaf 56. Kleiner geeft de melding "past pas vanaf".
- **Nog wel scherp:** de staande hoeken van de vorm zelf, over de hele lengte en aan de bovenrand van elke schaal: bliksem 26 graden, maan 50, boom 55, ster 56 (van bovenaf gezien). De kling heeft 97, het hart 101.

## Twee knoppen voor een tester
Geef ze mee aan `ontwerp()`, met dezelfde `maat`, dan past dezelfde greep nog. Grenzen staan in `INSTELBAAR`, daarbuiten volgt een duidelijke melding.
| Klacht | Knop | Standaard | Probeer | Wat verandert er (kling 350 mm, maat 45) |
|---|---|---|---|---|
| Te los, een deel schiet eruit | `stopHelling` | 0,02 | 0,03 (grens 0,033) | valt pas uit bij 0,70 mm ruimer in plaats van 0,50; kern wordt iets dunner (41 in plaats van 46 N) |
| Zakt terug | `stopHelling` | 0,02 | 0,015 (grens 0,0143) | vlakkere stop, 33 in plaats van 25 mm in elkaar |
| Wil niet meer dicht | `stopHelling` | 0,02 | 0,025 tot 0,03 | steilere stop, klemt minder vast |
| Dop laat los | `klikGroef` | 0,45 | 0,55 (grens 0,35 tot 0,6) | neus grijpt 0,56 in plaats van 0,47 mm |

Welke kant echt helpt, weten we pas na een print.

## Namen
`schoneNaam()` zet telefoontekens om: elk soort hartje wordt ♥, kromme apostrofs worden ', lange streepjes -, vreemde spaties een gewone, onzichtbare tekens verdwijnen. Andere plaatjes en tekens krijgen de melding welke tekens wel kunnen. `tekst.naam` is de naam zoals hij op de greep staat.

## Dicht alles gelijk (`gelijkDicht`, staat standaard uit)
Gewoon steekt dicht alleen het **tweede** deel 10 mm uit: dat staat op de lippen van de dop. De delen daarbinnen vallen tussen de lippen door tot op de plaat (gemeten in de STL, alle tien vormen). Alleen het buitenste deel hoger maken zou die dus 10 mm laten wegzakken. Daarom doet `gelijkDicht: true` twee dingen: het buitenste deel wordt 10,2 mm hoger en tussen de lippen komt een blokje van 10 mm. Dan rust alles even hoog, 0,2 mm onder de rand.
- Lengte open, overlap (25 mm), stop, klem, speling en aansluitmaat blijven gelijk; de binnenste delen worden 1,7 tot 2,6 mm korter. De dop is anders: niet ruilen met een gewone.
- Hoogste deel bij de standaard 158 mm, bij de testkling 114 mm. Boven 180 mm, zonder dop of met een eigen conus volgt een nette weigering.
- Niet geprint. Nadeel: dicht is er geen randje meer om aan te trekken als een zwiep niet genoeg is.

## Aansluitmaat voor een losse stootplaat of handgreep
Vast vanaf nu, uit `ontwerp(...).aansluiting` (en `AANSLUITING` in `index.js`):
- **De onderste 34 mm van de greepkoker is glad**, zonder naam of uitstulping, mits `vrij` waar is. Met een lange naam op de koker is `vrij` onwaar: zet de naam dan op de handgreep.
- **`omtrek`**: de buitenlijn in mm, in dezelfde stand als de STL. Dit is de grootste maat; de koker wijkt er over die 34 mm hooguit 0,1 mm naar binnen van af.
- Houd zelf 0,2 mm ruimte rondom aan. Onderaan zit een schuin randje van 0,3 mm.
- De dop heeft dezelfde buitenlijn en een voet van 3 mm. Sluit de handgreep de onderkant zelf, zet dan `dop: false`; de koker wordt dan 0,5 mm dunner, dus neem altijd `omtrek` uit hetzelfde ontwerp.

## Toetsen (23 dec)
`node test.js` keurt alleen het STL-bestand, los van de code die het maakt: 177 modellen, 0 fout, 10 van 10 vormen (gedraaid in acht stukken, hooguit 0,6 GB).
`node toets-maten.js`: 2171 modellen op hele maten, 11 vormen, 0 fout. Duurt samen ruim 20 minuten.
- **nieuw: elke hele maat** van de kleinste tot 110 mm, elke vorm, 6, 4 en 3 schalen. Oorzaak van "Het vlak van deze vorm is niet te vullen": bij smalle vormen lagen twee kliklippen van de dop over elkaar, omdat alleen hun hoekpunten werden vergeleken. Ze houden nu langs hun hele omtrek 2 mm afstand;
- **nieuw: nergens een spitse kop**, en beide knoppen op hun uiterste stand, ook als de printer 0,1 mm afwijkt;
- elk deel dicht, juiste aantal delen, alles op het bed, delen raken nergens, overal minstens de ingestelde speling;
- **geen deel loopt door zichzelf heen.** Dit keurde de oude ster met naam EMMA af (600 en 770 mm). Oorzaak: letters over een krappe holle hoek. De naam mijdt die nu;
- **bij 0,3 mm ruimer** blijft bij alle elf vormen minstens 8 mm in elkaar;
- **speling 0,20 tot 0,28** op de standaardmaat;
- **de dop** heeft minstens drie lippen en grijpt minstens 0,1 mm achter de rand;
- klemvlak ligt over de hele overlap aan, wand minstens 0,8 mm, overhang hooguit 50 graden;
- twaalf expres kapotte modellen worden alle twaalf afgekeurd, onmogelijke instellingen geweigerd.

Geen grens is verruimd. Drie toetsen zijn wel aangeraakt: het model dat expres te ruim is staat op 0,6 in plaats van 0,4 mm (bij 0,4 houdt hij nu gewoon), de dikte van de kern wordt fijner gemeten (het grove raster zag een scherpe hoek als los stuk), en bij de proef van 0,3 mm telt de ruimte rond de pen van de dop niet mee (de lippen wel).

## Pas zeker na een echte print
1. Of de speling uitkomt, en of ruwe laagjes eerder klemmen dan de rekensom.
2. **Of hij blijft staan en niet doorschiet.** Geschat voor de ronde vorm: 330 N om een deel door te trekken bij 0,4 mm, 210 N bij 0,5 mm (was 50 N) en 50 N bij 0,7 mm. Dat is een bovengrens met aangenomen stijfheid en wrijving.
3. Of hart, ster en kling even goed klemmen als rond. Vlakke en holle wanden buigen mee, dus waarschijnlijk minder.
4. Of een zwiep genoeg is om alles uit te schuiven, en hoe je hem weer inschuift (tik op tafel).
5. Slijtage, breken na een val, scherpe hoeken bij kinderen, en of de hoge smalle kern op het bed blijft staan.
6. Scheef uitschuiven: de toets schuift alleen recht omhoog.
7. Of de kliklippen van de dop houden en na vaker openen niet breken.

**Volgende stap:** drie mensen met verschillende printers doen `TESTKAART.md`, daarna de ronde vorm op volle lengte, dan pas hart en ster.
