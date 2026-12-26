# Keuring blender-gewrichten (commits 7ec70b1..090edb4), 25-12-2026 17:04 NL, automatische keurder
Wat ik keurde: commit 090edb453 (`gesloten.py`, `betaald/glad.py`, `e2e/toets_zips.py`, LEESMIJ-bestanden van concept 0.1.16 en Pro 1.2.31)
Akkoord: nee

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | De LEESMIJ van Pro 1.2.31 zegt dat main sinds 16 dec een schil in `gesloten.py` heeft. Daarmee slaat Figure from rig de nek op VRoid over op alle drie de maten (e2e op main rood, run 51541360130). Deze commit zet precies die `gesloten.py` weer op main, en in de diff staat geen oplossing. | Feit (uit de tekst van de LEESMIJ) | midden | Een groene e2e op main na deze commit, of een toets die de nek op VRoid weer laat zien. |
| A2 | De schil gaat met `offset=-1` "naar binnen". Staan de normalen van een open VRoid-mesh naar binnen, dan groeit de figuur juist naar buiten. | Vermoeden | laag | Een proef op een mesh met omgekeerde normalen: blijft de maat gelijk? |
| A3 | Zonder muis gezien: de LEESMIJ van concept 0.1.16 zegt "[muis] GOED in 5.3.0 en 4.2.23 (GEZIEN 25 dec)". Het log zie ik niet. | Vermoeden | midden | Het logregel `[muis] GOED` uit de run. |
| A4 | De benen-vast code (`benen_vast.py`) en de nieuwe toets (`e2e/toetsen_benen_vast.py`) zitten niet in deze diff. Ik kan dus niet nagaan of 1.2.31 doet wat de LEESMIJ belooft. | Feit | hoog | Commit 7ec70b11 apart keuren. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | De hash van `gesloten.py` in `GEKEURD` is vernieuwd. Het commentaar noemt als laatste uitslag "nakeuring nee" en daarna "afgewerkt op verzoek van de hoofdchat". Een ja van een keurder staat nergens. | Feit | midden | Keuring: de hash in `GEKEURD` mag pas mee na een akkoord. |
| B2 | Het nieuwe `glad.py` zegt in de docstring "Pro 1.2.31". De LEESMIJ zegt dat 1.2.31 de verkochte 1.2.30 is plus alleen de benen-controle. In `glad.py` staat zelf "Keuring 15 dec (nee)" en ik zie geen akkoord. | Feit | midden | Wat verkocht wordt moet gekeurd zijn en met de plakkaart kloppen. |
| B3 | Het oude `concept-pro-benen-vast/toets_benen_vast.py` en de patch zijn weggehaald. Volgens de LEESMIJ staat de toets nu in `e2e/toetsen_benen_vast.py`, maar dat bestand zie ik niet in deze reeks. | Vermoeden | midden | Controleer dat het bestand bestaat en 0 fout geeft. Tests mogen niet verdwijnen om te slagen. |
| B4 | `architectuur.md` staat niet bij de gewijzigde bestanden. Er is een nieuwe module `glad.py` en een nieuwe functie `schil_erbij`. | Vermoeden | midden | architectuur.md bijgewerkt. |
| B5 | Er is geen toets voor `glad.py` in de diff. | Feit | hoog | Een toets bij nieuw gedrag. |
| B6 | Bestandsgrootte van `gesloten.py` kan ik niet zien. `glad.py` is 210 regels. Persoonsgegevens, sleutels en AI-beeld zie ik niet. De cijfers hebben GEZIEN-labels. | Vermoeden | laag | Regeltelling van `gesloten.py` (±400). |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | De melding bij vaste benen (in LEESMIJ) is een lange Engelse tekst met drie stappen. Ik kan niet zien hoe die in het paneel past. | In een venster tonen met de stappen als lijst. | klein |
| C2 | Na Figure from rig zegt de uitleg nog niet "eerst Undo", terwijl de armen al gesneden zijn. De LEESMIJ noemt dit zelf. | De zin "Undo eerst" toevoegen. | klein |
| C3 | `eilanden()` in `glad.py` loopt met een Python-lus over alle randen en punten. Op een mesh van 200K driehoeken kan dat merkbaar traag zijn, terwijl er een tijdsgrens van 5 s per gewricht is. | Meten, en zo nodig vectoriseren. | midden |

## Deel C: is het goed genoeg?
Deze wijziging bevat geen beeld, winkeltekst of speelbare onderdelen die ik kan zien. Een blindtest is er niet. Ik geef dus geen cijfers. Het oordeel op niveau van de beste concurrent blijft aan Daan en Iris, na een groene e2e.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
1. A1: main krijgt `gesloten.py` terug met de schil waarvan de eigen LEESMIJ zegt dat de e2e rood is (nek op VRoid). Toon een groene e2e op main of een oplossing voor de nek.
2. B1: werk de hash in `GEKEURD` pas bij na een akkoord op `gesloten.py`. Nu staat als laatste uitslag "nee".

**Kan**
- B2: haal "Pro 1.2.31" uit de docstring van `glad.py`, of leg uit hoe het zich verhoudt tot de LEESMIJ. Zet er een akkoord bij voor het meegaat in Pro.
- B3 en A4: toon dat `e2e/toetsen_benen_vast.py` bestaat en groen is.
- B4: noem `glad.py` en `schil_erbij` in `architectuur.md`.
- B5: schrijf een toets voor `glad.py`.
- A2: proef de schil op een mesh met omgekeerde normalen.
- C1, C2 en C3 uit deel C.

---
Automatische keurder, model `claude-sonnet-5-5`, 43625 tokens in, 6209 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
