# Keuring blender-gewrichten Pro 1.2.12 (issue 505, tweede poging), 29-11-2026, automatische keurder
Wat ik keurde: commit 40964da74 (e7a64b0..40964da): `architectuur.md`, `betaald/scharnier.py`, `betaald/verlies.py`
Akkoord: ja

## Deel A: doet het wat beloofd is?
De opdracht is de beschrijving van #505 en #493 in `architectuur.md` plus het ontwerp. Dat de toets 493 weer groen is, staat alleen in het commitbericht. Ik zie geen testlog.

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Bij te veel verlies probeert `opnieuw` het eerst met omhulsel H zonder meldingen. Lukt dat niet, dan volgt de oude snede (`ZONDER`). De logica klopt: bij `MET_H` stopt de recursie met CANCELLED, en bij `al_h` (rig-vangnet) gaat het meteen naar de oude snede. | Feit (uit de diff) | hoog | Een toets die beide paden doorloopt. |
| 2 | In het geval dat ook H mislukt, krijgt de koper de oude snede zonder controle en zonder waarschuwing. Voor 1.2.12 weigerde de add-on met een reden. Een figuur kan dus stil een stuk missen, bijvoorbeeld het hoofd van de Knight bij een elleboog langs het lijf. | Feit (uit de diff) | hoog | Een toets waarin H faalt en de uitkomst een waarschuwing of weigering is. |
| 3 | `_Stil` kopieert maar vijf eigenschappen van de operator. Gebruikt `execute` ergens anders `self` voor (andere eigenschappen, `self.properties`), dan geeft de tweede poging een AttributeError. | Vermoeden | midden | Een run waarin `execute` alle gebruikte velden van `self` haalt, of een groene e2e op een geval met te veel verlies. |
| 4 | Een mislukte H-poging kan sporen achterlaten, zoals `bron["cj_weigering"]` of losse hulpobjecten. Daarna slaagt de oude snede, maar de bron kan nog een weigeringsmelding dragen. De diff laat niet zien of dat wordt opgeruimd. | Vermoeden | laag | Een toets die na de terugval `cj_weigering` en het aantal objecten controleert. |
| 5 | De controle werkt alleen met Manifold (5.x). Met Exact (4.2) is er geen controle meer, ook niet in de oude toestand van de tweede poging. Dat staat nu wel eerlijk in `architectuur.md`. | Feit (uit de diff) | hoog | n.v.t. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | `architectuur.md` is in dezelfde commit bijgewerkt en past bij de code: `verlies.opnieuw`, `_Stil`, `ZONDER`, alleen Manifold, nooit slechter dan live. | Feit | hoog | architectuur.md bijgewerkt: voldaan |
| 2 | Er is in deze commit geen test aangepast of toegevoegd. De bestaande toetsen zijn dus niet versoepeld. Voor `opnieuw`, `_Stil` en de terugval zelf is geen nieuwe toets te zien. | Feit | midden | Tests niet aangepast om te slagen: voldaan. Nieuwe code zonder eigen toets: kan |
| 3 | `scharnier.py` staat in de diff al voorbij regel 306 en is waarschijnlijk groter dan ±400 regels. De totale lengte zie ik niet. | Vermoeden | laag | Bestanden onder ±400 regels. `wc -l` zou het bevestigen. |
| 4 | De commentaarzin in `verlies.py` "neemt scharnier.py de gratis bereid zonder H" is onbegrijpelijk. Er staat geen persoonsgegeven of sleutel in de wijziging. | Feit | hoog | Leesbaarheid, kan |
| 5 | In `architectuur.md` staan GEZIEN-aanduidingen ("GEZIEN 29 nov, lokaal 5.3.0"). Ik kan die niet nakijken. | Vermoeden | midden | Cijfers met GEZIEN/DERDEN/GOK |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Een koper ziet bij de terugval op de oude snede niets, terwijl een deel van het figuur kan ontbreken. | Een waarschuwing in het paneel zoals "Part of the mesh far from the joint may be missing, check before printing". | klein |
| 2 | Bij een geslaagde tweede poging worden de meldingen alsnog doorgegeven. Dat is goed voor de koper. | n.v.t. | klein |

## Deel C: is het goed genoeg?
Deze wijziging bevat geen beeld, video, winkeltekst of schermen. Ik kan dus geen cijfer geven en doe dat ook niet. Een blinde test is niet van toepassing. Het speelplezier en het beeld keuren Daan en Iris. Voor live zetten is een keuring door een agent nodig, die ik niet vervang.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Geef een waarschuwing als de laatste terugval (`ZONDER`) is gebruikt en er mogelijk toch een stuk figuur mist (A2 en C1). Dit is geen regressie ten opzichte van de live 1.2.11. Het is wel het tegendeel van wat #505 wilde bereiken en zou nu stil gebeuren.
- Voeg een toets toe voor beide terugvalpaden: H slaagt, en H faalt met de oude snede. Controleer daarbij de volledigheid van `_Stil` (A3) en resterende sporen zoals `cj_weigering` (A4).
- Laat een log van de toets 493 en de toets 505 (`toetsen_elleboog_lijf`) zien. Het "weer groen" staat nu alleen in het commitbericht en ik kon het niet nagaan.
- Controleer de lengte van `scharnier.py` en splits hem als hij boven ±400 regels zit.
- Herschrijf de onduidelijke zin in de docstring van `verlies.py`.

---
Automatische keurder, model `claude-sonnet-5-5`, 24179 tokens in, 4200 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
