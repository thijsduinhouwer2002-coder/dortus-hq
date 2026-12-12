# Antwoord aan de Pro-koper met de MakeHuman-mens: heupen te laag, arm in de romp (12 dec 2026, nacht)

STATUS: GEKEURD (`commercie/antwoorden/keuring-2026-12-12-everret-heup.md`: akkoord ja, geen moet; kan 1, 2, 4, 5 en 6 verwerkt). Hoofdchat, voor versturen (kan 3): leg zijn exportedbody.png naast `ev53/p26/r/dicht.png` (scratchpad); ziet zijn romp er anders uit (een hap uit de oksel in plaats van de schouderkop aan de romp), dan klopt de schouderzin niet en eerst terug naar mij. Niets verstuurd.
De hoofdchat verstuurt vanaf thijs@dortus.com in de bestaande draad "Click Joints Pro", als antwoord op zijn mails van 12 dec 23:32 ("I've got it working in blender 5.3 ... I feel like the hip joints need to be much higher", met blenderscreenshotHL.png) en 23:34 ("It also cuts a large portion of the arm out of the body", met exportedbody.png). Naam en adres staan bij Thijs. Geen bijlagen.

Zijn screenshots heb ik zelf niet gezien (niet in de Gmail-koppeling van deze sessie te vinden); de hoofdchat beschreef ze. Wat hij ziet klopt met mijn eigen nabouw (zie bronnen).

---

Subject: Re: Click Joints Pro

Hi,

Great to hear it works in 5.3, and that you got the neck in by hand. Thank you for the screenshots, they make it very clear.

You are right on both. I ran your BasicMale.fbx at 300 mm in Blender 5.3 with the steps from my last mail, and I see the same thing:

- The hip cut sits on the thigh, about 16 mm below the top of the thigh bone, just under the crotch. So the body part keeps the top of both thighs.
- The shoulder cut sits about a third of the way down the upper arm, so the body part keeps the top of each arm.

Click Joints cuts straight across the limb, and it moves the cut down the limb until the ball joint has room to turn without hitting the body. I think that on your model, with the legs close together and the arms close to the chest, this pushes the cut lower than where you would put it.

I tried placing the hips and shoulders by hand, with the 3D cursor near the top of the thigh and the upper arm, also with a smaller ball, but on your model Click Joints then says "Too thin here for a ball joint". So right now I don't have a way to get them higher that I can recommend.

We are going to improve where the hips and shoulders go on models like yours. I can't give you a date yet, but I will let you know when it is in an update.

Thijs, Dortus

---

## Bronnen per zin (GEZIEN 12 dec, Blender 5.3.0, Pro 1.2.26, scratchpad `ev53/`)
- "works in 5.3", "I see the same thing": `ev53/p26/log.txt`, zijn BasicMale.fbx met de stappen uit de mail van 22:25 (high-polyMesh weg, rig x0,01716 naar 300 mm, Check mesh, Figure from rig): 8 gewrichten in 35 s, overgeslagen alleen "Neck (only a tiny ball fits here ...)"; dat past bij zijn "I had to manually place the neck".
- "hip cut about 16 mm below the top of the thigh bone": `ev53/meet.py` op `pro_figuur.blend`: Left/Right hip punt z 143,9 mm, kop van thigh_l z 160,2 mm, 16,5 mm langs het bot (bot 73,7 mm). Beeld `ev53/p26/r/dicht.png` (zelf bekeken): de romp loopt door tot net onder het kruis, de dijen beginnen daaronder.
- "shoulder cut a third of the way down the upper arm": Left/Right shoulder punt 14,5 mm van de kop van upperarm_l langs het bot (bot 43,6 mm, dus 33%). Romp-deel x -49,1 tot 49,1 mm, kop upperarm_l x 32,3 mm. Op `dicht.png` hoort de bovenkant van de bovenarm (schouderkop) bij de romp.
- "moves the cut down the limb until the ball has room": `click_joints/betaald/rig.py` kogel_schuif (r. 277 e.v.): de kogel schuift langs de lidas uit de romp, eerst tot de hele bolnaad buiten de romp ligt (vol bereik). Uitleg in gewone woorden, geen belofte.
- "tried higher by hand ... Too thin here for a ball joint": `ev53/hand/` op het ongesneden figuur (`pro_voor_rig.blend`), knoppen Hip en Shoulder met de 3D-cursor: heup op 0, 5, 10% van het dijbot langs het bot en op 7, 12, 20% rechtop; schouder op 0, 10, 20% van de bovenarm langs het bot. Alle negen: "Too thin here for a ball joint. Try a thicker spot." Keuring kan 1: ook met Auto uit en een kleinere kogel (heup 8 en 12 mm op 0%, 10 mm op 10%; schouder 6 en 8 mm op 0%, 8 mm op 10%, mappen `ev53/hand/k_*`): alle zes dezelfde melding. Niet alle plekken liggen hoger dan de automatische (heup 20% rechtop is ongeveer even hoog); ook daar weigert de knop met de hand, dat staat als los punt in R13. Daarom "I don't have a way ... that I can recommend".
- "We are going to improve": opdracht hoofdchat, taak R13 in `producten/blender-gewrichten/taken.md`. Geen datum.
- Niet beweerd: geprint, klikt, wanneer de verbetering komt, hoe hoog het straks wordt.
