# Retarget (gratis Blender-add-on: animatie van het ene skelet op het andere, met 19 kant-en-klare skeletlijsten)

Afkijker, zo 29 nov 2026 ±15:45 NL, issue #20. Waarom deze: "Figure from rig" van Click Joints Pro moet aan de botnamen zien welk bot een schouder, elleboog, heup, knie of nek is. Retarget doet precies dat voor 19 soorten skeletten, met één lijst per soort. Zijn lijsten zijn dus een kant-en-klare toets voor onze naamregels. Ook gelezen: MMD Tools (de add-on die MMD-figuren in Blender zet), omdat Retarget twee MMD-lijsten heeft en wij MMD nergens noemen. GitHub valt buiten de toegang van deze taak, dus beide komen uit de zip van Extensions. Niets uitgevoerd, alleen gelezen.

## Feiten (curl, GEZIEN 29 nov ±15:15)
- **Retarget** 6.0.0, zip van https://extensions.blender.org/add-ons/retarget/ (sha256 a030d02f...), Blender 5.0 en nieuwer. Maker KBS-DEV, een voortzetting van Expy Kit en Animaide. 42.136 regels Python. Licentie **GPL-3.0-or-later** (manifest). **38.196 downloads, 15 reviews, gemiddeld 5,0** (pagina en https://extensions.blender.org/add-ons/retarget/reviews/).
- **MMD Tools** 4.5.14, zip van https://extensions.blender.org/add-ons/mmd-tools/ (sha256 ed3b7818...), GPL-3.0-or-later. **645.600 downloads, 59 reviews, gemiddeld 5,0** (pagina, GEZIEN).

## Wat ze slim doen (bestand en regels)
1. **Eén bestand per skeletsoort, als gewone lijst.** `rig_mapping/presets/` heeft 19 bestanden (Mixamo, Rigify drie keer, CloudRig drie keer, Unreal twee keer, Daz 8 en 9, VRoid, MMD twee keer, Auto-Rig Pro, ActorCore, RenderPeople, MocapOnline, Mixamo Control). Elke regel zegt welk bot welke rol heeft: `skeleton.left_leg.upleg = 'LeftUpLeg'` (`Mixamo.py`). Een nieuwe soort is een nieuw bestand, geen nieuwe regel in de code.
2. **Eerst de soort van het hele skelet, dan pas de botten.** `preset_handler.py` r. 75 tot 104 (`findPreset`): de lijst waarvan de meeste namen in de rig staan wint; staat elke naam erin, dan stopt hij meteen. Een naam als "Leg" krijgt zo zijn betekenis uit het skelet: bij Mixamo is LeftLeg het onderbeen, bij MMD is Leg het bovenbeen.
3. **Voorvoegsel één keer.** `preset_handler.py` r. 445 tot 450: alles tot de laatste ":" van het eerste bot is het voorvoegsel, en dat plakt hij voor elke naam uit de lijst (zelfde idee als Mixamo Rig, zie `mixamo-rig.md`).
4. **Zelf een lijst maken in het N-paneel** (paginatekst: "You can add your own preset in the N-panel"). Een rig die er niet tussen zit, kan de gebruiker zelf koppelen en bewaren.
5. **MMD Tools zet de kant om naar Blender.** `utils.py` r. 70 tot 78: 左腕 wordt 腕.L, 右ひざ wordt ひざ.R (standaard aan, `operators/fileio.py` r. 319 tot 323). Vertalen naar Engels staat bij het importeren standaard uit ("Disabled" is de eerste keuze, `translations.py` r. 430 tot 431). Kiest de gebruiker de ingebouwde lijst, dan wordt 腕 Arm, ひじ Elbow, 足 Leg (het bovenbeen), ひざ Knee, 足首 Ankle en 首 Neck (`translations.py` r. 115, 116, 148, 150, 159, 160).

