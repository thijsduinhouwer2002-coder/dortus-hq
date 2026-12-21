# Kerstregels, variant "Gumroad en Superhive" (rol 2 Kooproute, 21 dec)

Voor als de 30% ook op Gumroad staat (kaart `commercie/plaatsrij/2026-12-22-kerstkorting-pro.md`, stap G1 en G2; besluit Thijs 16 dec 21:56: Superhive én Gumroad). Niets live gezet, niets gecommit.

## Welke variant wanneer (versie 2, na kerst-beide-keuring.md)
Controle **di 22 dec 00:30 NL**:
- Superhive: `superhive-actie.md` §6 (`"on_sale":true`, `"price":1330`; Studio-licentie $34.30 of $49).
- Gumroad: **niet alleen de kale productpagina.** Open in een privévenster de echte knop-URL van /click-joints/ (met `option=` en utm), bijvoorbeeld die van de hero-knop, en ook de Studio-knop (`option=Lzd8uGgbNKd3Wcu8rV1RBQ...`). Gezien moet worden: $19 doorgestreept met $13.30, en bij Studio $49 met $34.30 of gewoon $49. Volgens `commercie/geplaatst.md` (27 nov 13:15) kent Gumroad mogelijk geen "vanzelf toepassen" meer, terwijl kaart G2 daarop rekent. Werkt de korting alleen via een code-link, dan telt Gumroad hier als **nee**: anders beloven de knoppen "30% off" terwijl de klant $19 ziet.

| Superhive on_sale | Gumroad Personal $13.30 via knop-URL | Studio GEZIEN op $34.30 in beide winkels | Plaats |
|---|---|---|---|
| ja | ja | ja | `superhive-banner-beide-studio.patch` + `yt-xmas-beide-studio.patch` |
| ja | ja | nee, of niet in beide | `superhive-banner-beide.patch` + `yt-xmas-beide.patch` (regel "Pro Personal is 30% off", Studio blijft $49) |
| ja | nee | (n.v.t.) | `superhive-banner.patch` + `yt-xmas.patch` (Superhive only; zie daar mag-punt 2 over Studio) |
| nee | ja | (n.v.t.) | geen van deze; eerst een Gumroad-only-variant laten maken |
| nee | nee | (n.v.t.) | niets |

Steeds maar één variant per pagina: ze raken dezelfde regels. Bij "Studio alleen op Gumroad $34.30": toch de Personal-variant; de Studio-knop zegt dan $49 terwijl Gumroad minder vraagt (te weinig beloofd, niet te veel).

## Wat superhive-banner-beide.patch en -studio.patch doen (/click-joints/)
Alles van `superhive-banner.patch` (twee Superhive-knoppen "Get it on Superhive, 30% off"), plus:

| Regel | Oud | Nieuw |
|---|---|---|
| r96 knop blender-landing (Gumroad) | "Get Click Joints Pro, $19" | "Get it on Gumroad, 30% off" |
| r118 knop hero (Gumroad) | "Get Click Joints Pro, $19" | "Get it on Gumroad, 30% off" |
| r145 knop quick-start | "Get Click Joints Pro, $19" | "Get Click Joints Pro, 30% off" |
| r232 knop compare | "Get Pro, $19" | "Get Pro, 30% off" |
| r302 knop onder | "Get Pro, $19" | "Get Pro, 30% off" |
| r103 en r122 (mag-punt 1) | "$19 once, ..." | "Normally $19 once, ..." |
| nieuwe regel onder de hero-note | (geen) | Personal-variant: "Christmas sale: Pro Personal is 30% off on Gumroad and Superhive, Dec 22 to Dec 26. See it on Gumroad or on Superhive". Studio-variant: "Christmas sale: Click Joints Pro is 30% off on Gumroad and Superhive, ..." |
| alleen Studio-variant: r244 Studio-knop Gumroad | "Get Studio, $49" | "Get Studio, 30% off" |
| alleen Studio-variant: r122 link in de hero-note | "Studio, $49" | "Studio, 30% off" |

