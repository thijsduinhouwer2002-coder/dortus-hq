# Keuring blender-gewrichten KAART.md (Pro 1.2.10 compleet op de tak), 28-11-2026, automatische keurder
Wat ik keurde: commit f568f40a3, alleen `producten/blender-gewrichten/KAART.md` (reeks 966ff4a..f568f40)
Akkoord: ja

## Deel A: doet het wat beloofd is?
Het is een statusregel op de kaart, geen code. Ik toets de beweringen tegen wat de tekst zelf zegt. Ik kan geen run of tak openen.
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De kaart zegt dat #410, #411 en #412 klaar zijn: Neck getoetst, cursor op de as geeft Hinge placed bij Knee, Elbow en Ankle, en de maat leest "238,000 mm". | Vermoeden | midden | Het log van e2e 46182098973 en de toetsen op tak `claude/blender-410`. |
| 2 | De groene run staat op 17e665a, niet op f568f40. Of de tak sinds 17e665a nog code kreeg, zie ik niet. | Vermoeden | midden | `git diff 17e665a f568f40`: alleen KAART.md betekent dat de claim klopt. |
| 3 | De gratis code zou gelijk blijven aan main en 0.1.3, met de maatfix als Pro-omhulsel `betaald/leesbare_maat.py`. Dat past bij de regel dat de zip-controle gratis gelijk houdt. | Vermoeden | midden | De zip-toets (`toets_zips.py`) in dezelfde run. |
| 4 | De kaart zegt eerlijk "Nakeuring Daan #438" en geeft zichzelf geen akkoord. Er wordt dus niets uitgebracht zonder ja van Daan. | Feit | hoog | n.v.t. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Cijfers en runs hebben het label GEZIEN (e2e 46182098973 in 4.2.23, 5.2.3 en 5.3.0). Dat kan ik hier niet nalopen. | Vermoeden | midden | Cijfers met GEZIEN, DERDEN of GOK |
| 2 | Er komt een nieuw bestand `betaald/leesbare_maat.py` bij. Of `architectuur.md` dat noemt, staat niet in deze wijziging. | Vermoeden | laag | architectuur.md bijgewerkt |
| 3 | In deze wijziging staan geen persoonsgegevens, sleutels of wachtwoorden. | Feit | hoog | Geen persoonsgegevens |
| 4 | Er zijn geen tests aangepast en het is een klein tekstbestand. | Feit | hoog | Tests niet aangepast om te slagen; bestanden onder ±400 regels |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Niet van toepassing: de wijziging bevat niets dat een speler of koper ziet. De cijfers 1 tot 10 en de blinde test zijn hier niet aan de orde. De verbeteringen zelf (leesbare maat, Hinge placed) zijn wel een stap voor de gebruiker. Of ze goed voelen, kan alleen Daan of Iris beoordelen.
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De meldingstekst "Mesh is 238,000 mm in size" kan voor Engelse kopers verwarrend zijn. Een komma als duizendtalteken leest daar soms als decimaal. | Schrijf "238000 mm" of "238 m", of controleer de gekozen opmaak. | klein |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Zet in de kaart bij de run ook de commit van de tak waar hij op draait, en noem uitdrukkelijk dat f568f40 alleen de kaart wijzigt. Dan is de claim "compleet en groen" direct controleerbaar.
- Controleer of `architectuur.md` `betaald/leesbare_maat.py` noemt, in de commit die de code toevoegt.
- Uitbrengen van Pro 1.2.10 mag pas na het ja van Daan (#438). Het huidige `Akkoord: ja` in ontwerp.md geldt voor 1.2.8.
- De maatopmaak in de melding, zie deel C.

---
Automatische keurder, model `claude-sonnet-5-5`, 18931 tokens in, 2502 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
