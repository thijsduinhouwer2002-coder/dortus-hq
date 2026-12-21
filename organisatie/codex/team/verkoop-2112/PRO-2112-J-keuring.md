# Keuring PRO-2112-J nieuwe stap 2 voor het Bambu-antwoord, 21 dec 2026, Lotte
Wat ik keurde: organisatie/codex/team/verkoop-2112/aimia.md, voorstel voor stap 2 in het conceptantwoord van forum-kopers.md
Akkoord: ja

Getoetste zin:
> 2. Click Check mesh. These models are often not watertight; Make watertight closes that on a copy, so your original stays as it is. If it can't, it says so, e.g. "Make watertight failed: ... bad edges. Try a larger voxel size.": change Voxel (mm) the way the message says and click it again.

## Deel A: klopt het met wat gebruikers nu hebben?
| # | Punt | JA/NEE | Bewijs | Zekerheid |
|---|---|---|---|---|
| 1a | Versie bij gebruikers | JA, 0.1.14 | Extensie-API (curl): click_joints 0.1.14, archief sha256:00280f68...f6f6c. Zelf gedownload: sha256 van de zip is precies die hash. | hoog |
| 1b | Zip gelijk aan de git-tag | JA | `gesloten.py` uit de gedownloade zip is regel voor regel gelijk aan `git show click-joints-v0.1.14:producten/blender-gewrichten/click_joints/gesloten.py` (diff leeg). | hoog |
| 1c | Melding letterlijk | JA | 0.1.14, operator `CLICK_JOINTS_OT_maak_gesloten.execute`: `self.report({"ERROR"}, "Make watertight failed: " + fout_tekst(fout))`; `fout_tekst` geeft `f"{fout} bad edges. Try a larger voxel size."`. Met "..." voor het getal klopt het citaat letterlijk. | hoog |
| 1d | Tweede melding en richting | JA | Het andere geval ("the copy came out much smaller ... try a smaller voxel size ...") noemt de omgekeerde richting. "change Voxel (mm) the way the message says" dekt beide. Het veld heet in 0.1.14 letterlijk "Voxel (mm)" (`eigenschappen.py`), de knop "Make watertight" (`paneel.py`). | hoog |
| 1e | Main wijkt niet af | JA | `git diff click-joints-v0.1.14 HEAD -- gesloten.py`: 47 regels erbij (de schil), geen enkele regel met report, failed, bad edges, voxel size of hide. | hoog |
| 2 | Origineel blijft ongewijzigd | JA | `dichte_kopie` werkt op `new_from_object` (een nieuwe mesh) of `samen_mesh`; bij mislukken wordt alleen die nieuwe mesh verwijderd en stopt de knop met CANCELLED. Pas bij succes gaat het origineel op verborgen (`o.hide_set(True)`), niet gewijzigd. Docs: "your original mesh is kept as it was". | hoog |
| 3 | Belooft niet dat het daarna lukt | JA | "If it can't, it says so ... change Voxel (mm) ... and click it again" is een instructie, geen uitkomst. "closes that on a copy" is iets sterker dan "tries to", maar de volgende zin zegt meteen dat het kan mislukken. Of een andere voxel bij Meshy of Tripo echt helpt is niet getest (GOK, staat eerlijk in aimia.md). | hoog |

## Deel B: regels en leesbaarheid
| # | Punt | JA/NEE | Bewijs |
|---|---|---|---|
| 4a | Geen gedachtestreepjes | JA | Geen. |
| 4b | Geen "clicks", "holds a pose", "we printed", link of Pro | JA | Geen van alle. |
| 4c | Leesbaar voor iemand zonder Blender-ervaring | JA, met kanttekening | Knoppen en veld staan bij hun echte naam. Wel stroef: `voxel size.": change` (aanhalingsteken, punt en dubbele punt achter elkaar). En "your original stays as it is" zegt niet dat het origineel verborgen wordt; een beginner kan denken dat het weg is. |

## Cijfers
| Vraag | Cijfer | Waarom |
|---|---|---|
| Juist | 9 | Elke naam en melding letterlijk in 0.1.14, nagekeken op de echte zip. |
| Eerlijk | 9 | Zegt dat het kan mislukken, belooft geen uitkomst. |
| Leesbaar | 7 | Eén lange zin met een citaat erin; leestekens rond het citaat stroef. |

## Moet
Geen.

## Mag
1. Leestekens: "If it can't, it says so, for example "...bad edges. Try a larger voxel size." Then change Voxel (mm) the way the message says and click it again."
2. "so your original stays as it is (just hidden)", zodat een beginner niet schrikt dat het model weg is.

Eindoordeel: AKKOORD.
