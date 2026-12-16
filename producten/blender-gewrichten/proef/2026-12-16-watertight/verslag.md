# Make watertight op VRoid: gaten in haar en kraag (16 dec 2026)

Aanleiding: Codex zag op 16 dec in de gratis VRoid-kit (release `printkit-d-30cm`, AvatarSample_D, CC0, 30 cm) gaten en
spleten in pony en haar, twee gaten in de kraag, uitsparingen onder de strik en ogen zonder iris in reliëf
(`organisatie/codex/droombeelden/stl-controle.png`).

## Oorzaak (GEZIEN)
- Niet de grens van 600 voxels. De voxel van Make watertight is standaard 0,5 mm; bij 300 mm hoog grijpt de grens
  nauwelijks in (0,5058 mm). Met de grens op 1000 kwam er 0,5000 mm uit en hetzelfde beeld (`remesh-v1000.json`).
- Wel: VRoid-haar, kraag en strik zijn plaatjes zonder dikte. Gaten dichten maakt er een dubbel plaatje van, dunner dan
  één voxel. De voxel remesh laat dat rafelen of wegvallen, en Pro haalt de losse snippers daarna weg: zo ontstaan de
  spleten in de pony en de gaten onder de strik.

## Reparatie
`click_joints/gesloten.py` (gratis en Pro, dezelfde code): elke open mesh krijgt vóór de remesh een Solidify-schil van
2 voxels naar binnen (`SCHIL_VOXELS`, `schil_erbij`). Bij een dicht lichaam ligt die schil binnen de huid; een dichte
mesh krijgt niets en blijft zoals hij was. `MAX_VOXELS` bleef 600. naden.py, toetsen_dun.py en grof_net.py niet aangeraakt.

Geprobeerd en afgewezen (beelden zelf bekeken):
| Variant | Uitslag |
|---|---|
| grens 1000 voxels | zelfde beeld, voxel 0,500 mm |
| schil 0,6 mm (zoals Make figurine) | haar beter, nog twee gaten in de kraag |
| schil 1,0 mm (2 voxels) | pony, haar, kraag en strik dicht: gekozen |
| schil 1,5 mm | gelijk aan 1,0, figuur iets dikker |
| schil van de gedichte mesh | spleten en kraaggaten bleven staan |
| iris naar voren (0,6 mm) | geen effect: de iris ligt ±1,7 mm achter het ooglid, en het dichten van het oog bedekt hem |

## Meting (GEZIEN, Blender 5.3.0 op deze laptop)
Make watertight alleen (`remesh-*.json`):
| | voxel | tijd | vlakken | dicht |
|---|---|---|---|---|
| voor | 0,5058 mm | 3,1 tot 4,3 s | 385.440 | ja |
| na | 0,5058 mm | 3,4 tot 3,6 s | 381.658 | ja |

Hele kit (`levering/maak_kit.py`, Pro van deze code, `kit-uitslag-na.json`): KLAAR, 9 gewrichten, 10 delen, niets
overgeslagen, alle 10 delen dicht volgens `is_gesloten` in Blender, 13 snippers weg, geen verlies, 236 s.

STL's los gelezen zoals een slicer (`manifold-*.json`, script: punten op exact dezelfde float32-plek zijn één punt,
daarna per rand het aantal vlakken):
| Deel | open randen (1 vlak), release | open randen, nieuw | raakranden (4 vlakken), release | raakranden, nieuw |
|---|---|---|---|---|
| head | 0 | 0 | 3 | 12 |
| torso | 0 | 0 | 6 | 12 |
| left upper arm | 0 | 0 | 5 | 5 |
| right upper arm | 0 | 0 | 10 | 3 |
| right thigh | 0 | 0 | 0 | 1 |
| overige 5 | 0 | 0 | 0 | 0 |
Elk deel van beide kits heeft 0 open randen: geen gaten. Wat overblijft zijn raakranden: twee dichte oppervlakken die
langs één rand tegen elkaar liggen (rand met 4 vlakken), bij de nek-snede op ±243 mm hoogte waar het haar de snede
raakt. Totaal release 24, nieuw 33: hoofd en romp meer, rechterbovenarm minder. Niet opgelost in deze run (zit in het
snijden van Pro, niet in Make watertight; de remesh zelf heeft er 0, `na_gesloten.stl` en `voor_gesloten.stl`).

