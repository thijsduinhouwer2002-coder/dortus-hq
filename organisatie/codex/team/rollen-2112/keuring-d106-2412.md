# Keuring D106: uitleg "benen iets open zetten" (patch D105), do 24 dec 2026
**Akkoord: NEE voor d105-benen.patch (6). JA (8) voor d106-benen.patch: de run zonder spreiden gaf om 09:50 precies 3 (ellebogen en nek), dus hij mag nu toegepast.**
Patch getest op site 4d91df1 (= origin/main 09:38): past, HTML klopt, geen dubbele ankers. Niet in een browser gezien en de stappen zijn door niemand met de hand gedaan: alleen script, broncode en bestanden.
## Moet (staat al in d106-benen.patch)
| # | Bevinding | Zekerheid | Nieuwe tekst |
|---|---|---|---|
| 1 | **Je ziet de botten niet.** Onze pagina laat Bone Dir op Temperance zetten; alleen bij de stand "Blender" zet de import "In Front" aan (`node.py`, 4.5 en 5.3). De botten zitten dan verstopt in het lichaam: "click the thigh bone" loopt vast | feit, hoog | "Show the bones. In the list at the top right, click Armature. In the panel below it, open the green tab with the small figure (Data), open Viewport Display and tick In Front." Na afloop weer uit, anders klik je het skelet aan in plaats van het lichaam |
| 2 | Verkeerde kant op: niets over gezegd. Je ziet het wel: been gaat naar binnen, of de voet staat 20 graden scheef | feit, hoog | "Did a leg swing in, or a foot tilt more? Press Ctrl + Z and type the number with the other sign." |
| 3 | Voetbot wijst van voren recht van je af en ligt op de punt van het scheenbot: je pakt snel LowerLeg | botten: feit; misklik: vermoeden | "If it says LowerLeg at the ankle, click the same spot again." |
| 4 | "Become one piece" klopt niet voor ons figuur: zonder spreiden zijn de benen bij de knie los (json, kier 0,6 mm), en toch weigert Pro | feit, hoog | "When the trouser legs touch, or almost touch, Pro usually skips the knees and hips." |
| 5 | "There is no ankle joint": er is wel een knop "More bones (ankles too)" | feit, hoog | "Figure from rig adds no ankle joints, so closing the legs tilts the soles." |
| 6 | Lange jas "still joins the legs" is alleen voorspeld | feit, hoog | "the cloth can still join the legs" |
| 7 | "[NUMBER]" en "needed 15" stonden in HTML-commentaar: niet zichtbaar op de pagina, wel in de openbare bron | feit, hoog | weggehaald, regel staat hieronder |
| 8 | docs: "there is a fix" is te mooi | oordeel | "there is something you can try in Blender", plus "results vary by model" |

Toegevoegd: de melding die Pro zelf geeft, "the cut would take both legs (they touch here)" (GEZIEN in `rig.py` en in het log van de run zonder spreiden, beide heupen). Wie daarop zoekt, vindt nu de uitleg.
## Antwoord per vraag
1. **Stappen:** menu's, knoppen en tekens kloppen in 4.5 en 5.3 (broncode; plus is met de klok mee, zelfde kant als het meetscript). Rug naar je toe klopt voor de 7 VRM 0.x-bestanden. Botnamen eindigen overal op UpperLeg, LowerLeg en Foot. De VRM Add-on is niet nagekeken.
2. **Waar:** 7 van 9, vlakke zolen en ruim 5 cm (2 x 27 mm) staan in de json. Een figuur, staat erbij. Geen belofte dat het blijft staan of dat wij printten. Alleen in 5.3 gemeten, staat erbij.
3. **3 naar 7:** leest goed, staat op drie pagina's gelijk. De 3 is ellebogen en nek, de 7 dezelfde drie plus knieën en heupen.
4. **Tegenspraak:** `/click-joints/free/` zei "Pro does not solve this". Moet mee en zit erin: "by itself", met link. `/click-joints/joint-check/` zei alleen "change the outfit"; link zit er ook in. Mag later: `joint-check/pagina.js` "Pro can't cut one leg free" (met E53), en de andere pagina's uit de tabel van D105 (blijven waar).
5. **Engels:** natuurlijk. Het blok is lang, maar elke stap is nodig. Links, `#legs`, `#outfit` en meetnaam `naar-benen-uitleg` kloppen.
## Plaatsen
- Zelfde pc, zelfde script, Pro 1.2.30, Blender 5.3 (GEZIEN, `Sakurada_Fumiriya__0.json` en `__10.json`): 3 zonder, 7 met 10 graden. Knieën en heupen werden zonder spreiden geweigerd omdat de benen aan elkaar zitten. Geen getal meer aan te passen.
- Daarna een keer in de browser kijken (kader `#legs`, ook op telefoonbreedte), met umami uit.
- De kortste versie uit D105 (mail, reactie) mist stap 1. Begin met: "Click Armature in the list at the top right, open the green Data tab, Viewport Display, tick In Front. Switch to Pose Mode ..." en eindig met "Back to Object Mode, untick In Front, click the body, ..."
- AvatarSample_A, pas na meting, onder de zin over 3 naar 7: "A second one, in a sweater and wide trousers, needed 15 instead of 10 and went from 2 to N of 9 joints."
