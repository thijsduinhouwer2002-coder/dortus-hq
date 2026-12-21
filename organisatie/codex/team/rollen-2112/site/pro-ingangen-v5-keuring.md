# Keuring V5 Pro-ingangen (site-patch en winkeltabel), ma 21 dec 2026 21:22 NL, aparte keurder (Claude)

Akkoord site-patch: ja
Akkoord winkeltabel: ja

Wat ik keurde: `organisatie/codex/team/rollen-2112/site/pro-ingangen-v5.md` en `organisatie/codex/team/rollen-2112/site/pro-optie.patch` (dortus-site, 4 bestanden), toegepast in de worktree `v5wt` op origin/main `54f25d4`.

## Moet (blokkeert akkoord)
Geen.

## Kan (mag later)
1. Regel 45 van pro-ingangen-v5.md loopt door elkaar ("de nieuwe 1 keer Telling nu in de HTML"). Maak er twee zinnen van, en zeg erbij dat in de HTML de nieuwe link straks ook 2 keer (BOOTH Pro) en 3 keer (BOOTH Free) staat, niet 1 keer. Bij BOOTH Free staat 1 van de 3 in een JSON-blok met `\u0026` in plaats van `&`; tel die mee, anders lijkt de oude link "nog 1 keer" te staan of de nieuwe "maar 2 keer".
2. BOOTH maakt van de kale URL pas in de browser een link (in de HTML van curl staat geen `<a href>` naar Gumroad). Na plaatsen één keer op telefoon tikken en kijken of `option=` in de adresbalk van Gumroad staat. Met curl is dat niet te zien.
3. itch Free link 4 heeft als ankertekst de kale URL zonder query ("duinhouwer8.gumroad.com/l/click-joints-pro"). Alleen de href aanpassen, de ankertekst laten staan.
4. /click-joints/press/ (de 5e zonder optie) blijft open tot de eigenaar van de ongecommitte wijziging hem doet; de regel in de tabel zegt precies wat er moet gebeuren.
5. Buiten deze taak: de JSON-LD `Offer` voor Studio ($49) op /click-joints/ en /click-joints/es|pt|de|fr|id/ wijst naar de Gumroad-pagina zonder `option=` (op / staat hij wel goed). Geen klikbare link voor kopers, wel netter voor zoekmachines.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Optie-id's kloppen. data-page van de Gumroad Pro-pagina: Personal `1mHrvgaPRTHFGYM4QWZSCA==` (1900 + 0), Studio `Lzd8uGgbNKd3Wcu8rV1RBQ==` (1900 + 3000), Supporter `quantity_left` 0. | feit (curl) | hoog | |
| 2 | Site-telling klopt precies: alle 65 sitemap-pagina's plus /yt/ met curl, alleen `href` geteld: Personal 60, Studio 17, zonder 5. De 5 zonder zijn exact /click-joints/press/, /click-joints/merch/, /ja/click-joints/merch/, /tools/joint/, /tools/mirror/, met de utm's uit de tabel. | feit (curl, alle pagina's) | hoog | |
| 3 | Patch voegt alleen `option=<id>&amp;` vóór `utm_source` toe in 4 regels; utm-velden, ankerteksten en data-umami-velden blijven gelijk (diff regel voor regel gelezen). `git -c core.autocrlf=false apply --check` slaagt op schone kopieën van origin/main (na fetch, nog steeds `54f25d4`). De worktree-diff is byte voor byte gelijk aan het patchbestand. | feit | hoog | |
| 4 | Licentiekeuze past bij de tekst: beide merch-pagina's naar Studio (pagina gaat over verkopen; de andere 3 Gumroad-links op die pagina's zijn al Studio; op ja staat ernaast al de BOOTH Pro-link), /tools/joint en /tools/mirror naar Personal ("Click Joints Pro" zonder licentiewoord). | feit (tekst gelezen) | hoog | |
| 5 | BOOTH Pro (9296907): oude link staat exact, 2 keer in de HTML (beide in hetzelfde tekstblok, direct na 「Studio は Gumroad で購入できます：」), 0 keer in `9296907.json`. Studio is daar de juiste keuze. | feit (curl, html-unescaped) | hoog | |
| 6 | BOOTH Free (9296940): oude link staat exact na 「海外カード・ドル払いの方：Gumroad（$19）」, 3 keer in de HTML (2 gewoon, 1 in JSON met `\u0026`), 1 keer in `9296940.json`. $19 = Personal, klopt. | feit (curl) | hoog | |
| 7 | itch Free: link 3 exact 1 keer, anker "Click Joints Pro, $19"; link 4 exact 1 keer, anker "duinhouwer8.gumroad.com/l/click-joints-pro". itch Pro: enige Gumroad Pro-link heeft al Studio-optie (`utm_content=studio`, anker "Studio ($49) on Gumroad."). | feit (curl, na twee keer 429 en 522 van itch) | hoog | |
| 8 | Headless-dumps: m2 (zonder option) beide `aria-checked="false"`, "Choose an option" 2, "I want this!" 0, prijs leeg. m1 (Personal, `%3D%3D`-vorm, option vooraan) Personal true, "Choose an option" 0, "I want this!" 2, prijs 19. m4 (Studio) Studio true, "Choose an option" 0, "I want this!" 2, prijs 49. Dezelfde URL-vorm als in patch en tabel. | feit (bestanden gelezen) | hoog | |
| 9 | Of BOOTH's eigen autolink de `%3D%3D` meeneemt in de tikbare link. | vermoeden (waarschijnlijk wel) | midden | Tik na plaatsen op telefoon (Kan 2) |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Cijfers en aantallen zijn GEZIEN met bron (curl, dumps); niets besteld. | feit | hoog | 5 Eerlijk |
| 2 | Geen persoonsgegevens; `check.py`: "Controle openbare repo: OK". | feit | hoog | 2 |
| 3 | Press-pagina niet aangeraakt omdat iemand anders er ongecommitte wijzigingen in heeft: netjes. Winkels plaatst de hoofdchat volgens de tabel. | feit | hoog | 6 en 4 |
| 4 | Elke link houdt zijn eigen `utm_source`. | feit | hoog | Meten |

## Deel C: is het goed genoeg? (kort, het gaat om links)
| Vraag | Cijfer | Waarom |
|---|---|---|
| Komt de koper waar de tekst hem belooft? | 9 | Na de wijziging landt elke link op een gekozen licentie met "I want this!" en de juiste prijs ($19 of $49), net als de andere 77 links op onze eigen site (niet naast een concurrent gelegd; het gaat om links, niet om beeld). Eén punt eraf: press blijft voorlopig zonder optie. |
| Zou ik zo kopen? | 9 | Eén stap minder ("Choose an option" weg) op het moment dat iemand al wil kopen. |
| Zou Thijs er trots op zijn? | 9 | Kleine, nette, meetbare fix zonder bijwerkingen. |
