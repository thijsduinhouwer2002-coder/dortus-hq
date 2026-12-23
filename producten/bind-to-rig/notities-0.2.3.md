# Click Bind: notities uit de broncode van 0.2.3

Dit stond als commentaar en docstring in de zip van 0.2.3. Sinds 0.2.4 staat in de zip alleen kort Engels commentaar;
de kennis (waarom iets zo is, metingen, bronnen) blijft hier letterlijk bewaard. Regelnummers horen bij 0.2.3.
Nieuwe interne notities: hier of in `LEESMIJ.md`, nooit in `click_bind/`.

## __init__.py

- r1-2 bestand: Click Bind: bind a character to its rig, also where Automatic Weights fails
  ("Bone Heat Weighting: failed to find solution for one or more bones").
- r22 melding: Regels voor de melding en het paneel, en of het een waarschuwing is.
- r24 `eind_met = r["botten_eind"] - (len(r["botten_zonder_gewicht"]) - len(z`: eindbotjes die toch gewicht kregen
- r87 `except Exception as e:`: noqa: BLE001  laat de gebruiker zien wat er misging, niets half achterlaten
- r97 `LIJST_OPEN = 5`: tot zoveel hulpbotten staat de lijst open
- r122 `arm.data.click_bind_hulp_open = len(lijst) <= LIJST_OPEN`: lange lijst dicht, met het aantal in de kop

## botten.py

- r1 bestand: Click Bind: botten zoeken (vervormend, handen, links en rechts).
- r11 handen: Hand-botten: vervormende botten met minstens 3 kinderen die zelf een keten zijn (vingers).
- r16 `if b.name not in zij:`: het hoofd heeft ook ketens (haar, ogen), maar zit in het midden
- r20-21 niet de heup (benen, staart) of de borst (armen, nek): vingers zijn kort t.o.v. de rig
  in wereldruimte: een rig met lokale Y omhoog en 90 graden op het object (Mixamo) telt hetzelfde
- r39 _kanten: Per bot: +1 links (x > midden), -1 rechts, 0 midden, in armature-ruimte. En de marge.

## controle.py

- r1 bestand: Click Bind: controle vooraf. Alles wat het binden onveilig maakt, melden we voordat er iets verandert.
- r5 problemen: Lijst met meldingen (Engels, voor de gebruiker). Leeg = veilig om te binden.

## delen.py

- r1-12 bestand: Click Bind: losse delen beschermen.

  Een figuur uit losse harde delen (helm, arm, tuniek, schedel) gaat door de gezamenlijke voxelhuid als één klomp:
  een hand naast een groot hoofd krijgt dan gewicht van het hoofd, een riem van de dij. Hier:
    1. per object de delen zoeken: punten op dezelfde plek samenvoegen (naden van UV en harde randen), dan
       aaneengesloten stukken;
    2. elk vervormend bot hoort bij het deel waar het grootste stuk van het bot binnen ligt;
    3. een deel met eigen botten krijgt alleen gewicht van die botten, plus een smalle overgang bij de gewrichten
       waar het deel aan een ander deel vastzit (het ouderbot bij de wortel, een kindbot dat het deel verlaat);
    4. wat er wegvalt, vullen we aan uit de afstand tot de toegestane botten.
  Een deel zonder eigen bot (riem, mantel, haarlok) blijft zoals de huid het gaf.
- r21-22 stuurbotten (IK, control, pole, target, MCH) liggen vaak precies in een voet of hand, maar sturen alleen
  andere botten. Ze tellen niet als eigen bot van een deel (dus een beschermd deel krijgt er geen gewicht van).
