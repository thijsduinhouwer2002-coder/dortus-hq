# Keuring Eerlijke tekst Blender 4.2 in README, 22-12-2026, automatische keurder
Wat ik keurde: commit 004d6e10c, bestand producten/blender-gewrichten/repo-click-joints/README.md (één alinea)
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De README zegt nu eerlijker dat Pro in Blender 4.2 "many joints" kan overslaan, en raadt 4.5 of nieuwer aan. Dat past bij de titel "eerlijke tekst". | Feit (uit de diff) | Hoog | n.v.t. |
| 2 | De titel noemt "live op site en alle winkels", maar de diff bevat alleen deze README. Site, Superhive, Gumroad en extensions.blender.org zie ik niet. | Feit dat ze ontbreken; vermoeden dat ze elders staan | Midden | Een controle van de live pagina's met curl, of een commit in de repo van de site |
| 3 | "It can skip many joints" in 4.2 komt in de aangeleverde tekst niet met een meting. Het ontwerp zegt wel dat 4.2 groen test, maar geeft geen slagingspercentage per Blender-versie. | Vermoeden | Laag | Een log van de e2e-run met het aantal overgeslagen gewrichten op 4.2 en op 4.5+ |
| 4 | "A newer Blender is free and installs next to your old one" is algemeen bekend en helpt de lezer. Ik heb het niet in de bron gezien. | Vermoeden | Midden | Blender-downloadpagina of documentatie (curl) |
| 5 | De zin zegt alleen "For Pro". De oude zin gold voor beide versies. Voor de gratis versie op 4.2 is dus niet duidelijk wat geldt. | Feit (uit de diff) | Midden | Beslissing van de bouwer of 4.2 voor de gratis versie hetzelfde geldt |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen tests, geen code en geen persoonsgegevens aangeraakt. | Feit | Hoog | Tests niet aangepast, geen persoonsgegevens |
| 2 | Het bestand is klein en architectuur.md hoeft voor een tekstwijziging niet mee te veranderen. | Feit | Hoog | ±400 regels, architectuur.md |
| 3 | Er staan geen nieuwe cijfers in de zin, behalve de versiegrens 4.5. Die komt uit het ontwerp. | Feit | Midden | Cijfers met GEZIEN/DERDEN/GOK |
| 4 | De README noemt Pro met een link. Dat is alleen veilig als de README niet in de zip op extensions.blender.org zit (voorwaarden 6.1 en 6.3). De architectuur zegt dat de zip geen Pro-link heeft, maar niet of dit bestand erin zit. | Vermoeden | Midden | extensions.blender.org 6.1 en 6.3 |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De alinea is één lange rij waarschuwingen: 250 mm, 4.5, 4.2, "some joints may be skipped" en de Pro-regel. Een koper leest dit niet helemaal. | De Blender-versie als aparte korte regel of als lijstje zetten | Klein |
| 2 | De zin over 4.2 mist een duidelijke handeling: welke versie downloaden en waar. | Een link naar blender.org/download erbij | Klein |

## Deel C: is het goed genoeg?
Dit is één alinea tekst, geen beeld of hoofdbeeld. De blinde test geldt dus niet. Ik heb geen concurrentvoorbeeld naast deze alinea gelegd en geef daarom geen cijfers.

| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | Geen cijfer | Niet vergeleken, en een tekstalinea is niet te zien |
| Zou ik het zelf kopen of bekijken op basis van dit? | Geen cijfer | Eerlijker dan voorheen, maar het levert geen koopreden op |
| Zou Thijs er trots op zijn? | Geen cijfer | Eerlijkheid past bij de regel van Thijs, maar de opmaak is druk (zie C1) |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Controleer met curl of de live site en de winkelpagina's echt dezelfde 4.2-tekst hebben (A2). Zonder die controle klopt de titel niet.
- Onderbouw "many joints" met een getal uit de e2e-log, of zeg het zwakker (A3).
- Maak duidelijk of de 4.2-waarschuwing ook voor de gratis versie geldt (A5).
- Splits de lange alinea op in korte regels (C1).
- Controleer dat deze README niet in de zip op extensions.blender.org zit (B4).

---
Automatische keurder, model `claude-sonnet-5-5`, 19687 tokens in, 3205 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
