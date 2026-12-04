# Keuring #879 nette deelnamen na Figure from rig (#858), vr 4 dec 2026, Daan
Wat ik keurde: commit 344481d (`betaald/rig.py`) in de zip 1.2.14 (e9a2223), changelogregel in `winkel/pro-volgende.md`, e2e 47406163387.
Akkoord: nee

Proef (GEZIEN, Blender 5.3 bpy): AvatarSample_D (VRoid, CC0), Temperance, 300 mm, Make watertight, Figure from rig: 7 gewrichten, 8 zichtbare delen. Per deel de naam en waar het deel echt zit (x negatief = linkerkant van de avatar, want "left forearm" ligt op x -130..-60):

| Naam die Pro geeft | Waar het deel zit (mm) | Wat het echt is | Goed? |
|---|---|---|---|
| Body left forearm | x -130..-60, z 231..243 | linkeronderarm | ja |
| Body right forearm | x 62..130, z 232..243 | rechteronderarm | ja |
| Body left shin | x -19..-1, z 0..100 | linkeronderbeen | ja |
| Body right shin | x 1..19, z 0..100 | rechteronderbeen | ja |
| **Body body** | x -20..20, z 238..300 | **hoofd** | nee |
| **Body head** | x -64..-17, z 220..247 | **linkerbovenarm** | nee |
| **Body right upper arm** | x -36..37, z 93..257, 110k punten | **romp** | nee |
| **Body left upper arm** | x 18..67, z 220..247 | **rechterbovenarm** | nee |

## Deel A
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Scharnierdelen (knie, elleboog) krijgen de goede naam | feit | hoog | |
| A2 | Bij de kogels (nek, schouders) gaat het mis: 4 van 8 namen fout op de avatar van de zet. Het hoofd heet "body", de romp "right upper arm" | feit (tabel) | hoog | |
| A3 | Vermoedelijk kiest `noem_lid` bij een kogel de verkeerde kant als "voorbij het gewricht" (deel B is bij deze avatar na eerdere sneden niet altijd het stuk aan de kant van het lid), of schuift de naam door bij een volgende snede in een stuk dat al een naam had | vermoeden | midden | meten welk deel het kind-bot (J_Bip_C_Head, J_Bip_L_UpperArm) bevat en daarop noemen |
| A4 | De toets (`toetsen_rig.py`, "pop") controleert alleen "left shin" en "body"; geen hoofd en geen bovenarm, dus hij is groen terwijl het op een echte rig fout gaat | feit | hoog | |
| A5 | Op VRoid heet het mesh "Body", dus de romp zou "Body body" heten (dubbel woord) | feit (naam figuur "Body") | hoog | |

## Deel B
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | De changelogregel belooft dat elk deel "is named after what it is"; dat klopt nu niet | feit | hoog | beloof nooit meer dan getest is |

## Deel C
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | "Dog left shin" is beter dan "Dog_shin_L": een koper leest het meteen, ook in de map met STL-bestanden | zo houden | |
| C2 | Een STL "Body head" die een arm is, is erger dan "Body_A_A_A": de koper vertrouwt de naam en print of schaalt het verkeerde stuk | Moet 1 | midden |

| Vraag | Cijfer | Waarom |
|---|---|---|
| Op het niveau van de beste? | 5 | helft van de namen fout op de avatar van de zet |
| Zou ik het kopen? | 6 | |
| Trots? | 5 | |

## Moet
1. Op AvatarSample_D (Temperance, 300 mm) krijgen alle 8 delen de juiste naam: head, body, left/right upper arm, left/right forearm, left/right shin. Noem een deel naar het bot dat het bevat (bijvoorbeeld waar de kop van het kind-bot ligt), niet naar A of B.
2. De toets controleert ook hoofd en beide bovenarmen, op een figuur met kogels bij nek en schouders (zoals de VRoid-avatar), en faalt op de huidige code.
3. Geen dubbel woord als het mesh al "Body" heet (bijvoorbeeld "Body torso", of de naam van de rig gebruiken).

## Kan
- Verborgen tussendelen in de outliner ook netjes noemen (bijvoorbeeld "… (cut)"), want een koper ziet ze in de outliner.
