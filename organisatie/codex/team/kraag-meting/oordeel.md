# Meting kraag, nek en haar bij Make watertight op VRoid (17 dec 2026, meting-kraag)

Vraag: waar ontstaan de rafelige kraag, de gaten in de nek en het gescheurde haar bij Click Joints Pro op VRoid, en hoe los je dat op? Ik heb niets gebouwd en geen productcode gewijzigd. De varianten zetten alleen constantes in een geïnstalleerde kopie van Pro (`SCHIL_VOXELS`, `MAX_VOXELS`, `voxel_mm`).

Opzet (GEZIEN): AvatarSample_D, E en G (CC0, opengameart), Blender 5.3.0, lichaam 300 mm. De werkwijze volgt `levering/maak_kit.py`: alle meshes samen en daarna Make watertight. Ik gebruikte Pro van main (d6b13b70a0, met de schil van 16 dec). De camera staat op hals, kraag en pony, vanuit dezelfde hoek, plus een tweede camera van achteren. De render is Workbench in grijs, met holtes zichtbaar. Scripts staan in `scripts/` en de ruwe cijfers in `D-meting.txt`, `E-meting.txt`, `G-meting.txt`, `D-voxelreeks.json` en `kit-stl-meting.json`.

## Beelden
- `D-bron-watertight.jpg`, `E-bron-watertight.jpg`, `G-bron-watertight.jpg` tonen per avatar drie rijen (pony, kraag en hals, achterhaar). In elke rij staan vier kolommen: de bron, Make watertight zonder schil (de code tot 16 dec), de huidige code (schil van 2 voxels, voxel 0,5) en de proef met een schil van 3 voxels.
- `D-voxelreeks.jpg`: dezelfde pony bij verschillende voxels en schildiktes.

## Cijfers (allemaal GEZIEN, eigen run 17 dec)
Make watertight geeft altijd 0 open randen. Een gat in de uitvoer is dus een tunnel door een te dunne wand, geen open rand. Daarom tel ik **genus** (het aantal tunnels in het hoofdstuk, uit V - E + F) en meet ik de **wanddikte**: een straal vanaf de huid naar binnen, 4000 punten per zone. De zone kraag is de band rond de halsbasis. De zone haar ligt boven de kin en verder dan 20 mm van de hoofdas.

| Avatar | Variant | voxel | genus | haar < 0,8 mm | haar < 1,2 mm | kraag < 0,8 mm | kraag p10 | tijd |
|---|---|---|---|---|---|---|---|---|
| D | zonder schil | 0,51 | 63 | 17,6% | 38,5% | 5,4% | 1,44 mm | 11 s |
| D | **nu: schil 2 vox** | 0,51 | 20 | 0,1% | 2,2% | 1,5% | 1,73 mm | 11 s |
| D | schil 3 vox (1,5 mm) | 0,51 | **13** | 0,4% | **0,7%** | 1,6% | **2,78 mm** | 12 s |
| E | zonder schil | 0,51 | 50 | 16,5% | 40,0% | 8,2% | 0,99 mm | 17 s |
| E | **nu: schil 2 vox** | 0,51 | 21 | 0,7% | 14,8% | 3,2% | 1,06 mm | 15 s |
| E | schil 3 vox | 0,51 | **19** | 0,2% | **0,9%** | **2,7%** | **1,52 mm** | 16 s |
| G | zonder schil | 0,51 | 90 | 16,5% | 31,2% | 13,2% | 0,69 mm | 13 s |
| G | **nu: schil 2 vox** | 0,51 | 38 | 0,3% | 5,2% | 2,9% | 1,34 mm | 14 s |
| G | schil 3 vox | 0,51 | **35** | 0,2% | **0,8%** | 3,9% | **1,76 mm** | 14 s |

Voxelreeks op D (schil steeds 2 voxels, dus dunner in mm bij een fijnere voxel):
| voxel | genus | haar < 0,8 mm | vlakken | tijd |
|---|---|---|---|---|
| 0,5 | 20 | 0,1% | 381.654 | 4 s |
| 0,4 | 30 | 0,2% | 628.914 | 6 s |
| 0,3 | 51 | 5,3% | 1.145.394 | 8 s |
| 0,25 | 74 | 14,9% | 1.664.492 | 13 s |
| 0,3, zonder schil | 113 | 23,4% | 1.140.552 | 8 s |

Voxel 0,3 met een vaste schil in mm:
| Avatar | 1,0 mm schil: genus, haar < 1,2 mm | 1,5 mm schil: genus, haar < 1,2 mm |
|---|---|---|
| D | 44, 4,9% | 43, 0,8% |
| E | 46, 18,1% | 54, 1,4% |
| G | 74, 6,7% | 83, 1,2% |

Bron (GEZIEN): D heeft 15.091 open randen (2.005 in de kraagzone, 2.932 in het haar), E heeft 10.108 (1.203 en 2.747), G heeft 11.750 (3.058 en 1.251). Haar, kraag en strik zijn plaatjes zonder dikte.

Eind-STL's van de gratis kits uit `dortus-lokaal/hoekmeting-2026-12-17` (GEZIEN, punten op exact dezelfde float32-plek samengevoegd):
| Kit | gemaakt | open randen | raakranden | V-E+F |
|---|---|---|---|---|
| D head | 16 dec (met schil) | 0 | 11 | -13 |
| D torso | 16 dec | 0 | 12 | -6 |
| E head | 14 dec (zonder schil) | 0 | 1 | -91 |
| E torso | 14 dec | 0 | 6 | 6 |
| G torso | 15 dec (zonder schil) | 0 | 26 | -146 |
Hoe negatiever V-E+F, hoe meer tunnels. E-hoofd en G-romp hebben er veel meer dan D.

