# Kapitein Verkeer: dossier

Webpagina's lees je met `curl` in Bash, nooit met WebFetch.

## Meter
Bezoekers naar onze productpagina's per bron (utm_source per plek): Umami op dortus.com, Gumroad Analytics (views en checkout-opens per bron).

## Stand (8 dec 2026)
- Gumroad 30 dagen (GEZIEN door de hoofdchat): 560 views op alle producten samen; Click Joints Pro 9 checkout-opens, 2 kopen; Split Pro en Click Cuts 0 checkout-opens.
- Grootste bron tot nu toe: BlenderNation (25 bezoekers op 18 nov, daarna 0 tot 8 per dag; GEZIEN, berichten/meter.md).
- Nulmetingen voor deze ronde (GEZIEN 8 dec ±23:27 NL): Printables 1944474 4 downloads, 1939601 12 downloads; utm-bronnen discord-tripo, reddit-vroid, reddit-meshy, reddit-dummy13, reddit-3dprinting: 0.

## Hypothese
Het lek is verkeer, niet de pagina: wie Pro ziet, koopt redelijk. Elke plek waar makers van figuren of grote prints al samenkomen, met een bericht dat eerst iets gratis geeft, brengt meer bezoekers dan nog een winkeltekst. Toets: na 7 dagen per utm_source minstens 20 bezoekers op 3 van de 5 plekken (GOK als drempel).

## 15 plekken waar we nog niet staan (onderzoek 8 dec, curl)
Bereik: DERDEN met bron, of GOK. "Al gedaan" uitgesloten: r/blender (27 nov), r/VRchat (5 dec), CG Channel, 80.lv, lijstjes-schrijvers (10 mails 30 nov), BlenderNation (post 9 dec gepland).

| # | Plek | Bereik | Regels | Wat werkt daar | Product | Keuze |
|---|---|---|---|---|---|---|
| 1 | Tripo AI Discord, discord.gg/tripoai | 79.554 leden, 7.386 online, niveau 3 (DERDEN, Discord invite-API) | pas zichtbaar na lid worden | showcase-bericht dat iets gratis geeft | gratis Click Joints, Pro | **top 5** |
| 2 | r/meshyai | 22.300 (DERDEN, arctic-shift) | geen regels in de API; makers delen eigen tools (MeshTailor) | tutorials, printshowcase; dagelijks printposts | Click Joints, Click Cuts | **top 5** |
| 3 | r/VRoid | 21.585 (DERDEN) | "showcase VRoid-related products you want to sell", flair Product/Advertisement, 1 advertentie per week, regel 7 "Absolutely NO AI" | eigen creaties, video | VRoid-kit, Pro | **top 5, alleen via modmail** |
| 4 | r/Dummy13 | 2.174, 1.140 posts (DERDEN) | "No direct advertisements; link in the body OK" | remixen met Printables-link (25 tot 45 punten) | grip joints, Click Joints | **top 5** (klein, maar precies het publiek) |
| 5 | r/3Dprinting | 3.465.158 (DERDEN) | minder dan 10% zelfpromotie, restricted websites | eerlijke makerpost met beeld en beperkingen | gratis knipper, Split Pro | **top 5** |
| 6 | BlenderArtists, Released Add-ons and Extensions (cat. 50) | 5.601 draden; nieuwe draden 70 tot 450 views (DERDEN, Discourse-json); concurrent "299 Tools ... Figure 3D Printing" 441 views, SlicerJoint Pro 323 en 252 | tag free of commercial; site verbiedt door AI geschreven posts (staf, t/1598841) | eerlijke release-draad met beperkingen | gratis Click Joints, Click Cuts | niet door ons te schrijven: Thijs schrijft zelf (plakkaarten met feiten: producten/blender-gewrichten/winkel/plak-blender-artists.md, producten/blender-splitser/winkel/plak-blenderartists.md) |
| 7 | YouTube "vroid to 3d print" | top 10 met 837, 975, 2.900 views (DERDEN, YouTube-zoekpagina) | n.v.t. | tutorial | Pro, avatar | opdracht Regisseur |
| 8 | YouTube "blender ball joints 3d print" | top: 29.390 (4 jaar oud), Cleave 1.540 (1 maand) | n.v.t. | tutorial Blender 4.2+ | gratis Click Joints | opdracht Regisseur |
| 9 | YouTube "split stl for 3d printing" | druk (452K, 3,4 mln), maar gratis-tool-video's halen 10K in weken | n.v.t. | tutorial | knipper, Split Pro | opdracht Regisseur |
| 10 | 3D Printing Discord, discord.gg/3dprinters | 64.503 leden, niveau 3 (DERDEN) | onbekend tot lid | showcase | testblok, Click Cuts | tekst al gekeurd 2 dec (commercie/verspreiden/2026-12-02-plekken-discord.md), nooit geplaatst: hoofdchat eerst die |
| 11 | prusa3d Discord | 13.470, niveau 2 (DERDEN) | onbekend | showcase | testblok, Click Cuts | idem, al klaar sinds 2 dec |
| 12 | Nomad Sculpt Discord | 12.935, niveau 2 (DERDEN) | onbekend | showcase | gratis Click Joints | al klaar sinds 3 dec (2026-12-03-plekken-discord.md) |
| 13 | r/BJD | 39.348 (DERDEN) | "one announcement of a new release with [news] flair"; Discord van BJD is anti-AI | release-aankondiging | Pro | later, zelfde AI-vraag als r/VRoid |
| 14 | r/PrintedMinis | 161.908 (DERDEN) | regels niet leesbaar met curl | prints van minis | knipper, Click Cuts | later: splitsen speelt weinig bij minis (GOK) |
| 15 | r/ActionFigures | 232.321 (DERDEN) | "don't use the sub for Self-Promotion" | n.v.t. | Pro | afgevallen om de regel |

