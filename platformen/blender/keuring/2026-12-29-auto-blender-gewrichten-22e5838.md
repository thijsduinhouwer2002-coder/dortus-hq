# Keuring blender-gewrichten (Click Joints Pro na 1.2.33), 29-12-2026, automatische keurder
Wat ik keurde: commit 22e58389b (d861262..22e5838), alleen de tekst van de wijziging
Akkoord: ja

## Deel A: doet het wat beloofd is?
Er staat geen aparte opdracht voor deze wijziging. Ik toets aan de commitbelofte: rig niet open laten staan, geen vliezen, eerlijk aantal graden.

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | `herstel` en `klaar` in `benen_open.py` zetten rig en kopie terug als er geen gewricht lukt, er een fout is of een andere ronde telt. De aanroepen staan in `rig.py` (fout), `rig_dicht._terug` en het pad "niets gelukt". De logica klopt zoals geschreven. | Feit (code gelezen) | midden | Groene e2e met `toetsen_meer_figuren.py` onderdeel 8 in 4.2, 5.2 en 5.3. |
| 2 | Staan de originelen in een uitgezette of verborgen collectie, dan doet de knop de benen niet open. Dat is getoetst voor `exclude` en `hide_viewport`. | Feit (test aanwezig), werking vermoeden | midden | Run-log met "originelen in een verborgen collectie". |
| 3 | `vliezen_naaien` naait alleen naden waarvan het deksel buiten het figuur hangt. De test met een veer in twee lappen toetst dat (langste rand onder 25 mm). Of echte figuren zoals Draconic Sorceress en Dark Astronaut nu goed gaan, zit niet in de tests. | Vermoeden | midden | Handmatige of e2e run op die twee figuren, met een plaatje van het resultaat. |
| 4 | `heel_bereik` zakt het aantal graden in lijst, bogen en bericht als het hele deel eerder iets raakt. De test met een muur geeft verwachte waarden (36 graden en 135 graden). Mijn eigen rekensom komt op ongeveer 37,5, dus binnen de marge van 4. | Feit (rekensom), werking vermoeden | midden | Groene toets onderdeel 10 en de AvatarSample_B-meting (knie 45 in plaats van 135). |
| 5 | Op 4.2 gebruikt de krappe-ellebogenronde (`ZUINIG`) geen Self Intersection meer, zodat de MPFB-mens geen 14,7 GB vraagt. Dat is alleen met een CI-opmerking onderbouwd. | Vermoeden | midden | CI 4.2.23 op de MPFB-mens met geheugenmeting. |
| 6 | De extra spleet tussen de dijen in de tweede ronde (`cj_benen_los` en `cj_kruis_z` wissen) is alleen getoetst als de solver Manifold is. In 4.2 niet. | Feit | hoog | Een heup-toets in 4.2. |

## Deel B: houdt het zich aan onze regels?

| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | `architectuur.md` is bijgewerkt voor `herstel`, `klaar`, `vliezen_naaien` en `heel_bereik`. | Feit | hoog | architectuur.md bijgewerkt: ok |
| 2 | De tests zijn alleen uitgebreid (onderdelen 8 tot 10), geen bestaande toets is verzwakt. | Feit | hoog | Tests niet aangepast om te slagen: ok |
| 3 | `rig.py` is ver boven 1700 regels (de wijziging zit rond regel 1245 tot 1790) en groeit nog. | Feit | midden | Bestanden onder ±400 regels: niet gehaald, maar al zo voor deze commit. Zie kan. |
| 4 | De nieuwe cijfers in `architectuur.md` (45 graden tegen 135, 10 GB) hebben daar geen GEZIEN, DERDEN of GOK. In `heel_bereik.py` staat wel "GEZIEN, eigen meting". | Feit | hoog | Cijfers met GEZIEN/DERDEN/GOK: klein gat |
| 5 | Er zijn geen persoonsgegevens of sleutels, geen spelerstekst van Hats en geen AI-beeld of geluid. | Feit | hoog | ok |

## Deel C: zou een gebruiker het leuk en fijn vinden?

| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Het bericht "Bends less because another part is in the way: Left knee 45°" is eerlijk en duidelijk. Het staat achteraan een lange melding en de statusbalk laat bij lange meldingen het midden weg (zie architectuur.md). Vermoeden, niet gezien. | Het bericht ook in het paneel tonen, niet alleen in de statusbalk. | klein |
| 2 | Dat knie en elleboog nu minder graden tonen, kan op het verkooppraatje drukken (135 wordt 45). Voor de koper is dat wel eerlijker. | Winkeltekst nakijken op beloofde graden. | klein |
| 3 | De rig blijft niet meer open staan als er niets lukt. Dat voorkomt een verwarrende stand bij de koper. | Niets nodig. | klein |

## Deel C: is het goed genoeg?
Er is geen beeld of scherm meegestuurd en een blinde test is hier niet van toepassing. Ik kan dus geen cijfers geven. Daan of Iris moeten de uitkomst op echte figuren zien, vooral Draconic Sorceress, Dark Astronaut en AvatarSample_B.

| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet te beoordelen | Alleen code gezien. |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet te beoordelen | Geen winkelbeeld in deze wijziging. |
| Zou Thijs er trots op zijn? | niet te beoordelen | Dat hangt af van de echte figuren na deze reparaties. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Zet het run-id van de groene e2e (4.2, 5.2, 5.3) bij de commit of in `ontwerp.md`. Nu is niet te zien dat de tests draaien en slagen (vermoeden).
- Toets de extra spleet van de tweede ronde ook in 4.2.
- `heel_bereik.meet` bouwt per hoekstap een nieuwe BVH (tot ±60 per scharnier). Meet de tijd op een zwaar figuur en zet hem bij het cijfer.
- Zet GEZIEN of GOK bij de nieuwe cijfers in `architectuur.md`.
- Splits `rig.py` op (ver boven de ±400 regels).
- Test 8 zet `voxel_mm = 1.0` en zet die niet terug. Zet de oude waarde terug.
- Heeft de koper een bronmesh zelf onzichtbaar gemaakt, dan zet `open_benen` die met `hide_set(False)` zichtbaar voor de zichtbaarheidscontrole. Ik kon niet zien of de `finally` dat terugzet (vermoeden).

---
Automatische keurder, model `claude-sonnet-5-5`, 37105 tokens in, 6780 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
