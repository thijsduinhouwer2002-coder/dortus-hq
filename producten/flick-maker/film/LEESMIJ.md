# Zwaardfilms uit de echte STL's (F17, wo 23 dec 2026)
Staande filmpjes, 1080 x 1920, 30 beelden per seconde, zonder stem. Films 1 tot 3 zijn op 23 dec als proef in Blender gedraaid (10 beelden). **Films 4 en 5 en het herstelde eindbeeld van film 2 nog niet:** daarvan zijn alleen het rekenwerk, een grove schets en een droogloop met een nagemaakte Blender gedaan.

| Film | Duur | Wat | Tekst |
|---|---|---|---|
| 1 | 9,0 s | EMMA groeit letter voor letter op de riddergreep, zwiep, zwaard schiet uit, terug naar de naam; het einde sluit aan op het begin | Type a name. Get a sword. |
| 2 | 11,8 s | acht grepen, telkens dezelfde beweging van 1,3 s, dan alle acht met nummer | Which one is yours? |
| 3 | 8,0 s | wortel ligt op tafel, springt op, schiet uit, vliegt weg en valt weer op tafel | This carrot is hiding something |

| **4** | 9,0 s | **de roos:** vaasje dicht op een tafeltje, EMMA groeit in rood, knikje, de roos schiet omhoog terwijl het vaasje opwipt en weer landt, wiebelt na, zakt weer in; het einde sluit aan op het begin | Type a name. / One flick and it shoots up. |
| 5 | 9,0 s | dezelfde beweging met BE MINE eronder, roze decor, voor Valentijn | Type a name. / A rose that never wilts. |

De roos komt van de tak `origin/printprogramma` (`speelgoed/roos`): `delen.mjs` zet een kopie in de werkmap en verandert niets aan de tak. Kleuren zijn de set Classic red uit het programma. De roos wordt nog vaak aangepast: eerst `git fetch origin`, dan pakt hij de nieuwste; bij het rekenen meldt hij welke versie dat is. Staat `speelgoed/roos` later gewoon naast deze map, dan pakt hij die.

## Opdrachten (Git Bash, vanuit de repomap)
```bash
F=producten/flick-maker/film/film.sh
bash $F kijk 1          # geen Blender: controle en schets, 1 tot 3 min
bash $F proef alles     # 10 beelden per film, halve maat, Eevee
bash $F vol 1           # een hele film met keuring en mp4
TOT=07:00 bash $F nacht # alle vijf, de rozen eerst; wacht op een andere Blender en stopt netjes om 07:00
bash $F montage 1       # alleen tekst en mp4 opnieuw
```
Uitvoer: `dortus-uitgaven/flick-film/`. Eerst `film<nr>-<code>-proef/blad.jpg` bekijken, daarna de mp4 op gewone snelheid. Afgebroken? Zelfde regel nog eens. Verandert de kern, de beweging of het licht, dan begint hij vanzelf in een nieuwe map.

**Rekentijd.** GEZIEN in de proef: 1,8 tot 2,1 s per beeld op halve maat, 1 tot 4 min per film met de delen erbij. Vol is vier keer zoveel beeldpunten: reken op 4 tot 8 s per beeld, dus 20 tot 45 min per film (GOK), alle vijf samen 2 tot 4 uur. De roos kost de eerste keer 1 tot 3 min extra per film voor de delen. Na de eerste beelden staat de echte tijd in `log/`.

**Te donker of licht?** De proef noemt een waarde: `EXPO=0.4 bash $F proef 1`. Geef dezelfde waarde mee bij `vol`. Ook: `VAAG=0` (sneller), `SAMPLES=16`, `MUZIEK=<rechtenvrij bestand>` (zonder is de film stil; geen nagemaakt klikgeluid).

## Wat hij zelf tegenhoudt
Vooraf: meer dan 6 woorden tegelijk in beeld, iets onder het tafelblad, langer dan 12 s, leeg eerste beeld, geen beweging in de eerste seconde, koker verder dan de vaste stop, zwaard of naam buiten beeld, tekst over het zwaard, letters lager dan 16 beeldpunten op 360 breed, einde dat niet op het begin aansluit. Na het renderen: lege of zwarte beelden en een naam die te weinig afsteekt. Gemeten bij de naambeelden: film 1 letters 30, film 2 letters 23 tot 28, film 4 en 5 rond 45 tot 49 beeldpunten hoog. **Helemaal uitgeschoven is dat 8 of 9 bij het zwaard en 16 tot 18 bij de roos: dan is de naam bij het zwaard niet te lezen**, daarom staat hij eerst groot in beeld.

## Voor het plaatsen
- **De naam heeft in de film een eigen kleur, de STL is een stuk in een kleur** (geldt voor films 1, 2, 4 en 5). Zo maak je dat na: met een meerkleurenprinter, door de letters in het printprogramma te kleuren, of met een verfstift. Een gewone filamentwissel per laag werkt hier niet: de letters lopen over veel lagen, dus dan krijgt de hele greep of vaas banen. Losse letters maken we nog niet. Zet in de beschrijving: "Name shown in a second color: needs a multi-color printer or a paint pen." Liever niet? Zet in `films.json` `letter` gelijk aan `kleur` en doe de proef opnieuw.
- **Dicht staat de roos zoals in het programma:** de binnenste buizen rusten 10,2 mm hoger op de dop, daardoor blijven bloem en blaadjes vrij van de vaasrand (berekend). `delen.mjs` rekent dit elke keer na en meldt het als het niet meer past.
- De roos zakt in de film vanzelf weer in; in het echt duw je hem terug.
- **De wortel zit nog niet in het programma.** De kokers komen uit de echte kern met de omtrek uit `../vormen/wortel.js`; het loof is een platte vorm die nog nergens aan vastzit. Film 3 pas plaatsen als de wortel te kiezen is.
- In film 1 groeien de letters alleen in beeld; de eindstand is de echte greep. De kokers natrillen een halve graad, een GOK voor de speling.
- "3D render" staat in elk beeld. Zet ook in de beschrijving: "3D render, not a photo of a print".

## Een film erbij
Nieuw blok in `films.json` met `regie`: `naam` (een greep), `acht` (vier tot acht grepen), `roos` (`"roos": true`, `naam` en eventueel `onder`) of `ding` (`wortel`, `potlood`, `paraplu`), en het nummer toevoegen in `film.sh`. Potlood en paraplu staan klaar in de lijst, maar zijn niet doorgerekend.

`delen.mjs` maakt de losse STL's, `beweging.py` alle standen en de camera, `flick_film.py` is Blender, `controle.py` keurt, `montage.py` zet tekst en maakt de mp4. `film.sh` gebruikt hetzelfde blender-slot als de andere scripts. Blijft het slot liggen na een stroomstoring, haal het dan alleen weg als er zeker geen Blender draait.
