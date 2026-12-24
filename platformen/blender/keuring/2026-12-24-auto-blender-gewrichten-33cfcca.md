# Keuring Click Joints Pro: zelfde heupkogel links en rechts, 24-12-2026, automatische keurder
Wat ik keurde: commit 33cfccad1 (bereik 0d0e5ef..33cfcca), bestand `producten/blender-gewrichten/click_joints/betaald/kogel_schuin.py`
Akkoord: ja

## Deel A: doet het wat beloofd is?
De opdracht noemt deze wijziging niet. Ik toets tegen de belofte uit het commitbericht en tegen de eisen in `ontwerp.md` (gesloten delen, speling, snelheid).

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | `passing.binnen` wordt tijdelijk vervangen door een versie die ook "binnen" zegt als drie stralen met oneven aantal snijpunten het bevestigen. Het kan dus alleen meer punten als binnen tellen, nooit minder. Dat past bij het doel, een punt in de romp dat ten onrechte als buiten gold. | Feit (uit de diff) | hoog | Niet van toepassing. |
| 2 | Of links en rechts nu dezelfde kogel krijgen, kan ik niet zien. De diff bevat geen test en geen loguitslag. De opmerking "GEZIEN, MakeHuman 200 mm" is niet te controleren. | Vermoeden | midden | Een e2e-run op de MakeHuman-figuur waarin de kogelstraal van beide heupen gelijk is. |
| 3 | De patch werkt alleen als de code overal `passing.binnen(...)` aanroept. Een module die `from .passing import binnen` gebruikt, houdt de oude functie. | Vermoeden | laag | Zoeken naar `import binnen` in de repo, of de e2e-run. |
| 4 | Er komen drie extra stralen per aanroep bij, alleen als de oude test "buiten" zegt. De snelheidseis (onder 5 s per gewricht) is niet gemeten. | Vermoeden | laag | De tijdregel in de e2e-log op het figuur van 200K driehoeken. |
| 5 | `Vector` en `_snijpunten(bvh, p, r)` (een privé-functie uit `rig`) worden gebruikt zonder dat de import of de aanroepvorm in de diff te zien is. Klopt dat niet, dan faalt het laden van de Pro-module. | Vermoeden | midden | Een groene import in de e2e-run, of het bestandsbegin. |

## Deel B: houdt het zich aan onze regels?

| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is geen test aangepast of toegevoegd. Er is dus ook niets aangepast om te slagen, maar het nieuwe gedrag is niet getoetst. | Feit | hoog | Tests in de echte Blender (ontwerp, "Wanneer is het af") |
| 2 | Er zijn geen persoonsgegevens of sleutels in de diff. De wijziging is klein, en het bestand zal ruim onder 400 regels blijven. | Feit (bestandsgrootte is vermoeden) | midden | Geen persoonsgegevens, bestanden onder ±400 regels |
| 3 | `architectuur.md` is niet bijgewerkt. De patch op `passing.binnen` en het "voorstel"-karakter staan nergens beschreven. | Feit | hoog | architectuur.md bijgewerkt |
| 4 | De bewering "GEZIEN" in de code heeft geen verwijzing naar een run of bestand. | Feit | hoog | Cijfers en beweringen met GEZIEN, DERDEN of GOK, met bron |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Ik zie alleen code. Een speler of koper merkt hier hooguit dat de heupen op elkaar lijken.

| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Een symmetrische heup is voor een koper een zichtbare winst, want een verschillende kogel links en rechts voelt als een fout. Of het gelukt is, kan ik niet zien. | Een schermafbeelding van beide heupen naast elkaar op tak `schermen`, zodat Daan het kan keuren. | klein |
| 2 | Cijfers voor de vragen "top op niveau van de beste", "zou ik het kopen" en "zou Thijs trots zijn" kan ik niet geven. Er is geen beeld en geen vergelijking met een concurrent. Dit is geen beeld voor de winkel, dus de blinde test geldt niet. | Daan of Iris keurt het resultaat op beeld. | klein |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Voeg een e2e-toets toe die op de MakeHuman-figuur controleert dat links en rechts dezelfde heupkogel krijgen (Deel A 2, Deel B 1).
- Controleer in de log de tijd per gewricht en of de Pro-module nog laadt (Deel A 4 en 5).
- Zoek of ergens `from .passing import binnen` staat, want daar werkt de patch niet (Deel A 3).
- Werk `architectuur.md` bij met de tijdelijke vervanging van `passing.binnen` (Deel B 3).
- Voeg bij "GEZIEN" het runnummer of de bron toe (Deel B 4).
- Laat Daan de heupen op een schermafbeelding keuren voor uitbrengen (Deel C 1 en 2).

---
Automatische keurder, model `claude-sonnet-5-5`, 20302 tokens in, 3728 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
