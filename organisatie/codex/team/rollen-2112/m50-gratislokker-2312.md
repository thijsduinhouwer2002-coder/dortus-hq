# M50 · Tweede gratis extensie als lokker · wo 23 dec 2026 · onderzoek, niets gebouwd
**Uitslag: geen 7. Beste kandidaat is Pose Check (6,2): laat zien waar een figuur scheurt als hij beweegt, met Click Bind als logische volgende stap.** Pin Cut opnieuw indienen (5,6) is bijna af, maar wacht op een ja van Thijs. Downloads lukken waarschijnlijk wel. Dat ze kopers geven, is bij onze eerste gratis extensie nog niet gebleken.
**Eerst dit, voor de hoofdchat:** `robots.txt` van extensions.blender.org zet Claude met naam op slot (`User-agent: Claude-User` en `ClaudeBot`, `Disallow: /`, GEZIEN 23 dec). Curl zonder naam komt erdoor, maar dat is een omweg langs een blokkade (regel 3). Ik las dit pas na drie pagina's (API, onze eigen pagina, een lijstpagina) en ben toen gestopt. De cijfers hieronder komen uit de telling die M33 vanochtend al had opgeslagen (1.332 add-ons) en onze API-kopie van 8 nov. Regel 14 stuurt agents nog steeds naar die API: daar is een besluit over nodig. docs.blender.org en projects.blender.org hebben hetzelfde slot.
## Top 15 snelgroeiers (downloads GEZIEN door M33, 23 dec; per dag berekend)
"≥" = stond op 8 nov nog niet in de API, dus hooguit 45 dagen oud: downloads gedeeld door 45 is de ondergrens. Zonder "≥" is de publicatiedatum bekend. **Niet volledig:** van add-ons uit juli tot 8 nov ken ik maar een deel van de datums, dus daar kunnen er missen.

| # | Extensie | Per dag | Totaal | Sterren van | Wat hij doet |
|---|---|---|---|---|---|
| 1 | wanderer | ≥154 | 6.932 | 8 | precies tekenen met vastklikken |
| 2 | editable-motion-paths | ≥136 | 6.135 | 13 | bewegingslijn slepen als een mesh |
| 3 | curiomesh | ≥103 | 4.617 | 2 | nette vierkante vlakken voor scans |
| 4 | polytailor | ≥92 | 4.162 | 6 | retopologie met de hand |
| 5 | anyimage | ≥90 | 4.059 | 2 | beginnen vanuit een plaatje |
| 6 | easy-slice-print | 88 | 9.823 | 22 | model splitsen voor de printer |
| 7 | dolly-zoom | 87 | 6.341 | 7 | een camera-effect |
| 8 | facetor | ≥84 | 3.767 | 9 | aantal vlakjes van ronde vormen |
| 9 | moveset | ≥83 | 3.732 | 0 | 55 gratis bewegingen voor elk mensfiguur |
| 10 | bulletproof-retarget | ≥82 | 3.690 | 4 | beweging overzetten in één klik |
| 11 | shape-draw | ≥82 | 3.685 | 4 | omtrek klikken en uittrekken |
| 12 | polygraph | 71 | 2.203 | 5 | tellers voor games |
| 13 | step-forge | 69 | 6.660 | 0 | STEP openen en opslaan |
| 14 | texel-kit | ≥68 | 3.060 | 1 | textuurdichtheid meten |
| 15 | city-pro | ≥67 | 3.014 | 3 | steden maken |