## Wat er mis gaat (en wat gebruikers zeggen)
- Retarget, 15 reviews (GEZIEN 29 nov): lof ("An absolute must have!", "you just saved my life", "Can't believe this is free"). Klachten: vingers vervormen bij het overzetten (Hspernova, 5.0.3); geen goede uitlegvideo, "It's hard to understand where to select the source rig" (Ameen-10, 2.8.2); werkt niet in 5.1 (Youen-Bouley, 5.0.1). De maker antwoordt op bijna elke review, vaak met "it's now possible".
- Fout in hun eigen lijst: `ActorCore.py` r. 22 zet de rechter onderarm op `R_ForearmTwist01`, links r. 29 op `L_Forearm`. Een draaibot in plaats van het echte bot.
- MMD Tools, 59 reviews: vooral lof ("Absolute game changer for those who want to use MMD models"); één klacht dat na verwijderen MMD-gegevens in de botten achterblijven (Nattakid-Pharpittayakul, 4.5.14).

## Wat dit betekent voor ons
**Nagerekend:** alle 209 gewrichtsbotten uit de 19 lijsten van Retarget door onze `herken()` (deel van `producten/blender-gewrichten/click_joints/betaald/rig.py` boven de operator, zonder Blender, GEZIEN 29 nov 15:30). 151 goed, 58 fout. Twaalf soorten helemaal goed (Mixamo, Rigify Deform en Metarig, Unreal 4 en 5, Daz 9, VRoid, Auto-Rig Pro, RenderPeople, MocapOnline). Geen enkel draaibot telt per ongeluk als gewricht (0, GEZIEN). De bedieningsbotten (Mixamo Control 0/11, CloudRig Control 0/11, Rigify `upper_arm_fk`) zijn geen gat: die rigs hebben ook vervormende botten die wij wel lezen.

De echte gaten:
1. **MMD: 0 van 11, en met Engelse namen gaat het fout.** Met de standaard van MMD Tools (腕.L, ひじ.L, 足.L, ひざ.L, 足首.L, 首) vindt Figure from rig niets: "No shoulders, elbows, hips, knees or neck found" (`rig.py` r. 665). Met de Engelse namen erger: `Leg.L` wordt een **knie op de heup** (bij MMD is Leg het bovenbeen), en `Knee.L` en `Elbow.L` kennen we niet (`herken` geeft `None`, GEZIEN). Dan staat er een scharnier met eindstop waar een kogel hoort, en geen gewricht in knie en elleboog. MMD-figuren zijn anime-poppetjes, precies wat mensen als actiefiguur willen printen (GOK); MMD Tools heeft 645.600 downloads (GEZIEN).
2. **Gewone namen Knee, Elbow, Ankle kennen we niet.** `Knee.L`, `knee_L`, `Elbow.R`, `ankle_L` geven `None` (GEZIEN). Ook CloudRig (de rig van Blender Studio) noemt zijn knie zo: metarig 9/11, vervormend 3/11, want `DEF-Thigh_1.L` en `DEF-Knee_1.L` hebben een volgnummer `_1` dat wij niet weghalen.
3. **Daz 8: de nek** heet `neckLower` (10/11).

Lessen voor de bouw (gezet als #542 bij Bram):
- "knee", "elbow", "ankle" als kern; de MMD-namen 腕, ひじ, 足, ひざ, 足首, 首 (met .L/.R en met 左/右 vooraan); "neckLower"; volgnummer `_1` achteraan weghalen.
- Net als `findPreset`: eerst naar het hele skelet kijken. Heeft dezelfde kant een "knee"-bot (of ひざ), dan is "leg" (of 足) de heup, niet de knie. Mixamo (LeftUpLeg plus LeftLeg) blijft zoals nu.
- De 19 lijsten zijn een gratis toets: `e2e/toets_namen.py` kan per soort de 11 namen krijgen.
- Later (niet nu): een eigen koppeling kiezen als Figure from rig niets vindt, zoals Retarget in het N-paneel. Pas zinnig als er klachten komen; de lat zegt nu "8 rigsoorten" en met deze fix worden het er meer.
- Ons voordeel blijft: Retarget en MMD Tools maken geen printbare delen; geen van beide raakt Click Joints.

Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.
