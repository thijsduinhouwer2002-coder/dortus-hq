# Keuring blender-gewrichten (Click Joints Pro 1.2.34 en gratis 0.1.16), 01-01-2027, automatische keurder
Wat ik keurde: commits 11606812d, 7274ea21a, e70f60ab7 en 191849045 (8ffab4c..16d2be9), alleen de tekst en code in de wijziging. De twee zips zijn niet meegestuurd.
Akkoord: ja

## Deel A: doet het wat beloofd is?
De opdracht is hier de CHANGELOG-sectie 0.1.16 plus de eerdere opdracht in ontwerp.md. Ik heb niets gedraaid. Wat "feit" heet, is wat uit de code of de keuringsteksten te lezen is.

| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | De rem in `zwaar.py` hangt op de juiste plekken: `bewaak` voor het bakken, `TeZwaar` in `snij_heel`, en in `plaats` en `plaats_scharnier` met opruimen en een melding. Dat past bij de belofte "stopt met een melding, model onveranderd". | feit (code) | hoog | groene run van `toetsen_zwaar.py`; het log zag ik niet |
| A2 | De omhulselcontrole kijkt bij meer dan 2% buiten H naar de echte huid. Dat volgt de uitleg in het commentaar en de keuring (trein en robot krijgen nu een gewricht). De meetcijfers (197.774 en 97.509 punten) komen uit de keuring, niet van mij. | feit (code), vermoeden (de cijfers) | midden | de groene run, of de trein en robot zelf draaien |
| A3 | In `een_lid._samen` wordt de Exact-lus bij zwaar overgeslagen (`for zelf in () if zwaar ...`). Ik zie niet of code na de lus variabelen uit die lus gebruikt. De keuring zegt dat het goed gaat met de voxelvorm. | vermoeden | laag | een run met `MAX_UNION_EXACT` op 10, zoals `toetsen_zwaar.py` al doet |
| A4 | De CHANGELOG-sectie 0.1.16 heeft vijf regels, in gebruikerstaal, zonder belofte over printen. De zin over Make watertight noemt nu alleen wat de keuring mat (open beker, schuin deel onder uitgerekte ouder). | feit | hoog | de grens van 1024 tekens voor de release notes: ik schat ±800, niet geteld |
| A5 | De geheugenschatting rekent met het totale geheugen van de computer. Waar `SC_PHYS_PAGES` ontbreekt, vermoedelijk op macOS, valt hij terug op 8 GB. Mac-gebruikers met meer geheugen kunnen dan onnodig geweigerd worden bij zware sneden. | vermoeden | midden | `os.sysconf("SC_PHYS_PAGES")` proberen op een Mac, of de workflow click-joints-mac-windows |
| A6 | De schatting zonder Self Intersection (1,5 KB per driehoek) kan te laag zijn, volgens de keuring zelf (A6 daar). De belofte "stopt als het niet past" geldt dus niet voor elk geval. | feit (keuring) | midden | een echt figuur dat zonder Self Intersection boven de helft van het geheugen komt |
| A7 | De sha's in `wissel_0116.py` (0624c689 en dad7fe09) komen overeen met de keuring. De zips zelf heb ik niet gezien. | feit (sha's), vermoeden (inhoud) | midden | sha256 van beide zips uitrekenen en `bouw_0116.py` opnieuw draaien |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | In `toets_zips.py` zijn alleen twee hashes bijgewerkt en is `zwaar.py` toegevoegd. Geen bestaande eis is versoepeld. | feit | hoog | tests niet aangepast om te slagen |
| B2 | `gewricht.py` (644 regels) en `een_lid.py` (546) zijn ruim boven ±400 en groeien nog. De nieuwe logica staat wel in een eigen bestand van 78 regels. | feit | hoog | bestanden onder ±400 regels |
| B3 | `architectuur.md` is bijgewerkt met `zwaar.py` en de opbouw van 0.1.16. De CHANGELOG is ook bijgewerkt. | feit | hoog | architectuur.md bijgewerkt |
| B4 | In de diff staan geen persoonsgegevens, sleutels of wachtwoorden. De zips kon ik niet inzien. | feit (diff), vermoeden (zips) | midden | geen persoonsgegevens |
| B5 | Nieuwe cijfers in `zwaar.py` en `omhulsel.py` dragen GEZIEN met machine en Blender-versie. | feit | hoog | cijfers met GEZIEN/DERDEN/GOK |
| B6 | Beide keuringen zijn er, met "Akkoord: ja". De 1.2.34-keuring gold commit 191849045. Daarna is nog code veranderd (e70f60ab7: melding bij het scharnier en de tekst van de melding), alleen door de bouwer getoetst. | feit | midden | keuring door een agent bij live zetten |
| B7 | De gratis zip bevat volgens de keuring geen Pro-knop, link of prijs. De CHANGELOG noemt Pro niet. | feit (keuring) | midden | geen verwijzing naar betaald op extensions.blender.org |

## Deel C: zou een gebruiker het leuk en fijn vinden? (alleen de tekst is te beoordelen)
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| C1 | De melding bij een te zware snede zegt hoeveel geheugen het kost, dat er niets is gesneden en wat je kunt proberen. Dat is duidelijk, vermoedelijk ook fijner dan een Blender die stopt. | niets nodig | |
| C2 | Een gebruiker met veel geheugen die de snede wél had kunnen doen, heeft geen uitweg. | een schakelaar "Try anyway", met waarschuwing dat Blender kan stoppen | midden |
| C3 | Mac-gebruikers krijgen vermoedelijk een te lage geheugengrens (zie A5). | geheugen op Mac lezen via `sysctl hw.memsize` | klein |

## Deel C: is het goed genoeg?
De wijziging bevat geen beeld, omslag of winkelplaat, dus de blinde test geldt hier niet. Uit tekst kan ik geen eerlijke cijfers geven voor uiterlijk of kooplust. Ik neem de cijfers 8, 8 en 8 van de gratis keuring van 31 december niet over als mijn oordeel.

| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet te geven | alleen tekst en code; het paneel is in deze wijziging bijna ongewijzigd |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet te geven | geen winkelpagina of beeld gezien |
| Zou Thijs er trots op zijn? | niet te geven | een add-on die netjes weigert in plaats van te crashen is een goede reden, maar dat is een vermoeden |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
1. A7: de sha256 van beide zips uitrekenen en `bouw_0116.py` opnieuw draaien voor de uitgave. De zips zijn hier niet gezien.
2. A5 en C3: op macOS het geheugen goed lezen, zodat niet met 8 GB wordt gerekend.
3. A6: de schatting zonder Self Intersection ophogen, of in de uitleg zeggen dat hij te laag kan zijn.
4. B2: `gewricht.py` en `een_lid.py` bij een volgende ronde splitsen, ze zitten ver boven ±400 regels.
5. B6: na de laatste meldingswijziging een korte hernieuwde keuring, of de bouwer zet erbij dat het alleen de tekst en de afhandeling in het scharnier betreft.
6. C2: een "Try anyway"-schakelaar overwegen.

---
Automatische keurder, model `claude-sonnet-5-5`, 49310 tokens in, 9375 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
