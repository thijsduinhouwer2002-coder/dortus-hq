# Keuring blender-gewrichten KAART-notitie #455, 29-11-2026, automatische keurder
Wat ik keurde: commit 8d4633469 (alleen `producten/blender-gewrichten/KAART.md`, commits f203f56..8d46334)
Akkoord: ja

Dit is een tekstwijziging in de kaart. De code staat op tak `claude/blender-419` (e49e3a3) en zit niet in deze diff. Ik keur dus of de notitie klopt met zichzelf en met de regels, niet of de fix werkt.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De notitie beschrijft de fix: de knop zet de as-bron tijdens het plaatsen op 3D cursor en daarna terug. Uitslag: 8 van 8 kogels, 0,00 graden van het bot. | Vermoeden (ik zie alleen de tekst, niet de code of de toets) | midden | Code van e49e3a3 en `e2e/toetsen_rig_kijk.py`, plus het e2e-log met de regel 8 van 8. |
| 2 | "#419 dicht (e2e groen in alle drie, Daan ja #454)". De vorige alinea zegt dat bij 4.2.23 en 5.3.0 alleen de stap "Betaalde build" groen was en de beelden nog liepen. Er staat geen runnummer bij. | Vermoeden | midden | Een runnummer met alle drie de Blender-versies volledig groen. |
| 3 | De 8-van-8-meting is alleen lokaal in 5.3.0 gedaan. De notitie laat open of de nieuwe toets ook in 4.2.23 en 5.2.3 liep. | Feit (staat zo in de tekst) | hoog | De e2e-run van tak 419 na e49e3a3, per Blender-versie. |
| 4 | De ontwerp-akkoorden gaan tot Pro 1.2.8. Pro 1.2.11 staat in de notitie als "klaar om te plakken", dus als uitbrengen. | Feit | hoog | Een eigen "Akkoord: ja" voor 1.2.11 voordat er geplakt wordt. Deze wijziging brengt zelf niets uit. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is een nieuwe toets (`toetsen_rig_kijk.py`) en geen bestaande toets is aangepast. Dat volgt uit de tekst, niet uit de diff. | Vermoeden | midden | Tests niet aangepast om te slagen |
| 2 | In deze diff is `architectuur.md` niet aangepast. Of dat nodig is, hangt af van of de code op tak 419 het gedrag van de presetknop en Figure from rig verandert. | Vermoeden | laag | architectuur.md bijgewerkt |
| 3 | Het cijfer "8 van 8" en "0,00 graden" heeft het label GEZIEN. De bewering "e2e groen in alle drie" heeft geen label en geen runnummer. | Feit | hoog | Cijfers met GEZIEN/DERDEN/GOK |
| 4 | Er staan geen persoonsgegevens, sleutels of wachtwoorden in de wijziging. De KAART-notitie is ruim onder 400 regels toegevoegd (2 regels). | Feit | hoog | Geen persoonsgegevens, bestanden onder ±400 regels |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Er is niets te zien of te spelen in deze wijziging, dus ik kan hier niets over de gebruikerservaring zeggen. | Een speler zou na de fix in het vooraanzicht moeten zien dat de knieën goed buigen. Dat bevestigen beelden uit de e2e-run. | klein |

## Deel C: is het goed genoeg?
Niet van toepassing: de wijziging bevat geen beeld, video, winkeltekst, spel of site die een klant ziet. Ik geef daarom geen cijfers en er is geen blinde test nodig voor dit stuk.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Zet bij "e2e groen in alle drie" het runnummer, zodat het een feit is en geen vermoeden (Deel A 2, Deel B 3).
- Meld bij de 8-van-8-meting of de nieuwe toets ook in 4.2.23 en 5.2.3 groen was, naast de lokale 5.3.0-meting (Deel A 3).
- Controleer of `architectuur.md` op tak 419 is bijgewerkt voor de nieuwe as-bron-omzetting (Deel B 2).
- Vraag een apart "Akkoord: ja" in `ontwerp.md` voor Pro 1.2.11 voordat die wordt geplakt (Deel A 4).

---
Automatische keurder, model `claude-sonnet-5-5`, 18652 tokens in, 2732 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