- r23 `from .hulp import STUUR`: noqa: E402,F401  (een bron voor de naamregel)
- r24 `BINNEN_DEEL = 0.6`: een bot hoort bij een deel als minstens dit deel van zijn lengte erbinnen ligt
- r25 `BINNEN_LEEG = 0.25`: ... of minstens dit deel, als dat deel verder geen enkel bot heeft (v0.2.2)
- r26 `OVERGANG = 0.35`: straal van de overgang bij een gewricht, als deel van de botlengte
- r27 `MIN_PUNTEN = 8`: kleinere delen krijgen geen eigen bot, maar volgen wel het deel waar ze tegenaan zitten
- r28 `LOS = 0.12`: een bot verder dan dit (deel van de hoogte) van zijn ouder is een los stuurbot
- r29 `BOOM = 0.3`: een tweede boom in een deel telt mee vanaf dit deel van de botlengte van de grootste
- r30 `KLEIN = 0.08`: een los stuk kleiner dan dit (deel van de hoogte) is een gewrichtje, geen mantel
- r31 `AANSLUIT = 0.03`: tegen een ander deel aan: binnen dit deel van de modelhoogte
- r35 _delen: Label per punt: welk los deel van dit object (punten op dezelfde plek tellen als één).
- r49 zelfde plek: verbind elk punt met het eerste punt op die plek
- r64-66 _binnen: Binnen een deel: het dichtstbijzijnde vlak kijkt van het punt weg, en in minstens 5 van de 6 richtingen
  ligt het deel om het punt heen (een open kaart haar of een lap stof omsluit niets; een arm die bij de
  schouder open is wel).
- r75 bescherm: Ws: lijst (N x B) gewichten per object, in de volgorde van botten. Geeft (nieuwe Ws, rapport).
- r83 `delen = []`: (obj_index, punt-indices, boom)
- r98-99 elk bot bij het deel waar het het meest binnen ligt. Behalve een los bot: een bot ver van zijn ouder
  (IK- en stuurbotten die aan de wortel hangen maar in de hand of knie liggen) hoort bij geen deel.
- r101 `ouder_van = lambda j: naam_j.get(bones[j].parent.name) if bones[j].par`: noqa: E731
- r102 `eigen = {}`: deel-index -> set botindices
- r103 `twijfel = []`: (bot, deel) voor botten tussen BINNEN_LEEG en BINNEN_DEEL
- r121-122 los bot (ver van zijn ouder): alleen een deel waar verder geen bot in ligt (een IK-voet met een eigen
  voetstuk, v0.2.3); een los bot in een hand of knie naast de echte botten telt niet
- r129-132 tweede ronde: een bot dat nergens genoeg in ligt, krijgt een deel waar nog geen enkel bot in zit (een
  onderarmstuk waar het bot maar half in ligt), anders volgt dat stuk de bovenarm en buigt de elleboog niet
  AUTO beslist alleen op de strenge toewijzing hierboven: een mouwstuk waar een armbot maar half in ligt, maakt
  van een VRoid-figuur geen figuur uit losse delen (0.2.2 deed dat bij import met de standaard botrichting)
- r137-138 derde ronde (v0.2.3): een deel zonder bot waar de kop van een nog vrij bot in ligt, krijgt dat bot (een
  IK-voet aan de wortel die omhoog door de enkel wijst: alleen zijn kop zit in het voetstuk)
- r152 `if auto and not modulair:`: Auto laat dit model toch met rust: niet verder rekenen
- r156-157 per deel alleen de hoofdboom(en): botten die via hun ouders in dit deel samenhangen. Een tweede, veel
  kleinere boom in hetzelfde deel (stuurbotten voor voet of knie naast het echte been) valt af.
- r173-174 een deel zonder eigen bot (vinger, riem, gesp) dat tegen een deel met botten in hetzelfde object zit,
  volgt dat deel
- r193-194 het deel waar de meeste punten tegenaan liggen, niet het ene punt dat ergens tegenaan komt: een jas die
  bij de schouder de arm raakt maar overal langs de romp ligt, hoort bij de romp
- r201 `if eigen_obj:`: een deel in hetzelfde object gaat voor
- r204-205 een los object zonder botten (cape, mantel) dat tegen romp en armen ligt, hangt aan de romp: alleen het
  gezamenlijke ouderbot van alle delen die het raakt, en de botten daarboven
- r220-221 een klein los stuk tussen een deel en zijn kinddeel (kogelgewricht bij een knie of elleboog) buigt
  mee met beide; een knoop of embleem tegen borst en arm niet
- r247 `if o is not None and o not in B:`: wortel van het deel: het ouderbot vlak bij het gewricht
- r250 `elif ouder[j] in B:`: een kindbot dat het deel verlaat (arm uit het lijf)
- r269-270 _modulair: Is het figuur uit losse delen gebouwd? Ja als een arm in een ander deel zit dan de romp waar hij aan hangt
  (KayKit: losse armen naast een tuniek). Een doorlopende huid (VRoid, Cesium) heeft arm en borst in één deel.

## huid.py

