# Keuring blender-gewrichten, Figure from rig leest MMD en Knee/Elbow (#542), 29-11-2026, automatische keurder
Wat ik keurde: commit bf2f7c3c6 (range 63d7c8c..bf2f7c3), alleen de tekst van de diff
Akkoord: ja

## Deel A: doet het wat beloofd is?
Getoetst tegen de belofte in KAART.md (#542): MMD lezen, Knee/Elbow/Ankle, CloudRig `_1`, `neckLower`, en "leg" wordt de heup naast een knee-bot.

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De code doet wat KAART.md zegt. `knie_kanten()` kijkt naar het hele skelet en `herken(naam, knie)` maakt "leg" de heup op een kant met een echte knee-bot. Mixamo (`LeftUpLeg` plus `LeftLeg`, geen knee) blijft knie. De `.strip()` na de dubbele punt lost ook het "mixamorig: LeftArm" van Daan op. | Feit (uit de code) | Hoog | Een groene e2e-run op bf2f7c3 zou het in Blender bevestigen. |
| 2 | "95 namen 0 FOUT": ik tel 78 in VERWACHT (51 oud plus 27 nieuw) en 17 in IN_RIG, samen 95. Dat klopt met de diff. | Feit | Hoog | Het log van de naamtoets. |
| 3 | "182 van 207 gewrichtsbotten goed, was 151" op de 19 skeletlijsten van Retarget 6.0.0 staat als GEZIEN. Het script en de lijsten zitten niet in deze wijziging en ik kan ze niet nalopen. | Vermoeden | Midden | Het meetscript of de uitslag in de repo, bijvoorbeeld onder `proeven/`. |
| 4 | Er staat geen run-id van de e2e voor deze commit in KAART.md (bij #526 stond die er wel). `toetsen_rig.py` is aangepast, dus de Blender-kant is alleen op tekst nagekeken. | Vermoeden | Midden | Een groene run op bf2f7c3 in 4.2.23, 5.2.3 en 5.3.0. |
| 5 | Bij de vroege terugkeer voor 左/右 vooraan (`左足D`, `右腕_1`) worden de regels voor `D` en `_N` overgeslagen. Dat is een kleine randgeval, want MMD Tools zet normaal om naar .L/.R. | Vermoeden | Laag | Een testnaam `左足D` in VERWACHT. |
| 6 | Een rig met een eigen bot dat exact `knee` heet naast een `leg` die echt de knie is, krijgt nu een heup op de knie. Zo'n rig is zeldzaam. | Vermoeden | Laag | Een proef op een paar echte skeletten met een knee-hulpbot. |
| 7 | Andere plekken die `herken(` aanroepen (buiten `gewrichten` en `kogel_fout`) zijn niet in de diff. Als die er zijn, krijgen ze de knie-kanten niet mee. | Vermoeden | Laag | Een zoekactie op `herken(` in `click_joints/`. |

## Deel B: houdt het zich aan onze regels?

| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | De tests zijn uitgebreid en niet versoepeld. In `toetsen_rig.py` is de controle per naam vervangen door één gebundelde controle. Dezelfde lijst wordt gebruikt en elke FOUT-regel wordt gelogd. | Feit | Hoog | Tests niet aangepast om te slagen: ok |
| 2 | `architectuur.md`, KAART.md en `winkel/pro-volgende.md` zijn bijgewerkt en komen overeen met de code (kernen, `knie_kanten`, `_1`, 足D/足IK). | Feit | Hoog | architectuur.md bijgewerkt: ok |
| 3 | `rig.py` heeft regels boven de 545 (blijkt uit de hunk-kop) en is dus ruim boven ±400. De wijziging maakt hem groter. Dit was al zo, maar het wordt er niet beter op. | Feit | Midden | Bestanden onder ±400 regels: afwijking (kan) |
| 4 | De cijfers in KAART.md hebben een label (GEZIEN). Het label "rest zijn bedieningsbotten, GEZIEN" kan ik niet nalopen (zie A3). | Vermoeden | Midden | Cijfers met GEZIEN/DERDEN/GOK |
| 5 | Geen persoonsgegevens, sleutels of wachtwoorden in de diff. | Feit | Hoog | Geen persoonsgegevens: ok |
| 6 | Er is geen AI-beeld, geen AI-geluid en geen Hats-spelerstekst. De changelogregel is Engels en geschreven vanuit de gebruiker. | Feit | Hoog | Steam- en Hats-regels: niet van toepassing |

## Deel C: zou een gebruiker het leuk en fijn vinden?

| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Ik kan hier niets zien of spelen. Het gebruikersgevolg is dat MMD-figuren nu gewrichten krijgen waar eerst "no joints found" stond. Dat is waardevol voor die doelgroep. Dat de gewrichten op de goede plek zitten, kan ik uit tekst niet zeggen. | Een echte MMD-figuur met "Figure from rig" draaien en het beeld bekijken (Daan). | Klein |
| 2 | Het issuenummer "(#542)" staat in de changelogregel voor klanten. De gratis changelog doet dat niet. | Het nummer weglaten. | Klein |

## Deel C: is het goed genoeg?
Er is geen beeld, video, winkelpagina of spel om te beoordelen. Alleen één changelogregel is nieuw voor de klant. Ik geef geen cijfers 1 tot 10 en geen vergelijking met een concurrent, want dat zou verzonnen zijn. Het uiterlijk van de uitkomst blijft aan Daan, volgens KAART.md ("Issue dicht na Daan").

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:**
- Geen.

**Kan:**
- Zet een run-id van een groene e2e op bf2f7c3 (4.2.23, 5.2.3, 5.3.0) in KAART.md (A4).
- Leg het meetscript en de uitslag van "182 van 207" vast in de repo, zodat GEZIEN controleerbaar is (A3).
- Voeg een testnaam `左足D` toe en laat de 左/右-tak ook de `D`- en `_N`-regels doorlopen (A5).
- Zoek naar andere `herken(`-aanroepen die de knie-kanten niet krijgen (A7).
- Splits `rig.py` op, want hij is ruim boven ±400 regels (B3).
- Haal "(#542)" uit de klanttekst (C2).
- Daan keurt het resultaat op een echte MMD-figuur voordat het issue dicht gaat.

---
Automatische keurder, model `claude-sonnet-5-5`, 29031 tokens in, 7187 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
