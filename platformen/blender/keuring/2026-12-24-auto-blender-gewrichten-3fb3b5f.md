# Keuring blender-gewrichten gratis 0.1.16 (concept), 24-12-2026, automatische keurder
Wat ik keurde: commits fbc9b99..3fb3b5f (3fb3b5f13), map `producten/blender-gewrichten/concept-0116-gratis/volgende/`
Akkoord: ja

Dit ja geldt alleen voor het concept in de map `volgende/`, niet voor uitbrengen. De vier bestanden met de nieuwe werking (`gewricht.py`, `paneel.py`, `schaal.py`, `voorbeeld.py`) kreeg ik niet te zien, en de zip ook niet. Wat ik wel zag, is hieronder beoordeeld.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De changelog belooft zoomen, "Open export folder", samenvoegen van meerdere delen, werkmelding, cursor-fouten en Convert to mm bij 1,7 m. De code hiervoor zit in de bestanden die ik niet kreeg. | Vermoeden | laag | Een groene e2e-run in 4.2, 5.2 en 5.3 op de zip van 0.1.16, plus schermen van het paneel. |
| 2 | `bouw_zip.py` eist dat alleen de zeven bestanden in `CODE` inhoudelijk afwijken van 0.1.15-c. De rest mag alleen andere uitleg hebben (commentaar en docstrings). Dat controleert hij met een vergelijking van de code zonder docstrings. | Feit | hoog | `python bouw_zip.py kijk` uitvoeren en de GOED-regel in het log zien. |
| 3 | In de zichtbare bestanden (`exporteer.py`, `beweeg.py`, `een_lid.py` enz.) staat niets voor "Open export folder" of de samenvoeg-knop. Dat past bij de beschreven opzet, want die zit in `paneel.py` en `gewricht.py`. | Vermoeden | midden | De diff van `paneel.py`. |
| 4 | "Vorm, pasvorm en exportbestanden zijn gelijk aan 0.1.15" klopt voor `beweeg.py`, `exporteer.py`, `drie_mf.py`, `een_lid.py` en `passing.py` (volgens `bouw_zip.py` alleen uitleg anders). Voor `gewricht.py` kan ik het niet nagaan. | Vermoeden | midden | De patch `van-0115c-naar-0116.patch` lezen op de regels in `gewricht.py` die vorm of passing raken. |
| 5 | In `__init__.py` krijgt alleen een build die precies "Click Joints" heet de nieuwe hulp (`EERSTE_HULP`). Ontbreekt het manifest, dan blijft het oude gedrag. Dat is een veilige keuze. | Feit | hoog | Niet nodig. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | `toets_zonder_blender.py` is gewijzigd (46277 tekens) en niet meegestuurd. Ik kan dus niet zien of toetsen zijn aangepast om te slagen. | Vermoeden | laag | Tests niet aanpassen om te slagen |
| 2 | `een_lid.py` heeft 437 regels, `gesloten.py` 362. `gewricht.py` is waarschijnlijk groter dan 400 regels (de wijziging alleen is al 34376 tekens). `een_lid.py` is voor zover te zien ongewijzigd. | Feit voor `een_lid.py`, vermoeden voor `gewricht.py` | midden | Bestanden onder ±400 regels |
| 3 | `architectuur.md` staat niet in de wijziging, terwijl er gedrag bij komt (knoppen, melding, zoomen). Het is een concept buiten `main`. | Feit | hoog | architectuur.md bijgewerkt |
| 4 | Het commitbericht noemt "winkels bijgewerkt, hulppagina live, 0.2.6 opnieuw bevroren". De wijziging bevat alleen het concept 0.1.16. | Feit | hoog | Herleidbaarheid (geen regel uit het formulier) |
| 5 | In `blender_manifest.toml` staat een contactadres van de maker. Dat hoort bij een winkelvermelding en ik neem het niet over. Verder staan er geen sleutels of persoonsgegevens in de zichtbare bestanden. | Feit | hoog | Geen persoonsgegevens |
| 6 | `CHANGELOG-0.1.16.md` heeft 10 regels, terwijl `CHANGELOG.md` zegt: hooguit 5 regels per versie en 1024 tekens voor de winkelnotitie. Mijn schatting is ±1020 tekens met koppen. | Feit (regels), vermoeden (tekens) | midden | Regels van CHANGELOG.md |
| 7 | Cijfers met GEZIEN/DERDEN/GOK, spelerstekst van Hats en AI-beeld of -geluid komen in deze wijziging niet voor. | Feit | hoog | n.v.t. |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Ik kan het paneel niet zien. Het blijft een vermoeden dat de nieuwe regels ("not on your model", het blijvende refusal-bericht) duidelijk zijn. | Schermen van het paneel in elke nieuwe toestand op tak `schermen`, voor Daan en Iris. | klein |
| 2 | Zoomen op het voorbeeldfiguur en de werkmelding klinken goed voor een nieuwe gebruiker. De werking is niet te zien. | Een korte opname van Load sample character, Place joint en Export. | klein |
| 3 | De knop "Open export folder" is handig, maar of hij ook werkt op een bestand zonder opslagpad (tijdelijke map) staat niet in wat ik kreeg. | Dit handmatig proberen met een niet-opgeslagen bestand. | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet te geven | Alleen tekst gezien, geen beeld. Beoordelen door Daan met schermen, naast het beste voorbeeld van een concurrent (bijvoorbeeld Cleave of Cut Flex op Superhive). |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet te geven | Er is geen winkelbeeld in deze wijziging. |
| Zou Thijs er trots op zijn? | niet te geven | Zie hierboven. |

Geen cijfer betekent hier niet dat het goed is. Voor uitbrengen is een keuring met schermen nodig.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen voor het opslaan van dit concept.

**Kan (en nodig vóór uitbrengen):**
- Bewijs bij de zip van 0.1.16: sha256 en een groene e2e-run in 4.2, 5.2 en 5.3, volgens "Wanneer is het af" in `ontwerp.md`.
- De patch en `toets_zonder_blender.py` laten nakijken. Controleer of er geen toets is versoepeld en of `gewricht.py` onder ±400 regels blijft of wordt opgesplitst.
- De changelog inkorten tot 5 regels, onder 1024 tekens, voordat `click-joints-uitgave.yml` hem gebruikt.
- `architectuur.md` bijwerken bij het samenvoegen naar `main`.
- Het manifest wijst naar `https://dortus.com/click-joints/free/`; de vorige keuring (A6) had de kale `https://dortus.com/click-joints/`. Controleer met `curl` of die pagina live is en geen Pro-verwijzing toont (ToS 6.1 en 6.3).
- Het commitbericht klopt niet met de inhoud. Zet de bedoelde winkel-, hulppagina- en 0.2.6-wijzigingen in een eigen commit, zodat duidelijk is wat bevroren is.

---
Automatische keurder, model `claude-sonnet-5-5`, 77429 tokens in, 10174 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
