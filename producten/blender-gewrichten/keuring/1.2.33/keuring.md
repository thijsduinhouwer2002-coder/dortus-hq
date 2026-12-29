# Keuring Click Joints Pro 1.2.33 "botten die niet langs hun lid liggen", 28 dec 2026, aparte keurder
Wat ik keurde: commit 9d03dc3f, recht_bot.py en rig.py; zip z33 (nieuw) naast z32 (oud)
**Akkoord: nee, cijfer 6**

Het doel op AvatarSample_D is gehaald. Er zijn twee achteruitgangen ten opzichte van 1.2.32. Een bestaande CI-toets staat rood in 4.2.23, 5.2.3 en 5.3.0.

## Moet
### M1 (hoog, feit): de gespiegelde knie buigt opzij als maar een kant een grens heeft
Oorzaak (code gelezen): draaien() slaat een bot met grens over en draait het andere wel. spiegel_stops geeft de kant (+1/-1) van het niet-gedraaide bot door aan het gedraaide bot. Met een stop slaat _uit_rig buig_naar over.
Stappen op het echte model: AvatarSample_D, Bone Dir BLENDER, 300 mm, Make watertight, Limit Rotation X 0 tot 120 (LOCAL) alleen op het linker scheenbot, Figure from rig, 5.3.0. Script /tmp/keur33/d2.py, logs LO.log en LN.log.
| | Linkerknie, buigkant | Rechterknie, buigkant | Melding rechterknie |
|---|---|---|---|
| oud | (0,-1,0) naar achteren | (0,-1,0) naar achteren | 0-120 mirror |
| nieuw | (0,-1,0) naar achteren | **(1,0,0) opzij** | 0-120 mirror, geen waarschuwing |
Nieuw meldt 9 gewrichten zonder waarschuwing; de koper merkt het pas na het printen.
Klein: `/tmp/keur33/s.sh 5.3.0 33 x knieL` (en 32). Nieuw: buigkant (1,0,0), bereik 52 in plaats van 120. Met grens -120 tot 0 (`knieLneg`): buigkant (-1,0,0), oud (0,1,0).
Een grens op beide knieen of op een elleboog gaf dezelfde buigkant als oud.

