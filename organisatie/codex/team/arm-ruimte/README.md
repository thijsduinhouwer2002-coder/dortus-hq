# D-ARM-RUIMTE: vrijloop van de elleboog op een kopie van kit D (Claude, 17 dec 2026)

**Oordeel: AFGEWEZEN.** De uitsparing haalt 135 graden zonder overlap. Toch voldoet geen variant aan alle eisen: er blijven plekjes met een wand onder 1,2 mm, rechts komen er niet-manifold randen bij en de snede zit in de hoek van het scharnierhuis. Bij twijfel afgewezen.

## Eerst gecontroleerd: loopt dit al?
GEZIEN: in `organisatie/`, `producten/` en `git log` (laatste 15 commits) staat geen werk aan de vrijloop van de elleboog. Wel staan er de meting van Codex en de keuring D-SCHARNIER (`organisatie/codex/droombeelden/controle-d/`). In `producten/blender-gewrichten/ontwerp-1.1.md` staat niets over deze uitsparing.

## Wat er gebeurde
- Bron (GEZIEN): de release-ZIP `AvatarSample_D_free_poseable_figure_30cm.zip`, sha256 `7ffa37f6…a49b`, uitgepakt in `C:/Users/thijs/dortus-lokaal/arm-ruimte-2026-12-17/zip/`. De bovenarmen zijn byte voor byte gelijk aan die van de keuring. Er is niets in `producten/` of in de uitgegeven kit gewijzigd.
- Snijder: de onderarm, gedraaid naar 137 graden om dezelfde as als de keuring (Z, draaipunt van Codex). Die wordt beperkt tot de ring van 19 tot 34 mm van de as. Binnen 19 mm (tong, knokkel, aanslag) blijft alles onaangeroerd. Daarna geldt bovenarm min snijder (Blender 5.3.0, Boolean EXACT). Ik heb drie vormen geprobeerd:
  - `groef`: de onderarm zelf, wat een smalle groef geeft;
  - `breed2.5` en `breed4`: de onderarm 2,5 of 4 keer uitgerekt langs de as, voor flauwere zijkanten;
  - `prisma`: het omhulsel over de hele breedte, een echte afschuining.
- De nieuwe STL's staan alleen lokaal: `C:/Users/thijs/dortus-lokaal/arm-ruimte-2026-12-17/na-<vorm>/parts/`.

## Tabel (GEZIEN, `meet-*.txt`; beste variant `breed2.5`)

| Meting | Links voor | Links na | Rechts voor | Rechts na |
|---|---:|---:|---:|---:|
| Eerste contact (graden, hele delen) | 129,78 | 135,05 | 129,82 | 135,05 |
| Snijdende paren op 130 / 135 graden | 36 / 169 | 0 / 0 | 54 / 286 | 0 / 0 |
| Plek van het eerste contact na de snede | | r 17,3 tot 19,3 mm, niets binnen 6 mm | | r 16,8 tot 19,3 mm, niets binnen 6 mm |
| Punten binnen 18 mm van de as verschoven | | 0,000000 mm | | 0,000000 mm |
| Doorsnede dwars op de arm op 0/4/8/12/16 mm (mm²) | 24,53/25,65/42,11/64,52/269,14 | gelijk | 24,55/25,66/42,13/64,53/269,33 | gelijk |
| Doorsnede op 20/24/28 mm (mm²) | 279,74/317,54/227,92 | 274,68/309,98/227,92 (-1,8%/-2,4%/0) | 279,78/317,55/228,20 | 274,73/310,00/228,20 |
| Doorsnede in het vlak door de as (mm²) | 344,02 | 334,39 | 353,35 | 344,09 |
| Volume (mm³) | 5120,46 | 5047,43 (-73) | 5340,25 | 5270,48 (-70) |
| Diepte van de uitsparing, max (mm) | | 1,86 | | 1,81 |
| Kleinste wand loodrecht op de snede (mm) | | 0,35 (9 van 630 vlakjes onder 1,2) | | 0,38 (3 van 693 onder 1,2) |
| Niet-manifold randen | 3 (r 30) | 3 (gelijk) | 6 (3 op r 25,2 in het contactgebied) | 9 (6 nieuw op r 23,6 tot 23,8) |

