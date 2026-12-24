# Hats staat op pauze (24 dec 2026): wat je kunt hergebruiken

Thijs speelde de proefnacht en vond het "saai en gelimiteerd, het verveelt heel snel na 6 nachten al". Dat ging over de versie VOOR dit alles (alleen lopen erbij). Versie 2 hieronder heeft hij nog niet gespeeld. Er wordt niet verder gebouwd.
Zijn andere wens, NIET verwerkt in versie 2: in de kelder hoeft Gloop niet te lopen, dat leidt af van de vallen; lopen hoort bij uitstapjes buiten.

## Los voorbeeld: begin hier
`python3 voorbeeld/bouw.py uit.html` maakt een bestand waarin Gloop door het dorp loopt, met vier bewoners, zonder kelder of regels (H wisselt van hoed). `voorbeeld/dorp.js` is 50 regels en laat precies zien wat je minimaal moet klaarzetten. Getest: start zonder fouten.

| Bestand | Wat | Aanroep |
|---|---|---|
| 00-core | tekenvlak 640x360, gebeurtenissen, toeval, licht | `H.mk, H.on, H.emit, H.light` |
| 10-gl | licht, gloed, schaduw, kleur per wereld (WebGL2 met terugval) | `H.gl.present(kleur, gloed)` |
| 40-hatart | 40 hoeden | `H.hatart.draw(ctx, id, x, y)` |
| 41-gloopart | Gloop: lopen, happen, dreunen, druipen, hoedentoren | `H.gloopart.draw(ctx, emi, gl)` |
| 45-village | dorp van 2080 px, 36 spullen heel en kapot, feest naar alarm | `H.village.draw / drawFront / props / spots` |
| 50-heroart | mensen, 6 dorpelinguiterlijken, 5 vaste bewoners, 10 handelingen | `draw(ctx, emi, {type, vill, look, act, actT, hat})`, `bust()` voor gesprekken 64x64 |
| 70-fx | deeltjes en effecten | `H.fx.burst(soort, x, y)` |
| 71-audio | muziek (dorp, jacht, einde, 5 werelden) en geluid, zelf berekend | `H.audio.setBiome, sfx, loop` |
| 85-intro | speelbare opening: schrikken, wegrennen, hoeden pakken, vluchten | als voorbeeld van gedrag van mensen |
| 86-story + 52-story.css | gesprekken met portret, keuzes die onthouden worden | als voorbeeld |

## Beperkingen
- Alles is van OPZIJ getekend. Een spel van schuin boven, zoals Stardew Valley, vraagt nieuwe tekeningen van huizen, grond en loopbeelden naar voren en achteren. Hoeden, portretten, licht, effecten en geluid blijven dan bruikbaar.
- Bij WebGL houdt de lichtlaag licht tegen tussen de kerkergangen. In fase `intro` hangen lampen in het dorp daarom op y 98, 168, 236 of 302.
- Niemand heeft het geluid beluisterd. Snelheid is alleen op een rekenmachine zonder videokaart gemeten.

## Stand van versie 2
`python3 build.py uit.html`. Regels 74 van 74, meta, verhaal, scherm (`ui-spel`) en opening zijn groen. Nog niet: als geheel nagekeken door een onafhankelijke speler, getest op echte Windows, opnieuw als Windows-versie gebouwd.
Versie 1 staat bij commit cd51ba76 en ouder.
