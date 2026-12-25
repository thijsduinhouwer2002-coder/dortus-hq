# Eerste gewricht met twee klikken, en een fout in 0.1.16 (concept voor na 0.1.15, 25 dec 2026)
**Niet uitbrengen zonder ja van Thijs. Het pakket van 29 december (0.1.15) is niet aangeraakt.**

**0.1.16 zonder deze patch niet uitgeven (GEZIEN).** Wijs je met Shift + rechtsklik een plek aan en klik je Place joint, dan weigert 0.1.16 met "too thin here". Dat gebeurde bij de goede knie van het voorbeeldfiguur, met een echte muis, in 5.3.0 en 4.2.23. Zo werkt iedereen met een eigen figuur. 0.1.15 heeft de fout niet (in beide versies met de muis nagelopen). Oorzaak: de nieuwe melding "Working" roept `redraw_timer` aan, en die wist het 3D-beeld uit de context. Place joint weet dan niet meer waar je vandaan kijkt. De oudere toetsen draaien zonder venster en zien dit niet; `toets_echte_muis.py` wel.

Een nieuwe gebruiker klikt "Load sample character" en dan "Place joint". Nu gebeurt er niets en staat er "Too thin here", omdat hij eerst zelf met Shift + rechtsklik een knie moet aanwijzen. Met deze patch staat de 3D-cursor al op een knie en lukt die klik meteen.

`eerste-knie.patch` hoort op `../concept-0116-gratis/volgende/bron` (0.1.16 van E44):
```
cp -r ../concept-0116-gratis/volgende/bron /tmp/knie && patch -d /tmp/knie -p1 < eerste-knie.patch
```
**Met de patch slaagt `toets_echte_muis.py`: `[muis] GOED` in 5.3.0 en in 4.2.23 (GEZIEN 25 dec).**

## Wat er verandert (alleen in de gratis versie; punt 1 tot 4 en 6 achter `EERSTE_HULP`, punt 5 altijd)
1. `voorbeeld.py`: de knop zet na het laden de cursor op een knie. Nog een keer laden zet het figuur weer op de oude plek, ook na Ctrl + Z.
2. `gewricht.py`: staat de cursor daar nog, dan rekent Place joint alsof je van voren kijkt. Zo maakt het niet uit hoe het beeld staat.
3. `gewricht.py`: mislukt een snede, dan probeert hij het nog twee keer, 0,4 mm hoger en 0,4 mm lager, voor de foutmelding komt. Dit geldt ook voor eigen modellen, behalve als een poging langer dan 15 seconden duurde.
4. `paneel.py`: de tip zegt "The 3D cursor is on a knee.", en stap 5 van First steps past daarbij.

5. `gewricht.py`: het 3D-beeld blijft bewaard tijdens de melding "Working" (de fout hierboven).
6. `gewricht.py`: zitten de benen aan elkaar vast in een kopie van Make watertight met een skelet, dan zegt de melding hoe je ze eerst een stukje opent.

Regel voor de changelog: "Load sample character now puts the 3D cursor on a knee, so your first click on Place joint makes a joint."
Tweede regel: "If the legs of your character touch, Place joint now tells you how to open them first."
## Gemeten (GEZIEN, Linux, echt Blender-venster zonder echte muis: de opdracht achter elke knop)
| Versie | Blender 5.3.0 | Blender 4.2.23 |
|---|---|---|
| 0.1.15 (nagemaakt uit de patch van E44) | tweede klik: 0 delen | 0 delen |
| 0.1.16 van E44 | 0 delen | 0 delen |
| met deze patch | 2 delen, Good fit, 2 STL's | 2 delen, Good fit, 2 STL's |

Ook goed in Edit Mode, met een uitgezet eerder figuur, met een gedraaid figuur, na draaien van het beeld (7 standen) en bij 4 andere combinaties van eenheid en plek. Beeld: `beeld-5.3.png`.
Herkansing, 4.2.23, 80 vaste willekeurige plekken op het voorbeeldfiguur: zonder 79 goed, met 80 goed. Een kleine winst. De eerste gekozen plek (26 mm hoog) mislukte in 4.2 wel; daarom staat de cursor nu op 30 mm.

Eigen figuur, twee knieën, 5.3.0 en 4.2.23: VRoid HairSample_Male (gewone broek) geeft zonder spreiden 0 van 2. Met de stappen uit de nieuwe melding (dijen 10 graden naar buiten) zijn het er 2 van 2 met Good fit. Nagespeeld met een script, niet door een mens. Bij AvatarSample_A (wijde broek) en B (lange jas) hielp 10 of 15 graden niet, 0 of 1 van 2 (alleen 5.3.0, met de voeten teruggedraaid). Bij A zegt Place joint "Good fit" terwijl de snede door beide broekspijpen gaat; dat herstelt deze patch niet, zie PR 1276.

Volledige gratis toets (`e2e/test_achtergrond.py`) op de eindversie: 5.3.0 798 goed en 4 fout, 4.2.23 779 goed en dezelfde 4 fout. Die 4 verwachten nog de oude meldingen van 0.1.15. 0.1.16 zonder deze patch geeft in 5.3.0 precies dezelfde 798 en 4; in 4.2.23 is dat niet los gedraaid. Ze zijn niet aangepast: dat hoort bij de uitgave van 0.1.16.

Keuring door een aparte keurder: eerst nee (6), drie fouten hersteld, daarna ja (8,5). Punt 5 en 6 kwamen daarna: punt 5 kreeg ja (9,5), punt 6 eerst nee om drie kleine punten. Die zijn hersteld en opnieuw gedraaid, niet nog eens apart gekeurd. De 80 plekken zijn gemeten voor dat herstel; de snede zelf is daarna niet veranderd.

## Niet gedaan
Geen mens heeft dit geprobeerd, niets is geprint, de herkansing is niet op eigen modellen gemeten en Pro is niet gedraaid. Of dit verkopen oplevert is onbekend. PR 1276 snijdt in 4.2 ook opnieuw als er iets mist: bij samenvoegen een van de twee kiezen.
