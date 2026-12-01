# Keuring blender-gewrichten plakkaart gratis 0.1.4, 01-12-2026, automatische keurder
Wat ik keurde: commits b5a7fdb..1a6b568 (1a6b56837), bestanden `winkel/plak-gratis-0.1.4.md` en `winkel/controle-gratis-0.1.4.sh`, alleen als tekst gelezen
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De wijziging doet wat het commit belooft voor de plakkaart: status "klaar om te plakken", lichtere releasenotes en een eerlijke Lite-zin tot goedkeuring. | Feit | hoog | Staat zo in de diff. |
| 2 | De Lite-zin "(also submitted to extensions.blender.org)" is waar zodra de Extensions-zip is ingediend. Daarna volgt stap 5b. De volgorde klopt als stap 2 (Extensions) vóór stap 3 (Superhive) staat. | Vermoeden | midden | Het kopje van stap 2 en de volgorde in de lijst (staat in de afgekapte tekst). |
| 3 | Het commit noemt drie Pro-Shorts, EXUnYa1Bvvk en keuring #719. Dat staat niet in de twee meegestuurde bestanden, dus ik kan het niet keuren. | Feit | hoog | De andere bestanden uit het commit. |
| 4 | "Daan akkoord ja 8 (#713)" en "e2e 46535926626 groen in 4.2.23, 5.2.3 en 5.3.0" staan als GEZIEN in de plakkaart. Ik kan ze niet nakijken. De akkoordregels bovenaan `ontwerp.md` noemen geen 0.1.4. | Vermoeden | midden | Een akkoordregel voor 0.1.4 in `ontwerp.md` en het logboek van die run. |
| 5 | De e2e is groen op a3dc220, terwijl de tak nu op 2b44b16 staat. De plakkaart zegt dat dat commit alleen een CHANGELOG-regel is en niet in de zip zit. | Vermoeden | midden | `git diff a3dc220..2b44b16` toont alleen CHANGELOG.md. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen persoonsgegevens, sleutels of wachtwoorden in de diff. | Feit | hoog | Geen persoonsgegevens |
| 2 | De nieuwe zin staat in de plakkaart als regel 5 ("niets beweren wat nog niet zo is") en is bewust voorzichtig. De cijfers behouden hun label (GEZIEN, GOK). | Feit | hoog | Cijfers met GEZIEN/DERDEN/GOK |
| 3 | In het script zijn alleen commentaarregels gewijzigd (0.1.3 naar 0.1.4). `direct_sha` is niet aangeraakt. Het verschilt van de 0.1.3-sha op dortus.com in de plakkaart (c312fc75), en de proef gaf daar FOUT zoals verwacht. Dat past bij een sha voor 0.1.4. | Vermoeden | midden | Tests niet aangepast om te slagen |
| 4 | De releasenotes komen uit `CHANGELOG.md` (workflow, max 1024 tekens). De nieuwe eerste regel in de plakkaart moet letterlijk gelijk zijn aan de CHANGELOG van tak `claude/blender-014`. Dat zie ik hier niet. | Vermoeden | midden | CHANGELOG-sectie 0.1.4 naast het plakblok leggen |
| 5 | Geen code, geen architectuurwijziging, bestanden klein. `architectuur.md` hoeft niet bij. | Feit | hoog | Architectuur bijgewerkt, bestanden onder ±400 regels |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De nieuwe releasenote-regel is korter en duidelijker ("Shift + right click on the skin of a limb and click Place joint: ..."). Dat las de gebruiker eerder zwaarder. | Niets nodig. | klein |
| 2 | De controle grept op `0\.1\.4` in de hele Extensions-pagina. Dat kan per ongeluk op een andere tekst slaan en dan ten onrechte GOED geven. | Grep op de versieregel in de paginakop, of een patroon met woordgrens. | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet te geven | Er is geen beeld en geen winkelpagina meegestuurd, alleen een interne plakkaart en twee regels notes. Ik kan niets naast een concurrent leggen. |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet te geven | Zelfde reden. |
| Zou Thijs er trots op zijn? | niet te geven | Zelfde reden. Er is geen klantbeeld in deze wijziging, dus de blinde test geldt hier niet. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Zet de Daan-akkoordregel voor 0.1.4 (#713) ook bovenaan `ontwerp.md`, zodat de keten sluitend is.
- Controleer vóór het plakken of de releasenotes in de plakkaart gelijk zijn aan de CHANGELOG van tak `claude/blender-014`.
- Maak het grep-patroon in de controle strakker (zie Deel C, rij 2).
- Het deel van het commit over de Pro-Shorts en EXUnYa1Bvvk is hier niet gekeurd. Laat dat apart nakijken.

---
Automatische keurder, model `claude-sonnet-5-5`, 21167 tokens in, 4512 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
