# SCHOEN-BOT: fout per bot aan schoen en enkelnaad (VRoid D, E, F)

Opdracht van Codex, 17 dec. Niets in `producten/` gewijzigd, niets geplaatst.

## Eén commando (uit deze map)
```
"C:/Users/thijs/Tools/blender/blender-5.3.0-windows-x64/blender.exe" -b --factory-startup -P schoen_bot.py -- C:/Users/thijs/Projects/dortus-uitgaven/click-bind-modellen/D.glb uit head head
```
Eén binding per model, daarna alle varianten op dezelfde gewichten. Duur GEZIEN: ongeveer 1,5 min per model.
Met `patchtest head` vervangen door `patchtest patch` draait de echte binding met `schoen-los.patch` erin.

- Click Bind: `head/click_bind` = schone versie uit git (`git archive HEAD`, commit 77a709350b). Gebruikt voor alles.
  Controle: `lokaal/click_bind` (de ongecommitte wijzigingen in producten, niet van mij) gaf op D precies dezelfde getallen (`uit/ronde2`, eerste ronde `D-lokaal.json`).
- Pose vast, als TEAM-BIND-SCHOEN: rechter dij 60 graden naar voren, rechter knie 85 graden naar achteren.
- Sets uit de eigen VRoid-gewichten: schoen = voet+tenen >= 0,5; enkel = onderbeen >= 0,5 en geen schoen (kous tot de knie);
  been_r/been_l = hele beenketen >= 0,5; alles = elk punt. Rek = randverlenging in % van rust (max en p99);
  afw = verplaatsing t.o.v. de eigen gewichten in % van de modelhoogte (max en p95).

## 1. Diagnose per bot (GEZIEN, `uit/*-head.json`, "diagnose")
Gemiddeld Click Bind-gewicht op de schoenpunten van het gebogen been:

| model | voet+tenen R | onderbeen R | ander been | wortel (Root/Global/Position) | schoenpunten met ander been > 0,01 |
|---|---|---|---|---|---|
| D | 0,889 | 0 | 0,0035 | 0,108 | 16 van 480 (max 0,237) |
| E | 0,859 | 0 | 0 | 0,141 | 0 van 709 |
| F | 0,818 | 0 | 0 | 0,182 | 0 van 709 |

Enkelpunten: ander been 0 op alle drie; wortel 0,047 / 0,033 / 0,055.

**Hypothese weerlegd.** Het is niet het andere been. De schoen hangt voor 11 tot 18% aan de wortelbotten
(Root, Global, Position). Die liggen op de vloer en bewegen niet mee, dus de zool blijft op de vloer staan,
naast de staande schoen. Dat leek op "naar de andere schoen getrokken". Heat weighting geeft de zool aan de
wortel omdat die het dichtstbij ligt.

