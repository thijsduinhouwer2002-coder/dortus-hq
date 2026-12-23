# Skelet-mixer, stand van de proefdag · wo 23 dec 2026, 14:40 NL · gepauzeerd voor de pop-out toys en het zwaard
Alles is rekenwerk. Er is niets geprint. De proef is **niet af**: de vraag JA of NEE is nog niet te beantwoorden.

**Staat er:** rekenkern met ruggengraat, ribben, drie staarten, vleugels of vinnen, en drie zelfgemaakte koppen (`src/`). Kop, lengte, ribben, staart en vinnen zijn los te kiezen. De negen keuzes staan in `src/negen.ts`. Geen model van een ander gebruikt.
**Draaien:** `npm i`, `npx tsx src/bouw.ts 5`, `npx tsx src/toets.ts 5`, `python3 plaatje.py uit/5-gebogen.stl 5.png` (heeft trimesh, embreex en pillow nodig).

## Laatste toets (GEZIEN), de drie dieren
| Model | Dicht | 20 graden draaien | Uitsteken bij printen | Lostrekken | Past op 256 mm |
|---|---|---|---|---|---|
| 2 | ja | 0 van 273 standen raken, minstens 0,35 mm vrij | 0 lagen | 0 van 1.014 | ja, recht |
| 7 | ja | 0 van 525 standen raken, minstens 0,35 mm vrij | 0 lagen | 0 van 1.950 | ja, in een bocht van 7 graden per gewricht |
| 5 | onbekend | onbekend | onbekend | onbekend | onbekend |

Model 5 (met vleugels) was na 170 seconden niet klaar en gaf geen uitslag. Oorzaak: de vleugelwervel houdt na het snijden splinters, dus hij wordt steeds opnieuw gemaakt, met 6 tot 8 seconden rekenen plus controle per poging. Een eerdere versie van model 5 raakte bij het draaien nergens, maar had tussen twee wervels maar 0,09 mm ruimte en stak op 4 lagen uit.

De toets is mijn eigen rekenwerk, behalve de controle op dichte delen, die komt van een eerdere tak. "Lostrekken" test 26 rechte richtingen per gewricht in drie standen, niet wrikken of buigen van plastic.

## Nog te doen, op volgorde
1. Model 5 door de toets: vleugelwervel lichter maken of het vlies als apart plat stuk toevoegen.
2. De zes mengvormen (1, 3, 4, 6, 8, 9) toetsen. Ze zijn nog nooit getoetst. Alleen model 6 is ook nog niet gebouwd, dat werd afgebroken.
3. Negen plaatjes zonder naam in `producten/skelet-mixer/beeld`. `schets/` heeft er nu drie, alleen als tussenstand.
4. Blinde keuring door iemand die niets weet. Dat is de grens die het zwaarst weegt, en daar zegt de rekentoets niets over.

## Bestaat het al gratis?
**Een programma dat dierenskeletten laat mengen: niet gevonden.** Vier van de vijf sites zijn alsnog opengezet en gelezen (GEZIEN, 23 dec).
| Site | Wat het doet | Zelfde als ons idee? |
|---|---|---|
| [PartForge](https://www.partforge.ai/parts/articulating-skeleton--0360e8fa20d0) | gratis mensenskelet, hoogte en ruimte instelbaar, losse botten die je zelf in elkaar zet, 7 downloads | nee: geen dier, niets te mengen, niet in een keer geprint |
| [FlexIt](https://mrvarity.com/apps/flexit/) | gratis, snijdt je eigen model in schakels met scharnieren | nee, maar wie al een model heeft kan het hiermee zelf |
| [PrintPal](https://printpal.io/tools/flexi-model-creator) | gratis, zet gewrichten in je eigen model of in een model dat het zelf maakt uit tekst of foto | gedeeltelijk: ook een skelet kan zo, een mix kiezen niet |
| [STL Studio](https://stlstudio.io/flexi-generator) | maakt modellen uit tekst of foto en heeft een flexi-bewerker; alleen de code van de site gelezen, niet zelf geprobeerd | gedeeltelijk, zoals PrintPal |

**Dit haalt wel iets van ons idee af:** met PrintPal of STL Studio vraagt iemand in gewone woorden om een gemengd skelet en zet er gewrichten in. Hoe goed dat lukt is niet geprobeerd.
**Nog open:** [flexi3d.app](https://www.flexi3d.app/) gaf twee keer geen verbinding. MakerWorld (zes modelpagina's, waaronder een [parametric flexi rex](https://makerworld.com/en/models/1920496)) en all3dp.com weigeren ons zelf. Kijk daar in Chrome met het filter Customizable op "skeleton". Zoeken op GitHub en op het forum van Bambu gaf een leeg antwoord, dat bewijst niets.