Afgevallen: Blender Community Discord, VRChat Discord, Bambu Lab Official, 3DMeltdown (allemaal niveau 4: telefoon nodig). Meshy- en VRoid-Discord: geen openbare uitnodiging gevonden met curl.

## Wat loopt
- Plaatsrij `commercie/plaatsrij/2026-12-09-verkeer-c.md` (cloud-run 9 dec ±02:00 NL): Product Hunt (gratis knipper, utm producthunt; vraagt een makeraccount van Thijs), r/cosplayprops (Click Cuts 1.1.21 helmen, reddit-cosplayprops), r/BambuLab (A1-knipperpagina, reddit-bambulab; pas na merge split-printerpaginas). Keuring: `commercie/plaatsrij/keuring-2026-12-09-verkeer-c.md`.
- Plaatsrij `commercie/plaatsrij/2026-12-09-verkeer-b.md` (cloud-run 9 dec ±00:05 NL): 3 nieuwstips voor de gratis knipper (Notebookcheck, VoxelMatters, Clever Creations), wacht op de hoofdchat. Mails: telt mee voor de 20 per dag.
- Plaatsrij `commercie/plaatsrij/2026-12-09-verkeer.md`: 5 plekken GEKEURD (r/VRoid alleen modmail), wacht op de hoofdchat.
- Regisseur: `commercie/filmpjes/youtube-zoektermen-2026-12-09.md` (3 tutorials op zoekterm).

## Klaar
- 9 dec ±04:00 NL (cloud): geen nieuwe plekken (11 gekeurd en niet geplaatst, stap 1 van de opdracht). Contactwegen nagekeken: Clever Creations als antwoord in het eigen Gmail-gesprek van 28 nov (geen formulier); VoxelMatters heeft geen redactie-adres, route is formulier /contribute/ (DERDEN, WebSearch). Overzicht 'plaatsbaar door de hoofdchat' en 'voor Thijs' bovenaan `commercie/plaatsrij/2026-12-09-verkeer-b.md`. Netwerk nog steeds dicht (curl 000).
- 9 dec ±02:00 NL (cloud): 3 nieuwe plekken (Product Hunt, r/cosplayprops, r/BambuLab) geschreven door 3 werkers, gekeurd door een aparte keurder. Regels van de subs niet leesbaar (netwerk), staat als check voor de hoofdchat.
- 9 dec ±00:05 NL (cloud): 3 nieuwstips knipper geschreven en gekeurd; nieuwe soort plek: sites die al over een gratis browser-splitter schreven (bron `commercie/vermeldingen/artikelen-stl-splitter.md`).
- 8 dec: onderzoek 15 plekken, 5 plakklare berichten met eigen utm, keuring plus nakeuring, YouTube-plan.

