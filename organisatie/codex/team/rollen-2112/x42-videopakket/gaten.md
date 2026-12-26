# X42 · Wat ontbreekt om dit waar te maken · vr 25 dec 2026
**Bijgewerkt door X50 na de proeven van X45 (25 dec).** Pro 1.2.30 op AI-figuren met een eigen skelet, 30 cm, Voxel 1 mm: Meshy 4 van 9, Tripo 5 van 9 (GEZIEN, `x45-ai-figuur/uitslag.md`). Eerder, in november, met ons eigen skelet op 15 cm: hooguit 3 van 9. **Grootste risico nu: past en houdt het in het echt (punt 3).**
**Advies: film rond het voorbeeldfiguur, AI-figuur als eerlijke proef. De maker stuurt ons eerst het bestand.** `pakket.md` en `vragen.md` zijn daarop aangepast; bronnen staan in `vragen-bronnen.md` (niet meesturen).

| # | Gat | Wat we weten | Kleinste test op de HP |
|---|---|---|---|
| 1 | Een kaal AI-figuur, vers uit Meshy of Tripo | De twee geteste figuren kwamen van openbare projecten en droegen jas, rugzak of schouderstukken. Of een kaal figuur meer gewrichten krijgt, is niet getest (GOK) | Eén kaal figuur in A-houding door dezelfde proef halen |
| 2 | De zekere route is nog niet letterlijk tot het eind gevolgd | X45 probeerde het: import en schaal goed, na 800 s nog bezig bij weinig vrij geheugen. In een andere meting 9 van 9 (`vroid-17cm-2212.md`) | Opdracht C, met minstens 4,5 GB vrij geheugen |
| 3 | Past en houdt het? | Wij printten niets. Na de print van een klant is de kom op 15 dec verruimd; een print van de nieuwe vorm kennen we niet | Kan niet op de HP. Vraag de maker eerst de teststaafjes en één knie te printen |
| 4 | Het poseren valt tegen | Op ons voorbeeld: schouders en hoofd ongeveer 20 graden, benen alleen naar voren tot ongeveer 55. Armen hangen niet recht omlaag | In de `demo.blend` van A drie poses zetten (stap, knielen, armen omhoog), kijken wat botst |
| 5 | Benen die elkaar raken | Benen 10 graden spreiden: van 3 naar 7 bij één VRoid-figuur (GEZIEN, `e51-benen-los-2412.md`), bij het Tripo-figuur geen verschil (weer 5 van 9, X45) | Geen test nu |
| 6 | A-houding en de keuze Mixamo | Nooit zelf gebruikt; onze voorbeeldprompt is uit het pakket gehaald. A-houding is bij Meshy een knop voor betalende gebruikers (DERDEN, [hulp](https://help.meshy.ai/en/articles/10255659-how-to-generate-3d-models-with-a-pose-t-pose-or-custom-poses)). Tripo weigert curl (403) | Eén figuur laten maken en door de proef van X45 halen; kost een account, misschien geld: ja van Thijs |
| 7 | Skelet "3ds Max Biped" | Onze gidsen zeggen dat Pro het leest. Pro kent `Bip01 L Thigh`, maar niet `Bip001 L Thigh` (GEZIEN, naamlezer). Welke naam Meshy schrijft is onbekend | Voorvoegsel `bip001 ` toevoegen in `kern/botten.py`, met toets. Het pakket noemt Biped niet |
| 8 | Lang wachten | AI-figuren 230 tot 841 s met Voxel 1 mm. Voorbeeld 264 s, maar bij weinig vrij geheugen meer dan 800 s. Maker denkt dat Blender vastzit | Staat in het pakket |
| 9 | Anderen maken ook gewrichten | Hi3D, 3D AI Studio en Meshy staan in het register (DERDEN) | Geen test; vraag 4 in `vragen.md` |

## Opdracht die nog openstaat
```
C  python -B -X utf8 organisatie/codex/team/rollen-2112/v20-eerste-proef/proef.py --alleen 5.3 --route lang --opnieuw
```
- Opdracht A en B zijn gedaan door X45. Beelden blijven op de HP: Meshy-figuur zonder licentie, Tripo-figuur alleen om te testen.

## Ook gevonden
- **Fout op dortus.com:** de gids over Meshy en Tripo zegt dat we nog nooit zo'n model door Pro haalden. Patch klaar: `x50-ai-eerlijk/site.patch`. Plaats die voor het pakket weggaat, want het pakket verwijst naar de uitslagen op de site.
- **Voor Thijs:** mag een film met reclame-inkomsten met Pro Personal? Staat nergens.
