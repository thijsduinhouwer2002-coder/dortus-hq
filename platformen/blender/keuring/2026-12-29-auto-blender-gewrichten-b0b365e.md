# Keuring blender-gewrichten (terugzetten bij fout, graden ook op verborgen tussendelen), 29-12-2026, automatische keurder
Wat ik keurde: commit b0b365e08 (3062999..b0b365e), drie bestanden, alleen de tekst van de wijziging
Akkoord: ja

## Deel A: doet het wat beloofd is?
De opdracht in `ontwerp.md` gaat over Pro 1.2.8. Deze wijziging is een nakeuring van 29 dec na 1.2.33, dus ik toets tegen de commitregel.

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | `bijwerken` schrijft het nagemeten aantal graden nu ook naar de verborgen tussendelen (`..._gesloten_A`) via `alle`. Dat past bij de klacht "bericht 113, lijst 135". | Feit (diff) | hoog | De groene e2e-run van `toetsen_meer_figuren.py`. Het resultaat van die run staat niet in wat ik kreeg. |
| 2 | De toets zet een verborgen tussendeel neer en eist dat lijst en `cj_bereik_graden` op alle delen gelijk zijn. Dat dekt de oorzaak. | Feit (diff) | midden | Een run waarin de toets zonder de fix rood wordt. |
| 3 | Het commitbericht zegt dat ook de schuif het juiste getal toont. De toets leest alleen de eigenschappen (`cj_gewrichten`, `cj_bereik_graden`), niet wat de schuif in het paneel laat zien. | Vermoeden | midden | Een schermafbeelding van paneel en schuif, of een toets op de uitgelezen waarde van de schuif. |
| 4 | `alle` pakt elk object met `cj_figuur == fig`, ook niet-meshes. Of `zet_graden` daar tegen kan, zie ik niet. | Vermoeden | laag | `figuur.zet_graden` lezen, of een figuur met een rig-leeg object in de toets. |
| 5 | `alles_terug` verwijdert objecten die de knop maakte (en lege meshes) en zet de zichtbaarheid terug. Dat is wat de commitregel belooft. | Feit (diff) | hoog | De groene run. |
| 6 | De fouttoets gooit de fout in `noem_lid`. De toets eist niet dat die fout ook echt optrad, want de `except` mag gewoon leeg blijven. Als `noem_lid` vóór het aanmaken van objecten draait, bewijst de toets het opruimen niet. | Vermoeden | midden | Een controle in de toets dat `RuntimeError` kwam, of een fout die pas ná het aanmaken van de kopie optreedt. |

## Deel B: houdt het zich aan onze regels?

| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is geen bestaande toets aangepast om te slagen. Er zijn twee toetsregels bijgekomen. | Feit (diff) | hoog | Tests niet aangepast om te slagen: ok |
| 2 | `rig.py` heeft regelnummers boven 1260, ver boven ±400 regels, en wordt 14 regels groter. | Feit (diff) | hoog | Bestanden onder ±400 regels: overschreden, al van tevoren |
| 3 | `architectuur.md` zit niet in de wijziging, terwijl er een nieuwe functie `alles_terug` is en de leesplek van het getal veranderde. De getoonde stukken zijn afgekapt, dus misschien staat het er al. | Vermoeden | laag | architectuur.md bijgewerkt |
| 4 | In de diff staan geen persoonsgegevens of sleutels. Er zijn geen cijfers of spelerstekst bijgekomen en geen AI-beeld of -geluid. | Feit (diff) | hoog | Regels voor gegevens, cijfers en Steam: ok |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Ik zie hier geen beeld en kan niets spelen.

| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Voor de koper is dit een herstel: het model blijft niet vol losse delen staan na een fout, en lijst en schuif geven één getal. Dat is fijner dan voorheen, maar alleen een schermafbeelding kan het bevestigen. | Na de fix een scherm met lijst en schuif naast het bericht met het aantal graden. | klein |
| 2 | Bij een fout komt de koper een kale `RuntimeError` tegen. Of het paneel daar iets begrijpelijks van maakt, kan ik niet zien. | Een korte Engelse melding in het paneel ("Could not build the figure, nothing was changed"). | klein |

## Deel C: is het goed genoeg?
Dit is geen nieuw beeld, geen winkeltekst en geen nieuw scherm. Een blinde test is niet nodig. Cijfers zijn uit alleen tekst niet te geven, dus ik doe niet alsof.

| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet te beoordelen | Er is geen beeld. Dat doen Daan en Iris op een schermafbeelding. |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet te beoordelen | Een interne bugfix verandert niets aan de winkelpagina. |
| Zou Thijs er trots op zijn? | niet te beoordelen | Dit hangt af van de groene e2e-run en een scherm. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
1. Laat de fouttoets eisen dat de nagespeelde fout echt optrad. Zorg ook dat de fout valt ná het aanmaken van objecten, zodat het opruimen bewezen wordt (A6).
2. Laat een toets de waarde van de schuif of boog lezen, niet alleen de eigenschappen (A3).
3. Controleer dat `figuur.zet_graden` goed omgaat met niet-meshes die `cj_figuur` dragen (A4).
4. Zet `alles_terug` en de nieuwe leesplek in `architectuur.md` als dat er nog niet in staat (B3).
5. Knip `rig.py` bij gelegenheid op, want het is ver boven ±400 regels (B2).
6. Bewaar de e2e-run van de volgende uitgave zodat te zien is dat de toetsen groen zijn. Zonder die run is mijn akkoord een voorlopig akkoord op alleen de tekst.

---
Automatische keurder, model `claude-sonnet-5-5`, 21929 tokens in, 4595 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
