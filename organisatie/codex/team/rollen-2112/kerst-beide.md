# Kerstregels, variant "Gumroad en Superhive" (rol 2 Kooproute, 21 dec)

Voor als de 30% ook op Gumroad staat (kaart `commercie/plaatsrij/2026-12-22-kerstkorting-pro.md`, stap G1 en G2; besluit Thijs 16 dec 21:56: Superhive én Gumroad). Niets live gezet, niets gecommit.

## Welke variant wanneer
Controle **di 22 dec 00:30 NL**, eerst Superhive (`superhive-actie.md` §6), dan Gumroad: `curl -sL https://duinhouwer8.gumroad.com/l/click-joints-pro | sed 's/&quot;/"/g' | grep -o '"discount_code":[^,]*'` plus privévenster: $19 doorgestreept met $13.30 ernaast.

| Superhive on_sale | Gumroad toont korting | Plaats |
|---|---|---|
| ja | ja | `superhive-banner-beide.patch` + `yt-xmas-beide.patch` |
| ja | nee | `superhive-banner.patch` + `yt-xmas.patch` (Superhive only) |
| nee | ja | geen van beide; dan eerst een Gumroad-only-variant laten maken (deze patches noemen Superhive) |
| nee | nee | niets |

Nooit de twee varianten van dezelfde pagina samen: ze raken dezelfde regels.

## Wat superhive-banner-beide.patch doet (/click-joints/)
Alles van `superhive-banner.patch` (twee Superhive-knoppen "Get it on Superhive, 30% off"), plus:

| Regel | Oud | Nieuw |
|---|---|---|
| r96 knop blender-landing (Gumroad) | "Get Click Joints Pro, $19" | "Get it on Gumroad, 30% off" |
| r118 knop hero (Gumroad) | "Get Click Joints Pro, $19" | "Get it on Gumroad, 30% off" |
| r145 knop quick-start | "Get Click Joints Pro, $19" | "Get Click Joints Pro, 30% off" |
| r232 knop compare | "Get Pro, $19" | "Get Pro, 30% off" |
| r302 knop onder | "Get Pro, $19" | "Get Pro, 30% off" |
| nieuwe regel onder de hero-note | (geen) | "Christmas sale: Click Joints Pro is 30% off on Gumroad and Superhive, Dec 22 to Dec 26. See it on Gumroad or on Superhive" |

In de hero en blender-landing staan de twee knoppen naast elkaar, vandaar daar "Get it on Gumroad", net als "Get it on Superhive". Elders blijft de productnaam staan.

Meting: knoppen houden hun href, `data-umami-event` en plek. De nieuwe regel heeft twee links: Gumroad met `utm_campaign=gumroad-xmas-30&utm_content=hero-note`, Umami `koop-gumroad-pro`, plek `xmas-30`; Superhive zoals in de Superhive-only-variant (`superhive-xmas-30`, `koop-superhive-pro`, plek `xmas-30`). De Gumroad-link kiest Personal (`option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D`), zoals de andere knoppen.

Bewust niet veranderd (de hoofdchat kan beslissen):
- Studio-knop "Get Studio, $49" (r244): of de 30% ook op de Studio-variant werkt is GOK tot 22 dec 00:30. Gezien $34.30: dan pas "Get Studio, 30% off".
- "$19 once ..." in r103 en r122 en de prijs "$19 once" in de tabel (r225): kloppen als normale prijs; de kerstregel staat er direct onder. Wil de hoofdchat ze ook aanpassen: dat is een kleine extra patch.

## Wat yt-xmas-beide.patch doet (/yt/)
- Knop boven (Gumroad, r44): "Get Click Joints Pro, $19" wordt "Get Click Joints Pro, 30% off" (anders staat $19 boven een regel die 30% off op Gumroad zegt). Knop onder ("... on Gumroad") noemt geen prijs en blijft.
- Nieuwe regel onder de vat-note, zelfde zin als hierboven, met Gumroad-link (`utm_source=youtube&utm_medium=short&utm_campaign=gumroad-xmas-30&utm_content=yt-note`, `koop-gumroad-pro`, pagina `yt`, plek `xmas-30`) en Superhive-link zoals in `yt-xmas.patch`.
- Let op: `dortus-site/yt/index.html` heeft ongecommitte wijzigingen van iemand anders. De patch is gemaakt tegen de live pagina (curl), niet tegen dat werkbestand. Voor plaatsen in dortus-site eerst `git -c core.autocrlf=false apply --check` daar; faalt hij, dan eerst die andere wijziging laten afronden.

## Controles (GEZIEN, 21 dec 14:25 NL)
- Verse curl van /click-joints/ byte voor byte gelijk aan `dortus-site/click-joints/index.html` (geen ongecommitte wijziging). Daarin staan de live claims-hero ("Pro reads your character's rig and places the joints in one click. Results vary by model.", "Figure from rig: joints from your rig in one click") en from-blender ("Pro adds the joints to your rigged figure in one click." met de skip-regel), dus de check hieronder is samen met die twee.
- Losse git-map met `core.autocrlf=false`, curl-kopieën van /click-joints/ en /yt/:
  - `apply --check` ok voor `superhive-banner-beide.patch` en `yt-xmas-beide.patch`; toegepast, dan `apply -R --check` ok; teruggedraaid geeft exact de curl-kopie.
  - `superhive-banner.patch` en `yt-xmas.patch` (Superhive only) passen ook nog op de live pagina's.
  - 0 CR in de patches.
- Na toepassen op /click-joints/: "30% off" in 7 knoppen (2 Superhive, 5 Gumroad), `$19` nog 3 keer (r103, r122, r225, zie hierboven).

## Na plaatsen en terugdraaien
- Controle na plaatsen: `curl -sL https://dortus.com/click-joints/ | grep -c 'gumroad-xmas-30'` geeft 1, `grep -c 'Get it on Gumroad, 30% off'` 2, `grep -c 'Get it on Superhive, 30% off'` 2; `/yt/`: `grep -c 'gumroad-xmas-30'` 1.
- Terugdraaien zo 27 dec 07:00 NL (eerder als Gumroad de korting niet toont): `git -c core.autocrlf=false apply -R` met dezelfde patch, live zetten, dan `grep -c '30% off'` 0 en `grep -c 'Get Click Joints Pro, \$19'` 3 op /click-joints/.
