# Keuring blender-gewrichten, Pro 1.2.32 (smal omhulsel bij arm dicht langs het lijf), 26-12-2026, automatische keurder
Wat ik keurde: commits 9130c3e..49405a8 (49405a8b2), vier bestanden: architectuur.md, betaald/een_lid_diep.py, betaald/rig.py, e2e/toetsen_een_lid.py
Akkoord: ja

## Deel A: doet het wat beloofd is?
De opdracht is de commitbeschrijving en de alinea in architectuur.md. In ontwerp.md staat geen apart punt voor 1.2.32.

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | `bereid_smal` probeert eerst het ruime omhulsel. Bij de melding `MELD_DICHT` probeert hij daarna het smalle omhulsel van 1.2.31 (KOM en KRAAG leeg, geen extra huidpunten). Dat is wat de commit belooft. | Feit (diff) | Hoog | n.v.t. |
| 2 | Tijdens Figure from rig is er geen herkansing. `rig.py` zet `RIG[0]` aan voor de run en in `finally` weer uit. | Feit | Hoog | n.v.t. |
| 3 | Het herstel na de tweede poging ziet er juist uit: `finally` zet KOM, KRAAG en `_huid_punten` terug. Bij mislukken gaat `kraag_r` terug naar de ruime waarde. | Feit (code gelezen) | Midden | Een toets die na `smal()` controleert dat KOM, KRAAG en `kraag_r` weer gelijk zijn aan het begin. |
| 4 | `maat` wordt vóór de eerste `bereid_diep` gelezen. Maakt `bereid_diep` een nieuw KRAAG-woordenboek, dan zet `finally` een verouderd exemplaar terug. | Vermoeden | Laag | Nakijken of `bereid_diep` `KRAAG[0]` vervangt of alleen aanpast. |
| 5 | De toets `smal` bootst het geval na met een blok in het andere been. Hij eist dat het ander been heel blijft, twee dichte delen en passing groen of oranje. Ook de weigering vanuit de rig wordt getoetst. Dat is een redelijke dekking. | Feit (tekst) | Midden | Een groene e2e-run met `smal` in het log. Die run staat niet in de wijziging. |
| 6 | De vlag `LAATSTE["smal"]` wordt alleen op True gezet. Als hij niet bij elke plaatsing wordt gewist, kan hij blijven staan. | Vermoeden | Laag | Nakijken waar `LAATSTE` wordt leeggemaakt. |
| 7 | Het cijfer "74 van 80" is nog niet met een run te controleren. | Vermoeden | Laag | Het e2e-log of de 80-proevenreeks. |

## Deel B: houdt het zich aan onze regels?

| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is een toets bijgekomen. Er is geen bestaande toets aangepast of versoepeld. | Feit | Hoog | Tests niet aanpassen om te slagen: in orde |
| 2 | architectuur.md is bijgewerkt met `bereid_smal`, de reden en de toets. | Feit | Hoog | architectuur.md bijwerken: in orde |
| 3 | De cijfers in architectuur.md (80 proeven, 74, 62, 74) hebben geen label GEZIEN, DERDEN of GOK en geen run-id. De docstring noemt "12 van 75 plekken" en "8 daarvan waren goed". Dat past niet netjes bij 80 proeven en 62 tegenover 74. | Feit (tekst) | Hoog | Cijfers met GEZIEN/DERDEN/GOK |
| 4 | `rig.py` heeft meer dan 1220 regels, dus ver boven de ±400. Er komen 3 regels bij. Het probleem bestond al. | Feit (regelnummer in de diff) | Hoog | Bestanden onder ±400 regels |
| 5 | Er staan geen persoonsgegevens, sleutels of wachtwoorden in de wijziging. | Feit | Hoog | Geen persoonsgegevens |
| 6 | De versie 1.2.32 staat in de commit en in architectuur.md, maar de wijziging bevat geen manifest en geen CHANGELOG-regel. | Vermoeden | Midden | Misschien al eerder gedaan. Controleer vóór uitbrengen. |
| 7 | Het akkoord in ontwerp.md gaat tot Pro 1.2.8. Er is nog geen keuring door een agent of Daan voor 1.2.32. | Feit | Hoog | Uitbrengen vraagt een eigen keuring |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Ik zie hier alleen code. Wat volgt is dus vermoeden.

| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Een robot met de arm dicht langs het lijf krijgt vaker een elleboog of schouder in plaats van een weigering. Dat is voor de koper een duidelijke winst. | n.v.t. | n.v.t. |
| 2 | Het smalle omhulsel geeft mogelijk minder bereik of een dunnere wand. Het paneel toont dat al, maar niet dat dit het smalle pad is. | Een korte regel zoals "Narrow fit: arm close to body" bij `LAATSTE["smal"]`. | Klein |
| 3 | Of de snede er netjes uitziet, kan ik niet zien. | Een beeld van de robotarm voor en na, bekeken door Daan of Iris. | Klein |

## Deel C: is het goed genoeg?
Dit is geen beeld of winkeltekst. Ik geef daarom geen cijfers: een cijfer zonder iets gezien te hebben zou verzonnen zijn. De blinde test is hier niet van toepassing. Voor het uiterlijk van het resultaat blijven Daan en Iris nodig.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
1. Zet bij de cijfers in architectuur.md een label (GEZIEN met run-id) en maak 80 proeven, 75 plekken en 12 geweigerd met elkaar kloppend.
2. Voeg een controle toe dat KOM, KRAAG en `kraag_r` na `smal()` weer hersteld zijn. Kijk ook na of `bereid_diep` `KRAAG[0]` vervangt (punt A4).
3. Controleer dat `LAATSTE["smal"]` bij elke plaatsing wordt gewist.
4. Voor uitbrengen als Pro 1.2.32 zijn nog nodig: manifestversie en changelog, een groene e2e-run (4.2, 5.2, 5.3) en een eigen keuring met Daan op de robotarm.
5. Splits `rig.py` op, want het is veel langer dan 400 regels.
6. Laat het paneel kort zeggen dat het smalle pad is gebruikt.

---
Automatische keurder, model `claude-sonnet-5-5`, 23054 tokens in, 5505 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