- r1 bestand: Click Bind: de schone huid maken (alle meshes samen door een voxel-remesh, losse binnenbellen eruit).
- r7 `DOEL_VLAKKEN = 120000`: bovengrens voor de grove huid (tijd en geheugen van heat weighting)
- r8 `FIJNHEID = 150`: grove voxelmaat = langste zijde / FIJNHEID
- r18-19 _wereld_bmesh: Alle meshes samen in één bmesh in wereldruimte (rustvorm). Met bol=(midden, straal): alleen vlakken
  met een punt binnen die bol; met vlak=(punt, normaal): ook alles achter dat vlak weg (de pols).
- r31 `if vlak is not None and tmp.faces:`: recht door de pols snijden: een vlakke snede sluit netjes
- r35 `if rand:`: de snede bij de pols dicht, anders weet de voxel-remesh niet wat binnen is
- r55 stukken: Label per punt: welk aaneengesloten stuk (union-find over de randen).
- r71-73 _eilanden: Welke stukken van de huid blijven. Binnenbellen (ogen, mondholte: een stuk binnen de omhullende doos van
  een groter stuk) zien geen bot en laten de hele heat-oplossing mislukken: die gaan weg. Een los stuk
  buiten de rest blijft alleen als er een bot in zit (een hoofd met een spleet tot de nek).
- r87 `if k == groot:`: bij gelijke stukken alleen het gekozen grootste overslaan, niet het andere

## hulp.py

- r1-4 bestand: Click Bind: hulpbotten. Besturingsbotten met Deform aan (IK-doelen, wapenslots, een wortel op de vloer) trekken
  bij heat weighting aan de huid. Codex (organisatie/codex/click-bind/hulpbotten.md) zag de grootste rek bij KayKit
  van 11-17% naar 2-4% gaan door ze alleen al over te slaan. Deze botten doen niet mee aan het binden; de koper ziet
  ze in het paneel en kan ze weer aanvinken.
- r11 `VLOER = 0.1`: een wortelbot met kinderen dat in de onderste 10% van de rig begint: wortel op de vloer
- r15 standaard: {botnaam: reden} voor vervormende botten die waarschijnlijk geen huid horen te dragen.
- r32 `if len(uit) >= len(vervormend) - 1:`: nooit (bijna) alles overslaan
- r38-39 overslaan: De botten die bij het binden niet meedoen: de lijst in het paneel als de koper die heeft gevuld, anders de
  standaardregels.

## kern.py

- r1-17 bestand: Click Bind, de rekenkern: gewichten die niet mislukken.

  Blender's Automatic Weights (bone heat) faalt op modellen met dubbele punten, losse of overlappende
  schillen en open randen ("Bone Heat Weighting: failed to find solution for one or more bones").
  Werkwijze:
    1. alle gekozen meshes samen door een voxel-remesh tot één gesloten huid (grootste stuk blijft);
    2. Blender's eigen heat weighting op die schone huid (daar lukt het wel), daarna gladstrijken;
    3. handen apart: een fijnere huid rond elk hand-bot, zodat vingers los blijven;
    4. gewichten terug op elk origineel (dichtstbijzijnde punt op de huid, barycentrisch);
       proef, standaard uit (strikt.py): punten met gewicht van botten die je vanaf het punt niet kunt zien
       opnieuw invullen vanuit hun buren (idee uit Robust Skin Weights Transfer, Abdrashitov 2023);
    5. links blijft links: een punt duidelijk links van het midden krijgt geen gewicht van rechtse botten;
    6. losse delen (delen.py, v0.2): bij een figuur uit losse harde delen (armen los van de romp) krijgt elk deel
       alleen gewicht van de botten die erin liggen, met een smalle overgang bij de gewrichten;
    7. hooguit 4 botten per punt, normaliseren, posecontrole (posecontrole.py: arm omhoog, knie gebogen, waarschuwen
       als een rand ver uitrekt), parent en Armature-modifier erop.
