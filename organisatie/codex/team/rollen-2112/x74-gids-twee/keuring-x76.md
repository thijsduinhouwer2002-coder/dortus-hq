# Keuring X76: gids Holding hands in Blender, vr 25 dec 2026
**JA, 8. Mag live met de nieuwe `site.patch`.** Zoals X74 hem aanleverde was het NEE: op beide VRoid-figuren kwam de pols nooit op het bolletje.
Alles GEZIEN, nagespeeld in Blender 5.3.0 met G en D. Klikken (botten in stap 2) en toetsen (Ctrl Tab, G, R, H, Ctrl P, Alt B) echt in een klein venster; menukeuzes via dezelfde operator, soms met botten per script gekozen.

| Stap | Uitslag | Gemeten en aangepast |
|---|---|---|
| 1 Importeren | aangepast | Temperance laat het onderarmbot 148,5 mm vóór de pols stoppen (standaard 224, Fortune 148). De zin "ends at the wrist" was fout. Tips erbij: In Front, botnaam linksboven, nog eens klikken bij het verkeerde bot |
| Nieuw: stap 2 | toegevoegd | Punt van het onderarmbot naar de pols: afstand 0,0 mm, figuur verandert 0,0 mm. Eerst `J_Sec_..LowerArm` verbergen, anders pak je dat bot (gebeurde bij beide). Met beeld voor en na |
| Rechte arm | aangepast | Loopt niet vast; "can get stuck" is weg. De elleboog blijft de kant op buigen die je hem geeft. Bij VRoid is dat R Z Z |
| 2 Bolletje op pols (nu 3) | klopt | 0,0 mm, ook bij de verschoven figuur |
| IK en Target (nu 4) | klopt na stap 2 | Pols en elleboog 0,0 mm verschoven. Zonder stap 2 sprong de arm 17 mm en miste de pols tot 148 mm. Botnamen voluit |
| Samenbrengen (nu 5) | klopt | Ctrl P > Object goed. Te laag gezet: pols 63 mm van het bolletje. Staat er nu bij |
| 3 R Y Y (nu 6) | klopt | Hand 30,0 graden om eigen as. Onderarm met IK aan: pols blijft op 0,0 mm |
| 4 Vingers | aangepast | VRoid: R X X sluit de vingers, R Z Z zwaait de duim. Individual Origins is nodig |
| 5 Apply Visual Transform | klopt | Na weghalen van IK 0,0002 mm en 0,0 graden verschil |
| 6 Controleren | aangepast | Frame Selected zoomt veel te dicht in: "zoom out" erbij. Random staat onder "Object". Alt B aan en uit klopt |
| 7 Pole Target | aangepast | Elleboog volgt, maar staat eerst 141 graden verkeerd; Pole Angle lost het op |
| Fouten | klopt | IK op het handbot: bovenarm beweegt 0,0 mm. Rigify heeft eigen IK-handen (hand_ik.L), standaard aan |

**Eindbeeld:** de handen houden elkaar echt vast, van drie kanten bekeken; kleine vingerrandjes kruisen.
**Tekst:** kop en toon zonder reclame, leest gewoon. Ongeveer 1.390 woorden (was 1.090), door stap 2. Click Together klopt: 4 van 4, 2 tot 3 cm, arm om schouder mislukt, knuffel 2 van 4 paren (stond er nog niet).
**Techniek:** past op 58f10e9 (`git apply --check`), `teller-wacht.js` erin, merktekens weg, HowTo-gegevens gelijk (7 stappen). Gids, /touch/, /touch/help/ en VRoid-gids in Edge op 360 en 1100: niets schuift opzij, geen kapot beeld. Daarna nog drie zinnen aangepast, niet opnieuw bekeken.
**Niet gedaan:** Mixamo-figuur, nieuwere VRoid-export en Chain Length 0 niet nagespeeld. Stap 2 en `forearm-bone.jpg` maakte ik zelf: laat een ander daar kort naar kijken. Komt er een nieuwe versie van de add-on, pas dan 0.1.4 aan (link en tekst).
**Ook fout elders:** `commercie/filmpjes/touch-lang/video.md` regel 25 en de oude film zeggen dat Temperance genoeg is. Dat klopt niet voor G en D.