## Overdracht aan de cloud-kapitein (8 dec 23:40 NL)
- Werkt met alleen curl: reddit.com geeft 403, gebruik `https://arctic-shift.photon-reddit.com/api/subreddits/search?subreddit=<naam>`, `.../api/subreddits/rules?subreddits=<naam>`, `.../api/posts/search?subreddit=<naam>&after=<datum>&limit=50&sort=desc` en `.../api/posts/ids?ids=<id>`. Discord: `https://discord.com/api/v9/invites/<code>?with_counts=true`. BlenderArtists: `https://blenderartists.org/t/<id>.json` en `/search.json?q=`. Printables: `www.printables.com` geeft 403, gebruik api.printables.com. YouTube-concurrentie: zoekpagina met curl en `ytInitialData` uitlezen.
- Search1API heeft geen tegoed (opwaarderen kost geld, dus niet doen).
- Status van de plaatsrij lees je in `commercie/plaatsrij/2026-12-09-verkeer.md` (GEPLAATST of niet) en `commercie/geplaatst.md`.

## Cloud-netwerk (GEZIEN 8 dec 22:58 UTC)
De cloudomgeving van deze geplande taak laat alleen GitHub door: curl naar dortus.com, arctic-shift, discord.com, extensions.blender.org, gumroad, api.printables.com en news.ycombinator.com geeft 403 van de proxy. WebSearch werkt wel. Gevolg: geen regels van fora lezen, geen nulmetingen, geen live pagina's nakijken. Tot Thijs het netwerkbeleid van de omgeving ruimer zet, schrijft de cloud-kapitein alleen op feiten die al gekeurd in de repo staan. organisatie/start.sh en ruflo/start.sh hangen hier ook (time-out).

## Volgende 3 stappen
(9 dec ±04:00 NL: van 11 gekeurde plekken zijn er 2 door de hoofdchat te versturen (Clever Creations, VoxelMatters); de andere 9 vragen een account van Thijs. Volgende run: pas nieuwe plekken als er minder dan 5 open staan, en dan alleen mail aan redacties of formulieren zonder captcha.)
(9 dec ±02:00 NL: geen nieuwe meting mogelijk, netwerk laat alleen GitHub door; stand ongewijzigd.)
- Nieuw: Product Hunt wacht op een vierkante thumbnail met GESLAAGDE blinde test (kapitein Split Pro of Daan) en een makeraccount van Thijs.
0. Thijs: netwerkbeleid van de cloudomgeving ruimer zetten (minstens dortus.com, arctic-shift.photon-reddit.com, discord.com, api.printables.com, extensions.blender.org), anders kan de cloud-kapitein niet meten en geen regels lezen.
1. 2 en 7 dagen na plaatsen: bezoekers per utm_source (Umami, Gumroad), score en reacties via arctic-shift; reacties met vragen doorzetten (triage).
2. De drie Discord-teksten van 2 en 3 dec (plek 10 tot 12) door de hoofdchat laten plaatsen of eerlijk schrappen; uitzoeken waarom ze bleven liggen (lid worden? kanaalregels?).
3. Antwoorden in plaats van posts: wekelijks via arctic-shift vragen zoeken ("ball joint", "too big for printer", "vroid print") in r/3Dprinting, r/blender, r/meshyai en één eerlijk antwoord per vraag klaarzetten.
- 9 dec hoofdchat (criticus): kies alleen plekken die de hoofdchat zelf kan plaatsen (formulier, mail, forum zonder captcha). Reddit, Discord en Cults3D bundel je apart onder 'voor Thijs'.
