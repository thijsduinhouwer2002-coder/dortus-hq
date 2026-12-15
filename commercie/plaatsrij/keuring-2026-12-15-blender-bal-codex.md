# Keuring Blender-Short kogelgewricht (Codex), 2026-12-15, keurder (blender-bal codex)
Wat ik keurde: `organisatie/codex/shorts/Click-Joints-Blender.mp4` (commit 345b3cb4eb, SHA-256 begint met dcddb76fa3ea, GEZIEN) met kaart `organisatie/codex/shorts/blender-bal.md` (titel en beschrijving). Vervangt de geplande Short informatief-1b.
Akkoord: nee

Eén moet-punt: de stem opent met de absolute regel "Zero gap prints fused." Verder klopt alles en is hij beter dan informatief-1b.

**Wat de stem letterlijk zegt** (faster-whisper small.en op de audio uit de mp4, GEZIEN):
```
 0.00- 1.40  Zero gap prints fused.
 1.74- 2.86  This one has room to turn.
 3.16- 5.80  Shift A, add a sphere 20 millimeters across.
 6.18- 7.46  Shift D to copy it.
 7.60- 9.54  Then S, 1.03.
 9.82-11.54  That's 0.3 millimeters of gap.
11.82-13.72  Makers use 0.2 to 0.4.
13.92-15.50  Now add a cube for the socket.
15.84-17.90  Boolean, difference, pick the big sphere.
18.14-19.00  H to hide it.
19.14-21.38  Alt Z, and you see the gap all around.
21.62-21.86  Enjoy.
```
Dat zijn dezelfde zinnen als in `commercie/filmpjes/informatief-1b/voorlees.md` (zelfde ElevenLabs-opname), alleen staat zin 9 nu vooraan als hook.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | 1080x1920, H.264 + AAC, 30 fps, 22,2 s (ffprobe). Klopt met de kaart. | Feit | hoog | ffprobe |
| A2 | Schaalpaneel: elk beeld van 7,5 tot 8,3 s los bekeken. Scale springt in één beeld van 1.000 / 20 mm naar 1.030 / 20.6 mm op X, Y en Z; geen tussenwaarden. Daarna blijft het 1.030 en 20.6 mm. | Feit | hoog | `overgang2.jpg` in de scratchpad |
| A3 | Rekensom in beeld: "20 x 1.03 = 20.6 mm", "20.60 - 20 = 0.60 mm", "Divide by two, 0.30 mm per side", pijlen "Here: 0.30 mm". Klopt: (20,6 min 20)/2 = 0,30 mm per kant. Stem "That's 0.3 millimeters of gap" valt precies op dat beeld. Geen tegenstrijdige waarden gezien. | Feit | hoog | tegels 8 tot 12 s |
| A4 | Stem en beeld lopen gelijk: Shift A op 3,2 s, Shift D op 6,2 s, S 1.03 op 7,6 s, bereik 0.20 - 0.40 mm met "Test this range / Adjust for your printer" op 11,8 s, kubus 13,9 s, Boolean 15,8 s, H 18,1 s, Alt Z 19,1 s. | Feit | hoog | whisper-tijden naast tegels |
| A5 | Beschrijving klopt met beeld: Esc om centraal te houden ("Then Esc" in beeld), 1.03, 20.60 mm, Boolean Difference, 0.30 mm per side, test op je eigen printer. | Feit | hoog | kaart naast beelden |
| A6 | Volgorde: de doorsnede met de gat-pijlen (10 tot 13 s) staat vóór "Add a cube" (14 s). Je ziet het af resultaat voordat de kubus gemaakt is. Leest als voorproefje, maar wie meedoet kan even zoeken. | Feit (volgorde), vermoeden (verwarring) | midden | kijker laten meedoen |
| A7 | Opening: rode kogel "0 mm clearance / FUSED SHUT?" en het steeltje wiebelt een paar graden tussen 0 en 1,5 s. Een vastgeprinte kogel die beweegt is licht tegenstrijdig. | Feit (beweging), vermoeden (opvatting) | laag | 0 / 0,5 / 1,0 s naast elkaar |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | **Stem opent met "Zero gap prints fused."** als vaste regel, zonder "can". Het beeld nuanceert ("FUSED SHUT?" met vraagteken), de stem niet. Het klopt ook niet altijd: bij losse delen die je in elkaar drukt geeft 0 mm een te strakke pasvorm en geen vastgeprinte kogel; printer, slicer en materiaal maken uit. De kaart zegt zelf al dat de uitspraak "te absoluut als algemene regel" is. Wij hebben niets getest (geen printer). | Feit (wat er gezegd wordt), oordeel over absoluut | hoog | 5 Eerlijk, beloof niet meer dan getest is |
| B2 | Nergens een claim dat Dortus of Thijs printte of dat het klikt; geen "not print tested". Geen merknaam, geen prijs. | Feit | hoog | 5 Eerlijk |
| B3 | "Makers use 0.2 to 0.4" plus "Test this range / Adjust for your printer" in beeld: netjes als derden gebracht (bronnen in `informatief-1b/script.json`, Maker's Muse en Engineer3D). | Feit | hoog | 5 Eerlijk, DERDEN |
| B4 | Alles in beeld is de Blender-viewport met eenvoudige modellen (bol, kubus, kogel met steel). Geen AI-beeld, geen AI-persoon. Stem is ElevenLabs: bij plaatsen het platformlabel aan (Altered or synthetic content). | Feit | hoog | 5 Eerlijk, besluit stem 8 dec |
| B5 | Geen persoonsgegevens in beeld (UI toont alleen Collection, Ball, Cutter, Socket). | Feit | hoog | 2 Openbaar |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | De hook werkt: rood "fused" tegen groen "free to turn" met een steel die echt kantelt. Precies wat de vorige keuring miste (C3: je zag niets draaien). | niets | - |
| C2 | Elke seconde verandert er iets (tekst, inzoom op de spleet, pijlen). Geen stilstand meer zoals 1b had van 7 tot 10 s. | niets | - |
| C3 | "Enjoy." duurt 0,24 s en het laatste beeld is het groene kogelbeeld van de opening: loopt mooi rond. | niets | - |
| C4 | Doorsnede vóór de kubus (A6). | Doorsnede-inzoom na de Boolean zetten, of kort "Preview" erbij in de hoek. | midden |
| C5 | Voor wie "Leave the top exposed" niet kent: waarom de kubus zo staat wordt niet uitgelegd. | Mag zo blijven; het is een Short. | - |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Naast BlenderVitals (`commercie/filmpjes/voorbeeld-blendervitals/elke-seconde.jpg`, https://www.youtube.com/shorts/a1OIIMqWC6M): zelfde genre, toetsen groot, maar scherper, met kleur en een duidelijke voor/na. Iets meer UI dan het voorbeeld. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Rood tegen groen in de eerste 3 s houdt vast; de rekensom met pijlen geeft iets om te onthouden. Volgorde doorsnede/kubus kost even. |
| Zou Thijs er trots op zijn? | 8 | Duidelijk beter dan informatief-1b: maat genoemd, spleet zichtbaar, draaien zichtbaar. Alleen de absolute eerste zin past niet bij "beloof niet meer dan getest". |

## Moet (blokkeert akkoord)
1. **Eerste zin minder absoluut** (B1). Nu letterlijk: "Zero gap prints fused." Wordt bijvoorbeeld "Zero gap can print fused." of "Zero gap often prints fused." **Alleen in de mp4 op te lossen (Codex)**, niet in titel of beschrijving: de hoofdchat maakt die ene zin opnieuw in dezelfde ElevenLabs-stem, Codex zet hem op 0 tot 1,4 s. Snelle uitweg zonder nieuwe opname: de zin uit de stem knippen en de opening op beeld ("FUSED SHUT?") plus geluid laten dragen, "This one has room to turn" blijft. Titel en beschrijving zijn al goed (geen absolute claim) en hoeven niet te wijzigen.

## Kan (mag later)
- Doorsnede met pijlen na de Boolean-stap zetten, of als voorproefje markeren (A6, C4). Alleen mp4.
- Rode kogel in de opening niet laten wiebelen, of juist laten "vastlopen" met een klein schokje (A7). Alleen mp4.
- Bij plaatsen: AI-label voor de stem aan (YouTube "Altered or synthetic content"), net als bij 1b. Roep.

## Nakeuring 1bad1d74fd
Wat ik keurde: `organisatie/codex/shorts/Click-Joints-Blender.mp4` in commit 1bad1d74fd (SHA-256 begint met ba99db52cb3e, GEZIEN), 1080x1920, 22,2 s.
Akkoord: ja

**Wat de stem nu letterlijk zegt** (faster-whisper small.en op de audio uit de nieuwe mp4, GEZIEN):
```
 1.34- 2.86  This one has room to turn.
 3.16- 5.78  Shift A, add a sphere, 20 millimeters across.
 6.18- 9.54  Shift D to copy it, then S, 1.03.
 9.82-11.54  That's 0.3 millimeters of gap.
11.82-13.72  Makers use 0.2 to 0.4.
13.92-15.50  Now add a cube for the socket.
15.86-17.90  Boolean, difference, pick the big sphere.
18.14-18.98  H to hide it.
19.14-21.36  Alt Z, and you see the gap all around.
21.62-21.88  Enjoy.
```
| # | Punt | Bevinding | Opgelost |
|---|---|---|---|
| N1 | Moet 1: absolute zin | "Zero gap prints fused." is weg. De eerste gesproken zin is "This one has room to turn." op 1,34 s, bij de groene kogel. De opening van 0 tot 1,3 s heeft alleen muziek en effecten (gemiddeld -25,5 dB tegen -14,7 dB met stem; whisper hoort daar niets). In beeld blijft "FUSED SHUT?" met vraagteken en "0 mm clearance": een vraag, geen regel. | ja |
| N2 | Kan: doorsnede voor de kubus | De vroege doorsnede (10 tot 13 s) heeft nu bovenaan het label "PREVIEW / SECTION". De echte doorsnede na Alt Z heet "SECTION VIEW". | ja |
| N3 | Kan: rode kogel wiebelt | Steel staat op 0, 0,5 en 1,0 s in dezelfde stand. | ja |
| N4 | Niets nieuws fout | 20 mm op alle assen, scale 1.030 en 20.6 mm, "20 x 1.03 = 20.6 mm", "20.60 - 20 = 0.60 mm", "0.30 mm per side", "0.20 - 0.40 mm, Test this range, Adjust for your printer": ongewijzigd en juist. Geen claim dat wij printten of dat het klikt, geen "not print tested". Alles is de Blender-viewport, geen AI-beeld of AI-persoon. Titel en beschrijving ongewijzigd en goed. | ja |

Cijfers deel C blijven 8 / 8 / 8. Bij plaatsen: label voor de synthetische stem aan (YouTube "Altered or synthetic content").
