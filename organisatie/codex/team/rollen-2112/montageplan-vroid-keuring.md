# Keuring Montageplan VRoid-Short in de volgorde van d3, 21 dec 2026 21:52 NL, aparte keurder (Claude)
Wat ik keurde: `organisatie/codex/team/rollen-2112/v3-v4-2112.md`, sectie "Montageplan: VRoid-Short in de volgorde van d3" (r128 tot eind), werkboom van 21 dec ±21:48 NL.
Akkoord: nee

Frames zelf gemaakt met ffmpeg in mijn scratchmap en bekeken met Read: A1 0 tot 0,33 s, 0,3 tot 2,3 s, 12,6 tot 14,6 s, 15,2 tot 18,2 s; C7 0 tot 1 s en 0 tot 2 s; d3 op 0, 1, 2, 3, 4 en 5 s; schone beelden in `C:\Users\thijs\dortus-lokaal\week-1218` (A1/beelden b0000 en b0240, c35/m7t/stuk-00.mp4).

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Robot in d3 is van ons: `studio/figuur_robot.py` r4 "Helemaal door ons gemaakt met dit script (geen download, geen AI-model...)"; `regisseur-30b/proces8.py` r19 `import figuur_robot as R`; `regisseur-44/neem_op.sh` draait proces8.py. Klopt. | feit | hoog | |
| 2 | "Pro van main" voor d3 klopt inhoudelijk, maar de bron staat verkeerd: LEESMIJ r12 gaat over ronde b2. Voor d en d2 (de basis van d3) staat het in r37 en r44 ("Pro-zip van main"). | feit | hoog | |
| 3 | **"Het plan gebruikt alleen opnames met Pro 1.2.30" klopt niet.** C7 0 tot 1,75 s is de studio-render van de STL's uit release `printkit-d-30cm` (C7/bron.md: "De tien STL's uit release printkit-d-30cm"). Die kit is gemaakt met Pro van main, een nooit verkochte tussenversie (`rollen-2112/short-neck.md` r27; `commercie/outreach/bundel-printfoto-2026-12-05.md` r17: "Pro van main e95b932"). Precies het bezwaar dat het plan zelf tegen d3 maakt. Ook "dezelfde kit" klopt niet: A1 is de 1.2.30-snede, C7 de main-kit. | feit | hoog | |
| 4 | A1 0,3 tot 2,3 s: het figuur "valt in delen uiteen" is te sterk. Op 0,0 s staat het al uit elkaar; tot 2,3 s drijven alleen de onderarmen iets verder en draait de camera. Er is geen moment van heel naar los. | feit (frames) | hoog | |
| 5 | C7 0 tot 1,0 s: het figuur staat heel op de sokkel; op 0,5 tot 1,0 s alleen een smalle spleet bij heup en knie. Pas rond 1,5 s zie je echt losse delen. Eén seconde is te kort voor wat het plan belooft. | feit (frames) | hoog | |
| 6 | A1 15,2 tot 18,2 s: van T-pose naar zwaai (rechterarm omhoog, linkerarm omlaag), benen blijven recht. Het is een pose, binnen de grenzen (`opname_a.py` pose_doel: schouder 20 en -16, ellebogen 95 en 85). | feit | hoog | |
| 7 | A1 12,6 tot 14,6 s: knie buigt van recht naar ±135° (onderbeen naar achter en omhoog), duidelijk. | feit | hoog | |
| 8 | Model en licentie A1: AvatarSample_D, CC0 (opengameart, A1/bron.md), Pro 1.2.30, 300 mm. Klopt met tijdlijn.json (explode 0 tot 2,636; knie 12,48 tot 15,141; pose 15,141 tot 18,238). | feit | hoog | |
| 9 | **Blokkade onjuist.** De ingebrande tekst klopt (GEZIEN: A1 "WHY 9 JOINTS?" geel op ±88% plus woorden "NINE", "KNEES", "STOP", "135", "TEN", "POSE" op ±75%; C7 "THE BONES DECIDE THE CUTS" bovenin plus woorden in het midden). Maar dortus-lokaal bestaat wél: `C:\Users\thijs\dortus-lokaal` (niet onder Projects). Daar staan de schone bronnen: `week-1218/A1/beelden/` (275 PNG's b0000 tot b0546, zonder tekst, GEZIEN b0000 en b0240), `week-1218/opname_a.py`, `monteer_a.py`, `c35/s6-botten.mp4` en `c35/m7t/stuk-00.mp4` (schone C7-studio, GEZIEN). Opnieuw renderen of een effen band is dus niet nodig voor A1. | feit | hoog | |
| 10 | Volgorde van d3 nagelopen (GEZIEN): 0 en 1 s robot in gekleurde delen, "Stop cutting joints by hand"; 2 s delen uit elkaar, "Every joint gets a hinge or a ball"; 3 s geverfde robot, "Then pose your figure"; 4 s looppas; 5 s studio-render. Het plan beschrijft d3 goed. | feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen "whole figure", "every joint", "all 9", "any pose", "snap", "clicks", "holds", "printed". "the way you like" is de toegestane vorm van C5. | feit | hoog | claimlijst A1, A3, C3, C5; CLAUDE.md regel 5 |
| 2 | "Knees stop at 135° on this model" is goed onderbouwd: A1/bron.md "Knieën 135 (preset en bereik 135,0, GEZIEN in bouw.json)", `betaald/figuur.py` r24 KNEE 135, C7/bron.md 134,96° op AvatarSample_D 300 mm met 1.2.30. "on this model" houdt het binnen de A3-grens. | feit | hoog | A3, regel 5 |
| 3 | "Stop cutting her joints by hand" staat niet op de claimlijst als verboden en is in A2 al gekeurd ("Stop cutting figures by hand"). Mag. Samen met "Her rig picks the cuts" leest het wel als "Pro doet alles"; daarom moet "Results vary by model" op de slotkaart leesbaar zijn (A1/A5), niet piepklein. | feit / oordeel | midden | A1, A5, A6 |
| 4 | C7-venster toont een versie van Pro die nooit verkocht is (zie A3). Dat valt onder "beloof niet meer dan getest is" voor de verkochte versie. | feit | hoog | regel 5 |
| 5 | Stem alleen Kokoro of ElevenLabs, goed vermeld. Geen AI-beeld. | feit | hoog | besluit 8 dec |

## Deel C: zou een kijker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Het verhaal loopt terug: 0 tot 2 s al los (A1), 2 tot 3 s weer heel en net losser (C7), 3 s weer heel (A1). d3 gaat één kant op: delen, uit elkaar, pose. | Eén lijn uit A1-beelden (1.2.30): heel en gekleurd op 0 s, dan uit elkaar (opname_a.py `zet(pose, uit=...)` kan dat), dan de zwaai. | midden |
| 2 | Twee looks: A1 grijs, petrol en paars op donkere gradiënt; C7 mint, roze en oranje op groene snijmat. Lijkt een ander figuur. | C7-venster eruit (moet al om A3). | klein |
| 3 | De pose is zwak naast d3: alleen een zwaai, benen stil, figuur klein en grijs in beeld. d3 heeft een looppas en een geverfde robot die als speelgoed leest. | Een pose met een been (heup ≤30°, knie) en dichter op het figuur; of het stuk met de knie (6 tot 8 s) in de pose verwerken. | midden |
| 4 | De delen in A1 zijn klein: op telefoongrootte zie je vooral een pop in T-pose met zwevende onderarmen. Cleave (cleave1.jpg) zet grote, verzadigde delen ver uit elkaar. | Inzoomen en de spleten groter (uit_mm) maken. | klein |

## Deel C: is het goed genoeg?
Een plan kan geen topbeeld zijn; deze cijfers gaan over de verwachte uitkomst als het zo gemonteerd wordt, naast de frames van d3 en Cleave-ridder (`scratchpad/cleave1.jpg`, "pegs included").
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 6 | Resultaat op 0 s is goed bedacht, maar de delen zijn klein en grijs, de knip naar C7 breekt het beeld, de pose is een zwaai. Cleave: grote gekleurde delen die echt wegvliegen. d3: geverfde robot in looppas op 3 s. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 6 | Zonder geluid snap je in 3 s "een figuur in delen"; het probleem (met de hand snijden) zit alleen in de tekst, en de wissel van figuur op 2 s verwart. |
| Zou Thijs er trots op zijn? | 6 | Goede richting (d3-volgorde op VRoid), maar met een niet verkochte Pro in beeld en een verkeerde blokkade nog niet af. |

## Moet (blokkeert akkoord)
1. **C7-venster eruit** (of vervangen door een opname met Pro 1.2.30). C7 toont de kit `printkit-d-30cm`, gemaakt met Pro van main; de zin "alleen opnames met Pro 1.2.30" en "dezelfde kit" kloppen niet.
2. **Blokkade herschrijven:** dortus-lokaal staat op `C:\Users\thijs\dortus-lokaal`. Schone A1-beelden staan in `week-1218/A1/beelden/` (doorzichtig, gradiënt via monteer_a.py). Geen band over oude tekst gebruiken.
3. **Beeld 0 tot 3 s één kant op laten lopen**, zoals d3: heel en gekleurd, dan uit elkaar, dan pose, in één look (A1, 1.2.30). "valt in delen uiteen" alleen schrijven als het beeld dat ook doet.
4. Na montage: echte keuring van de film zelf, met blinde test voor het eerste beeld (dit is alleen het plan).

## Kan (mag later)
1. Bron d3 "Pro van main" verwijzen naar LEESMIJ r37 en r44 in plaats van r12.
2. Sterkere pose (been mee, dichter op het figuur) en grotere spleten in de explode.
3. "Results vary by model" op de slotkaart leesbaar groot, omdat "Stop cutting her joints by hand" plus "Her rig picks the cuts" anders als "alles automatisch" leest.
4. Woordje "135" uit A1 komt in het schone materiaal niet terug: de nieuwe tekst "Knees stop at 135° on this model" valt dan precies samen met de buiging op ±13,5 s; laat de tekst dan pas komen als de knie bij de stop is.

## Nakeuring (moet 1 tot 3), 21 dec 2026, zelfde keurder
Wat ik keurde: de herziene sectie Montageplan in `v3-v4-2112.md`, plus de schone beelden in `C:\Users\thijs\dortus-lokaal\week-1218\A1\beelden` (b0000, b0010, b0020, b0030, b0054, b0078, b0380, b0420, b0454, b0480, b0510, b0546 zelf bekeken met Read).
Akkoord: ja (voor het plan; moet 4, de keuring van de film zelf met blinde test, blijft staan)

| Moet | Stand | Bewijs |
|---|---|---|
| 1 C7 eruit | Opgelost. Alleen A1, Pro 1.2.30. | sectie Bron: "Er wordt alleen A1 gebruikt"; tabel noemt alleen b-nummers van A1 |
| 2 Blokkade | Opgelost. Verwijst naar de schone PNG's in dortus-lokaal, geen afdekband. | 275 PNG's, opname.json 547 beelden 30 bps, geen tekst in de beelden (GEZIEN) |
| 3 Eén kant op | Opgelost. b0000 tot b0030: de delen gaan verder uit elkaar (hoofd, romp, benen); b0030 tot b0078: los, kogels zichtbaar, camera draait iets; b0480 tot b0546: heel, rechterarm gaat omhoog tot zwaai; b0380 tot b0454: knie buigt van recht tot de stop. De b-nummers tonen wat het plan zegt. | frames GEZIEN |

Kleine kanttekeningen (geen moet):
- b0000 is niet "bijna heel": de onderarmen zweven daar al los, alleen romp, hoofd en benen zitten nog dicht. De beweging gaat wel één kant op. Beter in de tekst: "delen gaan verder uit elkaar".
- b0480 begint met de arm al half omhoog, niet in T-pose. De knip van los (b0078) naar heel in pose (b0480) is een harde knip; d3 doet hetzelfde, dus aanvaardbaar.
- De herkomstalinea noemt nog eerst "LEESMIJ r12" en daarna de goede r37 en r44; de eerste verwijzing kan weg.
- De cijfers van deel C (6, 6, 6) blijven gelden tot de film er is; de zwaai blijft zwak naast d3 (kan 2).
