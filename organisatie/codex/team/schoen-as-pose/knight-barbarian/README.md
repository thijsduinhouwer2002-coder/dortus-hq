# SCHOEN-AS-POSE: Knight en Barbarian FBX, voet en enkel bij een diepe kniebuiging

Opdracht van Codex, 17 dec. Niets in `producten/` gewijzigd, niets geplaatst. Blender 5.3.0, Click Bind 0.2.3 (HEAD 58add6dcaa).

## Herhalen (één commando per model)
Werkmap met `los/click_bind` (HEAD plus [schoen-los.patch](../../schoen-bot/schoen-los.patch)) en `as/click_bind`
(idem plus [as.patch](../../../click-bind/schoen-as/as.patch)); kern.py op LF, schoen-los met `patch -p4`, as met `patch -p1`.
```
blender -b --factory-startup --python-exit-code 1 -P schoen_as_pose.py -- Knight.glb uit <werkmap>
```
(zelfde met `Barbarian.fbx`; duur GEZIEN ongeveer 1 minuut per model.)

## Hoe
- Eén echte binding met schoen-los. De stap `kern.schoen_los` is omwikkeld: de invoer is precies wat 0.2.3 ongewijzigd schrijft
  (**v1**), de uitvoer is **v2** (schoen-los), en op dezelfde invoer draait ook `schoen_los` uit de as-kern (**v3**).
  Controle GEZIEN: geschreven gewichten gelijk aan v2 (max verschil 0,0).
- Referentie: de eigen huidgewichten van beide modellen (KayKit-rig: root, hips, upperleg, lowerleg, foot, toes).
- Sets uit die eigen gewichten, per gebogen kant: voet = foot+toes >= 0,5; enkel = lowerleg >= 0,5 en geen voet;
  grens = randen met één punt in voet en één in enkel; been = hele beenketen >= 0,5; alles.
- Pose per kant apart: dij 60 graden naar voren, knie 85 graden naar achteren. Buigrichting GEZIEN in de json: enkel komt
  0,086 m achter de knie (`knie_buigt_naar_achteren: true`, beide kanten, beide modellen).
- Maten: rek = randverlenging in % van rust (max/p99); afw = verplaatsing t.o.v. eigen gewichten in % modelhoogte (max/p95);
  naad = opening tussen punten die in rust samenvallen (Knight 2014 paren, Barbarian 0).

## Uitslag (GEZIEN, rek max/p99 in %, afw max in % hoogte)
| model | kant | variant | voet rek | enkel rek | grens rek | been rek | alles rek | voet afw | naad max |
|---|---|---|---|---|---|---|---|---|---|
| Knight | R | eigen | 32,3/9,3 | 46,9/46,0 | 23,9/23,8 | 77,6/44,2 | 77,6/17,0 | 0 | 0 |
| Knight | R | v1 0.2.3 | 21,5/11,5 | 42,8/42,5 | 19,0/18,9 | 43,0/42,5 | 43,0/13,9 | 0,29 | 0 |
| Knight | R | v2 schoen-los | 3,5/0 | 42,8/42,5 | **34,5/34,0** | **123,4**/43,1 | **123,4**/15,5 | **0,72** | 0 |
| Knight | R | v3 + as | gelijk aan v2 | | | | | | |
| Knight | L | v1 | 21,2/11,4 | 42,7/42,4 | 19,0/18,9 | 42,9/42,3 | 42,9/13,9 | 0,28 | 0 |
| Knight | L | v2 = v3 | 3,3/0 | 42,7/42,4 | **34,4/34,0** | **123,2**/43,0 | **123,2**/15,6 | **0,72** | 0 |
| Barbarian | R | eigen | 0/0 | 31,3/29,2 | 26,2/26,1 | 69,9/32,1 | 69,9/10,1 | 0 | geen paren |
| Barbarian | R | v1 | 6,9/5,1 | 22,7/20,3 | 21,0/20,9 | 44,2/26,3 | 44,2/8,4 | 0,33 | |
| Barbarian | R | v2 = v3 | 1,1/0,5 | 22,7/20,3 | **33,9/33,7** | 44,2/31,7 | 44,2/8,4 | 0,07 | |
| Barbarian | L | v1 | 6,5/4,9 | 22,1/21,4 | 21,0/20,9 | 52,0/28,5 | 52,0/7,7 | 0,36 | |
| Barbarian | L | v2 = v3 | 0,7/0,3 | 22,1/21,4 | **35,1/35,0** | 52,0/33,8 | 52,0/7,7 | 0,05 | |

Punten met meer dan 1% gewichtsverschil (GEZIEN, halve som van absolute verschillen): v1 tegen v2 Knight 82 (max 0,076),
Barbarian 13 (max 0,034), gelijk aan de meting van Codex. v2 tegen v3: 0 op beide (max 0,0). Op de voetpunten zit 0,0 wortelgewicht
in v1: de wortelstap doet hier niets, alleen "voeten stijf" werkt (gemiddeld dij-gewicht op de voetpunten weg: Knight 1,2%, Barbarian 0,2%).

Beelden (zelf bekeken): [Knight](Knight-vergelijk.png), [Barbarian](Barbarian-vergelijk.png); kolommen eigen, v1, v2, v3;
boven rechts gebogen, onder links; gebogen been oranje.

## Oordeel
- **Knight: v2 en v3 afgewezen.** Nieuwe rekpiek boven de schoen: grootste rek in het been van 43,0 naar 123,4% (R) en 42,9 naar 123,2% (L),
  op rusthoogte 0,176 m, net boven de voet (foot begint op 0,145 m). Grensrek voet/enkel 19,0 naar 34,5%, verder dan de eigen gewichten (23,9).
  Voetafwijking t.o.v. eigen gewichten slechter: 0,29 naar 0,72% hoogte. Dat is precies de waarschuwing van SCHOEN-BOT: zonder wortel
  blijft alleen voeten stijf over, en dat maakt een naad boven de schoen.
- **Barbarian: v2 en v3 afgewezen, minder zwaar.** Voet zelf beter (rek 6,9 naar 1,1%, afw 0,33 naar 0,07%), maar de grensrek voet/enkel
  stijgt van 21,0 naar 33,9% (R) en 21,0 naar 35,1% (L), boven de eigen gewichten (26,2 en 28,2). De knik verhuist naar de enkelrand.
  Geen nieuwe scheur in de zin van een open naad (geen samenvallende punten om te meten), wel een scherpere vouw.
- **as.patch:** op deze twee rigs geen enkel verschil met schoen-los (0 punten), dus geen eigen effect te beoordelen; ook geen schade.
- Advies: schoen-los niet op rigs zonder wortelgewicht op de voet laten werken (of het stijf-deel alleen toepassen als het wortel-deel
  echt iets weghaalt). Niet getest, GOK.

## Grenzen (eerlijk)
- Eén pose, rechtop gebonden. Rek is een randmaat: een vouw van 34% is niet per se zichtbaar; in de beelden (360 px per vak, low-poly)
  is het verschil tussen v1 en v2 met het oog nauwelijks te zien. Ik heb de 123%-rand niet apart van dichtbij gerenderd.
- Barbarian FBX heeft geen samenvallende punten, dus naad is daar niet te meten; Knight heeft er 2014 en die bleven dicht (0).
- Het KayKit-rig heeft IK- en controlebotten die als vervormend gelden; Click Bind gaf ze hier op de voetpunten 0 gewicht.
