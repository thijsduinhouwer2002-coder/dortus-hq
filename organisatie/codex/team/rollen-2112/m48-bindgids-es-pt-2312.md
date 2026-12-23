# M48: hulppagina Bone Heat in het Spaans en Braziliaans Portugees (23 dec 2026)

**Uitslag: twee pagina's en patch klaar voor keuring. Niets geplaatst.** Patch: `m48-bindgids-es-pt-2312/m48-bindgids-es-pt.patch` (LF).

**Volgorde: eerst M40, dan deze.** Getest op site-HEAD c463f0f: past na `keuring-m40.patch` (gekeurde versie) en ook na M40's eigen patch. Zonder M40 past hij niet.

## Wat erin zit
- `/es/click-bind/gids/bone-heat-weighting-failed/` en `/pt/...` (hreflang `pt-BR`), zelfde vorm als M40. De correcties van M40's keurder over schaal en normalen zijn overgenomen.
- hreflang en, ja, ko, zh-Hans, es, pt-BR en x-default op alle zes versies; taalregel onderaan de Chinese en Koreaanse pagina; twee sitemapregels; twee regels in llms.txt; links vanaf `/click-joints/es/` en `/click-joints/pt/` (de enige bestaande pagina's in deze talen).
- Meetlink: `utm_source=es-gids-bone-heat` en `pt-gids-bone-heat`, medium gids, campagne click-bind, content tekst of knop.
- Melding en menunamen nagezocht in Blenders taalbestanden 5.3.0 en 4.2.23. De melding is in beide versies gelijk. Portugees heeft geen vertaling voor "By Distance", "Voxel" en "Voxel Size": die staan er in het Engels. "With Empty Groups" heet per versie anders, beide namen staan erbij.
- Zoekaanvulling Google (GEZIEN 23 dec; aantallen onbekend): de melding letterlijk in beide talen, Spaans ook "influencia de huesos por calor blender".
- Getest: HTML sluit, JSON, interne links, ankers, sitemap. Bekeken op 1200 (Spaans) en 500 breed (Portugees), voor de laatste tekstwijziging bij schaal; daarna niet opnieuw bekeken.
- **Niet gedaan:** gelezen door iemand met Spaans of Portugees als moedertaal; menu's niet in Blender zelf geopend.

## Vertaling van zinnen die afwijken van M40 (beide talen, tenzij erbij staat)
| Plek | Nederlands |
|---|---|
| Titel | ES: [melding, kort]: zo los je de fout in Blender op. PT: hetzelfde |
| Beschrijving | Beweeg je de botten en volgt de mesh niet? Gratis oplossingen, op volgorde, voor "Bone Heat Weighting: failed to find solution" in Blender. |
| Kop | Fout in Blender: "[hele melding]" |
| Inleiding | Komt deze fout bij Ctrl+P, dan kan de mesh zonder gewichten zijn gebleven en de botten niet volgen. Probeer eerst deze gratis oplossingen: je hebt alleen Blender nodig. Bewaar eerst een kopie. |
| Namen | In het Engels heet het "...". Zelfde fout. Menunamen verschillen iets per versie, daarom staat het Engels erbij. PT ook: sommige blijven in het Engels. |
| Stap 1, proef | We kregen de fout na op twee eenvoudige testmodellen (5.3.0 en 4.2.23). Bij beide verdween hij door alleen de delen te splitsen. |
| Schaal | Op die twee modellen hielpen schaal toepassen, 10 keer groter en normalen naar buiten niet. Heeft je mesh heel kleine, dichte vlakken, dan kan samen groter maken wel helpen: zie stap 5 van de Engelse gids. |
| Normalen | Kijk ook de normalen na. Een ander testmodel, binnenstebuiten, gaf geen fout maar slechte gewichten; Shift+N herstelde dat bijna helemaal. Het waren eenvoudige modellen, bij jou kan het anders zijn. |
| Click Bind | Liever stap 3 niet met de hand? Click Bind is onze betaalde add-on (4.2 of nieuwer, $14.99). Een knop maakt de voxelkopie, berekent de gewichten en zet ze over. |
| Grenzen | Maakt geen skelet. Bij een diep gebogen knie scheurde in een proef de schoen. Bij standaard glTF-import waarschuwde Click Bind bij 2 van 3 VRoid-voorbeelden voor uitrekking rond de knie. Soms zelf bijwerken. Niet beter op modellen die al goed gingen. |
| Prijsregel | Een keer betalen, geen abonnement. Add-on in het Engels, betalen in dollars via Gumroad, zonder belasting. Werkt het niet voor jouw personage: antwoord binnen 30 dagen op de Gumroad-bon, dan krijg je alles terug. |
| Links op Click Joints | Geeft Blender een fout bij "Met automatische gewichten" en volgt je personage de botten niet? Zo los je de fout op. |