In de hero en blender-landing staan de twee knoppen naast elkaar, vandaar daar "Get it on Gumroad", net als "Get it on Superhive". Elders blijft de productnaam staan.

Meting: knoppen houden hun href, `data-umami-event` en plek. De nieuwe regel heeft twee links: Gumroad met `utm_campaign=gumroad-xmas-30&utm_content=hero-note`, Umami `koop-gumroad-pro`, plek `xmas-30`; Superhive zoals in de Superhive-only-variant (`superhive-xmas-30`, `koop-superhive-pro`, plek `xmas-30`). De Gumroad-link kiest Personal (`option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D`), zoals de andere knoppen.

Bewust niet veranderd: de prijzen in de tabel (r225 "$19 once", r237 "$49 once"). Dat is de prijslijst; de knoppen eronder noemen de korting. De Superhive-Studio-knop (r245) noemt geen prijs.

## Wat yt-xmas-beide.patch en -studio.patch doen (/yt/)
- Knop boven (Gumroad, r44): "Get Click Joints Pro, $19" wordt "Get Click Joints Pro, 30% off" (anders staat $19 boven een regel die 30% off op Gumroad zegt). Knop onder ("... on Gumroad") noemt geen prijs en blijft.
- Nieuwe regel onder de vat-note, zelfde zin als hierboven (Personal of Pro, per variant; /yt/ heeft geen Studio-knop), met Gumroad-link (`utm_source=youtube&utm_medium=short&utm_campaign=gumroad-xmas-30&utm_content=yt-note`, `koop-gumroad-pro`, pagina `yt`, plek `xmas-30`) en Superhive-link zoals in `yt-xmas.patch`.
- Let op: `dortus-site/yt/index.html` heeft ongecommitte wijzigingen van iemand anders. De patch is gemaakt tegen de live pagina (curl), niet tegen dat werkbestand. Voor plaatsen in dortus-site eerst `git -c core.autocrlf=false apply --check` daar; faalt hij, dan eerst die andere wijziging laten afronden.

## Controles (GEZIEN, 21 dec 14:25 NL)
- Verse curl van /click-joints/ byte voor byte gelijk aan `dortus-site/click-joints/index.html` (geen ongecommitte wijziging). Daarin staan de live claims-hero ("Pro reads your character's rig and places the joints in one click. Results vary by model.", "Figure from rig: joints from your rig in one click") en from-blender ("Pro adds the joints to your rigged figure in one click." met de skip-regel), dus de check hieronder is samen met die twee.
- Losse git-map met `core.autocrlf=false`, curl-kopieën van /click-joints/ en /yt/:
  - versie 2 (21 dec 14:35 NL, opnieuw verse curl, gelijk aan bron): `apply --check` ok voor alle vier (`superhive-banner-beide.patch`, `superhive-banner-beide-studio.patch`, `yt-xmas-beide.patch`, `yt-xmas-beide-studio.patch`); toegepast, dan `apply -R --check` ok; teruggedraaid geeft exact de curl-kopie.
  - `superhive-banner.patch` en `yt-xmas.patch` (Superhive only) passen ook nog op de live pagina's.
  - 0 CR in de patches.
- Na toepassen op /click-joints/: Personal-variant 7 keer "30% off</a>" (2 Superhive, 5 Gumroad), `$49` nog 3 keer (tabel, Studio-knop, hero-note); Studio-variant 9 keer, `$49` nog 1 keer (tabel).

## Na plaatsen en terugdraaien
- Controle na plaatsen: `curl -sL https://dortus.com/click-joints/ | grep -c 'gumroad-xmas-30'` geeft 1, `grep -c 'Get it on Gumroad, 30% off'` 2, `grep -c 'Get it on Superhive, 30% off'` 2; `/yt/`: `grep -c 'gumroad-xmas-30'` 1.
- Terugdraaien zo 27 dec 07:00 NL (eerder als Gumroad de korting niet toont): `git -c core.autocrlf=false apply -R` met dezelfde patch, live zetten, dan `grep -c '30% off'` 0 en `grep -c 'Get Click Joints Pro, \$19'` 3 en `grep -c 'Normally'` 0 op /click-joints/.