## Waar het misgaat
1. **In Make watertight (GEZIEN).** De bron is heel: plaatjes zonder dikte. Na de voxel remesh zonder schil (de code tot 16 dec) staan er gaten in het achterhaar (E, duidelijk zichtbaar), spleten in de pony, rafelige randen aan de strik en de kraag (D) en 50 tot 90 tunnels per figuur. Plaatjes die dunner zijn dan een voxel vallen gedeeltelijk weg.
2. **Waarom D het minst schade had (GEZIEN uit de zipdatums):** de kit van D is op 16 dec opnieuw gemaakt met de schil. De kits van E (14 dec) en G (15 dec) zijn van vóór de schil. Codex keek dus naar twee kits met de oude code.
3. **In de Pro-stap (gedeeltelijk GEZIEN):** hier komt geen nieuw gat bij in het oppervlak. Wel komen er raakranden bij de neksnede (D: 11 in het hoofd, 12 in de romp, ook al in het verslag van 16 dec). Daarnaast haalt Pro losse snippers weg, zoals de dunne zijlok. De rafelige kraag op het eerlijke hoofdbeeld (Pro 1.2.29, `commercie/plaatsrij/eerlijk-hoofd/`) is de oude remesh, met de neksnede er dwars doorheen. Mijn eigen Pro-run met renders van de delen is twee keer niet afgekomen binnen 15 minuten per avatar. Die ontbreekt dus, en daarom heb ik de kit-STL's hierboven gemeten.

## Mislukte en afgewezen proeven
- **Fijnere voxel (0,4, 0,3, 0,25) bij een schil van 2 voxels: slechter.** Genus loopt op van 20 naar 30, 51 en 74, en het dunne haar van 0,1% naar 14,9%. De schil wordt dunner in mm en de fijnere voxel ziet meer spleten tussen haarlokken als tunnel. De strik wordt wel scherper (zie de kraagrij van D).
- **Voxel 0,3 met een vaste schil van 1,0 of 1,5 mm:** de wanden zijn dik genoeg (haar < 1,2 mm daalt tot 0,8 tot 1,4% bij 1,5 mm), maar het genus blijft 43 tot 83. Het is 3 keer zoveel vlakken en 2 tot 3 keer zo traag (22 tot 42 s). Het snijden daarna kost meer geheugen; dat heb ik niet getest (GOK: te zwaar onder Exact in 4.2).
- **Grens 600 voxels:** die speelt hier niet. Bij 300 mm wordt de voxel 0,506 tot 0,509 mm (GEZIEN).
- **Mijn Pro-run in de meting:** de time-out van 900 s was twee keer te kort (D en E). G heb ik zelf gestopt om het slot vrij te geven. De bijbehorende beelden van de Pro-delen ontbreken.

## Beste proef
**Schil 3 voxels (1,5 mm) bij voxel 0,5** (GEZIEN). Het genus is op alle drie het laagst: 13, 19 en 35, tegen 20, 21 en 38 nu. Haar dunner dan 1,2 mm daalt naar 0,7 tot 0,9%, tegen 2,2 tot 14,8% nu, en de kraag wordt dikker (p10 1,5 tot 2,8 mm). Het kost dezelfde tijd en evenveel vlakken. In beeld is het verschil met nu klein: het haar is iets voller, de E-pony is dichter en G-achterhaar heeft minder spleten. De grote winst zit tussen zonder schil en nu.

## Voorstel
1. **Nu, zonder codewijziging:** maak de gratis kits van E en G opnieuw met de huidige Pro (de schil van 16 dec), net als D op 16 dec. Dat haalt het grootste deel van de schade weg (genus E 50 naar 21, G 90 naar 38; de gaten in het achterhaar van E zijn weg in beeld). Gebruik voor het winkelbeeld alleen kits van na 16 dec 21:10.
2. **Kleine productfix (v1.3, eerst keuren):** maak de schil in `gesloten.py` niet langer 2 voxels, maar `max(2 voxels, 1,5 mm)` in wereldmaat. Bij de standaardvoxel van 0,5 is dat 3 voxels. Bij een fijnere voxel blijft de schil dan 1,5 mm en wordt hij niet dunner.
3. **Niet doen:** alleen de voxel verfijnen. Dat maakt meer gaten, niet minder.
4. **Apart en later:** de raakranden bij de neksnede (in Pro, niet in Make watertight) en een gladdere haarrand. Het trapje van 0,5 mm blijft bij elke schil.

Risico's van punt 2:
- De figuur wordt rond haar en kleren 0,5 mm dikker naar binnen. Op 16 dec ging de nek van ±20 naar ±15 graden toen de schil kwam (GEZIEN in kit-uitslag). Met 1,5 mm kan de nek of de schouder nog een stap verliezen (GOK). Meet daarom de hoeken van alle 9 gewrichten op D, E en G voor en na.
- De schil komt bovenop `dun.py` (rok 0,75 mm). Bij 1,2 mm vielen eerder de heupen weg. Daarom moeten de heupen op alle drie de avatars 9 van 9 blijven halen.
- Een open mesh met omgekeerde normalen krijgt de schil naar buiten en wordt dan 1,5 mm dikker aan de buitenkant (bezwaar K3 uit de keuring van 16 dec).
- Een kleine figuur van 100 mm krijgt naar verhouding een dikke schil. Begrens daarom op `min(1,5 mm, 3 voxels)`, of test op 100 en 150 mm.
- De gratis `gesloten.py` verandert mee. Daarvoor moeten de sha256 in `toets_zips.py` en architectuur.md bijgewerkt worden (zoals op 16 dec).

Niet beweerd: dat iets geprint is, dat het klikt of dat het printbaar is. Alleen digitale meting in Blender.