- r28 `from .huid import _huid, _randen, _wereld_bmesh, stukken, voxelmaat`: noqa: F401  (stukken ook voor strikt)
- r34 `from .botten import _hand_bol, _kanten, _vervormend, handen`: noqa: F401  (ook gebruikt door proef/meet.py)
- r36 `HAND_FIJNHEID = 45`: fijne voxelmaat = handstraal / HAND_FIJNHEID
- r38 `GLAD_KEER = 3`: gladstrijken op de huid
- r41 `VER = 2.0`: hand: fijne huid verder dan VER * voxel van het punt telt niet
- r45 _alleen: Alleen actief en ook geselecteerd, actief is het actieve object.
- r62 ---------------------------------------------------------------- gewichten als matrix
- r64 _heat: Blender's heat weighting op de huid; geeft (N x B) gewichten in de volgorde van botten.
- r78 glad: Laplace-gladstrijken over de randen. Punten zonder gewicht (sommen 0) doen niet mee als bron.
- r115 _overzetten: Voor elk punt (wereld): gewichten van het dichtstbijzijnde punt op de huid en de afstand.
- r130 ---------------------------------------------------------------- invullen en opschonen
- r135 bij gelijke waarden kunnen er meer dan n overblijven: dan de kleinste extra weg
- r167 lege groepen (bot zonder gewicht) blijven staan: zo kun je later zelf schilderen
- r170 ---------------------------------------------------------------- hoofdfunctie
- r172-173 bind: Bindt de meshes objs aan arm. Geeft een rapport (dict) terug. Eerst de controle vooraf (controle.py);
  gaat het daarna toch mis, dan verdwijnt alleen wat deze aanroep zelf maakte (op identiteit, niet op naam).
- r187 hulpbotten tijdens het rekenen even zonder Deform, zodat heat weighting ze niet ziet; daarna terug
- r200 oude gewichten van overgeslagen botten weg, anders trekken ze nog aan de mesh
- r210 `MIN_DELEN = 3`: AUTO: losse delen beschermen als de armen los van de romp zijn en minstens zoveel delen eigen botten hebben
- r222 1-2. grove huid, heat, gladstrijken
- r246 3. handen: fijne huid per hand
- r259 `if len(bmh.faces) < 20:`: hand herkend, maar te weinig model eromheen: grove huid, wel melden
- r266 `for f in (1.0, 1.3, 0.75):`: heat faalt soms op één voxelmaat; een andere maat lukt dan vaak wel
- r288 4-6. per origineel
- r293 `klaar = []`: eerst alles rekenen, pas daarna schrijven: gaat er iets mis, dan is geen model half gebonden
- r306 `t = np.clip((rad * 1.3 - d[binnen]) / (rad * 0.3), 0, 1)`: 1 binnen de hand, 0 aan de rand
- r321 alleen als er iets overblijft
- r326 6b. losse delen: alleen de eigen botten (delen.py)
- r328 `hoogte = float(np.ptp(np.array([(o.matrix_world @ Vector(c)).z for o i`: zoals Codex
- r337 `except Exception as e:`: nooit een binding breken die zonder deze stap wel lukt: dan de gewone huid
- r339 6b2. gewicht alleen langs het oppervlak van het eigen ledemaat (oppervlak.py, v0.2.3): hand tegen heup
- r345 `except Exception as e:`: noqa: BLE001  nooit een binding breken die zonder deze stap wel lukt
- r349 6c. posecontrole: arm omhoog, knie gebogen, op de nieuwe gewichten (posecontrole.py), niets in de scène
- r353 `except Exception as e:`: noqa: BLE001  een controle mag het binden nooit tegenhouden
- r362 `obj.parent_type, obj.parent_bone = "OBJECT", ""`: een mesh die aan een bot hing, beweegt anders dubbel
- r373 eindbotjes (puntje van een keten, geen kinderen, naam op _end) horen geen gewicht te krijgen

## oppervlak.py

- r1-9 bestand: Click Bind v0.2.3: gewicht alleen langs het oppervlak van het eigen ledemaat.

  Bij een figuur waarvan de hand tegen de heup ligt (Meshy Survivor), smelt de grove huid hand en heup samen en
  krijgt een stuk heup gewicht van de hand. In de mesh zelf ligt dat stuk heup dichtbij de hand (in rechte lijn)
  maar ver weg langs het oppervlak (via arm, schouder en romp). Per bot: de stukken van de mesh waar het bot gewicht
  geeft, en het stuk dat het dichtst bij het bot ligt houdt het. Een ander stuk op dezelfde aaneengesloten mesh dat in
  rechte lijn dichtbij ligt maar langs het oppervlak veel verder, verliest dat gewicht. Losse stukken (haarlokken,
  knopen, losse delen) raakt deze stap niet: daar is geen weg langs het oppervlak.