Waarom de eigen controle "open: []" zei: `is_gesloten` telt in Blender per rand de vlakken in de topologie. Daar zijn
de twee oppervlakken losse punten op dezelfde plek, dus elke rand heeft precies 2 vlakken en het deel is dicht. Een STL
bewaart alleen plekken; wie inleest voegt punten op dezelfde plek samen en dan krijgt zo'n rand 4 vlakken. Mijn eerste
STL-controle (bmesh remove_doubles) telde die als "open" (2 open plus 1 met 3 vlakken): dat was een fout in mijn
meting, niet in de STL. De keurder zag die eerste cijfers.

## Wat anders is aan de kit (GEZIEN)
- Haar, pony en kraag zonder gaten, strik dicht (`watertight-voor-na.jpg`, `kit-stl-voor-na.jpg`).
- Nek ±15° in plaats van ±20° (het dikkere haar zit dichter op de nek). Linkerheup 0 tot 60° in plaats van 0 tot 56°.
- De schoudersnede ligt anders: het schouderstuk van de mouw zit nu aan de romp, de bovenarm is korter (37 in plaats
  van 45 mm). Zie `kit-exploded-voor-na.jpg`.
- Ogen: gelijk aan voor, nog steeds zonder iris in reliëf (zie boven).
- Trapjes van één voxel op haarranden blijven (fijnere voxel kost geheugen bij het snijden; niet in deze run).

## Tests (GEZIEN, lokaal Windows, logs in deze map)
- `toetsen_vroid_haar.py` (AvatarSample_D met haar, 300 mm, Pro van deze code, 5.3.0): KLAAR 0 FOUT, 9 gewrichten,
  10 delen, niets overgeslagen, geen cj_verlies, rok gehouden (`toetsen_vroid_haar.log`).
- `toetsen_schaal` + `toetsen_gat` (uit de achtergrondtest): 0 fouten op 5.3.0 met de gratis zip en met Pro, en op
  4.2.23 met de gratis zip (`toetsen_gat_schaal_*.log`). De hele `test_achtergrond.py` stopt op Windows in
  `toetsen_teksten` (ctypes.CDLL(None) werkt alleen op Linux en macOS), vóór de watertight-toetsen; los van deze wijziging.
- `toetsen_delen.py`: KLAAR 0 FOUT. `toetsen_dun.py`: KLAAR 0 FOUT.
- `toets_zips.py`: sha256 van `gesloten.py` bijgewerkt (op verzoek van de hoofdchat, na punt 1 en 2). Lokaal geen FOUT
  meer op gesloten.py; de overige meldingen komen van CRLF in mijn werkmap bij andere bestanden en van de versie in mijn
  eigen zipbouwer, niet van de repo.

## Nieuwe STL's (lokaal, niet in git)
`C:/Users/thijs/dortus-lokaal/printkit-d-30cm-2026-12-16/`: dezelfde bestanden als de release (kit-zip, gratis zip,
fit_test-zip, 10 losse STL's, exploded-jpg, gratis README), gemaakt met Blender 5.3.0 (de release kwam van 5.2.3 in CI).

## Uitbrengen (voor de hoofdchat)
1. Keuring `keuring/2026-12-16-watertight-schil.md`: nakeuring nee op twee punten die nu afgewerkt zijn (STL-meting, vroid-toets); de hoofdchat kijkt zelf. Hash in `toets_zips.py` is bijgewerkt.
2. Release: of de workflow `.github/workflows/printkit-d.yml` opnieuw draaien (skill `actions`), of de lokale bestanden
   over de oude heen zetten in release `printkit-d-30cm`. Let op: de workflow vergelijkt README.txt met
   `proeven/932-kit/voorbeeld_README.txt`; die zegt Neck ±20° en Left hip 0 tot 56°, dus de workflow faalt tot die twee
   regels kloppen met de nieuwe kit (na keuring).
3. Daarna Gumroad (free-vroid-figure), BOOTH (9318023) en dortus.com: links wijzen naar de release, dus alleen de beelden
   controleren (exploded.jpg is nieuw). Met curl nakijken dat de zip 200 geeft.
4. Gratis extensie en Pro: nieuwe versie volgens de skill `uitbrengen`, na groene e2e in CI.
