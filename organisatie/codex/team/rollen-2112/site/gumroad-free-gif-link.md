# V5 Kooproute: GIF-link op Gumroad Free kiest geen licentie (rol 6 Site, ma 21 dec 2026 21:00 NL)

Pagina: https://duinhouwer8.gumroad.com/l/click-joints-free (beschrijving). Plaatsen doet de hoofdchat in Gumroad (product Click Joints Free, Edit, beschrijving: alleen de link van het anker "Click Joints Pro, $19" aanpassen). Niets besteld.

## Proef (GEZIEN, 21 dec 2026 rond 21:00 NL)

Links gelezen met curl uit `data-page` van de Free-pagina (`props.product.description_html`). Aankomst bekeken in een losse headless Edge zonder inlog (eigen leeg profiel, daarna verwijderd), iPhone-user-agent, venster 390 x 844, `--dump-dom`. Om de meting niet te vervuilen heb ik in de proef `utm_source=intern-v5-test` gebruikt in plaats van de echte bron; de licentiekeuze hangt alleen af van `option` (Gumroad purchaseReadiness, zie `organisatie/codex/samenwerking/groei/toets_licentiekeuze.py`). De serverkant (`data-page`) is voor beide links gelijk: prijs 1900 usd, Personal +0, Studio +3000, Supporter uitverkocht, `selection_discounts.option_id` null.

| Ingang | Link live | Zichtbare prijs bij aankomst | Licentie bij aankomst | Knop |
|---|---|---|---|---|
| 1. eerste Pro-link (anker "Click Joints Pro", alinea "Want a whole figure that moves?") | `https://duinhouwer8.gumroad.com/l/click-joints-pro?option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D&utm_source=gumroad-free` | $19 bovenaan; keuzes $19 Personal en $49 Studio | Personal (aria-checked true) | "I want this!" |
| 2. GIF-link (anker "Click Joints Pro, $19", alinea "See the difference.") | `https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=gumroad-free-gif&utm_medium=conversie` | geen prijs bovenaan; keuzes $19 Personal en $49 Studio | geen (beide aria-checked false) | "Choose an option" (geen koopknop tot de koper zelf kiest) |

Uitkomst: ingang 1 is goed, daar niets doen. Ingang 2 belooft "$19" maar de koper landt zonder keuze en ziet "Choose an option": één extra tik, en $49 staat even zwaar in beeld.

## Vervanging (alleen de href van ingang 2)

Oud (exact zoals live, 1 keer in `description_html`):
`https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=gumroad-free-gif&utm_medium=conversie`

Nieuw:
`https://duinhouwer8.gumroad.com/l/click-joints-pro?option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D&utm_source=gumroad-free-gif&utm_medium=conversie`

- `option` is de id van Personal, dezelfde als in ingang 1 en op dortus.com/yt/.
- `utm_source=gumroad-free-gif` en `utm_medium=conversie` blijven gelijk; ankertekst "Click Joints Pro, $19" blijft gelijk.
- Proef met de nieuwe vorm (met `utm_source=intern-v5-test`): Personal aria-checked true, Studio false, knop "I want this!" (2 keer), "Choose an option" 0 keer.

## Controle na plaatsen (curl)

`curl -s https://duinhouwer8.gumroad.com/l/click-joints-free`, uit `data-page` de beschrijving, tel:
- `utm_source=gumroad-free-gif&amp;utm_medium=conversie` zonder `option` ervoor: nu 1, daarna 0
- `option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D&amp;utm_source=gumroad-free-gif`: nu 0, daarna 1
- `utm_source=gumroad-free"` (ingang 1): 1 en 1

## Gezien, buiten deze taak

De tekst rond beide links bevat nog claims die de claimlijst verbiedt of beperkt: alinea 1 "puts a hinge with an end stop at every elbow and knee" (A1, Pro plaatst niet altijd elk gewricht) en de GIF-alinea "Pro: one button for all of them (all 9 joints on the VRoid sample avatar)" ("all of them" als A1; 9 van 9 alleen met "results vary by model", A3). Het Codex-voorstel `organisatie/codex/samenwerking/groei/gumroad_free_kooproute.py` (keuring-free-pro.md) vervangt alinea 1 al; de GIF-alinea is daar niet in meegenomen.