### M2 (hoog, feit): schouders vallen weg bij korte botten; toetsen_rig_omhoog.py faalt
Stappen: `blender -b --factory-startup --python e2e/toetsen_rig_omhoog.py -- <zip>`
| Blender | oud | nieuw |
|---|---|---|
| 5.3.0 | 0 FOUT | 1 FOUT: "1 kogels bij nek en schouders geplaatst" |
| 5.2.3 | niet gedraaid | 1 FOUT, dezelfde |
| 4.2.23 | 0 FOUT | 1 FOUT, dezelfde |
Nek-figuur: van 8 naar 7 gewrichten, beide schouders weg met "the cut would take both arms (they touch here)". Dat klopt niet, de armen raken elkaar niet.
Oorzaak: rig.driekwart nam bij een scheef bot de kop van het kind. Het rechtgezette bot telt niet meer als scheef, dus het punt ligt op 3/4 van de korte botlengte, nog in de romp. Bewezen: met driekwart tijdelijk altijd naar het kind (alleen in het geheugen, /tmp/keur33/p.py) komen beide schouders terug en zijn er 9 van 9.
Grens: botlengte 0,33 of minder van de afstand tot het kind faalt; 0,4, 0,5 en 1 gaan goed. Op AvatarSample_D is dit 0,49 bij de schouder en 0,20 bij de heup, dus een echte avatar kan eronder komen (vermoeden, niet gezien).
Ook mis bij een armature met schaal 0,01, een kwartslag gedraaide figuur, een voet zonder teen en een grens op een dij: alle met botten van 8 mm.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Bewijs |
|---|---|---|---|---|
| A1 | AvatarSample_D, BLENDER, nieuw: 9 gewrichten (oud 4). Gelijk aan TEMPERANCE met de oude zip | feit | hoog | DN.log, DO.log |
| A2 | Bereik gelijk aan TEMPERANCE: ellebogen en knieen 135, nek en schouders 20, heupen 56 en 60 | feit | hoog | idem |
| A3 | Knieen naar achteren, ellebogen en heupen naar voren (figuur kijkt naar +Y) | feit | hoog | idem |
| A4 | Alle 10 delen gesloten; volume per deel binnen 1% van TEMPERANCE | feit | hoog | idem |
| A5 | De rig bleef ongewijzigd (rust en pose, 5 decimalen) in alle synthetische proeven | feit | hoog | a-33.log, b-33.log |
| A6 | A, B en HairSample_Male: 2 gewrichten, oud en nieuw | feit uit logs van de bouwer | midden | /tmp/vr/log |
| A7 | 4.2.23, D: nieuw BLENDER 7, oud TEMPERANCE 6 | feit uit logs van de bouwer | midden | N42, O42 |
| A8 | Geen verschil in aantal, bereik en buigkant bij een goede rig, ook met mouw- of rokbotten, bij een losse IK-voet en bij een armpose van 30 graden | feit | hoog | a- en b-logs |
| A9 | Gespiegelde armature: 8 in plaats van 7 gewrichten, buigrichting gelijk | feit | hoog | b-logs |
| A10 | Geforceerde tweede ronde (rig_dicht): 8 en 8, net als oud. Daarna vindt elk deel zijn rig en lukt de knop Ankle | feit | midden | e-33.log, e2-33.log |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Bestaande toets rood (M2) | feit | hoog | code repareren, toets niet aanpassen |
| B2 | De nieuwe CI-stap toetsen_mens met CJ_RIG_FBX=1 raakt recht_bot.py niet: de regel "straightened" komt 0 keer voor en de uitslag is gelijk aan de oude zip. Waarschijnlijk omdat het voetbot daar geen teen als kind heeft | feit; oorzaak vermoeden | hoog; midden | toets moet de wijziging dekken |
| B3 | "Een rig die goed stond merkt niets" klopt niet letterlijk: draaien() neemt de som van alle kinderen, naar_kind het verste kind. Met 8 mouwbotjes per onderarm of 12 rokbotten per dij zijn 2 goede botten toch rechtgezet. De gewrichten bleven gelijk | feit | hoog | tekst klopt met gedrag |
| B4 | rig.py is 1665 regels, dat was al zo; recht_bot.py 143. architectuur.md is bijgewerkt. Geen persoonsgegevens gezien in de diff | feit | hoog | |

## Deel C: beeld
Een stilstaand beeld van D bekeken (/tmp/keur33/DN.png): complete figuur, delen herkenbaar. De rokzoom heeft happen boven de dijen; niet met een beeld van TEMPERANCE vergeleken. Cijfer 6 geldt voor de code; winkelbeeld en vergelijking met concurrenten vielen buiten deze opdracht.

## Kan
- K1: toets toevoegen met een grens aan een kant op een rig met botten omhoog en tenen, die de buigkant nakijkt.
- K2: CI-stap van B2 een teenbot geven, of op de regel "straightened" laten letten.
- K3: in draaien() dezelfde kindkeuze als naar_kind.

## Niet kunnen controleren
- VRM-add-on: oud en nieuw stopten allebei op de tijdlimiet van 25 minuten, dus geen uitslag.
- toetsen_reis_vroid.py met de nieuwe vierde ronde zelf niet gedraaid; D wel los.
- Een eigen "lost part" voor rig_dicht: de tweede ronde is geforceerd.
- D in 5.2.3, Rigify, Meshy en Mixamo, andere paneelknoppen dan Ankle, en een echte print.
- cesium.glb heeft geen herkende botnamen; robot en knight niet gedraaid.
