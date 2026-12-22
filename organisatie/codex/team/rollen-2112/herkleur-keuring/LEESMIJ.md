# Keuring van een herkleurde avatar (N5, 22 dec 2026)

Onafhankelijk van de bouwer: de scripts lezen alleen het bestand vóór en het bestand ná. Nodig: Python met numpy en Pillow.
**De bouwer past deze map niet aan.** Klopt een grens niet, meld het dan aan de hoofdchat.

## PNG (eerste proef: FBX met losse PNG's)
```
python -B -I keur_png.py VOOR.png NA.png --kleur "#F082B4" --masker MASKER.png
python -B -I keur_png.py VOORMAP NAMAP --gekozen trui.png --kleur "#F082B4" --masker MASKER.png
```
Masker: wit is gekozen, zelfde maat als de PNG. Maak het zelf, niet met het gereedschap van de bouwer. Zonder masker telt het hele zichtbare beeld als gekozen.

| Controle | Afgekeurd als |
|---|---|
| Naam, afmeting, kleurdiepte, alfakanaal, kleurprofiel | iets anders is |
| Alfa | één pixel verschilt |
| Buiten het gebied | één pixel verschilt, ook onder doorzichtige pixels |
| Kleurrand | meer dan 5% van de grenspixels nog naar de oude kleur wijst |
| Gekozen kleur | gemiddelde van het gebied meer dan 15 afwijkt in kleur, 12 graden in tint of 15 in licht (Lab) |
| Schaduw en plooien | volgorde van licht en donker onder 0,90, plooien onder 0,80, contrast buiten 0,35 tot 3 keer, of 5% extra zwart of wit |
| Map | een bestand weg, nieuw, hernoemd of (behalve de gekozen PNG) een byte anders is, ook de FBX |

## VRM (0.x en 1.0)
```
python -B -I keur_vrm.py VOOR.vrm NA.vrm --materiaal 15 [--masker MASKER.png]
```
Vergelijkt container, knopen, huid, gewichten, botten, uitdrukkingen, veerbotten, materiaalvelden, animaties en licentie. Alleen de kleurtextuur van het gekozen materiaal mag anders. Het gebied berekent het script zelf uit de vlakken van dat materiaal.

Uitgang van beide: 0 goed, 1 afgekeurd, 2 niet te lezen. `--json UIT.json` schrijft de uitslag weg. "LET OP" keurt niet af, maar moet iemand bekijken.

## De scripts zelf toetsen
`python -B -I toets_png.py AvatarSample_D.vrm` en `python -B -I toets.py AvatarSample_D.vrm Seed-san.vrm --mat1 0`. Elk duurt enkele minuten. Uitslag staat in `uitslag.txt`.
Avatars staan niet in de repo: [AvatarSample_D](https://opengameart.org/sites/default/files/avatarsample_d_0.zip) (CC0) en [Seed-san](https://github.com/vrm-c/vrm-specification/tree/master/samples/Seed-san) (VRM 1.0).

## Wat dit niet ziet
- **De grenzen voor kleur, rand en plooien zijn een GOK**, geijkt op deze toetsen. Kijk altijd ook zelf naar het beeld.
- Of de FBX in Unity of Blender goed laadt. De FBX zelf wordt alleen byte voor byte vergeleken.
- 16 bit PNG's: pixels alleen op de bovenste 8 bit.
- Een te krap of verkeerd masker, als de ondergrond bijna dezelfde kleur heeft.
- **De vaste schaduwkleur.** Bij AvatarSample_D is die van het haar paarsblauw (0,25 0,21 0,44). Roze haar houdt dus een paarsblauwe schaduwkant, want dat veld mag niet veranderen. Het script meldt dat, een mens beslist.
