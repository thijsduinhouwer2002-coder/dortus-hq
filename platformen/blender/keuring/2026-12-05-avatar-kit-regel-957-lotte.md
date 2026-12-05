# Keuring regel 'No Blender? We make the kit for you' op dortus.com/avatar/ (#957), 5 dec 2026, Lotte
Wat ik keurde: repo dortus, tak claude/avatar-kit-regel, commit f47f939 (avatar/index.html, 1 regel)
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Link gaat naar https://duinhouwer8.gumroad.com/l/yttrsb, live, titel "No Blender? Your VRoid avatar as a poseable print kit", $29 (curl, GEZIEN) | feit | hoog | curl |
| 2 | Belofte in de regel ($29, avatar die je zelf in VRoid Studio maakte) klopt met de Gumroad-tekst ("Only for avatars you made yourself in VRoid Studio") | feit | hoog | curl Gumroad |
| 3 | Meetlabel utm_source=dortus, utm_medium=avatar, utm_campaign=kit-hero; umami-event koop-gumroad-kit | feit | hoog | diff |

## Deel B: regels
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen AI, geen printclaim, geen persoonsgegevens, geen cijfer zonder bron | feit | hoog | harde regel 2 en 5 |

## Deel C: klant
Zelf bekeken (Playwright, lokaal geserveerd): 390 px (geen horizontale scroll, scrollWidth 390, regel past op 3 regels onder de prijs) en 1280 px. De Pro-knop blijft de hoofdzaak; de regel staat los onder prijs en btw-noot en leest als uitweg, niet als tweede koopknop.
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | "the kit" kan als fysieke kit gelezen worden; Gumroad zegt duidelijk "you get the files" | "We make the print files for you ($29)" | klein |
| 2 | Regel heeft dezelfde grootte als de lede-tekst erboven; iets kleiner (zoals de prijsregel) houdt de nadruk nog meer op Pro | kleinere letter | klein |

| Vraag | Cijfer | Waarom |
|---|---|---|
| Top niveau? | 8 | Eén heldere zin, prijs vooraf, past op telefoon. Vergelijkbaar met hoe Gumroad-makers een "done for you"-optie naast een tool zetten. |
| Zelf klikken? | 8 | Ja, als ik geen Blender heb is dit precies mijn vraag. |
| Thijs trots? | 8 | Rustig, eerlijk, meetbaar. |

## Moet
Niets.
## Kan
Deel C 1 en 2.
