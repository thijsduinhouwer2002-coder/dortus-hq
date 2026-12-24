# E30: de eerste tien minuten met de gratis Click Joints (24 dec 2026)
**Uitslag:** er zijn meer muren. De ergste: het voorbeeldfiguur zie je na de klik waarschijnlijk niet, en bij elk eigen .glb zegt de melding "Click Make watertight first" terwijl die knop niet in het paneel staat. PR 1269 en 1276 lossen dit allebei niet op.
**Hoe:** code van concept-0115-c gelezen, het echte `paneel.py` met een nagemaakte layout laten tekenen, onze .glb-bestanden nagerekend, Blenders broncode op GitHub gelezen. **Blender is niet gedraaid.** GEZIEN hieronder betekent dus: in code of bestand. Wat hij "denkt" is GOK. Of deze muren de verkoop drukken weten we niet; dat meet pas 0.1.16.

## 1. De vier routes, stap voor stap
| Stap | Wat hij klikt | Wat het paneel of Blender zegt | Waar hij vastloopt | Wat hij denkt |
|---|---|---|---|---|
| **a1** voorbeeld | Load sample character | "Shift + right-click a knee, then click Place joint." | Figuur is 12 cm en staat midden in de startkubus van 2 m. Zonder kubus is het een stipje en helpt de tip "press H" niet; View > Frame Selected staat dan alleen in stap 4 van de dichte hulp | "Er gebeurt niets" |
| a2 | meteen Place joint | "Too thin here for a ball joint. Try a thicker spot.", 5 seconden onderin, plus een rood draadbolletje | De cursor stond nog op de vloer. De tekst wijst de verkeerde kant op | "Dit figuur is te dun" |
| a3 | knie, Place joint | "Joint placed. Good fit" | Goed | "Wauw" |
| a4 | andere knie, zonder de borst te kiezen | tip zegt "click the chest"; wie hem mist krijgt weer "Too thin" | Het onderbeen is nog gekozen. Vanaf gewricht 3 is de tip weg | "Waarom nu niet meer?" |
| a5 | Export STL | "3 STL files in C:\Users\...\Temp\click_joints", 5 seconden | Bestand nooit bewaard, dus een verborgen map. Geen knop om hem te openen | "Waar staan ze?" |
| **b1** eigen .glb, 1,7 m | Import | "Mesh is 1700 mm ... Convert to mm" | Kubus staat om de benen, geen tip bij een eigen model. Is een leeg object of skelet gekozen, dan zijn de knoppen grijs zonder uitleg | "Doet het niet" |
| b2 | knie, Place joint | venster: "not watertight (9440 edges ...). Click Make watertight first." | **Die knop is er niet.** Hij verschijnt pas na Check mesh, en dat staat nergens | "Welke knop?" |
| b3 | Check mesh, Make watertight | niets tijdens het rekenen | Blender reageert niet, geen teller (die zit alleen in Place joint) | "Vastgelopen" |
| b4 | Convert to mm | "the mesh now measures 170.0 mm" | Kleiner dan de 25 cm die wij aanraden. Vergroten in de slicer maakt ook de speling groter, verkleinen kleiner; dat zegt niemand | niets, tot de print |
| **c1** losse delen, klikt het lijf aan | Check, Make watertight | alleen het lijf wordt dicht | De benen doen niet mee; niets zegt dat er nog vijf delen zijn | "Hij pakt mijn been niet" |
| c2 alles gekozen, delen open | zelfde | "+ 5 parts selected, joined into one" | Goed, na de omweg van b2 | |
| c3 alles gekozen, delen dicht (STL's) | Check mesh: "is watertight" | "+ 5 parts selected, joined into one", maar er komt geen knop en Place joint snijdt alleen het gekozen deel | "joined" klopt niet | "Maar het staat er toch?" |
| c4 alles in een open net | als b | als b | Na Make watertight goed | |
| **d1** VRoid | Import | gekozen is **Face** (23 cm), dus geen waarschuwing dat het figuur 1,6 m is | Hij wijst een knie aan, de melding gaat over Face | "Ik klikte het been aan" |
| d2 | Check, Make watertight, dan pas Convert | drie delen worden een, daarna 160 mm | Lang wachten zonder teller, armen en polsen dun | "Te dun, werkt niet met anime" |
| d3 | nek | "This limb is joined to another part ..." | Haar ligt tegen de rug; tip is vaag en na 5 seconden weg | stopt |

**Harde feiten (GEZIEN):**
- 23 van onze 23 leesbare .glb-figuren hebben open randen zoals Blender ze laadt, want .glb splitst punten op elke naad. b2 raakt dus vrijwel elk eigen .glb. Alle 23 hebben een skelet; volgens de importcode is bij 19 daarna geen mesh gekozen en bij de vier VRoids het gezicht.
- `Place joint` zet het merk `cj_gesloten` niet, en het paneel toont Make watertight alleen met dat merk (`gewricht.py` 344, `paneel.py` 209).
- Een waarschuwing geeft geen venster, alleen een regel onderin: 5 seconden, in Blender 5 hooguit 800 punten breed. Onze langste tekst is bijna 300 tekens; de tip over Unit Scale staat achteraan en valt daar dus weg. Bijna elke weigering is zo'n waarschuwing.
- Elke "Too thin" laat een rood draadbolletje achter. Dat kun je per ongeluk aanklikken, en dan gaat Place joint over dat bolletje.

## 2. Script
`e30-proef.py`: zeven routes (a, b, vier keer c, d) met eigen modellen, in 4.2 en 5.3. Het volgt de knoppen in het paneel en noteert per klik antwoord, melding, tijd en of het paneel de reden toont. Standaard naast elkaar: 0.1.15-c en 0.1.15-c met mijn herstel. Ook `--versie 1269,1276`.
`python -X utf8 organisatie/codex/team/rollen-2112/e30-proef.py --alleen a`, dan zonder `--alleen`, dan `--blender 4.2`. 14 starts per Blender, hooguit 20 minuten per start, gaat verder na onderbreken. Droge proef, paneeldeel en muurherkenning zijn getest; **het Blender-deel nog niet**. Zonder scherm zie je niet of het figuur in beeld staat: daarvoor een schermbeeld in 5.3 en 4.2.

## 3. Wat lossen de twee PR's op?
| Muur | 1269 | 1276 | Blijft over |
|---|---|---|---|
| skelet of kubus gekozen (b1) | ja, tip | nee | nee |
| te groot of klein, Face (b4, d1) | tip met Unit Scale, zelf invullen | nee | half: knop "Make it 28 cm" is beter |
| losse stukken in een net | knop Join into one | ja, als ze door elkaar lopen | nee |
| volgend deel kiezen (a4) | tip vanaf gewricht 3 | nee | ja, als hij de tip mist |
| oude "Good fit" blijft staan na weigering | "Last try: nothing was cut", alleen als er al een gewricht is | nee | ja, de reden zelf |
| open mond, naden, `Arm:L`, export mislukt | nee | ja | nee |
| a1, a2, a5, b2, b3, c1, c3 | nee | nee | **ja** |

**Top vijf voor 0.1.16, uitgewerkt in `e30-muren.patch`** (past op 0.1.15-c; bij 1276 een en bij 1269 twee kleine botsingen, met de hand oplossen):
1. **Voorbeeld niet te zien (a1).** De knop doet zelf Frame Selected. De kijker komt dan ook binnen de kubus, dus die zit niet meer in de weg (GOK, eerst op het scherm bekijken).
2. **Knop uit de melding ontbreekt (b2).** Een regel: Place joint zet het merk, dan staat Make watertight er meteen.
3. **Verkeerd deel of cursor ernaast (a2, a4, b1, d1).** Place joint snijdt het deel waar de cursor op ligt, ook als skelet, Face of onderbeen gekozen is. Ligt hij nergens op: "The 3D cursor is not on ..." zonder bolletje. Startkubus ervoor: "press H".
4. **Reden is na 5 seconden weg.** Blijft onder Place joint staan tot de volgende klik.
5. **Export zoek (a5).** Knop "Open export folder" en "Print at 100%. Scaling changes the gap in the joint."

Zit er ook in: c3, knop "Join 6 parts into one". Nog niet: c1 (regel "5 other parts are not selected"), b3 (voor de klik "This can take a minute"), knop 28 cm. `gewricht.py` is gedeeld met Pro: alles van punt 3 werkt alleen via de knop, niet in Figure from rig, maar Pro's Place joint verandert wel mee. Niets hiervan in 0.1.15.

## 4. Wanneer merkt hij dat Pro iets oplost?
**Nu:** in de versie van Blender Extensions nooit, en dat moet zo (6.1 en 6.3). In onze eigen zip (`direct.py`) te vroeg en niet precies genoeg: drie slotjes en "Get Pro" staan er voor zijn eerste gewricht. De regel bij het derde gewricht staat op het goede moment, maar zegt "Pro reads your character's rig" ook bij het voorbeeldfiguur, dat geen skelet heeft.
**Het goede moment:** na het derde gelukte gewricht op een eigen figuur met skelet. Dan weet hij dat het werkt en dat er nog zes keer hetzelfde werk komt. Niet na een weigering: benen die in een jas vastzitten lukken met Pro ook niet (E19).
**Voorstel eigen zip:** slotjes pas na het eerste gelukte gewricht. De regel alleen als er een skelet in het bestand staat, een keer, met kruisje. Concept, nog keuren: "3 joints placed by hand. / This character has a skeleton. / Pro reads it and places the / joints it can in one click."
**Versie voor Extensions:** niets in Blender, ook geen knop naar onze handleiding, want daar staat Pro. Het moment ligt op /click-joints/free/, onder de laatste stap: "Next: your own character", met eerst de gratis weg en dan een zin over Pro voor figuren met skelet. Pas na de lopende proef daar (60 bezoeken of 20 jan).
**Meten:** `utm_content=teller` bestaat al. Leg kliks per week voor en na 0.1.16 naast elkaar.
