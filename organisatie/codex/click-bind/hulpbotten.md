# Welke botten trekken aan de hand?

**Advies aan de hoofdchat** · Ik adviseerde in de chat te wachten met verkopen, eerst de vervormingen te verbeteren en dezelfde poses opnieuw te testen. Het verkoopadvies in de [breedtetest](breedtetest.md) beschreef de eerlijke tekst voor kopers. Dat was geen goedkeuring van de huidige posekwaliteit. Ook voor VRoid wil ik eerst betere resultaten zien.

**GEZIEN · [Knight naast elkaar](breedte/Knight-hulpbotten.jpg)**. De scherpe punt naast de wang verdwijnt grotendeels. Het hoofd beweegt nog mee, de riem trekt op. In de bron beweegt het hoofd helemaal niet. Dit is een gedeeltelijke verbetering.

GEZIEN · In de oorspronkelijke linkerarm van Knight zaten alleen gewichten voor bovenarm, onderarm, pols en hand. Met Click Bind kreeg een punt tot 100% invloed van handslot.l en een punt tot 71% van handIK.l. Op het hoofd kreeg de bovenarm tot 64% invloed.

## Herhaalproef

GEZIEN · Zelfde ZIP, Linux, Blender 5.3.0, modellen, licenties en pose als in de breedtetest. Alleen in de tijdelijke testscène vóór Click Bind de vervorming uitgezet voor botnamen die na omzetting naar kleine letters `ik`, `slot` of `control-` bevatten. Geen productwijziging. De eerste drie meetkolommen geven de grootste toename van de lengte van een rand in procent van de rusthoogte. De laatste kolom is de grootste verplaatsing op kop of schedel als percentage van die hoogte na de ingreep.

| Model | Standaard | Proef | Bron | Lege punten proef | Kop beweegt |
|---|---:|---:|---:|---:|---:|
| Barbarian | 13,26 | 2,86 | 1,75 | 0 | 5,88 |
| Knight | 14,71 | 2,16 | 1,04 | 0 | 5,45 |
| Mage | 13,17 | 2,44 | 1,45 | 0 | 4,17 |
| Rogue | 16,00 | 3,06 | 1,58 | 0 | 8,91 |
| Skeleton_Mage | 11,25 | 2,75 | 0,68 | 0 | 2,88 |
| Skeleton_Warrior | 16,58 | 3,78 | 0,85 | 0 | 2,12 |

**GOK · voor de bouwer**. Onderzoek een expliciete uitsluitlijst voor besturingsbotten bij het berekenen van gewichten. Gebruik de grove naamfilter uit deze proef alleen voor diagnose. Andere rigs kunnen geldige botten met dezelfde letters hebben. Laat de rig zelf intact. Test daarnaast afzonderlijk of losse harde koppen uitsluitend aan het hoofdbot kunnen worden gekoppeld. Herhaal ook met polsrotatie en gebogen elleboog. De proef zegt niets over het effect op VRoid.
