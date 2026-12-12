# Antwoord aan de Pro-koper met de MakeHuman-mens: T-pose herkent de botten slecht (13 dec 2026, nacht)

STATUS: GEKEURD (keuring nee, nakeuring ja: keuring-2026-12-13-everret-tpose.md). Klaar om te versturen door de hoofdchat. De hoofdchat verstuurt vanaf thijs@dortus.com in de bestaande draad "Click Joints Pro", als antwoord op zijn mail van 12 dec 23:54 ("I just tried it with a model in t-pose and it didnt detect the bones nearly as well ..."). Naam en adres staan bij Thijs. Geen bijlagen.

Zijn mail heb ik zelf niet gezien; de hoofdchat gaf de tekst en zette het bestand klaar (BasicMaleNoBones-tpose.fbx, staat bij Thijs, sha begint met 60a8fa07).

---

Subject: Re: Click Joints Pro

Hi,

Thank you for the T-pose file, that helps a lot.

I ran it in Blender 5.3 with Click Joints Pro 1.2.26 and the same steps as in my earlier mail: delete high-polyMesh, scale the rig to 300 mm, Check mesh, Figure from rig. You are right. It places the elbows, the knees and the left shoulder, and it skips the hips, the right shoulder and the neck. With the same steps your A-pose BasicMale.fbx gets 8 of 9, everything but the neck.

What I see on the T-pose model:
- Hips: with the legs straight down and close together, Click Joints finds no good spot for a hip ball.
- Right shoulder and neck: Click Joints says only a tiny ball fits there.

A step that helped for the hips: select the rig, switch to Pose Mode and go to front view. Then rotate one thigh bone at a time (mixamorig:LeftUpLeg and mixamorig:RightUpLeg) about 8 degrees, so the foot moves outward. The figure then stands with its legs a little apart. Run Figure from rig, and on your file it places 7 joints: both elbows, both knees, both hips and the left shoulder.

For the right shoulder and the neck in T-pose I don't have a way yet that I can recommend. For now the A-pose export works better.

T-pose is the most common pose, so we are going to improve this. I can't give you a date yet, but I will let you know when it is in an update.

Thijs, Dortus

---

- NA KEURING 1 (M1, keuze b): getest op zijn eigen route met zijn versie (`r14/t300`, `r14/b300`, Pro 1.2.26, 5.3.0): high-polyMesh weg, rig x0,01716 (figuur ±300 mm, mesh 0 open randen), Figure from rig. T-pose: 5 gewrichten (ellebogen, knieën, Left shoulder ±30°); overgeslagen Neck en Right shoulder "only a tiny ball fits here", beide heupen "no clean spot for a hip ball on this thigh (legs touch or the thigh is short)". Met beide dijbotten 8° naar buiten: 7 (plus Left/Right hip ±30°); overgeslagen Neck en Right shoulder. A-pose BasicMale.fbx op deze route met 1.2.26: 8 gewrichten, alleen Neck overgeslagen (`ev53/p26/log.txt`, 12 dec). De mail noemt 1.2.27 niet meer. De metingen met 1.2.27 na Convert to mm (hieronder) blijven als achtergrond: 4 en 6.
- M2: heupzin volgt nu de log (op de 300-mm-route geven beide heupen "no clean spot ... legs touch").

## Bronnen per zin, eerste versie (GEZIEN 13 dec, Blender 5.3.0, Pro 1.2.27 uit dortus-uitgaven, scratchpad `r14/`)
- Stappen en "only the elbows and knees": `r14/fig.py` op zijn T-pose-bestand (`r14/t/log.txt`): high-polyMesh weg, Convert to mm ("Unit scale 0.01: the mesh now measures 180.1 mm", de spanwijdte van de armen), mesh dicht (0 open randen), Figure from rig: 4 gewrichten (Left/Right elbow, Left/Right knee). Overgeslagen: Neck en beide schouders "only a tiny ball fits here (the bone sits near the skin), place it by hand"; Left hip "no clean spot for a hip ball on this thigh (legs touch or the thigh is short)"; Right hip "joint outside the mesh". Beeld `r14/beeld_t.png` (zelf bekeken): alleen de onderarmen en onderbenen los, de rest één deel.
- "A-pose BasicMale.fbx ... 8 of 9": zelfde script op zijn BasicMale.fbx van 11 dec (`r14/a/log.txt`): 174,8 mm, 8 gewrichten, overgeslagen alleen Neck.
- Het bestand: een rig met Mixamo-namen (65 botten); de rusthouding is een A-houding, de T-houding is een pose erop (bot LeftArm rust van z 14,0 naar 12,3, pose horizontaal op z 14,3; LeftUpLeg in pose recht omlaag). Click Joints werkt met de pose (`rig.py` gebruikt pose.bones), dus de pose is wat telt. Niet in de mail.
- "rotate each thigh bone about 8 degrees ... 6 joints": `r14/qb8/log.txt`: LeftUpLeg en RightUpLeg 8° om de voor-achteras (wereld-Y) door de botkop gedraaid, voet naar buiten (staart x 10 naar 16 mm); Figure from rig: 6 gewrichten (ellebogen, knieën, Left/Right hip ±20°); overgeslagen Neck en beide schouders "only a tiny ball fits here". In de UI is dat in vooraanzicht R met de as van het beeld; de richting zeg ik als "foot moves outward".
- "no way yet that I can recommend" voor schouders en nek: geprobeerd (a) armen 45° omlaag in Pose Mode (`r14/q45`, `r14/q45b`): schouders "too close to another joint, keep 15 mm apart", dus niet beter; (b) knop Shoulder met de hand met de 3D-cursor op de huid van de bovenarm, Shift+rechtsklik-achtig vanaf de voorkant, rotatie Y ±90° (`r14/hs`): op 15, 20, 25, 30% van de bovenarm steeds "too close to another joint, keep 20 mm apart"; Neck met de hand "too thin here" en "nothing was cut". Alleen met de cursor precies op de botas (script, `r14/h`, `r14/h2`) lukten links 15%, rechts 25% en de nek: 9 van 9, beeld `r14/beeld_pro_hand.png` (zelf bekeken). Dat kan een koper in de UI niet zo neerzetten, dus niet aangeraden.
- "We are going to improve": taak R14 in `producten/blender-gewrichten/taken.md`. Geen datum.
- "coming update (1.2.27)": de hoofdchat plaatst 1.2.27 zodra CI groen is; hij heeft nu 1.2.26. Met 1.2.26 geeft Convert to mm 17,5 mm (zie R12); als de mail eerder gaat dan 1.2.27 live is, staat dat er eerlijk als "coming".
- Niet beweerd: geprint, klikt, wanneer de verbetering komt, dat A-pose met een Mixamo-rig beter gaat (zijn A-pose-bestand met Mixamo-namen, BasicMaleNoBones.fbx van 11 dec, gaf 6: de schouders "no room on this 23 mm bone ... next to the elbow", `r14/nb/log.txt`).