**Waarom (GOK uit de lijst):** één handeling, in één zin te snappen, bruikbaar op elk model. Modelleren en beweging winnen, printen is kleiner. Ter vergelijking: Click Joints 29 per dag. Printers van 8 nov tot 23 dec: Easy-Print 53, MoldForge 53, SnapSplit 49, Print Prep 18. Klein gereedschap voor gewichten: Better Ragdoll 26, FlexForge ≥15, Weight Bucket ≥11, VG Rules ≥7.
## Regels ([voorwaarden](https://extensions.blender.org/terms-of-service/), 10 aug 2026; citaten uit `m6-gratisnaarpro-2312.md`, niet opnieuw geopend)
- **6.1** "Advertisements (links to commercial and funding websites, donation buttons, images or text labels prompting users to purchase anything) are not allowed inside the Blender UI." **6.2** "The description and images on the platform should only showcase features that are available in the version that is available on the platform. Showcasing features from commercial versions will be considered an advertisement and is not allowed." **6.3** "Extension must not use Blender's UI elements to promote its updates, commercial versions, or other extensions." **Dus kan het niet "vanzelf laten zien" dat er een betaalde versie is.** Over blijft: het veld Website op de platformpagina naar een hulppagina van ons, en onze makersnaam. In Blender zelf opent "Visit Website" de platformpagina (M6).
## Voorstel 1 · Pose Check · 6,2
- **Belofte:** "See where your character tears before you animate it." Buigt armen, ellebogen, polsen en knieën, kleurt rood waar de mesh rekt, noemt het bot en selecteert punten zonder gewicht. **Repareert niets**, dus Click Bind ($14,99) blijft nodig.
- **Code:** `click_bind/posecontrole.py` (185 regels: houdingen, rek, botnaam), `botten.py`, `hulp.py`. Nieuw: bestaande gewichten lezen, rood tonen, houding terugzetten, paneel. 2 tot 3 dagen (GOK).
- **Vraag:** "Heat Weighting: Failed to find solution" 320.199 weergaven, "Why does my model tear apart [...] when attempting to pose?" 7.872 ([Stack Exchange](https://blender.stackexchange.com/questions/100590), GEZIEN 23 dec). De foutmelding vraagt om binden, niet om controleren: het echte zoekwoord is klein.
- **Concurrenten daar:** geen enkele naam of korte omschrijving noemt dit (API-lijst). Dat is nog geen bewezen gat (regel 16). Dichtbij: EasyWeight (67.981), Randomize Bones Pose (14.177). Daarbuiten: Fit Doctor op GitHub (0 sterren); de betaalde SkinReady heeft testhoudingen (M15).
- **Verwacht:** 15 tot 30 downloads per dag (GOK: tussen Weight Bucket en Better Ragdoll, met ons eigen tempo als midden). **Weg naar een koop:** rode plek, platformpagina, Website, hulppagina "Why does my mesh tear?" met eerst de gratis handmatige oplossing en dan Click Bind. 0 tot 1 verkoop per maand (GOK).
- **Sterkste reden om het niet te doen:** Click Joints heeft 1.308 downloads en geen verkoop die aantoonbaar daarvandaan komt. Click Bind heeft er 0. We bouwen dan een ingang naar iets wat nog niet verkoopt.
- **Proef van een halve dag, €0:** de controle op vijf figuren met bestaande gewichten. **Ja** als hij bij alle vijf de scheuren vindt die je met het oog ziet, en bij een goed figuur hooguit één valse melding geeft. Anders stoppen.
## Voorstel 2 · Pin Cut opnieuw indienen · 5,6
- **Belofte:** "Cut a model for 3D print with pins, a fit test and STL export." Zip 1.1.0 is af (261 toetsen goed, 7 dec) en staat gratis op itch. Rest: hooguit 1 dag voor een nieuw eerste beeld, plaatsen en iets extra's voor de keurder.
- **Verwacht:** 20 tot 45 per dag (GOK: tussen Print Prep 18 en SnapSplit 49). **Concurrenten:** EasySlice Print (22 beoordelingen), Easy-Print, SnapSplit. Ons verschil: tot 4 pennen, controle op wanddikte, passingstest, open model dichtmaken. EasySlice heeft één pen per snede en weigert open modellen (M39). **Weg naar een koop:** Website naar hulp over grote modellen, daarna Click Cuts ($19) voor automatisch op bedmaat en zelf getekende sneden.
- **Sterkste reden om het niet te doen:** op 1 dec afgewezen: "does not have enough features to be worth hosting on the platform, includes advertisment". Reclame is eruit, "te weinig" kan terugkomen. Voeg je veel toe, dan maakt hij Click Cuts overbodig. Click Cuts wacht bovendien op een ja van Thijs (regel 9).
**Advies:** eerst de proef van een halve dag voor Pose Check, verder nog niets bouwen. Afgevallen: controle op open randen of losse delen (3D Print Toolbox groeit 1.158 per dag en controleert al) en gratis gewichten maken (dat is Click Bind zelf).
