# Keuring rok zonder spleet midden voor (#1175 voor #1163), 8 dec 2026, Daan
Wat ik keurde: commit 960392a, `click_joints/betaald/rig.py` (`_dij_diepte`, `benen_los`), beelden en uitslag in `proeven/1163-jurk/`
Akkoord: ja (voor main, niet uitbrengen; dat komt met 1.2.18)

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Voorkant AvatarSample_F 30 cm: de verticale spleet midden in de rok (vorige versie, `git show 53ac42d:...exploded.jpg`, zelf bekeken) is weg. Rok is één dicht vlak. | Feit (beeld zelf bekeken) | hoog | |
| 2 | Romp van achter: geen spleet, geen venstertjes in de rok. | Feit (beeld zelf bekeken, klein beeld 900 px) | midden | groter beeld of een render van onder de rok |
| 3 | Uitslag F: 8 van 9 (nek weg, zelfde reden als eerder), 9 delen, `open` en `fouten` leeg, heupen 0 tot 57. | Feit (json gelezen, GEZIEN door Bram) | hoog | |
| 4 | Tegenproef Shino 30 cm: dijen elk een eigen deel, met de spleet tussen de dijen zichtbaar onder het korte rokje, 7 van 9 zoals #953. De oude taak van `benen_los` werkt dus nog. | Feit (beeld zelf bekeken) | hoog | |
| 5 | Kan de dij echt 0 tot 57 zwaaien onder de rok zonder de rok te raken? Alleen het getal in de uitslag gezien, geen beeld in buigstand. | Vermoeden | midden | render van F met heup op 57 graden, zijaanzicht |
| 6 | Ik heb Blender niet zelf gedraaid: AvatarSample_F staat niet in deze omgeving en een kit duurt ±16 minuten (943 s, GEZIEN in json). | Feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Valt terug op de oude doos van 80 mm als er niets te meten is. Slechter dan nu kan het dus niet worden. | Feit (code gelezen) | hoog | geen achteruitgang |
| 2 | Zwakke plek: zit een lange rok na Make watertight overal aan de dij vast, dan raakt de straal eerst de rok, is de mediaan de rokdiepte en snijdt de spleet weer door de rok. Dan is het gelijk aan nu, niet erger. | Vermoeden | midden | proef met een lange rok tot over de knie |
| 3 | architectuur.md bijgewerkt (#1163 run 2), cijfers met GEZIEN, logregels `[cj-spleet]`. | Feit | hoog | |
| 4 | Geen nieuwe toets in de e2e voor "geen spleet door de rok". | Feit | hoog | kan later |

## Deel C: zou een koper het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Een spleet dwars door de rok zag je als koper meteen in je print: dat is nu weg. Grote winst voor elke VRoid-avatar met jurk. | | |
| 2 | Het "exploded"-beeld van F is niet uit elkaar getrokken (delen staan op hun plek), bij Shino wel. Voor een proef geen punt, voor een winkelbeeld wel. | delen een paar mm uit elkaar zetten als dit beeld ooit naar buiten gaat | klein |

| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit? | 8 | Rok gaaf, naden alleen bij de gewrichten. Vergeleken met de vorige versie en met de lat (`organisatie/lat/click-joints-pro.md`, Cleave en JointLab): een figuur met een dichte jurk en losse dijen is wat je daar ook wilt zien. Of JointLab of Cleave een jurk zo heel laat heb ik niet gezien (GOK dat het niet beter is). |
| Zou ik het kopen hierop? | 8 | Ja, een avatar met jurk komt er nu netjes uit. |
| Zou Thijs trots zijn? | 8 | Ja, het zichtbare foutje is weg zonder dat Shino slechter werd. |

## Moet / Kan
Moet: niets.
Kan: (1) render van F met heup op 57 graden van opzij, (2) proef met een rok tot over de knie, (3) een e2e-toets dat de rok voor en achter heel blijft.

Webpagina's lees je met curl in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.
