# Keuring vroid-glad (Click Joints Pro 1.2.31, niet uitgebracht), 15 dec 2026, keurder-vroid-glad
Wat ik keurde: `click_joints/betaald/glad.py` (nieuw, 181 regels), registratie in `betaald/__init__.py` (git diff), alinea onderaan `architectuur.md`, `proeven/vroid-glad/proef_glad.py` (243 regels), beelden `commercie/plaatsrij/vroid-glad/remesh-voor-na.jpg`, `figuur-voor-na.jpg`, `dortus-uitgaven/recept-video/eerlijk-hoofd/glad/hoofd-B.png`, logs `bouw-A.log` en `bouw-B.log`.
Akkoord: **nee**

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Ringen om de ogen zijn duidelijk weg, op beide beelden (remesh-stap en Figure from rig). Doel "gladder gezicht" gehaald. | Feit (beeld) | hoog | |
| A2 | Kraag en strik zijn **slechter**, niet beter. In `hoofd-B.png` en `figuur-voor-na.jpg` rechts: rafelige schilfers op beide schouders langs de kraag, een gerafelde strik met losse punten, en in de nekkom van het hoofd een versplinterde kraagrand. Bij A waren er drie ronde gaatjes in de nek; bij B zijn die weg maar vervangen door scherven. Doel "zonder gaten in kraag en nek" is daarmee niet als verbetering te verkopen. | Feit (beeld) | hoog | Close-up van kraag en strik A naast B |
| A3 | Haar is niet "heel": in B een zwart gat in het haar rechts naast het oor (`hoofd-B.png` rond x 760, y 290; `figuur-voor-na.jpg` rechts rond x 1320, y 245), en donkere scheuren tussen de lokken bovenop de kruin (ook al in de remesh-stap zelf zichtbaar). A had dat gat niet. | Feit (beeld) | hoog | Zelfde aanzicht van achter/zij, en losse-eilandtelling van het hoofddeel |
| A4 | **Schaalfout bij een niet-identieke matrix.** De kleine stukken en de lijm staan als objecten in `cj_glad` met matrix_world = identiteit (`glad.py:137-140`), het doelobject `a` krijgt `matrix_world = naar` (r.144). De booleaanse modifier zet operanden om met inv(a.world) @ o.world, dus alle stukken komen met inv(naar) verschoven/geschaald/gedraaid terecht. De meshes staan al in de ruimte van `naar` (zie `samen_mesh`). Bij VRoid D is `naar` vermoedelijk de identiteit, daarom zag de proef het niet. Bij een Mixamo-FBX (rig schaal 0,01 en 90 graden gedraaid, zie #1182 in `gesloten.py:188`) staan haar en lijm 100 keer te groot en gedraaid; de lijm is een kopie van het hele figuur, dus de union wordt een reus. `foute_randen` vangt dat niet (het is gewoon manifold). Oplossing voor de bouwer: elk object in `col` ook `matrix_world = naar`, of `a` op de identiteit laten. | Feit (code), uitkomst vermoeden | hoog (code) / midden (hoe erg) | Make watertight op een Mixamo-figuur (rig schaal 0,01) met glad aan; maten voor/na vergelijken |
| A5 | 429 tegen 29 weggehaalde "loose bits". Waarschijnlijk dunne eilanden (wimpers, lokpunten, strikpunten) waarvan de eigen remesh de lijm niet raakt, want de lijm ligt 1,5 voxel naar binnen. Die vallen dan los en de snipperstap gooit ze weg: stukken van het model verdwijnen zonder dat de koper het merkt, en de melding zegt "thin hair strands" terwijl het ook strik of wimpers kan zijn. Ook het zwarte gat in A3 past hierbij. | Vermoeden | midden | In `figuur-B.blend` vóór de snipperstap de 429 stukken tonen of hun maat en plek loggen |
| A6 | Zes keer "The parts overlap before they move" in B, nul in A. Dat zijn herkansingen van de plaatslus (`rig.py:1309`), alle 9 gewrichten landen toch. Wel een teken dat de mesh rond de gewrichten anders (rommeliger) is, en het kost tijd. | Feit (log) + vermoeden over oorzaak | midden | Per melding welk gewricht; vergelijk binnenkant van de mesh rond die gewrichten |
| A7 | Kosten: piek 3,36 GB tegen 3,08 GB (Figure from rig), 336 s tegen 240 s (+40%). Remesh-stap alleen 2,47 GB tegen 1,10 GB. Op een laptop van 8 GB haalbaar, maar 40% trager voor een resultaat dat op kraag en haar slechter is. | Feit (log, GEZIEN) | hoog | |
| A8 | Blender 4.2 en 4.5 zonder SDF-nodes: `kan()` geeft False, dan de oude remesh. Klopt. | Feit (code) | hoog | |
| A9 | `beeldje.py:108` roept `gesloten._remesh` via de module aan en krijgt dus ook de nieuwe remesh, met de schil-stukken uit het beeldje als "kleine eilanden". Niet getest in de proef. Zelfde schaalfout als A4 als `naar` daar geen identiteit is. | Feit (code), gevolg vermoeden | midden | Beeldje maken op VRoid en Mixamo met glad aan |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Gratis deel (`gesloten.py`) ongewijzigd; `naden.py`, `e2e/toetsen_dun.py`, `grof_net.py` niet aangeraakt (git status). | Feit | hoog | gratis gelijk, bestanden van een ander |
| B2 | Bestanden onder 400 regels (181 en 243). | Feit | hoog | |
| B3 | `architectuur.md` bijgewerkt, met GEZIEN. Maar de alinea belooft "heel haar" en "gaten in kraag en strik" opgelost; het beeld laat dat niet zien (A2, A3). | Feit | hoog | eerlijk, belof niet meer dan getest |
| B4 | Lek bij opruimen: de invoer-mesh `_stuk(basis, ~klein[lab])` (r.121) wordt nooit verwijderd (staat niet in `meshes`), en `m1` lekt als `oud(...)` een fout geeft (r.129-131). Weesmeshes blijven tot opslaan in het geheugen; bij een groot figuur kost dat RAM. | Feit (code) | hoog | opruimen bij fout |
| B5 | `except Exception: return None` slikt elke fout stil; de koper en het log zien niet dat glad mislukte. Minstens één logregel. | Feit | hoog | |
| B6 | Geen test in `e2e` voor glad (niet aangepast, maar ook niet toegevoegd). | Feit | midden | |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Het gezicht is het eerste waar een VRoid-koper naar kijkt, en dat is echt beter. Maar de schilfers op de schouders en de gerafelde strik vallen in een render net zo snel op, en het zwarte gat in het haar ook. Een koper ziet "kapot" in plaats van "ruw". | Glad alleen op het hoofd (gezicht en ogen) toepassen, kraag en strik via de oude weg; of dunne kleine eilanden niet apart remeshen | midden |
| C2 | 40% langer wachten zonder melding waarom. | Voortgangsregel "Smoothing face and hair..." | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit? | 5 | Gezicht beter, kraag/strik/haar slechter dan A (`hoofd-B.png` naast `figuur-voor-na.jpg` links) |
| Zou ik het kopen op basis hiervan? | 5 | Schilfers en gat zijn zichtbaar in een gewone render |
| Zou Thijs er trots op zijn? | 5 | Ruil van één fout voor een andere |

## Moet (blokkeert akkoord)
1. **A4**: stukken in `cj_glad` op dezelfde matrix als `a` zetten (of `a` op identiteit), en testen op een figuur met niet-identieke matrix (Mixamo, schaal 0,01). Zekerheid hoog.
2. **A2/A3**: kraag, strik en haar mogen niet slechter zijn dan A. Nu: schilfers op schouders en in de nekkom, gerafelde strik, zwart gat in het haar rechts. Zekerheid hoog (beeld).
3. **A5**: uitzoeken wat de 400 extra weggehaalde stukken zijn; geen modeldelen stil weggooien. Zekerheid midden.
4. **B4**: lek van de `_stuk`-mesh (r.121) en `m1` bij een fout dichten. Zekerheid hoog.
5. **B3**: alinea in `architectuur.md` pas "heel haar, geen gaten in kraag" laten zeggen als het beeld dat laat zien.

## Kan (mag later)
- B5: logregel bij een stille terugval naar de oude remesh.
- A6: de zes overlap-herkansingen verklaren.
- A9: beeldje met glad testen.
- C2: voortgangsmelding.
- `eilanden()` loopt in Python over alle randen; bij grote meshes traag (numpy of `bmesh`-eilanden kan sneller).
