# NK Auto IK (gratis Blender-add-on: armen en benen vinden en IK erop zetten)

Afkijker, ma 30 nov 2026 ±12:50 NL, issue #20. Waarom deze: Figure from rig van Click Joints Pro leest de rig alleen aan de botnamen. NK Auto IK doet hetzelfde soort werk (armen en benen in een rig vinden) en valt terug op de vorm van het skelet als de namen niets zeggen. Vraag: wat krijgt een koper bij ons met een rig die hij zelf extrudeerde en nooit hernoemde?

## Feiten (curl, GEZIEN 30 nov ±12:30)
- Zip 1.0.0 van https://extensions.blender.org/add-ons/nk-auto-ik/ (sha256 cbeb592fd7913d9c..., 13,6 kB), Blender 4.5 en nieuwer, maker nk-11. Eén bestand `__init__.py` van 1.013 regels plus README. Niets uitgevoerd in Blender, alleen gelezen.
- Licentie **GPL-3.0-or-later** (manifest).
- **2.404 downloads in een maand** (gepubliceerd 29 okt 2026), 1 review, 5,0 ("perfect", Zohreh-Eskandari). Klein maar snel voor een gratis rig-hulp van een onbekende maker; minder bewezen dan MPFB (356.067) of CloudRig.
- Tags: Rigging, Animation.

## Wat ze slim doen (bestand en regels)
1. **Namen in stukjes knippen in plaats van hele namen vergelijken.** `_TOKEN_RE` (r. 34) knipt op hoofdletters, cijfers en tekens: `upperarm01.L` wordt `upperarm`, `01`, `l`; `lShin` wordt `l`, `shin`; `Thigh_L` wordt `thigh`, `l`. Daarna telt alleen of een stukje in een set staat (`ARM_TOKENS`, `LEG_TOKENS`, r. 36 tot 39). Zo vallen MPFB-namen (ons #625) vanzelf goed, zonder per rig een regel.
2. **Terugval op de vorm als de namen niets zeggen** (`analyze`, r. 207 tot 236). Elke ketting van drie botten (bot, langste kind, langste kleinkind) is een kandidaat. Wijst de ketting omlaag (`vz < -0.45`) en begint hij onder 65% van de hoogte, dan is het een been; begint hij boven 55% en wijst hij niet steil omhoog, dan een arm. Score = korte bot gedeeld door lange bot (boven- en onderbeen zijn ongeveer even lang), keer 0,4 zonder hand of voet. Daarna gulzig de beste kettingen kiezen die geen bot delen (r. 239 tot 247).
3. **Rollen in de naam als weging, niet als eis** (`role_factor`, r. 54 tot 64): sleutelbeen of heup als bovenste bot keer 0,3, hand of voet keer 0,3, thigh of forearm keer 1,5. Zo wint het bovenbeen van het sleutelbeen zonder dat de naam moet kloppen.
4. **Links en rechts zonder namen** (r. 255 tot 289): de voorkant komt uit de richting van de voeten (punt van de teen, `_foot_direction` r. 109), anders uit de L/R-namen, anders -Y met een melding. Kant = welke kant van het midden het bot staat.
5. **Eerst kijken, dan doen.** Knop "Detect Limbs" laat zien welke botten hij zou nemen en verandert niets; klopt één lid niet, dan "Fill From Detection" en alleen dat lid met de hand verbeteren (README, kop Picking bones manually). Na het maken test hij elk lid zelf en meldt in het paneel de afwijking (README, Self-verification).
6. **Opnieuw draaien is veilig.** Alles wat hij maakt krijgt een merkje (`PROP_TAG`, r. 25); Create IK haalt eerst het oude weg (`remove_generated`, r. 404).

## Wat gebruikers zeggen
Eén review ("perfect"), geen issues-pagina (geen openbare repo gevonden). Te weinig voor klachten; de les zit in de code.

## Wat dit betekent voor ons (het gat)
**Figure from rig vindt niets op een rig die de koper zelf extrudeerde.** Blender noemt geëxtrudeerde botten `Bone.001`, `Bone.002` (met X-spiegel `Bone.L.001`, `Bone.R.001`); onze `herken` kijkt alleen naar namen. Ik heb drie botlijsten door `knie_kanten` en `herken` uit `producten/blender-gewrichten/click_joints/betaald/rig.py` (r. 1 tot 274, zonder Blender) gehaald, GEZIEN:

| Rig | Standaardgewrichten herkend (van 9) |
|---|---|
| Zelf geëxtrudeerd, Blender-namen (`Bone` tot `Bone.013`) | **0** |
| Spiegel-extrude (`Bone.L.001` enz.) | **0** |
| Rigify basic human (ter controle) | 9 |

De koper ziet dan "No shoulders, elbows, hips, knees or neck found in the bone names of Armature." en de knop stopt (`rig.py` r. 710). Hoeveel kopers zo'n rig hebben: GOK, maar wie een eigen sculpt print en "snel even" een rig zet, hernoemt zelden (GOK).

Daarna heb ik de vormregels van NK (punt 2 en 4 hierboven) in gewone Python nagebouwd op een zelf geëxtrudeerde T-pose met alleen Blender-namen (romp, nek, hoofd, per kant sleutelbeen, boven- en onderarm, hand, boven- en onderbeen, voet). Uitkomst, GEZIEN:

- Arm L: boven `Bone.L.001`, onder `Bone.L.002`, eind `Bone.L.003` (score 0,93); arm R idem.
- Been L: boven `Bone.L.004`, onder `Bone.L.005`, eind `Bone.L.006` (score 0,98); been R idem.
- Het sleutelbeen werd niet gekozen (te kort tegen de bovenarm). Dat zijn schouder, elleboog, heup en knie aan beide kanten: **8 van 9** (de nek doet NK niet; die is bij ons het bot onder het hoofd bovenaan de romp, GOK dat dat makkelijk is).

**Fix (issue #642 bij Bram):** vinden de namen minder dan 4 van de 8 arm- en beengewrichten, dan de vormregels van NK als terugval; in de melding zeggen dat het op vorm gevonden is, zodat de koper het nakijkt. Code niet overnemen maar zelf schrijven (GPL-3 is wel verenigbaar met onze GPL-add-on, maar het zijn 40 regels, zelf schrijven is schoner).

**Kleiner, voor later:**
- Het knippen in stukjes (punt 1) zou #625 (MPFB) en de losse regels voor CloudRig en Daz in één keer kunnen vervangen. Alleen als de 151 van 209 uit #542 niet zakt.
- "Detect" zonder iets te doen (punt 5): een regel in het paneel vóór de knop, "Will use: Left shoulder = Bone.L.001, ...", haalt de schrik weg van een snede op het verkeerde bot (GOK).

## Licentie en schoonmaak
GPL-3.0-or-later. Alleen gelezen; zip en testbestanden uit /tmp verwijderd na de run.
