# Keuring invulblad Short Neck Pro, ma 21 dec 2026, losse keurder (Claude-agent)
Wat ik keurde: `organisatie/codex/team/rollen-2112/short-neckpro-invulblad.md` (stand 21 dec ±22:17 NL)
Akkoord: ja, na nakeuring (eerste ronde: nee, zie onderaan)

Reden in één zin: tekst, video's, JSON en meetlink kloppen, maar de git-opdracht in stap 2 loopt nu vast en de regel voor 15:45 dekt niet alle gevallen.

Hoe: ffprobe en contactblad (2 beelden per seconde, beide video's, zelf bekeken), curl, vergelijking per regel met short-neck.md, `utm-door.js` nagebootst in node, Metricool alleen gelezen, de push nagebootst in losse klonen. In dortus-site is niets gewijzigd. Niet geluisterd naar de stem. Superhive geeft curl 403, dus de prijs is niet gezien.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | **Stap 2 faalt.** De lokale main van dortus-site (6b4b817) loopt 8 commits achter op GitHub (0f861c5). Nagebootst in losse klonen met dezelfde standen: `git push origin main` geeft `rejected (non-fast-forward)`. Dan staat er wel een losse commit in de gedeelde map, maar geen video online. | feit | hoog | `git rev-list --left-right --count origin/main...HEAD` geeft nu `8 0` |
| A2 | Gewoon `git pull` is geen uitweg: `yt/index.html` en `click-joints/press/index.html` hebben ongecommit werk van anderen en zijn ook in die 8 commits gewijzigd. | feit | hoog | `git diff --name-only HEAD origin/main` naast `git diff --name-only` |
| A3 | De opdrachten zelf raken geen werk van anderen: `git add` en `git commit --` noemen alleen de twee video's. Het probleem is alleen de achterstand. | feit | hoog | |
| A4 | Video's: 1080x1920, h264, 30 fps, aac stereo, 15,17 s, 2.385.007 en 2.382.552 bytes. Geluid in beide gelijk (md5 f1a60df8...). Slotkaarten kloppen per bestand, geen stripzin in beeld. | feit | hoog | |
| A5 | dortus.com-adressen van de video's: nu 404, zoals het blad zegt. Reserve op raw.githubusercontent.com: 200, juiste grootte, `application/octet-stream`. C7 in dezelfde map: 200, `video/mp4`. | feit | hoog | |
| A6 | Beschrijvingen: woord voor woord gelijk aan short-neck.md, op de twee bewuste verschillen na. In ZONDER is ook de kortingsregel weg, zoals bedoeld. Geen `<` of `>` (daarop ging Explode op 17 dec fout). | feit | hoog | |
| A7 | JSON geldig, titel 47 tekens, 16:00 +01:00 is 15:00 UTC. Velden passen bij de Metricool-tool. Op 22 dec staat alleen 469521911 (18:00, draft). | feit | hoog | |
| A8 | Landingspagina past: rig, kogel bij nek en schouders, scharnier bij elleboog en knie, "Results vary by model", "print one joint". Beide Pro-knoppen: Gumroad 200, optie Personal, $19, met `yt-neck-d / short / vroid-neck`. | feit | hoog (klik in browser niet getest) | |
| A9 | **15:45 dekt alleen "korting weg".** Niet geregeld: korting pas na 00:30 zichtbaar (ZONDER naar MET), Studio verandert (andere kortingsregel), of Chrome werkt om 15:45 niet terwijl MET gepland staat. In dat laatste geval kan een onware korting online gaan. | feit | hoog | |
| A10 | Volledige meetlink: slechter voor de kijker en levert vrijwel geen meting op. Hij is niet klikbaar en niemand typt drie utm-velden over. `dortus.com/yt` is kort en staat ook in de kanaalkop. | oordeel (GOK) | midden | bezoek yt-neck-d na 48 uur |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen mailadres, telefoon of adres in het blad. `check.py`: OK. | feit | hoog | 2 |
| B2 | Geen gedachtestreepjes. | feit | hoog | 8 |
| B3 | GEZIEN en GOK staan erbij, de meetgrens is eerlijk benoemd. | feit | hoog | 5 |
| B4 | Geen printclaim, geen klikclaim, AI-label aan. Personal-regel als Studio $49 blijft: klopt met claimlijst E3. | feit | hoog | 5 |

## Deel C: is het goed genoeg?
De video's zijn al gekeurd (Daan, 8/9/8) en hier niet opnieuw becijferd. Dit zijn cijfers voor het blad. Geen vergelijking met een concurrent en geen blinde test: het is een intern werkblad.
| Vraag | Cijfer | Waarom |
|---|---|---|
| Kan de hoofdchat hiermee om 00:30 in een paar minuten inplannen? | 5 | stap 2 loopt vast op de push |
| Klopt de inhoud (tekst, video, JSON, link)? | 9 | alles nagemeten, geen fout gevonden |
| Dekt de keuzeregel alle gevallen? | 6 | 00:30 goed, 15:45 onvolledig |

## Moet (blokkeert akkoord)
1. Stap 2: vervang de git-opdrachten door een route die niet vanaf de achterlopende lokale main pusht en het ongecommitte werk niet aanraakt. Bijvoorbeeld: `git fetch origin`, een tijdelijke losse worktree op `origin/main` buiten de map, daar alleen de twee video's kopiëren en committen, dan `git push origin HEAD:main`. Geen `git pull`, `stash` of `reset` in de gedeelde map.
2. Stap 1 en 6: laat om 15:45 de hele tabel opnieuw gelden, in beide richtingen: korting nu wel zichtbaar is MET, korting weg is ZONDER, Studio veranderd is de andere kortingsregel, Chrome werkt niet of twijfel is ZONDER.

## Kan (mag later)
1. Beschrijving: terug naar `More about Click Joints Pro: dortus.com/yt` (mijn advies). Bewaar yt-neck-d voor plekken waar een link klikbaar is. De hoofdchat beslist, want UUR-2202 vroeg erom.
2. Stap 2: zet erbij dat de curl na de push nog tot ongeveer 10 minuten 404 kan geven (GitHub Pages, `max-age=600`). Dan wachten, niet opnieuw pushen.
3. Stap 4: zet erbij dat regeleinden in `text` als `\n` in de JSON moeten.
4. Stap 1: `updateScheduledPost` vraagt `id`, `uuid` en de volledige `info`, en het id verandert daarna. Noteer dus ook de uuid.
5. Bij MET: verwijs naar plaatsblok-definitief.md stap 1b (`yt-xmas.patch`), anders ziet wie via /yt/ komt alleen $19 op Gumroad. Die stap gebruikt dezelfde achterlopende map en heeft dus hetzelfde pushprobleem.

Nakeuring: alleen moet 1 en 2.

## Nakeuring, ma 21 dec 2026, zelfde losse keurder (alleen moet 1 en 2, plus de verwerkte kan-punten)
Akkoord: ja (vervangt "nee" bovenaan)

De git-opdrachten zijn letterlijk uitgevoerd in kladklonen, met alleen andere paden en een nagemaakt GitHub. In dortus-site is niets gewijzigd en er is niets echt gepusht.

| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| N1 | Moet 1 opgelost. Lokale main achter en vuile bestanden in de map: de push slaagt, er komen precies twee bestanden bij (2.385.007 en 2.382.552 bytes), en het ongecommitte werk en de lokale main blijven gelijk. De worktree wordt daarna opgeruimd. | feit | hoog |
| N2 | Pusht iemand anders er net tussendoor, dan weigert de push. De herstelregel (`fetch`, `rebase`, opnieuw pushen) werkt, zonder het andere werk te overschrijven. | feit | hoog |
| N3 | Moet 2 opgelost: r14 dekt beide richtingen, Studio, twijfel en geen Chrome, en wijzigt video en beschrijving samen. | feit | hoog |
| N4 | Kan 2 tot 5 kloppen: wachttijd, `\n`, `id` plus `uuid`, en `yt-xmas` via een worktree. | feit | hoog |
| N5 | Beschrijvingen ongewijzigd sinds de eerste keuring, JSON geldig, geen gedachtestreepjes, `check.py` OK. | feit | hoog |
| N6 | `$W`, `$B` en `$M` bestaan alleen in dezelfde Bash-aanroep. In een nieuwe aanroep geeft de curl met lege `$M` altijd 404, en `git -C ""` werkt op de map waar je toevallig staat. In de proef weigerde de rebase daar door het ongecommitte werk. | feit | hoog |

| Vraag | Eerst | Nu |
|---|---|---|
| Kan de hoofdchat hiermee om 00:30 in een paar minuten inplannen? | 5 | 8 |
| Klopt de inhoud (tekst, video, JSON, link)? | 9 | 9 |
| Dekt de keuzeregel alle gevallen? | 6 | 9 |

Moet: geen.

Kan:
1. Zet in r25: "Nieuwe Bash-aanroep? Zet eerst de regel met W, B en M er weer voor." (N6)
2. Zet in r25: na de herstelregel nog `git worktree remove "$W"` vanuit dortus-site, want die stap is dan overgeslagen.
3. Kort adres `dortus.com/yt` blijft mijn advies; de keuze voor de meetlink is uitgelegd en geen blokkade.
