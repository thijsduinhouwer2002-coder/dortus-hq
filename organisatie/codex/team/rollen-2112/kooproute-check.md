# Kooproute-check dortus.com (UUR-1625, rol 2 Kooproute, 21 dec 15:35 NL)

Gecontroleerd met curl (GEZIEN, 21 dec 15:2x NL): alle `<a>` naar gumroad.com, superhivemarket.com en booth.pm op /click-joints/, /, /avatar/free-kit/, /avatar/vroid-figure/, /click-joints/docs/, /yt/ en /tt/. Dat zijn 36 links. Per link: `curl -sIL` status en eindadres, bestemming, Gumroad-optie volgens de regel uit `organisatie/codex/samenwerking/groei/toets_licentiekeuze.py` (functie `keuze`: alleen een `option` met bestaand id en `quantity_left` niet 0 kiest een licentie; zonder optie kiest Gumroad bij dit product met 3 opties niets), utm_source, en of knoptekst, bestemming en prijs kloppen (Gumroad `price_cents` 1900, Personal +0, Studio +3000, Supporter `quantity_left` 0).

Uitslag: 32 links zonder defect, **4 Gumroad-links zonder licentiekeuze (3 defecten, 3 patches)**.
- Gumroad: status 200 voor click-joints-pro, free-vroid-figure en affiliates; alle Pro-knoppen landen op /l/click-joints-pro; alle prijzen in knopteksten ($19 bij Personal, $49 bij Studio) kloppen met de optie.
- BOOTH: alleen de gratis kit (dortus.booth.pm/items/9318023) op /avatar/free-kit/, status 200. Geen Pro-knop naar BOOTH op deze pagina's.
- Superhive: alle 6 links (5 op /click-joints/, 1 op /) geven **403** op curl (eindadres wel het juiste product /products/click-joints-pro, utm aanwezig). Niet omzeild; bestemming en prijs daar niet GEZIEN.

## Defecten

Wat mis is bij alle drie: de link heeft geen `option=`. Volgens `keuze()` is er dan geen licentie gekozen; de koper komt op de Gumroad-pagina zonder dat Personal is geselecteerd en moet zelf kiezen, terwijl de knoptekst "$19" of "Pro" belooft. Alle andere Pro-knoppen op deze pagina's hebben `option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D` (Personal). De patch zet die optie vooraan in de query, de rest (utm, Umami) blijft. De nieuwe URL geeft met curl 200.

| # | URL, plek | Letterlijk (tekst, href) | Patch |
|---|---|---|---|
| 1 | https://dortus.com/click-joints/ r286, FAQ "I already have the free version", Umami `koop-gumroad-pro`, plek `already-free` | "See Click Joints Pro", `...click-joints-pro?utm_source=dortus-already-free&utm_medium=conversie&utm_campaign=pro` | `kooproute-already-free.patch` |
| 2 | https://dortus.com/click-joints/docs/ r156, vergelijking gratis en Pro, Umami `koop-gumroad-pro`, plek `docs-gif` | "Click Joints Pro, $19", `...click-joints-pro?utm_source=docs-gif&utm_medium=conversie&utm_campaign=pro` | `kooproute-docs-gif.patch` |
| 3 | https://dortus.com/tt/ r38 (boven) en r65 (onder), TikTok-landingspagina | "Get Click Joints Pro, $19" en "Get Click Joints Pro on Gumroad", `...click-joints-pro?utm_source=tiktok&utm_medium=landing&utm_campaign=top` en `...campaign=onder` | `kooproute-tt.patch` (beide links) |

Bewijs: uitvoer van de controle (scratchpad, `check.py`): "geen geldige option (Gumroad kiest niets)" voor precies deze 4 links; alle andere `koop-gumroad-pro` hebben optie `1mHrvgaP...` (Personal) en `koop-gumroad-studio` optie `Lzd8uGgb...` (Studio).

Opmerking (geen defect in de kooproute, alleen meting): de twee /tt/-links hebben geen `data-umami-event`. De utm meet wel. Niet in de patch, want niet gevraagd.

Opmerking 2: `organisatie/codex/samenwerking/groei/pro-upgrade.patch` (Codex) raakt dezelfde regel als defect 1 en past nog op live. Kies één van de twee; niet allebei toepassen.

## Controles van de patches (GEZIEN, 21 dec 15:3x NL)
- Verse curl van /click-joints/, /click-joints/docs/ en /tt/ byte voor byte gelijk aan de bestanden in dortus-site; die hebben geen ongecommitte wijzigingen.
- Losse git-map met `core.autocrlf=false`: `apply --check` ok voor alle drie, toegepast, `apply -R --check` ok, teruggedraaid gelijk aan de curl-kopie. 0 CR.
- Na toepassen: geen `click-joints-pro?utm` meer naar Gumroad op deze drie pagina's.
- Na `kooproute-already-free.patch` passen `superhive-banner.patch`, `superhive-banner-beide.patch` en `superhive-banner-beide-studio.patch` nog (`--check`).
- Na plaatsen: `curl -sL https://dortus.com/tt/ | grep -c 'gumroad.com/l/click-joints-pro?utm'` geeft 0, idem voor /click-joints/ en /click-joints/docs/.
