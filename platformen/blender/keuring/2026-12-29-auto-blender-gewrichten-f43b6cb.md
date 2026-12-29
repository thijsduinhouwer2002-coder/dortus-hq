# Keuring blender-gewrichten Pro 1.2.34 en gratis 0.1.16 (geheugen vol op zware modellen), 29-12-2026 20:02 NL, automatische keurder
Wat ik keurde: commits 111b82d..f43b6cb (e70f60ab7 en 191849045), alleen de tekst van de wijziging
Akkoord: ja

Ik kon niets draaien. De cijfers over trein, robot en piekgeheugen komen uit `keuring.md` en de bestandscommentaren en heb ik niet zelf gezien.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De oorzaak wordt in de code aangepakt. Boven `BUITEN_MAX` telt nu de echte huid (`_lid_buiten == 0`), dus een goede H wordt niet meer afgekeurd. Daardoor ontstaat de dure Exact-terugval niet meer. | feit (code gelezen) | hoog | Een run van `toetsen_zwaar.py` met "hulpvorm goed als de echte huid erin ligt" |
| 2 | Er is ook een vangnet. `bak` roept `zwaar.bewaak` aan. Past de schatting niet in de helft van het geheugen, dan volgt `TeZwaar`, een melding en een ongewijzigd model. Plaats en plaats_scharnier vangen dat netjes af en ruimen op. | feit (code gelezen) | hoog | Toets "te zwaar: niet gesneden, met melding" in CI |
| 3 | `snij_heel` slaat een te zware poging over en probeert de volgende. Pas als alle pogingen te zwaar zijn, of de beste nog te veel kwijt is, volgt `TeZwaar`. De logica klopt. | feit | midden | Een run met een figuur waar alleen de eerste poging te zwaar is |
| 4 | Gratis krijgt boven 60.000 vlakken de voxelvorm in plaats van de Exact-UNION. De comment zegt "zelfde grens als omhulsel.py", maar in de diff staat daar `MAX_VLAKKEN_EXACT = 30000`. Of `omhulsel` ook een `MAX_UNION_EXACT` heeft, zie ik niet. | vermoeden | laag | `grep MAX_UNION_EXACT` in `betaald/omhulsel.py` |
| 5 | De schatting is een vaste factor per driehoek (1,5 KB en 20 KB). Volgens `keuring.md` klopt die met Self Intersection, maar zonder Self Intersection kan hij te laag zijn. Dan is de rem geen volledig vangnet. | feit (volgens keuring) | midden | Een echt figuur dat zonder Self Intersection boven de helft van het geheugen komt |
| 6 | `geheugen()` op macOS gebruikt `os.sysconf("SC_PHYS_PAGES")`. Ik denk dat dat daar ontbreekt, dus dan geldt de terugval van 8 GB. Op Mac wordt dan eerder geweigerd dan nodig (rond 215.000 driehoeken met Self Intersection), ook op een Mac met 32 GB. | vermoeden | midden | Een run van de workflow `click-joints-mac-windows` met een print van `geheugen()` |
| 7 | De Windows-structuur voor `GlobalMemoryStatusEx` heeft op papier de juiste lengte van 64 bytes en dezelfde veldvolgorde als Windows vraagt. | vermoeden (gelezen) | midden | De Windows-run |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is een nieuwe toets `toetsen_zwaar.py`. Het gebruik staat in de kop, maar in de gewijzigde bestanden zit geen workflow. Of hij in CI draait, zie ik niet. | vermoeden | midden | Tests moeten echt draaien |
| 2 | Bestaande toetsen zijn niet versoepeld. In `toets_zips.py` zijn alleen de hashes van `een_lid.py` en `gewricht.py` bijgewerkt en is `zwaar.py` toegevoegd, met een comment waarom. Of de hashes kloppen met de eindtoestand kan ik niet narekenen. | feit (diff), vermoeden (hashes) | midden | Tests niet aanpassen om te slagen |
| 3 | De `GEKEURD`-lijst bevat geen nieuwe hash voor `betaald/scharnier.py` of `omhulsel.py`, ook al zijn die gewijzigd. Mogelijk heeft de betaalde map een eigen controle. | vermoeden | laag | Hashcontrole toets_zips |
| 4 | `gewricht.py` (±644 regels volgens de keuring) en `een_lid.py` (±546) zitten boven de ±400. Ze groeien nog, de nieuwe kern staat wel in een eigen bestand van 78 regels. | feit (volgens keuring) | midden | Bestanden onder ±400 regels |
| 5 | `architectuur.md` en `CHANGELOG.md` zijn bijgewerkt. De changelog beschrijft het vanuit de gebruiker en blijft bij 5 regels. | feit | hoog | architectuur.md bijgewerkt |
| 6 | Er staan geen persoonsgegevens of sleutels in de wijziging. Cijfers dragen GEZIEN of staan in de keuring. | feit | hoog | Geen persoonsgegevens, GEZIEN/DERDEN/GOK |
| 7 | De keuring van 191849045 is "onafhankelijk", maar het bestand zit in dezelfde wijziging, en na die keuring is code veranderd (scharnier-melding, tekst). Die laatste wijziging is alleen door de bouwer getoetst. | feit | hoog | Keuring op de uitgebrachte commit |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Er is geen beeld, scherm of spel om te bekijken. Dit gaat alleen over de meldingstekst.

| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Een gebruiker met een zwaar model krijgt nu een weigering in plaats van een gecrashte Blender. Dat is beter, maar het blijft een dood punt als de eerste tip niet werkt. | Een knop of tip die het aantal driehoeken verlaagt, bijvoorbeeld "Decimate a copy" | midden |
| 2 | De melding noemt "about N GB" en "triangles", wat voor een hobbyist abstract is. | Eén zin erbij, zoals "this model is very detailed" | klein |
| 3 | De tip "a spot a little further along the limb" helpt niet als de snede om het hele lid draait. | Eerst de zwaarte van het lid laten zien en dan pas advies geven | klein |
| 4 | Op Mac wordt waarschijnlijk te vroeg geweigerd (zie A6). Dat voelt voor de gebruiker onterecht. | Geheugen op macOS via `sysctl hw.memsize` lezen | klein |

## Deel C: is het goed genoeg?
Niet van toepassing. Er is geen hoofdbeeld, omslag, thumbnail, winkeltekst of site gewijzigd, dus ook geen blinde test. Ik geef daarom geen cijfers en dit deel blokkeert niets. Voor echte klantenervaring blijven Daan en Iris nodig, en bij live zetten een keuring door een agent.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
1. Controleer of `MAX_UNION_EXACT` ook in `betaald/omhulsel.py` bestaat. Als dat niet zo is, doet de toets met `om.MAX_UNION_EXACT = 10` niets en is de comment "zelfde grens" onjuist (A4).
2. Controleer dat `toetsen_zwaar.py` in een workflow draait (B1).
3. Keur de laatste commit opnieuw voor het uitbrengen, want de scharnier-melding en de tekst zijn na de keuring veranderd (B7).
4. Lees het geheugen op macOS goed uit, zodat de rem niet te vroeg weigert (A6).
5. Noem in de uitleg dat de schatting zonder Self Intersection te laag kan uitvallen (A5).
6. Splits `gewricht.py` en `een_lid.py` op als de volgende wijziging ze verder laat groeien (B4).

---
Automatische keurder, model `claude-sonnet-5-5`, 35222 tokens in, 7278 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