- r18 `DREMPEL = 0.02`: een punt hoort bij het gebied van een bot vanaf dit gewicht
- r19 `VERHOUDING = 3.0`: langs het oppervlak meer dan zo vaak verder dan in rechte lijn: een lek
- r20 `MIN_WEG = 0.12`: en minstens dit deel van de modelhoogte langs het oppervlak
- r24 _graaf: Wereldpunten, randen (ook tussen punten op dezelfde plek) en randlengtes.
- r56 _weg: Kortste weg langs de randen vanaf de punten in bron, tot grens.
- r78 _vullen: Punten zonder gewicht nemen het gemiddelde van hun buren over, stap voor stap.
- r96 langs_oppervlak: Geeft (nieuwe Ws, aantal punten waar een bot gewicht verloor).

## posecontrole.py

- r1-8 bestand: Click Bind: posecontrole na het binden.

  Zonder iets in de scène te veranderen: bovenarmen 65 graden omhoog, dan per been de dij 40 graden naar voren
  met de knie 80 graden terug. De punten bewegen we zelf (lineair, zoals de Armature-modifier) met de nieuwe
  gewichten. Per rand meten we hoeveel langer hij wordt, gedeeld door de hoogte van het model (meting van Codex:
  eigen gewichten van een model 0,7 tot 1,8 procent, een mislukte binding 11 tot 17 procent). Boven REK een
  waarschuwing met de plek: het bot dat daar het meeste gewicht heeft.
- r16 `REK = 0.10`: waarschuwen vanaf deze verlenging van een rand, als deel van de modelhoogte
- r22 _hoofdketen: Van een zijbot langs het kind met de meeste nakomelingen; het eerste lange bot is de bovenarm of dij.
- r26 lengte van gewricht tot gewricht (de staart van een bot wijst soms naar een kort hulpbot)
- r32 ledematen: {'arm': [(kant, [boven, onder]), ...], 'been': [...]} uit de vorm van de rig, niet uit de namen.
- r50 `continue`: draagt botten van de andere kant: romp, geen ledemaat
- r52 `uit["been"].append((int(k[b.name]), keten[:2], (lengte, 0)))`: loopt tot bij de grond
- r54-55 hoog aan de romp: een arm, ook als hij recht naar beneden hangt. Van haar en oorbellen onderscheiden
  door de hand: de arm draagt de meeste botten
- r57 per kant alleen de beste keten (geen staart, rok of haar)
- r87 _bot_matrices: Wereldmatrix per bot in botten, met de eigen draaiingen (bot -> 4x4 om zijn rustgewricht).
- r100 _plek: Naam voor de plek: het zwaarste bot dat geen stuurbot is; een wapen- of handslot telt als zijn ouder.
- r115 _hand: Het bot na de onderarm in de keten: het kind met de meeste nakomelingen (geen stuur- of slotbot).
- r122 controle: objs en Ws (N x B) zoals ze geschreven worden. Geeft (waarschuwingen, grootste rek).
- r126 `links_x = Vector((0, 0, 1)).cross(voor).x`: de linkerkant van het figuur ligt aan deze kant van X
- r127 `zij = lambda s: "left" if s * links_x > 0 else "right"`: noqa: E731
- r165 de draaiende keten (met alles eronder) heeft geen enkel gewicht: dan beweegt er niets

## strikt.py

- r1-4 bestand: Click Bind, proef "strikt" (standaard uit): lekken tussen ledematen tegengaan met de zicht-regel van
  Blender's heat weighting op het origineel, en onzekere punten invullen vanuit hun buren
  (idee uit Robust Skin Weights Transfer via Weight Inpainting, Abdrashitov e.a. 2023).
  Op ons eigen figuur in A-pose 58 tegen 62 lekkende punten, op VRoid slechter: daarom uit.
- r11-12 invullen: Onzekere punten krijgen het gemiddelde van hun buren; zekere punten liggen vast. Een stuk van het
  model zonder enig zeker punt houdt zijn eigen gewichten (daar is niets beters om uit te putten).
- r38-41 zicht: Heat-regel van Blender, op het origineel: een bot telt alleen als je het vanaf het punt kunt zien
  (de lijn naar het dichtstbijzijnde punt op het bot gaat door geen ander oppervlak). True voor punten
  waar botten die je niet kunt zien samen meer dan drempel van het gewicht hebben: daar is gewicht
  overgelekt, bijvoorbeeld van een arm die in de huid aan het lijf vastgroeide.
