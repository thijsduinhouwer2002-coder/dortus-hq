# Zwaardfilms uit de echte STL's (F17, wo 23 dec 2026)
Staande filmpjes, 1080 x 1920, 30 beelden per seconde, zonder stem. **Nog nooit in Blender gedraaid:** gecontroleerd zijn de syntax, het rekenwerk, een grove schets (daarin zijn de letters altijd zichtbaar en zonder eigen kleur) en een droogloop met een nagemaakte Blender. Licht, kleur en rekentijd weten we pas na de proef.

| Film | Duur | Wat | Tekst |
|---|---|---|---|
| 1 | 9,0 s | EMMA groeit letter voor letter op de riddergreep, zwiep, zwaard schiet uit, terug naar de naam; het einde sluit aan op het begin | Type a name. Get a sword. |
| 2 | 11,8 s | acht grepen, telkens dezelfde beweging van 1,3 s, dan alle acht met nummer | Which one is yours? |
| 3 | 8,0 s | wortel ligt op tafel, springt op, schiet uit, vliegt weg en valt weer op tafel | This carrot is hiding something |

## Opdrachten (Git Bash, vanuit de repomap)
```bash
F=producten/flick-maker/film/film.sh
bash $F kijk 1          # geen Blender: controle en schets, 1 tot 3 min
bash $F proef alles     # 10 beelden per film, halve maat, Eevee
bash $F vol 1           # een hele film met keuring en mp4
TOT=07:00 bash $F nacht # alle drie; wacht op een andere Blender en stopt netjes om 07:00
bash $F montage 1       # alleen tekst en mp4 opnieuw
```
Uitvoer: `dortus-uitgaven/flick-film/`. Eerst `film<nr>-<code>-proef/blad.jpg` bekijken, daarna de mp4 op gewone snelheid. Afgebroken? Zelfde regel nog eens. Verandert de kern, de beweging of het licht, dan begint hij vanzelf in een nieuwe map.

**Rekentijd (GOK, op grond van 3,9 s per beeld bij de plankfilm, GEZIEN in dat log):** delen 5 tot 10 min voor alles, eenmalig. Proef 2 tot 4 min per film. Vol: 270, 354 en 240 beelden, dus 20, 28 en 18 min, samen ruim een uur; reken op twee uur, want 65, 170 en 67 beelden krijgen bewegingsvaagheid en die zijn trager. Na de eerste beelden staat de echte tijd in `log/`.

**Te donker of licht?** De proef noemt een waarde: `EXPO=0.4 bash $F proef 1`. Geef dezelfde waarde mee bij `vol`. Ook: `VAAG=0` (sneller), `SAMPLES=16`, `MUZIEK=<rechtenvrij bestand>` (zonder is de film stil; geen nagemaakt klikgeluid).

## Wat hij zelf tegenhoudt
Vooraf: meer dan 6 woorden, langer dan 12 s, leeg eerste beeld, geen beweging in de eerste seconde, koker verder dan de vaste stop, zwaard of naam buiten beeld, tekst over het zwaard, letters lager dan 16 beeldpunten op 360 breed, einde dat niet op het begin aansluit. Na het renderen: lege of zwarte beelden en een naam die te weinig afsteekt. Gemeten bij de naambeelden: film 1 letters 30, film 2 letters 23 tot 28 beeldpunten hoog. **Helemaal uitgeschoven is dat 8 of 9: dan is de naam niet te lezen**, daarom staat hij eerst groot in beeld.

## Voor het plaatsen
- **De naam heeft in de film een eigen kleur, de STL nog niet** (zie `../STAND.md`). Klopt dat op de dag van plaatsen nog niet, zet dan in `films.json` `letter` gelijk aan `kleur` en doe de proef opnieuw; of de naam dan genoeg afsteekt, zegt de keuring.
- **De wortel zit nog niet in het programma.** De kokers komen uit de echte kern met de omtrek uit `../vormen/wortel.js`; het loof is een platte vorm die nog nergens aan vastzit. Film 3 pas plaatsen als de wortel te kiezen is.
- In film 1 groeien de letters alleen in beeld; de eindstand is de echte greep. De kokers natrillen een halve graad, een GOK voor de speling.
- "3D render" staat in elk beeld. Zet ook in de beschrijving: "3D render, not a photo of a print".

## Een film erbij
Nieuw blok in `films.json` met `regie`: `naam` (een greep), `acht` (vier tot acht grepen) of `ding` (`wortel`, `potlood`, `paraplu`), en het nummer toevoegen in `film.sh`. Potlood en paraplu staan klaar in de lijst, maar zijn niet doorgerekend.

`delen.mjs` maakt de losse STL's, `beweging.py` alle standen en de camera, `flick_film.py` is Blender, `controle.py` keurt, `montage.py` zet tekst en maakt de mp4. `film.sh` gebruikt hetzelfde blender-slot als de andere scripts. Blijft het slot liggen na een stroomstoring, haal het dan alleen weg als er zeker geen Blender draait.
