# M22 · Scheurt de VRoid-schoen door een vloerbot? · wo 23 dec 2026
**Uitslag: de proef staat klaar, in Blender is hij nog niet gedraaid.** De eerste helft van het vermoeden was al gemeten: op 17 dec hing de schoen bij VRoid D, E en F voor 11, 14 en 18% aan Root, Global en Position (GEZIEN door [SCHOEN-BOT](../schoen-bot/README.md)). Open is of overslaan vóór het binden de scheur weghaalt zonder iets anders stuk te maken.

**Let op, dit is eerder misgegaan.** Hetzelfde gewicht achteraf weghalen gaf op 17 dec nieuwe rek aan het staande been: D 95 naar 283%, E 268 naar 330%. De latere `kort`-correctie is [afgekeurd](../schoen-kort/uitslag.md), omdat de dij bij stappen 21 tot 28 punten slechter werd. Deze proef meet daarom ook kruis, dij en staand been, in stap, zijstap en hurk. Nieuw is dat Blender de gewichten nu uitrekent zonder die botten.

## De wijziging ([vloerketen.patch](m22-schoen-2312/vloerketen.patch), alleen `hulp.py`, 10 regels, schakelaar standaard uit)
Onder een overgeslagen vloerwortel slaat hij ook het volgende bot over als dat (1) op de vloer begint en (2) meer dan de helft van alle botten draagt. Regel 2 is nodig: bij RobotExpressive hangt `Foot.L` op de vloer aan de wortel. De regel van M15 ("hele keten vloerbotten") kan die voet meenemen.

## Draaien (Git Bash, geen andere Blender open)
```bash
cd /c/Users/thijs/Projects/dortus-hq/organisatie/codex/team/rollen-2112/m22-schoen-2312
bash draai.sh 5.3.0
bash draai.sh 4.2.23 D.glb E.glb F.glb Knight.glb mix/Xbot.glb
HEUR=BLENDER bash draai.sh 5.3.0      # alleen na een JA: de standaardimport van Blender
```
- **Figuren:** D, E, F, Knight (KayKit), Xbot en Michelle (Mixamo-skelet) en Fox. Buiten VRoid verandert de lijst alleen bij Fox; dat is dus de spannendste controle.
- **Duur (GOK):** ongeveer 15 minuten in 5.3 en 12 in 4.2. Een vergelijkbare proef met drie bindingen duurde ongeveer 3 minuten per VRoid (GEZIEN 17 dec).
- **Uitvoer:** `uit-<versie>-<tijd>/` met per figuur een json, een log en `<figuur>-schoen-knie.png`. Kolommen: eigen gewichten, voor, na. Rijen: knie en schoen, per been.

## Ja of nee (`oordeel.py`, draait vanzelf; grenzen liggen vast voor de eerste run)
**Vermoeden BEWEZEN** als op D, E en F het vloergewicht op de schoen van minstens 5% naar 0 gaat en de grootste schoenrek minstens 80% daalt. Daalt die minder dan 50%: WEERLEGD.

**Wijziging JA** alleen als alles klopt (exitcode 0; 1 = NEE, 2 = niet compleet):
1. D, E, F: vloerbotten 0 gewicht, rek in schoen, naad en enkel hooguit 10% (of het maximum van de maker), schoen hooguit 5% van de hoogte van zijn plek.
2. Elk figuur: geen leeg punt erbij, geen extra waarschuwing, rek in de posecontrole niet meer dan 0,1 punt hoger.
3. Elk figuur, elke pose: geen enkele zichtbare rand meer dan 20 punten slechter. Per lichaamsdeel hooguit 5 punten op de grootste rek en 0,5% van de hoogte op de grootste afwijking.
4. Zelfde bottenlijst (Knight, Xbot, Michelle): gewichten gelijk, op de ruis na. Elk figuur wordt daarvoor twee keer zonder wijziging gebonden.
5. Daarna zelf de drie VRoid-beelden bekijken. Een zichtbare scheur is alsnog NEE.

Kleine verslechteringen binnen die speling staan als "randen slechter" in de uitslag. Lees die ook.

## Getest zonder Blender (GEZIEN)
- `python -X utf8 test_zonder_blender.py`: 0 fout, met de Python van Blender 5.3 en 4.2. Alleen `hulp.py` wijkt af van de zip van 0.2.3. Uit de skeletten van 21 modellen: extra overgeslagen bij D, E en F `Global` en `Position`, bij Fox `b_Root_00`, bij de andere 17 niets.
- De hele meetgang is droog gedraaid met een nagemaakte Blender en verzonnen punten: json en oordeel sluiten op elkaar aan.
- **Niet getest:** het binden zelf, de echte poses en de beelden.

## Daarna
- **JA:** dezelfde regels in `hulp.py` van 0.2.4 (die code is gelijk aan 0.2.3) als 0.2.5, dan `breedte.sh` op alle figuren. Pas dan mag "The shoe still tore" van de pagina.
- **NEE door kruis of dij:** het vermoeden kan dan nog steeds bewezen zijn. Dan niet uitbrengen en de zin laten staan.
