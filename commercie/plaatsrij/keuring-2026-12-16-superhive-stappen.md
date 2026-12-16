# Keuring Superhive stap 1, 3 en 4, wo 16 dec 2026, Lotte
Wat ik keurde: `commercie/plaatsrij/2026-12-16-superhive-stappen.md` (titel, diff voor dortus-site/click-joints/index.html, ratingmail en regel voor de add-on)
Akkoord: ja (met kan-punten; de hoofdchat plaatst)

Webpagina's lees je met `curl` in Bash, nooit met WebFetch.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Titel A "Click Joints Pro: 3D Print Your VRoid as a Poseable Action Figure": "3D Print" op woord 4 en 5, "Poseable" en "Action Figure" erin, merknaam vooraan. Voldoet aan alle eisen. B voldoet ook. Twee varianten met voorkeur en eerlijke kosten (reeks "3D Print Action Figure" valt uit elkaar, GOK of dat telt). | feit | hoog | meten na plaatsen, zoals de kaart zegt |
| A2 | Huidige titel klopt: curl 16 dec op de productpagina geeft `<title>Click Joints Pro: Your VRoid as a Poseable 3D Print Action Figure`. | feit | hoog | |
| A3 | Diff past op het huidige bestand: `git apply --check` op `dortus-site` (laatste commit index.html 80d6f6b, 16 dec 17:59) slaagt zonder fout. Contextregels bestaan precies zo (hero rond regel 115 tot 119, from-blender rond regel 93, plans rond regel 229 en 240). Kopregels van de hunks wijken 1 regel af (from-blender begint op 92, niet 93); git vangt dat zelf op. | feit | hoog | |
| A4 | Links: productpagina, productpagina met utm, `/ratings` en `/ratings` met utm geven alle 200 (curl). `/reviews` geeft 301 naar de voorpagina, zoals de kaart zegt. | feit | hoog | |
| A5 | Inline `style="margin-top: 8px"`: de CSP van de pagina heeft `style-src 'self' 'unsafe-inline'`, dus het werkt. Wel de enige inline style op de pagina (grep vindt geen andere). | feit | hoog | |
| A6 | "Right now the page has none": waar. De JSON-LD van de productpagina heeft geen aggregateRating, de ratingspagina toont geen rating, alleen "Purchase this item to leave a review!" (curl 16 dec). | feit | hoog | |
| A7 | Superhive verkoopt Personal $19 en Studio $49 (twee varianten, 26083 en 26084, curl). De Studio-knop "Get it on Superhive" leidt naar dezelfde pagina met beide keuzes; de koper moet daar zelf Studio kiezen. | feit | hoog | zie kan K2 |
| A8 | Nulmeting steekproef: "vroid" pagina 1 nu groupfix 1, click-joints-pro 2 (kaart: 2, nr 1 groupfix). "action figure": click-joints-pro 1 (kaart: 1). "3d print": plek 152 (23 per pagina, pagina 7), kaart zegt 151; 1 plek verschil binnen een uur is ruis. | feit | hoog | |
| A9 | Add-on: `meld.py` regel 183 heeft precies `"Happy with it?"`, `betaald/__init__.py` regel 150 tot 151 de twee winkels met de productpagina. Klopt met de kaart (regelnummer 152 is 150, klein verschil). | feit | hoog | |
| A10 | De mail kan nu waarschijnlijk niet weg: Email Customers bereikte op 11 dec 0 kopers (`geplaatst.md` 11 dec 09:53, GEZIEN). De kaart zegt dat eerlijk en laat de hoofdchat eerst kijken. Goed. | feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen namen of adressen van kopers in de kaart (S1, S2, S3, "staat bij Thijs"). | feit | hoog | regel 2 |
| B2 | Mail: niets in ruil, hulp los van de rating, "honest rating", geen herinnering. Past bij de Superhive- en Gumroad-regels uit de kaart van 12 dec. | feit | hoog | regel 4 en 5 |
| B3 | Cijfers met GEZIEN of GOK, met bron. Geen gedachtestreepjes in de klantteksten. Engels. | feit | hoog | regel 5 en 8 |
| B4 | Elke nieuwe link een eigen utm (`utm_content=superhive`, `superhive-studio`, `blender-landing-superhive`; mail `review-s1/2/3`). | feit | hoog | Meten |
| B5 | Niets gewijzigd aan winkel of site; de hoofdchat plaatst. | feit | hoog | regel 4 en 6 |

## Deel C: zou een koper het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Hero krijgt drie grote knoppen naast elkaar, twee gouden even zwaar. Dat was de opdracht (gelijkwaardig), maar het is niet in een browser bekeken; op desktop kan de rij breken. | voor het live zetten zelf bekijken op 390 en 1280 px breed, niet pas erna | klein |
| C2 | Studio-kaart: "Get it on Superhive" zonder prijs en zonder "Studio" onder een $49-kaart. Wie commercieel wil verkopen, kan op Superhive per ongeluk Personal kopen. | knoptekst "Get Studio on Superhive" (en Pro-kaart "Get Pro on Superhive") | klein |
| C3 | Mail: "You get nothing for it and owe me nothing." klinkt wat stug. | bijv. "No strings attached, and you owe me nothing." | klein |
| C4 | Mail vraagt niet om een printfoto, terwijl de eerdere reviewmails dat wel deden en Bewijs ook om printfoto's draait. | één regel: "Printed a figure? I'd love a photo." | klein |

## Deel C: is het goed genoeg?
| Onderdeel | Cijfer | Waarom |
|---|---|---|
| Titel (stap 1) | 8 | Voldoet aan alles, droom blijft ("your VRoid as a poseable action figure"), leest natuurlijk. Vergeleken met de nr 1 bij "3d print" (surface-lab) en "vroid" (groupfix): die hebben een kale functienaam; ons voorstel zegt wat je krijgt. Effect op de plek is GOK tot de meting. |
| Site (stap 3) | 8 | Klopt technisch, past op het bestand, links 200, utm en Umami per plek. Min: niet visueel bekeken en de Studio-knop is vaag (C1, C2). |
| Mail en add-on-regel (stap 4) | 8 | Kort (88 woorden), persoonlijk, eerlijk, hulp eerst, geen druk, bewering "none" klopt. "Rate it where you bought it:" is helder; de kaart waarschuwt terecht voor de smalle zijbalk. |

## Moet (blokkeert akkoord)
Geen.

## Kan (mag later, maar liefst nu)
- K1: de pagina met de diff vóór live bekijken op telefoon- en desktopbreedte (C1).
- K2: knoptekst in de vergelijking "Get Pro on Superhive" en "Get Studio on Superhive" (C2).
- K3: zin "You get nothing for it..." zachter maken (C3).
- K4: printfotovraag in de mail (C4).
- K5: de oude tekstlink "Also on Superhive" in `plans-note` is met de nieuwe knoppen dubbel; kan blijven voor de zin over updatevoorwaarden.
- K6: na een eerste rating de zin "Right now the page has none" uit de mail halen voor latere kopers.