Andere varianten (GEZIEN):
- `groef`: de wand op de randen is 0,07 en 0,06 mm, met 45 en 43 vlakjes onder 1,2 mm.
- `breed4`: de kleinste wand is 0,38 en 0,29 mm.
- `prisma`: de doorsnede op 20/24/28 mm daalt 14, 20 en 16 procent en het volume met 562 mm³. Dat verzwakt de arm duidelijk.

## Eis voor de wanddikte
Eis: minstens 1,2 mm. Dat is een GOK met uitleg. Bij een 0,4 mm-spuitmond zijn dat drie printlijnen van 0,4 mm; twee lijnen (0,8 tot 0,9 mm) zijn de gangbare ondergrens van een slicer. Een figuur van 30 cm wordt vastgepakt en gebogen, dus ik neem drie lijnen. Bij hars kan het dunner, maar de kit is niet alleen voor hars.

## Waarom afgewezen
1. **Dunne randen.** Waar de snede de grens op r = 19 mm raakt, blijft een randje van 0,35 tot 0,38 mm over (rond z 246, y 4,9). Het gaat om een klein oppervlak (onder 0,1 mm²). Toch is het onder de eis, en zo'n randje breekt of print slecht.
2. **Rechts niet schoon.** De rechterbovenarm had al 3 niet-manifold randen precies in het contactgebied. Na de boolean zijn het er 6 nieuwe. Waterdicht is daarmee niet aangetoond.
3. **De snede zit in het scharnierhuis.** De beelden laten zien dat het contact niet in rond vlees zit. Het zit in de voorhoek van het hoekige scharnierblok van de bovenarm, op 19 tot 28 mm van de as. De keuring noemde dat "vlees" en dat klopt niet helemaal. De snede neemt aan weerszijden van een spleet een hap uit het blok (de grijze strook tussen twee rode vlakken). Of dat de wangen van het huis verzwakt, kan ik zonder generatorgegevens of print niet uitsluiten.
4. **Geen speling.** Na de snede ligt het eerste contact op 135,05 graden, op 17 tot 19 mm van de as. Tot 136 graden raakt er niets binnen 6 mm van de as. De arm stopt dus op het huis, 0,05 graden na de belofte, zonder enige marge voor printtolerantie.

## Advies (kritisch)
Niet met de hand in de uitgegeven STL snijden. Herstel het in de generator: meet het bereik op de hele delen (scharnier.py rond r. 424 kijkt alleen in een bol) en laat het blok op die plek afschuinen met de wandregels van de generator. Daarna komt een regressietest op deze kit. Tot dan is de eerlijke tekst voor de ellebogen "about 0° to 130°" of een bereik zonder getal; de knieën mogen op 135 blijven.

## Beelden (zelf bekeken)
`beelden/<kant>-<voor|na>-<boven|schuin>.png`:
- de elleboog op 135 graden, met de bovenarm grijs en de onderarm blauw;
- rood is nieuw vlak, of de onderarm die de bovenarm snijdt (bij voor: geel en rood op de hoek);
- `boven` kijkt langs de scharnieras, `schuin` kijkt van voren.

## Commando's
```sh
B="C:/Users/thijs/Tools/blender/blender-5.3.0-windows-x64/blender.exe"; W=C:/Users/thijs/dortus-lokaal/arm-ruimte-2026-12-17
"$B" -b --factory-startup --python-exit-code 1 -P maak.py -- $W/zip/parts $W/na-breed2.5/parts 137 19 breed2.5   # 15 s
"$B" -b --factory-startup --python-exit-code 1 -P meet.py -- $W/zip/parts $W/na-breed2.5/parts                   # 40 s
"$B" -b --factory-startup -P dun.py  -- $W/zip/parts $W/na-breed2.5/parts                                       # plek van de dunne randen, contact op 135,1 tot 136
"$B" -b --factory-startup --python-exit-code 1 -P beeld.py -- $W/zip/parts $W/na-breed2.5/parts beelden
```
Beperking: dit is een digitale proef op een ruwe STL. Er is geen print gemaakt en de breuksterkte is niet gemeten. De wanddikte is gemeten met één straal per vlakje, loodrecht naar binnen.
