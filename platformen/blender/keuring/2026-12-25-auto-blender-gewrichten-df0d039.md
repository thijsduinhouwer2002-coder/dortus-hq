# Keuring blender-gewrichten (c0c2030..df0d039), 25-12-2026, automatische keurder
Wat ik keurde: commits 090edb453 tot en met ec6ebd95d (Pro 1.2.31 `betaald/benen_vast.py`, concept gratis 0.1.16 als `eerste-knie.patch`, toetsen, LEESMIJ's, architectuur.md)
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | `benen_vast.py` weigert een gewricht als het deel onder de snede beide onderbenen of voeten bevat maar niet beide dijen. Dat past bij de belofte "geen gewricht dwars door twee benen die vastzitten". | Feit (code) | hoog | Een groene e2e-run voor 1.2.31 in 4.2.23, 5.2.3 en 5.3.0. |
| 2 | De cijfers in de LEESMIJ (1.2.30: 11 fout, 1.2.31: 0; 838 proeven, 118 naar 0) komen uit eigen lokale runs. Er staat geen CI-run-id bij en 5.2.3 wordt niet genoemd. | Vermoeden | midden | Run-id van de e2e op de 1.2.31-bron in 4.2.23, 5.2.3 en 5.3.0. |
| 3 | De uitzonderingen zijn bewust gebouwd en getoetst: cursor midden tussen de benen, kogel in taille of arm, zonder rig. Alleen Hip geeft de aparte melding. | Feit (testcode) | hoog | Het draaien van `toetsen_benen_vast.py`. |
| 4 | Het gratis 0.1.16 heeft zonder patch een fout: elke aangewezen plek geeft "too thin". De fix staat alleen als `.patch` in de repo, niet in de bron. De LEESMIJ waarschuwt hier duidelijk voor. | Feit (LEESMIJ) | hoog | De patch toegepast op de bron en `toets_echte_muis.py` draaien: `[muis] GOED`. |
| 5 | Voor Pro 1.2.31 staat in de opdracht (`ontwerp.md`, voor zover meegestuurd) nog geen akkoord van Daan of Thijs. | Feit | midden | Een `Akkoord: ja` voor 1.2.31 bovenaan `ontwerp.md`. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er zijn geen bestaande tests aangepast. De 4 falende gratis-toetsen zijn eerlijk gemeld en niet gladgestreken. | Feit | hoog | Tests niet aanpassen om te slagen: ok |
| 2 | `architectuur.md` heeft een regel voor `benen_vast.py` met toets en grens. | Feit | hoog | architectuur bijgewerkt: ok |
| 3 | De diff bevat geen wijziging in `test_betaald.py` of een workflow. `toetsen_benen_vast.py` lijkt dus niet in CI te draaien. De andere regels in architectuur.md zeggen wel "vanuit test_betaald". | Vermoeden | midden | Toetsbaar op GitHub Actions |
| 4 | `rig.py` heeft regelnummers boven 1300 en groeit door deze wijziging. `benen_vast.py` (232 regels) is wel binnen de maat. | Feit | hoog | Bestanden onder ±400 regels (bestaande overtreding) |
| 5 | In `waarom-gratis-niet-koopt.md` heeft de regel "ongeveer 205 downloads per week" geen label. De rest is GEZIEN of GOK. | Feit | hoog | Cijfers met GEZIEN/DERDEN/GOK |
| 6 | Er staan geen persoonsgegevens of sleutels in de wijziging. | Feit | hoog | Geen persoonsgegevens: ok |
| 7 | De LEESMIJ meldt dat de e2e op main rood is (nek op VRoid, run 51541360130). 1.2.31 is daarom van 1.2.30 gebouwd. | Feit (eigen melding) | hoog | Rood = niet uitbrengen: nu opgelost door de bouwbron, maar main is nog niet gerepareerd |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | De gratis patch zet `BENEN_VAST` als één melding van ongeveer 600 tekens in de statusbalk. Pro leerde in dezelfde wijziging dat Blender lange regels in het midden afknipt. | Dezelfde aanpak als Pro: korte melding plus stappen in een venster. | klein |
| 2 | De uitleg voor vaste benen vraagt 4 tot 5 handelingen in Pose Mode (bot draaien, Alt+H, opnieuw dichtmaken). Voor een beginner is dat zwaar. | Een knop "Spread legs" of een korte animatie in het venster. | groot |
| 3 | Load sample character zet nu de 3D-cursor op een knie. Dat is een duidelijke verbetering voor de eerste klik. Of het in een echte hand fijn voelt, is uit tekst niet te zien. | Een korte proef door een mens. | klein |
| 4 | Na Figure from rig staat in de uitleg nog niet "Undo eerst" (LEESMIJ noemt dit zelf bij "Later"). | Eén regel toevoegen. | klein |

## Deel C: is het goed genoeg?
Geen beeld bekeken: de beelden zijn niet meegestuurd en een blinde test hoort bij klantbeelden (hier niet aan de orde). Cijfers geef ik dus niet. Daan of Iris moeten de beelden en het gevoel van de eerste klik keuren voor het naar klanten gaat.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Zet de run-id van een groene e2e voor 1.2.31 (4.2.23, 5.2.3 en 5.3.0) in de LEESMIJ of het plakkaart.
- Controleer of `toetsen_benen_vast.py` vanuit `test_betaald.py` draait. Zo niet, hang hem eraan.
- Maak de gratis melding korter en zet de stappen in een venster (Deel C 1).
- Haal een `Akkoord: ja` voor 1.2.31 en 0.1.16 op, en pas pas daarna toe en breng uit. Voor gratis 0.1.16 geldt: nooit zonder de patch uitgeven.
- Repareer main (de schil in `gesloten.py`) voor de volgende Pro-uitgave.
- Zet een label bij "205 downloads per week".
- Splits `rig.py`, dat ver boven de 400 regels zit.

---
Automatische keurder, model `claude-sonnet-5-5`, 58081 tokens in, 8089 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
