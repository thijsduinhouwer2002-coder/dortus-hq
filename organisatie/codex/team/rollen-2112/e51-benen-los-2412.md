# E51: benen uit elkaar zetten voordat Pro snijdt (24 dec, 07:15; alleen voorspeld, geen Blender gedraaid)
Zet je bij een VRoid-figuur met een broek eerst de benen 10 tot 15 graden uit elkaar, dan zet Pro volgens onze voorspeller de knieën wel, en bij de gewone broek ook de heupen.
Een gebruiker kan dat nu al zelf in een paar klikken, zonder nieuwe versie: Pro neemt het figuur over zoals het in beeld staat, dus de houding hoeft niet eens toegepast (GEZIEN in de code van 1.2.30).
Voor lange jassen beloven we niets, en eerst moet Blender het bevestigen: vier runs, ongeveer 20 tot 60 minuten (GOK).
## Voorspeld op 30 cm: alle negen, tussen haakjes knieën en heupen (van 4)
| Figuur | Echt, 0 graden | 0 | 5 | 10 | 15 | 20 |
|---|---|---|---|---|---|---|
| Sakurada Fumiriya, broek | 3 (0) | 5 (0) | **9 (4)** | 9 (4) | 9 (4) | 9 (4) |
| AvatarSample_A, wijde broek | 2 (0) | 2 (0) | 2 (0) | 2 (0) | **5 (3)** | 5 (3) |
| AvatarSample_C, lange jas | 3 (0) | 4 (0) | 4 (0) | 5 (1) | 5 (2) | 6 (2) |
| AvatarSample_B, lange jas, **telt niet** | 0 (0) | 2 (0) | 6 (4) | 5 (4) | 6 (4) | 6 (4) |
| D, E / F / G, Victoria / Shino | 9 / 8 / 8 / 6 | 9 / 9 / 8 / 7 | gelijk | gelijk | gelijk | gelijk |

- **Hoe zeker?** De voorspeller had 79 van 90 goed, knie en heup 40 van 40, maar alleen bij figuren die rechtop stonden. Gespreide figuren zijn nooit met Pro vergeleken. Schouders en nek voorspelt hij slecht, dus reken bij Fumiriya op 7, niet op 9.
- **Fumiriya is stevig:** ook bij 3 graden en met grovere of fijnere blokjes 4 van 4. Kier bij de knie van 2 naar 28 mm (10 graden).
- **A:** de knieën lukken vanaf 15 graden met elke blokjesmaat, bij 12 nog niet. De heupen wisselen per blokjesmaat (0 tot 2), dus onzeker.
- **B telt niet:** de jas zit ook na het spreiden aan elkaar vanaf 5 cm boven de grond. De voorspeller haalt de hele jas weg bij de snede, Pro niet.
- **Echt bewijs, ander figuur:** op 13 dec gaf 8 graden bij een MakeHuman-figuur in Blender beide heupen erbij, van 5 naar 7 gewrichten (`commercie/antwoorden/2026-12-13-everret-tpose.md`, Pro 1.2.26).
- Armen 30 of 45 graden omlaag (A, B, Shino) helpt niet en kost soms een elleboog. Laat ze in T-houding.
## Vergeleken met andere wegen (nagebootst, knieën en heupen van 4)
| Weg | Fumiriya | A | C | Oordeel |
|---|---|---|---|---|
| Benen spreiden, 10 of 15 graden | 4 | 3 | 2 | **beste, minste werk** |
| Broek 10, 20 of 30% smaller (VRoid Studio) | 0 | 0 | 0 | helpt niet; bij Fumiriya raken ook de schoenen elkaar |
| Binnenkant pijpen 1 mm vrij van het midden (Blender) | 4 | 2 | 0 | werkt, maar is punten slepen; bij A schuift een punt 36 mm |
| Andere kleding: korte rok, of jurk tot boven de knie | | | | werkt al: D, E en Shino hebben 4 van 4 |
## Wat gaat er mis, en is dat erg voor een print?
- **Voeten scheef:** ja als je alleen de dij draait. Bij 10 graden wordt het figuur 0,4 tot 4 mm hoger doordat het op de rand van de zool staat. Draai de voet evenveel terug, dan is de zool weer vlak. Dat zit in het script en de uitleg.
- **Stof rekt uit:** broek niet zichtbaar (randen tot 4 mm bij 10 graden, 7 bij 15). Jassen wel: stukken tot 21 mm bij 10 en 26 bij 15 graden, een vlies tussen de benen. Rokken: bij 10 graden hooguit een enkele rand van 10 mm.
- **Stand:** elke voet staat ongeveer 26 mm (10 graden) of 38 mm (15) verder naar buiten; het figuur wordt hooguit 4 mm lager. Staat steviger. Elk deel wordt los geprint, dus geen extra steun door de stand (GOK).
- **Benen later weer dicht:** kan zover de heup draait en tot de stof elkaar raakt. Omdat er geen enkelgewricht is, komen de zolen dan scheef. Dus: de kleinste hoek nemen die werkt.
## Blender-script voor de hoofdchat
`python -B -X utf8 C:/Users/thijs/Projects/dortus-hq/producten/blender-gewrichten/proef-benen-los/e51-meet-benen.py`
- Fumiriya 10 en 0 graden, A 15 en 0 graden, Pro 1.2.30, in die volgorde. Met `--jas` ook B en C, met `--bewaar` een .blend om te bekijken. Tabel: `dortus-uitgaven/e51-benen-2412/tabel.md`. Voorspelling narekenen: `node --expose-gc tel.js --set hoek` in dezelfde map.
- Duur: D kostte eerder 264 s en E 695 s (GEZIEN in onze notities), hooguit 45 minuten per run. Wacht op 4,5 GB vrij geheugen en op het slot.
- Getest met een nep-Blender (hervatten, mislukte run, tabel) en nagebouwde matrices (voet 26 mm naar buiten, zool recht). **Het echte Blender-deel is nog niet gedraaid.**
- Grens: Fumiriya en A samen minstens 6 meer dan zonder spreiden, dan de uitleg plaatsen. Lukt alleen Fumiriya, dan alleen voor gewone broeken.
## Uitleg voor gebruikers (concept; pas na de Blender-proef en een keuring)
> **Trousers? Spread the legs first.** Trouser legs that touch become one piece, and Pro then skips the knees and hips.
> 1. Import and scale your character. Select the rig, switch to Pose Mode and press Numpad 1 for front view.
> 2. Click the left thigh bone (J_Bip_L_UpperLeg). Press R, type 10, press Enter. If the foot moves inward, undo and type -10.
> 3. Click the foot bone on that leg (J_Bip_L_Foot) and rotate it back by the same amount, so the sole is flat again.
> 4. Do the same on the other leg, with the opposite signs. For wide trousers use 15.
> 5. Go back to Object Mode and select the body. You don't need to apply the pose.
> 6. Click Make watertight, then Figure from rig. Long coats can still join the legs.
