# Keuring blender-gewrichten Pro 1.2.39 (testversie), 01-01-2027, automatische keurder
Wat ik keurde: commit 6c24c60 (range 5f2a48d..6c24c60), alleen de tekst van de diff
Akkoord: nee

## Deel A: doet het wat beloofd is?
De opdracht is `ontwerp.md` plus de eigen belofte van de commit: schouderscharnier, nek op het hoofdbot, open snede terugdraaien. Het laatste akkoord in `ontwerp.md` geldt voor 1.2.8 en dekt dit niet.
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Er is geen uitslag van een run voor 1.2.39. De keuring van 1.2.38 meldt 4.2.23 rood (knie met 4 open randen, daarna vielen beide heupen af). Of de terugdraai-regel dat oplost, staat nergens. | Feit | Hoog | Groene e2e in 4.2.23, 5.2.3 en 5.3.0, met `knight_yellow_watertight` erbij. |
| 2 | Open delen na de snede worden nu afgewezen met "the cut left open edges here, place it by hand", via `gesloten.is_gesloten`. Dat past bij de belofte. | Feit (code) | Midden | Log van de run met die melding op de knie. |
| 3 | Nek op het hoofdbot (`_hoofd_als_nek`) is voorzichtig gebouwd: alleen bij twee herkende schouders, geen nekbot en precies één hoofdbot. De nieuwe unit-test dekt KayKit-achtig, met nek, onbekende nek en dier. | Feit (test gelezen, niet gedraaid) | Midden | Groene `test_botnamen.py` en een run op een echte KayKit-rig. |
| 4 | Het schouderscharnier is een terugval als er geen kogel past. De e2e-toets `dunne_armen` slaat op Blender onder 4.5 de controle op "shoulder is een scharnier" over en telt dat als geslaagd. Op 4.2, waar de voorganger rood was, bewijst die toets dus niets. | Feit (code) | Midden | Uitleg waarom het onder 4.5 niet kan, of een eigen controle voor 4.2. |
| 5 | In `te_dicht_kogel` is de spleet-controle bij `dicht_op` weggehaald. De scharniers worden alleen nog achteraf getoetst door `scharnier_heel.py`. | Vermoeden | Laag | Een run waarin twee dicht bij elkaar liggende gewrichten nog steeds netjes afvallen. |
| 6 | Het blok `gewone_elleboog` is verplaatst en de voorwaarde is strenger (`sleutel == "SHOULDER"`, `elleboog in gelukt`, `per_naam[...]`). Uit de diff is niet te zien of het gedrag voor de elleboog gelijk bleef. | Vermoeden | Laag | Een run met de krappe-elleboog-toets uit de bestaande suite. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | `architectuur.md` staat niet in de gewijzigde bestanden. Toch zijn er nieuw gedrag en nieuwe toestand: `afstand.klein_deel`, `KLEIN_TEKST`, het schouderscharnier in `heup_scharnier` en nek-op-hoofd in `botten.py`. | Feit | Hoog | architectuur.md bijgewerkt |
| 2 | `rig.py` is veel groter dan 400 regels (de diff zit rond regel 600 tot 2040) en groeit verder. De keuring van 1.2.38 noemt "rig.py opdelen" al als open punt. | Feit | Hoog | Bestanden onder ±400 regels |
| 3 | Tests zijn toegevoegd (`test_hoofd_zonder_nek`, `dunne_armen`) en niet afgezwakt om te slagen. De 4.2-uitzondering in A4 is wel een zwak punt. | Feit | Midden | Tests niet aangepast om te slagen |
| 4 | Persoonsgegevens, sleutels of wachtwoorden: niets gezien. De figuurnamen (Mint, Carol North) zijn modelnamen. De cijfers in de commentaren dragen GEZIEN. | Feit | Hoog | Geen persoonsgegevens, cijfers met GEZIEN/DERDEN/GOK |
| 5 | Er is geen spelerstekst van Hats en geen AI-beeld of -geluid in deze wijziging. | Feit | Hoog | Hats en Steam |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Ik zie geen beeld en draai niets, dus dit zijn vermoedens uit de tekst. Cijfers voor "is het goed genoeg" geef ik niet: er is geen beeld en er is geen blinde-testuitslag. Daan of Iris moeten dit keuren.
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Bij een dunne arm wordt de schouder een scharnier dat alleen omlaag buigt. De speler heeft minder bewegingsvrijheid dan bij een kogel. De melding "hinge, no ball fits here" gaat alleen naar het log. | Toon het in het paneel: "Shoulder is a hinge here, a ball does not fit." | Klein |
| 2 | Op figuren met een groot hoofd of dikke leden (KayKit) zegt de add-on voortaan vaker "place it by hand". Een nieuweling weet dan niet hoe. | Bij die melding een korte tip, of een knop die de cursor alvast goed zet. | Midden |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
1. Geen groene run van 1.2.39 (A1). Uitbrengen pas na groen in 4.2.23, 5.2.3 en 5.3.0, met de rode knie van `knight_yellow_watertight` opgelost.
2. `architectuur.md` bijwerken met de drie nieuwe dingen uit B1.

**Kan**
1. `rig.py` opdelen (B2, al bekend en open).
2. De toets `dunne_armen` ook op 4.2 een echte controle geven (A4).
3. Laten zien dat de versoepeling bij `dicht_op` en het verplaatste elleboogblok niets breken (A5 en A6).
4. Het schouderscharnier en de "place it by hand"-reden beter zichtbaar maken voor de gebruiker (deel C).

---
Automatische keurder, model `claude-sonnet-5-5`, 30193 tokens in, 5293 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
