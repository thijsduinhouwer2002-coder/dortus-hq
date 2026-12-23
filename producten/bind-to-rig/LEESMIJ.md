# Click Bind v0.2.4 (map bind-to-rig, v0.1 15 dec, v0.2 tot v0.2.3 16 dec, v0.2.4 23 dec 2026)

Eerste versie die als gratis extensie kan, nog niet uitgebracht en niets naar buiten. Naam van de hoofdchat: Click Bind (familie van Click Joints en Click Cuts). Tagline: "Fixes Bone Heat Weighting: failed to find solution". Achtergrond: kans 1 in `organisatie/onderzoek-2026-12-16/volgend-product.md` (de foutmelding heeft één Stack Exchange-vraag met 320.007 weergaven, DERDEN: https://blender.stackexchange.com/questions/15964, geteld 15 dec).

## Concept v0.2.5 (23 dec, niet uitgebracht)

- Hersteld: lijf dat los blijft van het skelet, en "Separate parts" dat arm- en beengewicht weghaalde. Uitslag op 34 nieuwe figuren, met wat niet lukt: `proef/examen-025-2312/UITSLAG.md`. Tests: `proef/herstel_025.py`.
- Verkoop niet op "losse, stijve delen": 1 winst, 1 gelijk, 8 verlies tegen het gratis Surface Heat.

## Nieuw in v0.2.4 (23 dec): schone broncode, zelfde werking

- Alleen commentaar en docstrings: kort Engels voor kopers. Code, schermteksten en uitkomst gelijk aan 0.2.3, bewezen met `python proef/bron_gelijk.py dist/click_bind-0.2.3.zip dist/click_bind-0.2.4.zip` (GOED). De metingen van 0.2.3 hieronder gelden dus ook voor 0.2.4.
- De oude notities staan letterlijk in `notities-0.2.3.md`. Schrijf in `click_bind/` alleen nog Engels commentaar voor kopers: alles in die map gaat mee in de zip.
- Bouwen: `blender --command extension build --source-dir click_bind --output-dir dist`. Zonder Blender te starten kan het met hetzelfde bouwscript van Blender: `python -X utf8 <blender>/5.3/scripts/addons_core/bl_pkg/cli/blender_ext.py build --source-dir click_bind --output-dir dist`, daarna `... validate dist/<zip>`.
- Voor elke nieuwe versie: versie in `blender_manifest.toml` (de enige plek), regel in `CHANGELOG.md`, bouwen, zip nazoeken op interne tekst.

## Nieuw in v0.2.3 (16 dec): hand tegen heup, IK-voet, terugval van 0.2.2 hersteld

- **Gewicht langs het oppervlak** (`click_bind/oppervlak.py`): per bot de stukken van de mesh waar het gewicht geeft. Het stuk dichtst bij het bot houdt het; een ander stuk op dezelfde aaneengesloten mesh dat in rechte lijn dichtbij ligt maar langs het oppervlak meer dan 3 keer zo ver (en verder dan 12% van de hoogte), verliest het. Bij Meshy Survivor ligt een heuppunt 0,098 m van de hand en 0,66 m langs het oppervlak (GEZIEN). Losse stukken (haarlokken, knopen) raakt deze stap niet.
- **IK-voet** (`delen.py`): een bot ver van zijn ouder (een voet die aan de wortel hangt) mag een deel krijgen waar verder geen bot in ligt, en een deel zonder bot krijgt een vrij bot waarvan de kop erin ligt. Bij de Quaternius-robot wijst het voetbot omhoog door de enkel; nu draagt het het voetstuk en blijft de voet op de vloer, net als in het eigen bestand.
- **Terugval in 0.2.2 hersteld**: met de glTF-import zoals Blender hem standaard doet (bone heuristic "Blender") zette Auto bij VRoid D de bescherming van losse delen aan, en kregen onderarm en hand geen gewicht (0 punten op J_Bip_L_LowerArm, GEZIEN in `undo.py` en los nagedaan). Oorzaak: de tweede ronde van 0.2.2 gaf een armbot een eigen mouwstuk. Auto beslist nu alleen op de strenge toewijzing. 0.2.1 had dit niet. De breedtetest importeerde met "Temperance" en zag het daarom niet; hij draait nu ook met de standaardimport (`CB_HEUR=BLENDER`).
- **Lijst met hulpbotten inklapbaar**: dicht bij meer dan 5, met "Helper bones left out: N of M" in de kop (`hulplijst.py`: lange_lijst_dicht GOED). Zelf bekeken met venster (`proef/paneelbeeld.py`, beelden in `proef/paneel-023/`, Knight, 5.3.0 en 4.2.23 LTS): dicht staat "Helper bones left out: 21 of 21" met de knop "Bind to rig" er direct onder, open de 21 vinkjes. Dat beeld vond een fout die de proeven zonder venster misten: het eerste icoon (TRIANGLE_RIGHT) bestaat niet in Blender, en dan tekende het paneel na het vullen van de lijst niets meer, ook de knop niet. Nu DISCLOSURE_TRI_RIGHT/DOWN.

### Metingen v0.2.3 (GEZIEN, Blender 5.3.0, 16 dec, `proef/breedte/v023/`, pose met elleboog en pols)

Import met "Temperance" (zoals de tabel van 0.2.2), max / rek als deel van de hoogte:

| Model | v0.1 | v0.2.2 | v0.2.3 | oordeel |
|---|---|---|---|---|
| Meshy_Survivor | 42,2 / 19,4% | 42,2 / 19,4% | 10,6 / 6,2% | van fout naar matig: de heup rekt niet meer mee, een jasflap onder de opgeheven arm rekt nog; geen waarschuwing meer |
| RobotExpressive (Quaternius) | 12,0 / 6,3% | 13,8 / 3,5% | 4,5 / 3,5% | goed, voet blijft op de vloer |
| Soldier (Mixamo) | 7,1 / 6,1% | 7,1 / 6,1% | 5,9 / 5,1% | iets beter |
| KayKit (9), VRoid D/E/F, CesiumMan, RiggedFigure, Michelle, Xbot, Tripo_Ranger | | | gelijk aan 0.2.2 | VRoid E en F zelf bekeken: gelijk aan 0.1 |

- **Standaardimport** (`standaard-import/`, zonder Barbarian.fbx: geen glTF): VRoid D 11,2 / 7,8% (v0.1) tegen 10,5 / 6,7% (v0.2.3), E 20,0 / 19,0 tegen 19,8 / 18,8%, F 18,8 / 19,5 tegen 18,8 / 19,2%: Auto blijft uit, niet slechter dan v0.1. De hoge rek bij E en F zit ook in v0.1 (de proefpose draait daar de knie anders); de posecontrole geeft bij E en F met deze import 2 kniewaarschuwingen, net zo te verwachten bij v0.1. KayKit gelijk aan "Temperance". De Quaternius-robot met deze import: max 18,6% bij v0.1 en v0.2.3 (arm aan de schouder), rek 3,0 tegen 3,8%. Bij Michelle, Soldier en Xbot buigt de proefpose met deze import niets (0,0) en vindt de posecontrole geen ledematen: open punt.
- **Tegen 0.2.1, met beide imports** (`v023/tegen-021/`, kolom v01 is daar 0.2.1, 20 figuren per import): geen rij slechter dan 0.2.1 (grootste stap omhoog: Mage max 1,8 naar 1,9%). Beter: Meshy (standaard 48,9 naar 10,4%, Temperance 42,2 naar 10,6%), Skeleton_Rogue en Skeleton_Warrior (16,1 naar 3,4%, de elleboog), robot met Temperance (11,3 naar 4,5%), Tripo (8,1 naar 4,7%), Soldier (7,1 naar 5,9%), VRoid D standaard (11,2 naar 10,5%). VRoid D, E en F na de standaardimport zelf bekeken: gelijk aan 0.2.1.
- **KayKit met Separate parts uit** (`zonder-delen/`): max 6,6 tot 11,2%, rek 2,2 tot 3,9% (v0.1: 25 tot 33% / 13 tot 18%), geen waarschuwing. Met Auto (staat standaard aan) 1,3 tot 4,4%.
- Proeven met `dist/click_bind-0.2.3.zip` in 5.3.0 en 4.2.23 LTS: `codex.py` 13 van 13, `paneel.py`, `fouten.py`, `hulplijst.py` (10 punten) goed, `undo.py` met venster 16 van 16; de melding na binden op VRoid D: alleen "Helper bones skipped: Root", geen losse delen, geen posewaarschuwing.

## Nieuw in v0.2.2 (16 dec): hulpbotten overal uit, pols en elleboog

- **Hulpbotten** (`click_bind/hulp.py`): besturingsbotten met Deform aan doen niet meer mee, ook als Separate parts uit staat of het model niet uit losse delen bestaat. Standaardregels: naam (IK, ctrl, control, pole, target, MCH, PoleTarget), een slot- of socketbot zonder kinderen (KayKit handslot, Tripo socket_*), en een wortelbot op de vloer met kinderen. Tijdens het rekenen staat hun Deform even uit (heat weighting ziet ze dan niet) en daarna weer aan; hun oude gewichtsgroepen gaan van de mesh. Het rapport noemt ze ("Helper bones skipped").
- **Uitvinklijst in het paneel**: knop "Helper bones: N left out" vult een lijst met vinkjes (op het armature, dus per rig bewaard); een vinkje uit = dat bot bindt toch mee. "Reset list" zet de standaard terug. Proef: `proef/hulplijst.py` (9 punten, CB_HULP_OK in 5.3.0 en 4.2.23 LTS).
- **Pols en elleboog**: de posecontrole buigt nu ook per arm de elleboog 90 graden en de pols 50 graden; `proef/breedte.py` met `CB_POSE=pe` ook (rechter elleboog en pols).
- **Onderarmstuk zonder bot** (`delen.py`, BINNEN_LEEG 0.25): bij KayKit-skeletten ligt het onderarmbot maar voor 40% in het onderarmstuk, onder de grens van 60%. Dat stuk volgde dan de bovenarm en boog niet bij de elleboog (afwijking max 16,1% op Skeleton_Rogue en Skeleton_Warrior in de nieuwe pose). Een bot dat nergens genoeg in ligt, krijgt nu een stuk waar nog geen bot in zit, als het er minstens 25% in ligt: max 3,4%.
- Eerst geprobeerd en weer weggehaald: een regel "bot ver van zijn ouder". Die ving bij de Quaternius-robot de echte voetbotten.

### Metingen v0.2.2 (GEZIEN, Blender 5.3.0, 16 dec, `proef/breedte/v022/`)

Pose met pols en elleboog. Afwijking max en rek als deel van de modelhoogte, v0.1 tegen v0.2.2.

| Model | v0.1 max / rek | v0.2.2 max / rek | hulpbotten | oordeel |
|---|---|---|---|---|
| Knight | 25,2 / 16,3% | 1,3 / 1,0% | 21 | goed |
| Barbarian | 26,5 / 13,3% | 1,4 / 1,8% | 21 | goed |
| Mage | 25,0 / 14,8% | 1,9 / 1,7% | 21 | goed |
| Rogue | 26,9 / 17,5% | 1,7 / 1,5% | 21 | goed |
| Rogue_Hooded | 26,6 / 17,1% | 1,9 / 1,5% | 21 | goed |
| Skeleton_Mage | 32,5 / 13,0% | 4,4 / 0,4% | 21 | goed |
| Skeleton_Minion | 32,5 / 13,0% | 4,4 / 0,7% | 21 | goed |
| Skeleton_Rogue | 27,7 / 18,1% | 3,4 / 0,5% | 21 | goed |
| Skeleton_Warrior | 27,7 / 18,1% | 3,4 / 0,5% | 21 | goed |
| VRoid D | 7,0 / 5,6% | 7,0 / 5,6% | 1 (Root) | gelijk aan v0.1 |
| VRoid E | 10,1 / 7,3% | 10,0 / 7,3% | 1 | gelijk |
| VRoid F | 11,8 / 7,6% | 11,7 / 7,6% | 1 | gelijk |
| CesiumMan | 6,2 / 3,8% | 6,2 / 3,8% | 0 | gelijk |
| RiggedFigure | 2,8 / 3,8% | 2,8 / 3,8% | 0 | gelijk |
| Xbot (Mixamo) | 4,3 / 1,7% | 5,8 / 1,7% | 0 | goed, kruis iets minder dan v0.1 |
| Michelle (Mixamo) | 2,4 / 2,6% | 2,4 / 2,6% | 0 | gelijk |
| Soldier (Mixamo) | 7,1 / 6,1% | 7,1 / 6,1% | 0 | gelijk, riemtasjes |
| Tripo_Ranger | 8,1 / 4,6% | 4,7 / 4,5% | 6 (socket_*) | beter dan v0.2.1 (8,1%) |
| Meshy_Survivor | 42,2 / 19,4% | 42,2 / 19,4% | 0 | fout, posecontrole waarschuwt 3 keer |
| RobotExpressive (Quaternius) | 12,0 / 6,3% | 13,8 / 3,5% | 3 (Bone, PoleTarget.L/R) | matig, zie hieronder |

- CesiumMan: `breedte.py` kiest daar de verkeerde armketen (namen `Skeleton_arm_joint_*`), dus die rij is geen echte elleboog- en polsmeting.
- VRoid D, E en F zijn niet slechter: zelfde cijfers, beelden zelf naast elkaar bekeken (alleen Root valt weg, die droeg niets).
- In de oude pose (`v022/codexpose/`, zonder RobotExpressive) zijn alle KayKit-, VRoid-, Khronos- en Mixamo-cijfers gelijk aan v0.2.1 of hooguit 0,3 procentpunt anders.
- **Figuur van een andere maker: RobotExpressive** (Quaternius, CC0 1.0, DERDEN: https://github.com/mrdoob/three.js/tree/dev/examples/models/gltf/RobotExpressive). Stijve stukken aan botten, handen apart. Losse delen gaan aan; de naad tussen heup en been rekt minder dan met v0.1 (3,5 tegen 6,3%), de arm met elleboog en pols volgt. De rechtervoet volgt in v0.2.2 het onderbeen; in het eigen bestand blijft hij op de vloer staan, omdat het voetbot daar aan de wortel hangt (een IK-voet). Er scheurt niets, maar dat verschil is de max van 13,8%. In het paneel aanvinken helpt hier niet: losse delen kent het voetbot niet aan het voetstuk toe (het ligt ver van zijn ouder).
- Proeven met `dist/click_bind-0.2.2.zip`: alles goed in 5.3.0 en 4.2.23 LTS, zie "Extensie en randgevallen getest".

## Nieuw in v0.2 (16 dec): losse delen en posecontrole
**Losse delen beschermen** (`click_bind/delen.py`, optie "Separate parts", standaard Auto). Een figuur uit losse harde delen (KayKit: losse armen naast een tuniek, losse benen, hoofd, riem) kreeg in v0.1 gewicht dwars over de delen heen: de hand trok bij het hoofd uit, de tuniek boog mee met de knie. Nu:
- Gaat er in deze stap iets mis, dan valt Click Bind terug op de gewone huid met een WARNING ("Separate parts: skipped ..."); de binding zelf lukt dan gewoon.
- Delen per object na het samenvoegen van punten op dezelfde plek (UV-naden en harde randen maken anders honderden eilandjes).
- Elk bot hoort bij het deel waar minstens 60% van het bot binnen ligt. Stuurbotten (IK, ctrl, pole, target, mch, ook `handIK.l`) en botten ver van hun ouder tellen niet mee.
- Een deel krijgt alleen gewicht van zijn eigen botten, plus een smalle overgang (35% van de botlengte, aflopend) bij het gewricht waar het vastzit.
- Een deel zonder bot (vinger, riem, gesp) volgt het deel in hetzelfde object waar de meeste punten tegenaan liggen. Een los object zonder bot (mantel, cape) volgt alleen het gezamenlijke ouderbot van alles wat het raakt (de romp), niet de arm.
- Auto zet dit alleen aan als een arm in een ander deel zit dan de romp waar hij aan hangt, en er minstens 3 delen met botten zijn. Een doorlopende huid (VRoid, CesiumMan, RiggedFigure) blijft dus precies als v0.1: dezelfde gewichten, gemeten hieronder.

**Posecontrole** (`click_bind/posecontrole.py`). Na het binden rekent Click Bind, zonder iets in de scène te veranderen, elke arm 65 graden omhoog, elk bovenbeen 40 graden naar voren en elke knie 80 graden terug. Rekt een rand meer dan 10% van de modelhoogte uit, dan een WARNING in de melding: "Pose check: check the area around hand.l when the left arm is raised (stretches 15% of the height)", plus "Ctrl+Z puts the old weights back". Beweegt er niets bij een knie of arm: "nothing moves when ...". Armen en benen worden uit de vorm van de rig gezocht, niet uit de namen.
- Drempel 10%: bij Codex gaven de eigen gewichten van de makers 0,7 tot 1,8% en de foute bindingen 11 tot 17% (GEZIEN, `organisatie/codex/click-bind/breedtetest.md`).
- Getest (GEZIEN, 16 dec): met Separate parts op Off (dus de gewichten van v0.1) waarschuwt hij bij alle 9 KayKit-figuren, telkens bij beide handen (11 tot 16%, `proef/breedte/zonder-delen/*.json`); met v0.2 bij geen enkel model in de tabel. Bij RobotExpressive meldt hij terecht "nothing moves when the left knee bends: bones UpperLeg.L and below have no weight". Bij VRoid D, E en F waarschuwt hij niet (5,6 tot 8,5%), ook al scheurt de schoen van het gebogen been: hij vangt dus niet alles.
- CesiumMan: zijn romp wordt voor een arm aangezien (rig met een andere opbouw); daar test hij de verkeerde ketting. Geen waarschuwing, geen schade.

### Breedtetest v0.1 tegen v0.2 (GEZIEN, Blender 5.3.0 in de achtergrond, 16 dec)
Zelfde opzet als Codex: modellen met de bron-URL uit `organisatie/codex/click-bind/breedtetest.md` met curl opgehaald (CC0 of CC-BY, staan niet in de repo), eigen gewichten weg, binden, dan linkerarm 65 graden omhoog, rechterbovenbeen 40 graden naar voren en knie 80 graden terug. Links de gewichten van de maker, midden v0.1, rechts v0.2, in dezelfde pose. Afwijking = hoe ver een punt van de pose met de eigen gewichten ligt, rek = langste uitgerekte rand, beide als deel van de modelhoogte. Draaien: `bash proef/breedte.sh <modellen> <uit> <map met click_bind_v01> delen=AUTO`, dan `python proef/breedte_tabel.py <uit> <jpgmap>`. Beelden en cijfers per model in `proef/breedte/`. Goed/matig/fout zoals bij Codex (goed: bruikbaar in deze pose; matig: plaatselijk schilderwerk; fout: stilstand of ernstige vervorming), zelf beoordeeld op de beelden.

| Model (bron) | punten | v0.1 afwijking gem. / max, rek | v0.1 | v0.2 afwijking gem. / max, rek | v0.2 | delen |
|---|---:|---|---|---|---|---|
| [VRoid D](proef/breedte/D.jpg) (CC0) | 25.152 | 0,1% / 7,0%, 5,6% | matig | 0,1% / 7,0%, 5,6% | matig | uit |
| [VRoid E](proef/breedte/E.jpg) (CC0) | 18.743 | 0,1% / 10,1%, 7,3% | matig | 0,1% / 10,1%, 7,3% | matig | uit |
| [VRoid F](proef/breedte/F.jpg) (CC0) | 19.086 | 0,2% / 11,8%, 7,6% | matig | 0,2% / 11,8%, 7,6% | matig | uit |
| [Knight](proef/breedte/Knight.jpg) (KayKit, CC0) | 3.716 | 1,2% / 25,2%, 14,6% | fout | 0,0% / 1,3%, 0,9% | goed | aan |
| [Mage](proef/breedte/Mage.jpg) (KayKit, CC0) | 3.348 | 1,9% / 25,0%, 13,0% | fout | 0,0% / 1,8%, 1,1% | goed | aan |
| [Rogue](proef/breedte/Rogue.jpg) (KayKit, CC0) | 3.511 | 1,8% / 26,9%, 15,8% | fout | 0,0% / 0,9%, 1,1% | goed | aan |
| [Barbarian, FBX](proef/breedte/Barbarian.jpg) (KayKit, CC0) | 2.095 | 1,5% / 26,5%, 13,1% | fout | 0,1% / 1,3%, 0,9% | goed | aan |
| [Skeleton Mage](proef/breedte/Skeleton_Mage.jpg) (KayKit, CC0) | 3.716 | 1,5% / 32,5%, 11,3% | fout | 0,0% / 4,4%, 0,4% | goed | aan |
| [Skeleton Warrior](proef/breedte/Skeleton_Warrior.jpg) (KayKit, CC0) | 5.048 | 1,4% / 27,7%, 16,4% | fout | 0,1% / 3,4%, 0,2% | goed | aan |
| [Cesium Man](proef/breedte/CesiumMan.jpg) (Khronos, CC-BY 4.0) | 3.273 | 0,1% / 5,0%, 3,8% | goed | 0,1% / 5,0%, 3,8% | goed | uit |
| [Rigged Figure](proef/breedte/RiggedFigure.jpg) (Khronos, CC-BY 4.0) | 370 | 0,3% / 2,8%, 3,8% | goed | 0,3% / 2,8%, 3,8% | goed | uit |
| *extra, niet bij Codex:* | | | | | | |
| [Rogue Hooded](proef/breedte/Rogue_Hooded.jpg) (KayKit, CC0) | 3.196 | 1,7% / 26,6%, 15,4% | fout | 0,1% / 1,9%, 0,9% | goed | aan |
| [Skeleton Minion](proef/breedte/Skeleton_Minion.jpg) (KayKit, CC0) | 4.858 | 1,3% / 32,5%, 11,3% | fout | 0,1% / 4,4%, 0,7% | goed | aan |
| [Skeleton Rogue](proef/breedte/Skeleton_Rogue.jpg) (KayKit, CC0) | 4.811 | 1,4% / 27,7%, 16,4% | fout | 0,1% / 3,4%, 0,5% | goed | aan |

- Van de 11 modellen van Codex zonder de scans: v0.1 2 goed, 3 matig, 6 fout; v0.2 8 goed, 3 matig, 0 fout. Met de drie extra KayKit-figuren: 11 goed, 3 matig, 0 fout van 14.
- VRoid D, E, F: v0.2 is gelijk aan v0.1 (Auto zet de bescherming daar niet aan), niet slechter. Met de bescherming geforceerd aan werd VRoid wel slechter (gemiddelde afwijking 0,1 naar 2,4% bij E): de rok mocht dan alleen nog rokbotten volgen. Daarom staat On niet standaard aan.
- F is hier de VRM van VRoid (als glb), niet de eigen FBX-export van Codex. De twee scans (Kneeling Winged Monster, Figure of a Dancer) zijn overgeslagen: een scan van een beeld is geen doel van Click Bind.
- RobotExpressive (Quaternius, CC0) is ook gedraaid, maar de proef nam alleen de twee handen mee (de rest hangt zonder Armature-modifier aan botten), dus geen bruikbaar beeld of cijfer.
- "Goed" geldt voor deze ene pose. Andere poses, Mixamo-, Meshy- en Tripo-modellen zijn niet getest.
- Ons eigen rommelig figuur (`proef/meet.py rommelig-a`): lijfpunten met armgewicht 62 bij v0.1, 0 bij v0.2 (de jas zit in hetzelfde object en volgt nu de romp). De zijregel (been-naar-been 0) en 0 lege punten blijven.
- Ook na v0.2 opnieuw gedraaid en goed (GEZIEN, 16 dec): `codex.py` 13 van 13 in 5.3.0 en 4.2.23 LTS, `paneel.py` met `dist/click_bind-0.2.0.zip` CB_PANEEL_OK in beide versies (melding nu met "Separate parts: kept on their own bones"), `fouten.py` CB_FOUTEN_OK, `undo.py` met venster 16 van 16 in 5.3.0 en 4.2.23 LTS (Ctrl+Z geeft ook na v0.2 exact de toestand van voor).

### Mixamo, Meshy en Tripo (GEZIEN, Blender 5.3.0, 16 dec, v0.2.1)
Zelfde breedtetest (`proef/breedte.sh`, eigen gewichten weg, arm 65 graden omhoog, bovenbeen 40 graden naar voren, knie 80 graden terug). Modellen met curl opgehaald, niet in de repo:
- Xbot en Soldier: three.js-voorbeelden (https://github.com/mrdoob/three.js/tree/dev/examples/models/gltf), daar vermeld als van mixamo.com. Michelle: zelfde map, `mixamorig:`-skelet (GEZIEN); dat het een Mixamo-figuur is, is een GOK.
- Meshy: `survivor.glb` uit https://github.com/joseb33w/meshy-survivor-preview (volgens de README gemaakt met Meshy, auto-rig met `mixamorig:`-skelet; geen licentie, dus alleen lokaal gemeten, geen beeld in de repo).
- Tripo: `sample_ranger.glb` uit https://github.com/bakboem/ai-3d-character-pipeline (volgens de README Tripo Studio, Mixamo-rig; licentie alleen voor testen, dus geen beeld in de repo).

| Model | punten | v0.1 afwijking gem. / max, rek | v0.1 | v0.2.1 afwijking gem. / max, rek | v0.2.1 | delen |
|---|---:|---|---|---|---|---|
| [Xbot](proef/breedte/mixamo-meshy-tripo/Xbot.jpg) (Mixamo) | 28.374 | 0,1% / 4,3%, 1,7% | goed | 0,2% / 5,8%, 1,7% | goed | aan |
| [Michelle](proef/breedte/mixamo-meshy-tripo/Michelle.jpg) (Mixamo-skelet) | 16.340 | 0,0% / 2,4%, 2,6% | goed | 0,0% / 2,4%, 2,6% | goed | uit |
| [Soldier](proef/breedte/mixamo-meshy-tripo/Soldier.jpg) (Mixamo) | 7.434 | 0,4% / 7,1%, 6,1% | matig | 0,4% / 7,1%, 6,1% | matig | uit |
| Tripo Ranger (alleen cijfers) | 11.779 | 0,3% / 8,1%, 4,6% | matig | 0,3% / 8,1%, 4,6% | matig | uit |
| Meshy Survivor (alleen cijfers) | 14.577 | 1,1% / 42,2%, 19,4% | fout | 1,1% / 42,2%, 19,4% | fout | uit |

- Soldier: twee tasjes aan de riem schuiven mee met het been. Tripo Ranger: het puntoor is korter en een hulpbot `socket_shoulder_L` krijgt gewicht. Meshy Survivor: de linkerhand ligt in rust tegen de heup; de heup en het bovenbeen rekken mee met de opgeheven arm (slechtste punt 0,97 op LeftHand). De posecontrole waarschuwt daar wel: "check the area around LeftHand when the left arm is raised (stretches 21% of the height)".
- Xbot is een figuur uit losse schalen met kogelgewrichtjes. In v0.2.0 bleef het kniekogeltje bij het bovenbeen hangen (afwijking max 19,1%, slechter dan 0.1). **v0.2.1** lost dat op: een los stuk kleiner dan 8% van de modelhoogte dat tegen een deel en zijn kinddeel ligt (een gewricht), buigt met beide mee; een knoopje tegen borst en arm niet. Rond het kruis is v0.2.1 nog iets minder dan v0.1 (max 5,8 tegen 4,3%), in beeld een klein randje.
- v0.2.1 opnieuw gemeten op alle KayKit-, VRoid- en Khronos-modellen uit de tabel hierboven: exact dezelfde cijfers als v0.2.0. `codex.py` 13 van 13 en `paneel.py` CB_PANEEL_OK in 5.3.0 en 4.2.23 LTS met `dist/click_bind-0.2.1.zip`, `fouten.py` OK.
- Niet gemeten: of Blender's eigen Automatic Weights op deze vijf faalt. Ze hebben al nette gewichten van de maker; Click Bind is pas nodig als die ontbreken of kapot zijn.

## Wat het doet
Selecteer de mesh of meshes en de armature, dan **N-balk > tab Click Bind > Bind to rig** (of Object > Parent > Click Bind: bind to rig). Opties in het paneel van de laatste actie: Smooth (3), Fine hands (aan), Keep left and right apart (aan), Separate parts (Auto, On, Off; ook als keuze in de N-balk boven de knop).
0. **Controle vooraf** (`controle.py`), daarna pas iets veranderen. Geweigerd met de melding "Click Bind: nothing changed. ...": geen bot met Deform aan, geen mesh met punten, meshdata gedeeld met een ander object (ook als dat andere object niet geselecteerd is), vergrendelde vertex groups met de naam van een bot, een Mirror-modifier op de mesh (Click Bind rekent op de mesh zonder modifiers; Mirror wordt niet toegepast).
1. Alle meshes samen door een voxel-remesh tot één gesloten huid. Losse stukken blijven alleen als er een bot in zit en ze niet binnen een groter stuk liggen (ogen en mondholte weg; een los hoofd blijft, v0 gooide dat weg).
2. Blender's eigen heat weighting op die huid, daarna 3 keer gladstrijken.
3. Per hand (een zijbot met minstens 3 vingerketens, gemeten in wereldruimte, dus ook bij een rig met lokale Y omhoog en 90 graden op het object) een tweede, fijnere huid (VRoid: 2,9 tot 3,8 mm in plaats van 10,8 mm). De hand wordt recht door de pols afgesneden en dichtgemaakt; mislukt heat toch, dan nog twee andere voxelmaten, en lukt dat ook niet (of zit er te weinig model rond de hand) dan de grove huid **met een waarschuwing in de melding** per hand: "Hands: J_Bip_L_Hand refined, J_Bip_R_Hand coarse". Geen hand herkend: waarschuwing "Hands: not found, fingers use the coarse skin". Fine hands uit: "Hands: fine skin turned off".
4. Gewichten terug op elk origineel (dichtstbijzijnde punt op de huid), rond de handen overvloeiend naar de fijne huid.
5. Links blijft links ("Keep left and right apart"): een punt duidelijk links van het midden krijgt geen gewicht van rechtse botten (en andersom). Dat houdt benen van elkaar; arm tegen lijf houdt het **niet** los.
6. Eerst voor alle meshes rekenen, pas daarna schrijven: hooguit 4 botten per punt, normaliseren, parent (ook als de mesh eerst aan een bot hing: parent_type wordt OBJECT) en Armature-modifier.
7. Melding na afloop (en in het paneel, niet in het .blend bewaard): tijd, punten zonder gewicht, botten met gewicht (eindbotjes op `_end` apart geteld), welke botten niets kregen ("No weight: ..."), en per hand refined of coarse (zie punt 3). Een WARNING als er punten zonder gewicht zijn, of een hand coarse of not found is.
8. Gaat het tijdens het rekenen toch mis: melding "Click Bind failed: ...", en alleen de hulpobjecten en hulpmeshes die deze aanroep zelf maakte verdwijnen (op identiteit, niet op naam). Een fout tijdens het schrijven naar het tweede van twee modellen is niet getest (Codex A8).
9. Botkeuze: alle botten met Deform aan. Besturingsbotten met Deform aan kunnen dus ook huidgewicht krijgen (Codex zag dat bij een geïmporteerd model); "0 punten zonder gewicht" zegt niets over hoe goed de gewichten zijn.

Bestanden: `click_bind/` (de extensie: `__init__.py` paneel en operator, `kern.py` rekenkern, `delen.py` losse delen (v0.2), `posecontrole.py` (v0.2), `hulp.py` hulpbotten (v0.2.2), `oppervlak.py` gewicht langs het oppervlak (v0.2.3), `botten.py`, `strikt.py` een proef die standaard uit staat, `blender_manifest.toml`), `CHANGELOG.md`, `notities-0.2.3.md` (oude notities uit de broncode), `proef/bron_gelijk.py` (vergelijkt twee zips op code), `dist/click_bind-0.2.4.zip`, `dist/click_bind-0.2.3.zip`, `dist/click_bind-0.2.2.zip`, `dist/click_bind-0.2.1.zip`, `dist/click_bind-0.2.0.zip` en `dist/click_bind-0.1.0.zip` (gebouwd met `blender --command extension build`), `bind_to_rig.py` (prototype v0, alleen ter vergelijking), `proef/meet.py` (testset), `proef/paneel.py` (extensietest), `proef/fouten.py` (randgevallen), `proef/hulplijst.py` (hulpbotten en de lijst in het paneel), `proef/codex.py` (de blokproef en handproef van Codex, `codex-voor.txt` en `codex-na.txt`), `proef/tabel.py`, `proef/breedte.py`, `breedte.sh` en `breedte_tabel.py` (breedtetest v0.1 tegen v0.2), keuring in `keuring/`. De extensie is gesplitst: `controle.py` (vooraf), `huid.py`, `botten.py`, `kern.py` (378 regels), `strikt.py`, `__init__.py`.

Afgekeken (curl): Voxel Heat Diffuse Skinning (mesh-online.net/voxel.html: voxel-"standbeeld" plus Blender's eigen heat voor vingers en tenen), Surface Heat Diffuse Skinning op GitHub (zelfde maker, MIT: opties resolutie, invloed-botten, falloff), Robust Skin Weights Transfer (Abdrashitov 2023: zeker overzetten, onzeker invullen vanuit buren; als proef in `strikt.py`).

## Cijfers (GEZIEN, Blender 5.3.0 in de achtergrond, 15 dec, `proef/testset/*-verslag.json`)
Zelfde rig, eigen gewichten van het model eerst weg. "Lekken" = punten met meer dan 0,1 gewicht op een arm of been waar het model zelf (gewichten van de maker) minder dan 0,01 heeft; bij ons eigen figuur: lijfpunten met armgewicht plus beenpunten met gewicht van het andere been.

| model (bron, licentie) | punten | botten | punten zonder gewicht Ctrl+P / v0 / v0.1 | botten met gewicht | lekken | tijd v0.1 |
|---|---|---|---|---|---|---|
| VRoid AvatarSample_D, T-pose (CC0) | 25.152 | 139 | **25.152** / 0 / **0** | 0 / 110 / 117 | - / 691 / 655 | 14,9 s |
| VRoid AvatarSample_D, zelf in A-pose gezet | 25.152 | 139 | **25.152** / 0 / **0** | 0 / 109 / 115 | - / 733 / 691 | 27,4 s |
| eigen rommelig figuur in A-pose (armen 1 cm van de jas, benen tegen elkaar, open jas en mouwen, dubbel hoofd) | 1.876 | 11 | 264 / 0 / 0 | 11 / 10 / 11 | 0 / 98 / 62 | 5,4 s |
| RobotExpressive (Quaternius, CC0, losse delen) | 1.108 | 43 | 8 / 0 / 0 | 24 / 9 / 24 | 0 / 554 / 0 | 1,2 s |
| CesiumMan (Khronos, CC-BY 4.0, schoon model) | 3.273 | 19 | 0 / 0 / 0 | 19 / 17 / 19 | 11 / 190 / 9 | 4,3 s |
| Fox (Khronos, CC0/CC-BY, schoon) | 1.728 | 24 | 0 / 0 / 0 | 23 / 23 / 23 | 164 / 297 / 244 | 7,2 s |
| RiggedFigure (Khronos, CC-BY 4.0, schoon) | 370 | 19 | 0 / 0 / 0 | 19 / 19 / 19 | 13 / 18 / 18 | 3,7 s |

- Piek-RAM van het Blender-proces bij VRoid (na alle drie de methodes): 483,0 MB (T-pose) en 442,5 MB (A-pose); voor het binden 255,5 en 258,0 MB.
- Fijne handen op VRoid: T-pose links 2,1 s en rechts 2,2 s, A-pose links 9,4 s en rechts 3,3 s; alle vier zonder lege punten op de fijne huid, geen terugval. (In de eerste versie die gekeurd werd faalde de rechterhand stil; opgelost met de rechte snede door de pols.)
- Botten zonder gewicht op VRoid: T-pose 22 van 139, namelijk 14 eindbotjes (`_end`, horen niets te krijgen), 7 haarbotten en 1 rokbot (`J_Sec_L_SkirtBack`); A-pose 24, namelijk 12 eindbotjes, 11 haarbotten en dezelfde rokbot. Alle vingerbotten krijgen gewicht.
- RobotExpressive: Ctrl+P en v0.1 gebruiken allebei 24 van de 43 botten; v0.1 heeft 8 lege punten minder (0 tegen 8). Bij v0.1 krijgen onder meer Hips, Torso, Head, UpperArm en UpperLeg geen gewicht (het model bestaat uit losse stijve delen); geen bruikbaar beeld.
- VRoid is ingeladen met de glTF-import en `bone_heuristic="TEMPERANCE"` (botten wijzen naar hun kind). Daarmee faalt Ctrl+P op alle 25.152 punten. In de proef van v0 (standaard-import, botten recht omhoog) liet Ctrl+P er 17.575 leeg. Dat TEMPERANCE lijkt op wat de VRM-add-on of Mixamo geven is een GOK (niet met die twee getest).

**Stopregel uit de opdracht:** op schone modellen (CesiumMan, Fox, RiggedFigure) is Blender zelf al goed (0 lege punten) en is Click Bind niet beter: gelijk of iets slechter (Fox 244 tegen 164 lekkende punten, RiggedFigure 18 tegen 13). Beter dan Blender alleen op rommelige modellen: VRoid (alles tegen niets), ons eigen rommelig figuur (264 lege punten bij Ctrl+P) en RobotExpressive (8 lege punten). Daar zit de vraag.

**Tegen het prototype v0:** VRoid 110 naar 117 botten met gewicht (het oude getal 131 kwam uit de standaard-import, niet vergelijkbaar); been-naar-been-lekken op het eigen figuur 40 naar 0; CesiumMan 190 naar 9 lekkende punten; RobotExpressive 554 naar 0; los hoofd blijft nu heel.

## Beelden (zelf bekeken)
- `proef/testset/avatar_d-voor-na.jpg`: armen omhoog, been gebogen, vingers gekromd. Links Ctrl+P (staat stil), midden v0, rechts v0.1. De schoen van het gebogen been scheurt bij v0 en v0.1.
- `proef/testset/avatar_d-apose-voor-na.jpg`: VRoid eerst in A-pose gezet, dan armen naar buiten. Shirt en armen gaan mee; de schoen van het gebogen been scheurt bij v0 en v0.1.
- `proef/testset/avatar_d-handen.jpg` en `avatar_d-apose-handen.jpg`: bovenste rij linkerhand, onderste rij rechterhand; links Ctrl+P (hand staat elders, niet in beeld), midden v0, rechts v0.1. Vingers buigen bij beide los; bij v0.1 zijn wijsvinger, middelvinger en duim duidelijker van elkaar gescheiden. Kader niet gecentreerd.
- `proef/testset/rommelig-a-voor-na.jpg`: v0.1 hoofd heel (v0 vervormd); jas waaiert mee met de armen; het gebogen onderbeen draait bij v0 en v0.1 tot een lint.
- `proef/testset/cesiumman-voor-na.jpg`, `riggedfigure-voor-na.jpg`: v0 scheurt (CesiumMan: punt uit de hand, voet), v0.1 net zo schoon als Ctrl+P.
- Fox en RobotExpressive: beeld onbruikbaar (camera achter de vos, robot op schaal 100 buiten beeld), alleen de cijfers.

## Extensie en randgevallen getest (GEZIEN)
- `proef/paneel.py` in Blender 5.3.0 en 4.2.23 LTS: zip installeren als extensie, paneel in tab "Click Bind", `bpy.ops.object.click_bind()` FINISHED met melding "Bound 1 mesh(es) in 2.64 s. 0 of 1884 vertices without weight. 11 of 11 bones used. Hands: not found, fingers use the coarse skin" (5.3.0; 4.2.23: 3.39 s; dit testmodel heeft geen vingers), Armature-modifier gezet, geen hulpobjecten over, daarna weer verwijderd.
- `proef/fouten.py` (5.3.0): lege mesh en rig zonder botten geven CANCELLED met "Click Bind: nothing changed. select at least one mesh with vertices" en "Click Bind: nothing changed. the armature has no bones", niets blijft over, niets aangeraakt. Een hoed die met Ctrl+P > Bone aan het hoofd hing: daarna parent_type OBJECT, geen parent_bone, en bij 30 graden hoofd draaien wijkt de hoed 0,0 mm af van waar het hoofdbot hem heen draagt (dus niet dubbel).
- `proef/codex.py`, proeven uit de keuring van Codex (`organisatie/codex/click-bind/keuring.md`): oude versie (commit 4680d2c) 1 van 11 goed, nieuwe versie 13 van 13 (twee proeven voor de handmelding erbij), in Blender 5.3.0 en 4.2.23 LTS. Vreemd object `cb_hand_sculpt`, een Empty `cb_huid` en een losse mesh `cb_huid_bron` blijven staan, ook bij een geforceerde fout halverwege; gedeelde data, vergrendelde groep, Mirror en geen vervormend bot worden geweigerd zonder iets te veranderen; twee gelijke blokken volgen in beide volgordes elk hun eigen bot (was: allebei Side.R); de handdetector vindt de hand in beide stelsels (was 1 en 0).
- **Ongedaan maken, opnieuw en F9: getest met venster (16 dec), 16 van 16 goed in Blender 5.3.0 en 4.2.23 LTS** (`proef/undo.py`, uitslag en screenshots in `proef/undo/`). VRoid AvatarSample_D zonder eigen gewichten (Ctrl+P faalt daarop): binden, Ctrl+Z geeft exact de toestand van voor (groepen, modifiers, parent, matrices, gewichten, geen hulpobjecten of meshes over of weg), Ctrl+Shift+Z geeft exact de binding terug. F9 (laatste stap bijstellen, `ed.undo_redo` net als het redo-paneel): Smooth 0 en Fine hands uit geeft één binding met andere gewichten, terug naar de standaard geeft precies dezelfde gewichten als de eerste keer, Ctrl+Z daarna geeft de toestand van voor. Geweigerd binden (gedeelde mesh) en een fout halverwege: niets veranderd, geen undo-stap, Ctrl+Z draait alleen de stap van de gebruiker ervoor terug. Het rommelig figuur: binden, undo, redo goed. De oude meting op een lege scène kwam door de proef: een operator die je vanuit Python aanroept maakt in Blender geen undo-stap tenzij je `undo=True` meegeeft (ook een lege proefoperator niet, gezien met `print_undo_steps`); een klik op de knop doet dat wel. Click Bind zelf hoefde niet te veranderen.

- **v0.2.2 (16 dec)** met `dist/click_bind-0.2.2.zip`, in Blender 5.3.0 en 4.2.23 LTS: `codex.py` 13 van 13, `paneel.py` CB_PANEEL_OK, `fouten.py` CB_FOUTEN_OK, `hulplijst.py` CB_HULP_OK, `undo.py` met venster 16 van 16 goed.

## Wat nog niet werkt
- **Arm tegen lijf** bij een doorlopende huid: been-naar-been is opgelost (zijregel); bij losse delen lost v0.2 het op (eigen figuur 62 naar 0), bij een doorlopende huid niet: eigen figuur 62 lijfpunten met armgewicht (Ctrl+P 0), VRoid 655 en 691 lekkende punten. De proef "strikt" (zicht-regel plus invullen) gaf 58 op het eigen figuur maar scheurde VRoid, dus staat uit.
- **Kleding tussen arm en lijf** (open jas): waaiert mee met de arm, net als bij v0.
- **Schoenen** van een sterk gebogen been scheuren nog (VRoid); onderbeen van het eigen figuur draait tot een lint.
- Handen alleen bij een rig met vingerketens. Een synthetische rig met 90 graden draaiing werkt (codex.py); een echte Mixamo-FBX is niet getest.
- Trager dan v0: 15 tot 27 s op VRoid.
- Een Mirror-modifier wordt geweigerd in plaats van verwerkt; gedeelde meshdata ook.

## Wat een verkoopbare versie nog nodig heeft
1. Arm-naar-lijf lekken oplossen (bijvoorbeeld de huid per ledemaat snijden langs de botten), schoenen als "hand" behandelen.
2. Ctrl+Z en het paneel met de hand testen in de interface.
3. Meer echte rommelige modellen (Meshy, Tripo, Mixamo met het account van Thijs).
4. Winkelbeeld uit `avatar_d-voor-na.jpg`, maar met een betere hoek en zonder de scheurende schoen.
5. Kleding als tweede laag (Pro).
