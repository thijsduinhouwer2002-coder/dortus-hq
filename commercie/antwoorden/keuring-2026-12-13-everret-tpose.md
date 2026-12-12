# Keuring antwoord Pro-koper T-pose, 13 dec 2026, keurder (aparte Claude)
Wat ik keurde: commercie/antwoorden/2026-12-13-everret-tpose.md (mailtekst en bronnen), logs in scratchpad r14 (t, a, nb, qb8, q45, q45b), fig.py, beeld_t.png en beeld_qb8.png (zelf bekeken)
Akkoord: nee

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | De stappen in de mail (high-polyMesh weg, Convert to mm, Figure from rig) werken alleen met 1.2.27. Die is niet live (niet in geplaatst.md of hoofdchat.md). De koper heeft 1.2.26, en in de mail van 12 dec 22:25 kreeg hij te horen dat Convert to mm op zijn bestand een bug is (17,5 mm) en dat hij met de hand naar 300 mm moet schalen. Volgt hij nu "Convert to mm", dan krijgt hij met 1.2.26 een figuur van 18 mm en "too thin" overal. De mail zegt "coming update" maar zegt niet dat de stappen pas met die update werken, en geeft geen route voor nu. | feit | hoog | 1.2.27 live in Superhive/Gumroad, of een run van de dijstap met 1.2.26 op zijn eigen 300-mm-route (S 0.01716 op de rig, Check mesh, Figure from rig) |
| A2 | Heupstap klopt met qb8: LeftUpLeg en RightUpLeg 8 graden om wereld-Y door de botkop, staart x 1,0 naar 1,6 (voet naar buiten); log "6 joints", ellebogen, knieën, Left/Right hip ±20°; overgeslagen nek en schouders. In de UI is R in vooraanzicht een draai om de kijkas, in Pose Mode om de botkop: zelfde beweging. Alleen getest op ongeveer 175 tot 180 mm na Convert to mm met 1.2.27, niet op 300 mm en niet met 1.2.26. | feit | hoog | qb8/log.txt |
| A3 | "8 of 9" voor de A-pose BasicMale.fbx klopt: a/log.txt "8 joints. Skipped: Neck"; 9 = 2 ellebogen, 2 knieën, 2 schouders, 2 heupen, nek. Ook hier met 1.2.27 en Convert to mm (174,8 mm). | feit | hoog | a/log.txt |
| A4 | T-pose "only the elbows and knees, skips hips, shoulders and neck" klopt: t/log.txt 4 gewrichten. beeld_t.png toont alleen onderarmen en onderbenen los. | feit | hoog | t/log.txt |
| A5 | Zin over de heupen: "the legs ... touch at the top, so Click Joints finds no clean spot for a hip ball". Alleen Left hip kreeg "no clean spot ... (legs touch or the thigh is short)"; Right hip kreeg "joint outside the mesh". En de melding zegt "legs touch OF thigh is short", de mail maakt er een vaststaande oorzaak van. | feit | hoog | t/log.txt |
| A6 | Schouders en nek: "Click Joints says only a tiny ball fits there" klopt letterlijk met t/log.txt. "No way yet that I can recommend" is eerlijk: q45/q45b gaven "too close to another joint", en de route die wel 9 van 9 gaf (cursor precies op de botas via script) is in de UI niet te doen. Kanttekening: in hs/, h/, h2/ staan alleen .blend-bestanden, geen log; de meldingen "keep 20 mm apart" en "too thin here" van de handroute kon ik niet in een log nalezen. Ze staan niet in de mail, alleen in de bronnen. | feit (deels niet na te lezen) | midden | log van de hs-run |
| A7 | "For now the A-pose export with the MakeHuman rig works better": klopt, 8 tegen 4 (en de Mixamo-rig in A-pose gaf 6, nb/log.txt). | feit | hoog | a, t, nb |
| A8 | beeld_qb8.png: de heupkogels zitten weer onder het kruis, de romp houdt de bovenkant van de dijen. Dat is precies wat hij op 12 dec klaagde (heupen te laag, R13). De mail zegt "places both hips" zonder te zeggen dat ze op dezelfde lage plek zitten. | feit | hoog | beeld_qb8.png |
| A9 | Met de dijen 8 graden gedraaid staat het geprinte figuur met de benen iets uit elkaar. De mail zegt dat niet; een koper die een rechte houding wil, merkt het pas na het snijden. | feit | hoog | beeld_qb8.png |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen datum beloofd ("I can't give you a date yet"). Goed. | feit | hoog | geen datum |
| B2 | Niets over printen of klikken, geen AI genoemd. Goed. | feit | hoog | eerlijk |
| B3 | check.py: "Controle openbare repo: OK". Naam en adres "staan bij Thijs". De voornaam in de bestandsnaam volgt de bestaande reeks bestanden; niet nieuw. | feit | hoog | persoonsgegevens |
| B4 | "with the coming update of Click Joints Pro (1.2.27)" is op zich eerlijk (er staat niet dat hij live is), maar zonder te zeggen dat de stappen daarvan afhangen is het misleidend in de praktijk (zie A1). | feit | hoog | alleen wat getest is |
| B5 | Toon: vriendelijk, eerlijk, geeft hem gelijk, kort. Duidelijk voor iemand die al Pose Mode kent; voor een beginner mist "selecteer eerst de rig" en "één dij tegelijk" (met beide dijen tegelijk geselecteerd draait Blender om het midden en gaat één voet naar binnen). | feit | midden | duidelijkheid |

