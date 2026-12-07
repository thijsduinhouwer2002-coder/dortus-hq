# Keuring links naar de knip-webtool op Click Cuts en gidsen, ma 7 dec 2026, Daan
Wat ik keurde: dortus, tak `vindbaar-tools-links`, commit 57bff79 (#1053, keurissue #1058)
Akkoord: ja

Webpagina's lees je met curl in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## Deel A: klopt het?
| # | Bevinding | Feit of vermoeden | Zekerheid | Bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Tekst klopt met de live webtool (curl dortus.com/tools/split/, ±16:05 NL, GEZIEN): printerkeuze bestaat (`<select id="printer">`), "pin holes on both sides of every cut", "Your file never leaves your computer" (vak: "Your file is not uploaded"). | feit | hoog | curl |
| A2 | 15 nieuwe links, elk een eigen utm_source (site-click-cuts, site-gids-<naam>, met -nav en -footer), utm_medium=site, utm_campaign=tools-split. | feit | hoog | git diff |
| A3 | Geen horizontale scroll op 1366 en 390 (scrollWidth gelijk aan breedte) op /click-cuts/ en /click-cuts/gids/model-too-big-for-3d-printer/ (Playwright, GEZIEN). | feit | hoog | eigen schermafdrukken |
| A4 | Nav op 390: Guide, FAQ, Support, Free tool lopen van 148 tot 374 px, 16 px rand rechts, ruim vrij van het logo. "Get it" was op main op 390 al verborgen, dus niets verloren. | feit | hoog | Playwright, main en tak naast elkaar |
| A5 | De webtool linkt terug naar /click-cuts/ en naar Gumroad met utm_source=webtool (GEZIEN): de route naar verkoop is rond. | feit | hoog | curl |

## Deel B: regels
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Past bij het besluit van Thijs 7 dec 14:26 (webtool zonder Blender is de groeimotor). | feit | hoog | besluiten.md |
| B2 | Geen beloftes over printen, geen AI-tekst, geen persoonsgegevens. | feit | hoog | harde regels 2 en 5 |

## Deel C: bezoeker
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Het vak valt op maar wint het niet van de knoppen; zelfde stijl als de bestaande `.note`, op desktop even breed als de lede. Op de gidsen precies goed: wie zonder Blender binnenkomt, heeft meteen iets. | | |
| C2 | Op de verkooppagina /click-cuts/ staat het gratis alternatief vlak boven "Get Click Cuts". Risico dat iemand met Blender toch de gratis tool neemt: GOK. | Meten via utm (site-click-cuts tegen verkoop); zakt de verkoop, zet het vak dan onder de knoppen | klein |

| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Op niveau van de beste? | 8 | rustig en duidelijk; de concurrenten uit de lat (SnapSplit, Cleave) hebben geen weg voor wie geen Blender heeft (GOK, niet opnieuw nagekeken) |
| Zou ik klikken? | 8 | "No Blender?" zegt in twee woorden voor wie het is |
| Trots? | 8 | netjes in de stijl, op telefoon ook |

## Moet / Kan
- Moet: niets.
- Kan: C2 meten en zo nodig het vak op /click-cuts/ onder de knoppen zetten.
