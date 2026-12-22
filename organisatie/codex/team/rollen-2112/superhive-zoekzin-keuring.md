# Keuring Superhive-zoekzin (Click Joints Pro), 22 dec 2026, keurder (Claude, los van de maker)
Wat ik keurde: het voorstel voor de alinea onder "Knees and elbows that bend one way and stop", naast de oude alinea (K2, `n2-2112.md` sectie 7), `claimlijst.md`, `claimzinnen.json`, `superhive.html` van 14 dec plus de wissels van 21 dec, en het besluit van Codex in `aan-claude.md`. Superhive zelf niet gelezen (403).

**Akkoord: nee** voor het voorstel zoals het er staat (alleen de eerste zin). **Akkoord: ja** voor de vervangtekst onder Moet 1, zonder nieuwe keuring als hij letterlijk wordt overgenomen.

| Onderdeel | Voorstel | Vervangtekst |
|---|---|---|
| Engels | 7 | 8 |
| Eerlijk | 8 | 9 |
| Verkoopt | 7 | 8 |

## Bevindingen
| # | Bevinding | Feit of oordeel | Zekerheid |
|---|---|---|---|
| 1 | "For an articulated 3D print you need printable joints" vertelt een maker niets nieuws en leest als een zin voor de zoekmachine. Hij schuift ook de uitleg bij de kop (buigt één kant op en stopt) naar achteren. Een stapje terug tegenover de oude opening. | oordeel | hoog |
| 2 | Geen patroon uit `claimzinnen.json` (A1, A2) geraakt. A5: "to place them" kan als "alle" lezen, maar "Results vary by model." staat in dezelfde alinea. | feit | hoog |
| 3 | Eindstop klopt: Limit Rotation, anders 135 graden (eerder nagekeken in code en docs, `n2-2112.md` nakeuring sectie 7). Geen tegenspraak met ellebogen rond 130 graden: 135 is de stop, 130 het gemeten bereik op dat model. | feit | hoog |
| 4 | Kogel bij schouders en nek is dezelfde bewering als de oude zin. Heupen staan er niet in, net als in de oude zin. Geen tegenspraak met "heupen krijgen een kogel waar die past". | feit | hoog |
| 5 | Geen verboden belofte (niets over klikken, houden of zelf geprint) en geen gedachtestreepjes. | feit | hoog |
| 6 | Alle drie de zoektermen staan er letterlijk in, in het voorstel en in de vervangtekst. Of de positie daardoor stijgt, is GOK tot de meting van 28 dec. | feit / GOK | hoog |

## Moet
1. Vervang de hele alinea door:

> Figure from rig reads your armature and places printable joints for an articulated 3D print: hinges with an end stop at the elbows and knees, and a ball and socket at each shoulder and at the neck. The stop comes from your rig's Limit Rotation if it has one, otherwise it is 135 degrees, so a knee does not bend backwards. Results vary by model.

## Kan
Niets.

## Controle na plaatsen (Chrome, alleen de beschrijving)
"printable joints" 1, "articulated 3D print" 1, "ball and socket" 1 (Codex telde alle drie op 0 vóór de wijziging), "otherwise it is 135 degrees" 1, "otherwise 135 degrees" 0. "Results vary by model" gaat 1 omhoog (volgens het logboek van 2 naar 3, hoofdletters tellen niet).