## Deel C: toon en duidelijkheid (mail, geen beeldcijfer)
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Hij gebruikt sinds 12 dec de 300-mm-route. De nieuwe mail noemt opeens weer Convert to mm, de knop die we hem net een bug noemden. Dat verwart. | Eén zin: "these steps use 1.2.27, which fixes the Convert to mm size bug; until it is in your account, ..." met de route die nu werkt (getest), of eerlijk: wacht op 1.2.27. | klein |
| C2 | "A step that helped" is goed eerlijk geformuleerd (geen belofte). | | |

## Moet (blokkeert akkoord)
1. **A1/C1: route voor nu.** De stappen werken alleen met 1.2.27, die niet live is; met zijn 1.2.26 geeft Convert to mm 18 mm. Kies één: (a) verstuur pas als 1.2.27 live is en zeg in de mail dat hij moet bijwerken (en hoe); of (b) test de dijstap met 1.2.26 op zijn eigen route (rig naar 300 mm met S 0.01716, Check mesh, Figure from rig) en geef die stappen en dat getal; of (c) zeg expliciet dat deze stappen 1.2.27 nodig hebben en dat hij tot dan de 300-mm-route uit de vorige mail houdt, zonder een getal te noemen dat op die route niet gemeten is.
2. **A5: heupzin.** Maak de oorzaak niet stelliger dan de log: alleen de linkerheup kreeg "no clean spot (legs touch or the thigh is short)", de rechter "joint outside the mesh". Bijvoorbeeld: "Hips: with the legs straight down and close together, Click Joints finds no good spot for a hip ball."

## Kan (mag later)
1. A8: één zin dat de heupen met deze stap op dezelfde lage plek komen als op zijn A-pose-figuur (waar hij op 12 dec over schreef), zodat hij niet denkt dat dat ook opgelost is.
2. A9: zeg dat het figuur dan met de benen iets uit elkaar staat.
3. B5: "select the rig, switch to Pose Mode, and rotate one thigh at a time".
4. A6: bewaar een log van de hs-run naast de .blend, zodat de handroute na te lezen is.

## Nakeuring M1 en M2, 13 dec 2026, zelfde keurder
Akkoord: ja

| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| M1 | De mail noemt 1.2.27 niet meer en volgt zijn eigen route: Pro 1.2.26, high-polyMesh weg, rig x0,01716, Figure from rig. Nagelezen: t300 en b300 draaiden met de geïnstalleerde versie "1.2.26" (blender_manifest.toml). De mesh is na het schalen 0,31 x 0,30 x 0,05 m, dus 300 mm hoog. De logregel "mesh hoogte 0.5 mm" is een rekenfout in fig.py: daar wordt de wereldschaal twee keer toegepast. Het figuur zelf klopt. T-pose (t300/log.txt) gaf 5: ellebogen, knieën en Left shoulder ±30°. Overgeslagen: Neck en Right shoulder ("only a tiny ball fits here") en beide heupen ("no clean spot ... legs touch"). Dat is precies wat de mail zegt. Met de dijen 8 graden naar buiten (b300/log.txt; staart LeftUpLeg x 1,0 naar 1,6) gaf het 7: plus beide heupen ±30°. Overgeslagen: Neck en Right shoulder. Klopt met de mail. De A-pose op deze route met 1.2.26 in 5.3 gaf 8, alleen de nek overgeslagen (ev53/p26/log.txt). "8 of 9" klopt dus. | feit | hoog |
| M2 | "with the legs straight down and close together, Click Joints finds no good spot for a hip ball": op deze route geven beide heupen "no clean spot ... (legs touch or the thigh is short)". De zin is niet stelliger dan de log. | feit | hoog |
| Kan 2, 3 | De benen staan dan iets uit elkaar; rig selecteren, Pose Mode, vooraanzicht, één dij tegelijk. Verwerkt, duidelijk. | feit | hoog |

Kan (blokkeert niet):
1. De mail noemt de stap "Check mesh", maar fig.py roept Check mesh niet aan. Check mesh is een controle; de mesh had 0 open randen. Ik verwacht dus geen ander resultaat, maar letterlijk is deze stap niet nagespeeld.
2. Kan 1 (de heupen zitten weer laag, onder het kruis) staat er nog niet in. Op de 300-mm-route heb ik geen beeld gezien, dus ik eis het niet.
3. De logregel voor de hoogte in fig.py rekent fout. Voor een volgende meting liever m.dimensions direct loggen.

Toon is goed: vriendelijk, kort, eerlijk. Geen datum, niets over printen of klikken, geen AI.
