# Keuring blender-gewrichten regeleinden, 10-12-2026, automatische keurder
Wat ik keurde: commit 48e91dcc4 (reeks ee05d37..48e91dc), "Click Joints stap 2: regeleinden terug naar LF" in CHANGELOG.md, click_joints/paneel.py en e2e/test_betaald.py
Akkoord: ja

## Deel A: doet het wat beloofd is?
De opdracht is hier alleen "regeleinden terug naar LF", geen nieuwe functie.

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | In CHANGELOG.md en paneel.py is elke regel als weggehaald en opnieuw toegevoegd getoond. De zichtbare tekst is regel voor regel gelijk. | Feit voor de zichtbare tekst, vermoeden dat het alleen CRLF naar LF is | midden | `git diff --ignore-cr-at-eol ee05d37 48e91dc` voor deze drie bestanden moet leeg zijn. |
| 2 | test_betaald.py is niet meegestuurd (22285 tekens). Ik kan niet zien of daar alleen regeleinden veranderden. | Vermoeden | laag | Dezelfde `git diff --ignore-cr-at-eol` op dat bestand moet leeg zijn. |
| 3 | De commit zelf zegt alleen "regeleinden". Een stille inhoudelijke wijziging in het ongeziene bestand zou dus niet opvallen. | Vermoeden | laag | Een groene e2e-run op deze commit, plus de lege diff uit rij 2. |

## Deel B: houdt het zich aan onze regels?

| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | paneel.py is 179 regels en CHANGELOG.md is 90 regels. Beide zitten ruim onder de 400. | Feit | hoog | Bestanden onder ±400 regels |
| 2 | In de zichtbare delen staan geen persoonsgegevens, sleutels of wachtwoorden. | Feit voor de zichtbare delen | hoog | Geen persoonsgegevens |
| 3 | test_betaald.py is geraakt. Of een toets is aangepast om te slagen, kan ik niet zien. Bij een puur regeleinde-commit is dat onwaarschijnlijk. | Vermoeden | laag | Tests niet aangepast om te slagen. Bevestigen met de lege diff uit deel A rij 2. |
| 4 | architectuur.md is niet bijgewerkt. Dat hoeft ook niet, want er verandert niets in de werking. | Feit | hoog | architectuur.md bijgewerkt |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Er verandert niets wat een speler of koper ziet of speelt. Ik heb daarom niets te beoordelen en geef geen cijfers. De blinde test is niet van toepassing, want er is geen klantbeeld.

| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Niet van toepassing voor deze wijziging. | n.v.t. | klein |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Controleer met `git diff --ignore-cr-at-eol` (zie deel A rij 1 en 2) dat deze commit echt alleen regeleinden raakt, vooral test_betaald.py, dat ik niet kon zien.
- Voeg een `.gitattributes` toe met `* text=auto eol=lf`. Dan komt de CRLF/LF-wissel niet terug en blijven diffs leesbaar.
- CHANGELOG.md heeft twee kopjes "0.1.4" met verschillende datumnotaties. In de eerste staat bovendien "The rating line from 0.1.4 is gone" onder "Added". Dit stond al zo, maar het hoort recht voor de release.
- De kop van CHANGELOG.md zegt "at most 5 lines per version", maar 0.1.9 heeft 6 regels (4 bij Added, 2 bij Fixed). Check dat voor de release-notes op extensions.blender.org (max 1024 tekens).

---
Automatische keurder, model `claude-sonnet-5-5`, 31666 tokens in, 2555 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
