# X80 · Keuring korte clip Click Together · vr 25 dec 2026
**JA, 8. Op de site mag hij nu al. Voor X eerst één nieuwe run met een andere eerste zin (verwacht 8,5, GOK).** Alle drie de maten bekeken: overzicht van elke maat, overgangen in vierkant om het andere beeld, handen en rokken uitvergroot.

**Eerste zin moet anders: "Hands that almost meet."** "Two characters." noemt geen probleem; een vreemde ziet twee armen en weet niet wat er mis is. Nu is het verhaal: almost meet, one click, really meet. Even groot te zetten, dus geen ander lettertype of vak. Ook 0,2 s langer lezen, totaal blijft 7,6 s. Exacte wijziging, regel 11 en 12 van `clip.py`:
`sed -i 's/ZINNEN = \["Two characters\."/ZINNEN = ["Hands that almost meet."/; s/zweef=42/zweef=48/; s/eind=78/eind=72/' clip.py`
Gedraaid op de HP met de proefinvoer, alleen vierkant: past, lus rond (0,44 op 255). Breed en staand niet gedraaid. Niet toegepast in de map; daarna `x79-clip.yml` opnieuw starten.

| Punt | Oordeel |
|---|---|
| Begrijpelijk in één ronde | JA 8 met de nieuwe zin, 6,5 met de oude. Klik, balk en "They touch" zijn zonder uitleg te volgen |
| Tempo | JA 8. Klik en balk 2,2 s, handen in elkaar 2,6 s (wordt 2,4) |
| Telefoon, vierkant op 390 | JA 8,5. Koppen en knop groot; bordjes ongeveer 11 pixels, net leesbaar. Breed op 390: paneeltekst te klein, dus daar vierkant |
| Naad in de lus | JA 7,5. Halve seconde overvloeien, even drie handen in beeld, geen sprong |
| Anatomie | JA 7,5. Knik in de elleboog valt buiten de close-ups en is klein in de opname. Vingertoppen zakken uitvergroot iets in elkaar, pols heeft een hoekje; op telefoon niet te zien |
| Labels | JA 9. "Recreated", "Waiting time cut" en "3D render" staan op het goede moment; "10 s" is het echte paneel |
| Rokken | JA. Nergens iets onder een rok te zien |

**Posts:** herschreven in `posts.md`. Post 1 zei dat vingers "straight through each other" gaan, terwijl ook bij ons de toppen iets overlappen. Post 2 klonk als reclame. Lengte 251, 242 en 221 tekens, link als 23.
**Site: high five blijft bovenaan** (gezichten, sterkste beeld, meteen geladen). De clip komt direct eronder, in plaats van `floating-and-touching`, dat hetzelfde stilstaand vertelt. `site.patch` past op HEAD 7eeb641 (= live). Kopieer eerst `hold-hands.mp4` (720 x 720, 0,31 MB) en `hold-hands.jpg` (33 kB) uit `C:/Users/thijs/dortus-lokaal/films-2512/site/` naar `touch/`. Dit is de huidige clip met de oude zin.
**Getest in Edge, 360 en 1100, EN en JA:** video laadt pas als hij in beeld komt, speelt vanzelf zonder geluid, stopt buiten beeld en blijft stil na eigen pauze. Met minder beweging: stilstaand beeld van de handen in elkaar met een afspeelknop, niets gedownload. Niets schuift opzij. Niet getest: iPhone. Japanse tekst niet door een moedertaalspreker gelezen; tekst in de clip is Engels.
**Na de nieuwe run:** `ffmpeg -i hold-hands-vierkant.mp4 -vf scale=720:-2:flags=lanczos -c:v libx264 -preset slow -crf 23 -pix_fmt yuv420p -movflags +faststart -an hold-hands.mp4` en alleen de mp4 vervangen; de jpg blijft goed.
**Gumroad:** omslag laten staan (blinde test 4 van 4). Clip als tweede beeld, `breed` omdat de omslag ook 16:9 is; mp4, en `hold-hands-breed.gif` (4,1 MB) als dat niet mag. Uploadvak niet gezien.