## 2. Uitslag per variant (GEZIEN, rek max/p99 in %, afw max/p95 in % hoogte)
| model | variant | schoen rek | enkel rek | been_r rek | been_l rek | alles rek | schoen afw | enkel afw |
|---|---|---|---|---|---|---|---|---|
| D | eigen VRoid | 0/0 | 46/23 | 199/48 | 46/0 | 320/2,8 | 0 | 0 |
| D | huidig 0.2.3 | 322/172 | 139/120 | 322/160 | 95/10 | 509/27 | 7,0/6,1 | 4,9/3,6 |
| D | stijf (voeten-stijf.patch) | 0/0 | **139/120** | 321/110 | 95/0 | 509/12 | 0/0 | 4,3/2,1 |
| D | gericht (ander been weg) | 206/160 | 139/120 | 212/147 | 95/0 | **815**/26 | 7,0/6,1 | 4,9/3,6 |
| D | **schoen-los (wortel weg onder knie + stijf)** | 0/0 | 0,7/0,1 | 321/101 | 95/0 | 509/9,5 | 0/0 | 1,9/0,6 |
| E | eigen VRoid | 0/0 | 33/16 | 90/34 | 53/0,5 | 126/3,5 | 0 | 0 |
| E | huidig 0.2.3 | 574/210 | 104/90 | 574/184 | 268/1,7 | 574/44 | 10,0/6,9 | 3,2/2,1 |
| E | stijf | **1401/625** | 104/90 | 1401/353 | 268/1,7 | 1401/16 | 10,0/0 | 3,0/1,4 |
| E | gericht | 574/210 | 104/90 | 574/184 | 268/2,3 | 574/44 | 10,0/6,9 | 3,2/2,1 |
| E | **schoen-los** | 0/0 | 0,9/0 | 223/81 | 268/1,7 | 513/10 | 0/0 | 1,9/0,5 |
| F | eigen VRoid | 0/0 | 41/21 | 78/35 | 57/0 | 113/3,5 | 0 | 0 |
| F | huidig 0.2.3 | 646/233 | 148/122 | 646/215 | 42/0 | 646/46 | 11,6/8,3 | 5,2/3,7 |
| F | stijf | **1793/781** | **544**/136 | 1793/615 | 42/0 | 1793/17 | 11,6/8,3 | 5,2/2,2 |
| F | gericht | 646/233 | 148/122 | 646/215 | 42/0 | 646/46 | 11,6/8,3 | 5,2/3,7 |
| F | **schoen-los** | 0/0 | 0,7/0 | 246/71 | 42/0 | 301/9,1 | 0/0 | 1,8/0,5 |

De schoen-los-regels komen uit de echte binding met de patch erin (`uit/*-patch.json`) en zijn gelijk aan
de nabewerking (`knie_stijf` in `uit/*-head.json`). Tussenvarianten die ik verwierp staan ook in de json:
`wortel` (overal wortel weg: nieuwe rek bij het kruis, D been_l 95 naar 283, E 268 naar 330) en in `uit/ronde2`
een zachte variant op gewicht (zool bleef scheuren: zool hangt juist vooral aan de wortel).

Beelden (zelf bekeken): `uit/D-vergelijk.png`, `uit/E-vergelijk.png`, `uit/F-vergelijk.png`
(links naar rechts: eigen, huidig, stijf, gericht, schoen-los). Huidig en gericht: zool blijft op de vloer
naast de staande schoen, schoen scheurt open. Stijf: schoen heel op D, maar naad boven de schoen op D, E en F,
en op E en F scheurt de zool alsnog. Schoen-los: schoen en enkel heel op alle drie, geen nieuwe naad.

## 3. Oordeel
- **Gericht (ander been weg): verworpen.** Bijna geen effect (E en F: 0 punten met ander-beengewicht op de schoen)
  en op D een nieuwe scheur in het kruis: alles-rek max 509 naar 815%. `benen-los.patch` alleen ter vastlegging.
- **Stijf (voeten-stijf.patch): verworpen.** Op E en F veel slechter (schoenrek 574 naar 1401%, 646 naar 1793%), enkelnaad blijft.
- **Schoen-los: aanvaard voor de volgende stap** (productbouwer, met keuring). Op D, E en F is geen enkele maat
  slechter dan 0.2.3: schoenrek naar 0, enkelrek naar onder 1%, been_l gelijk, alles-rek gelijk of lager, afwijking lager.
  `schoen-los.patch` (tegen HEAD `producten/bind-to-rig/click_bind/kern.py`, `git apply --check --ignore-whitespace` slaagt).

## Grenzen (eerlijk)
- Gemeten op drie VRoid-modellen in één pose. Niet op Knight, Mixamo of andere rigs: daar heet de wortel anders of
  bestaat niet (dan valt het wortel-deel weg en blijft alleen voeten stijf over, en dat was op E en F juist slecht). Eerst ook Knight en Mixamo draaien
  voor het product in gaat.
- De grote rek die overblijft (D been_r 321% op 0,72 m, E 223%, F 246%) zit bij knie, dij en rok, niet aan de schoen.
  Die stond er bij 0.2.3 ook; het is een ander probleem.
- Werkt op wereldhoogte (knie tot halverwege de dij): een model dat niet rechtop staat bij het binden valt buiten de proef.
