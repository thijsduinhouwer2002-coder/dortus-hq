# Keuring kooproute-check (UUR-1625), ma 21 dec, keurder (los van rol 2)
Wat ik keurde: `kooproute-check.md`, `kooproute-already-free.patch`, `kooproute-docs-gif.patch`, `kooproute-tt.patch`, plus de overlap met `organisatie/codex/samenwerking/groei/pro-upgrade.patch`. Verse curl: /click-joints/ 200 (32038 bytes), /click-joints/docs/ 200 (60375), /tt/ 200 (6078).

## Is een ontbrekende voorselectie een defect?
JA, een aantoonbaar defect in de kooproute (wrijving), geen smaakkeuze. Gumroad-bron (DERDEN, `purchaseReadiness.ts` op commit d3ac7f0, met curl gelezen): `initialOptionId` geeft `null` zonder `option=` bij een niet-coffee-product met meer dan 1 optie. `needsOptionChoice` is dan waar, en de koopknop heet `INCOMPLETE_PURCHASE_CTA_LABEL = "Choose an option"` in plaats van de koopknop. De koper kan nog kiezen, dus de route is niet kapot. Maar er zit een extra stap in, en de knoptekst op onze pagina ("$19") is op Gumroad nog geen keuze. Alle andere Pro-knoppen op de site zetten Personal al voor (zelf geteld in `kooproute-check.md`, en ook `toets_licentiekeuze.py`). Gelijktrekken is dus herstel, geen nieuwe koers. Er verandert geen tekst en geen prijs, dus het valt onder "kleine wijzigingen" (dode link en utm-klasse). Een eindkeuring door Thijs is niet nodig.

## Per patch
| Patch | Personal past bij tekst en plek | Studio vindbaar | apply --check / -R --check | Oordeel |
|---|---|---|---|---|
| `kooproute-docs-gif.patch` (docs r156) | JA: linktekst "Click Joints Pro, $19" = Personal | JA: Studio staat 11 keer in de docs; op Gumroad blijven beide opties kiesbaar | exit 0 / exit 0, 0 CR | **AKKOORD** |
| `kooproute-tt.patch` (/tt/ r38 en r65) | JA: boven "Get Click Joints Pro, $19", onder "... on Gumroad" onder "Personal license $19 once" (r62) | Op /tt/ niet genoemd (was al zo); via "More about Click Joints" en op Gumroad zelf | exit 0 / exit 0, 0 CR | **AKKOORD** |
| `kooproute-already-free.patch` (/click-joints/ r286) | JA: neutrale tekst "See Click Joints Pro" in de FAQ voor wie al de gratis versie heeft; Personal is de gewone keuze, en Studio blijft op Gumroad een klik weg | JA, op dezelfde pagina (#compare) | exit 0 / exit 0, 0 CR | **AKKOORD** (keuze hieronder) |

Na alle drie passen `superhive-banner.patch`, `superhive-banner-beide.patch` en `superhive-banner-beide-studio.patch` nog (`--check` exit 0). `from-blender.patch` past niet meer, en dat hoort zo: die staat al live. Teruggedraaid geeft de pagina's precies de curl-kopie (`diff -r` leeg). Alle Gumroad-links op de drie pagina's hebben na toepassen een `option=`.

## Welke voor r286: rol 2 of Codex
- `pro-upgrade.patch` (Codex) past op live (`--check` exit 0), maar niet meer na de patch van rol 2 (exit 1). Het is dus het een of het ander.
- Codex verandert ook de tekst: "Pro Personal for your own use ($19). Selling your work? Compare Studio ($49) with Personal". Dat maakt de licentie duidelijker. Maar het is nieuwe klanttekst met twee prijzen. Volgens de regels moet die gekeurd worden, en tijdens de kerstactie botst "($19)" met de 30%-varianten (E1). De Codex-patch heeft ook geen `diff --git`-kop en geen index-regel. `git apply` werkt wel, maar de bron is minder goed na te gaan.
- **Keuze: nu `kooproute-already-free.patch` (rol 2).** Die herstelt het defect zonder nieuwe tekst. De Codex-tekst kan daarna als aparte wijziging, na 27 dec of zonder bedrag ("Pro Personal for your own use"), met een eigen keuring. Dan moet die patch wel opnieuw gemaakt worden tegen de pagina mét `option=`.

## Moet
Geen.

## Mag
1. /tt/: de twee Gumroad-links hebben geen `data-umami-event` (al gemeld in `kooproute-check.md`). Geef ze `koop-gumroad-pro`, pagina `tt` en plek `boven`/`onder`, net als /yt/. Dan is de TikTok-route ook in Umami te volgen.
2. Na plaatsen ook controleren in een privévenster dat Gumroad "Personal" voorgeselecteerd toont, niet alleen met curl status 200.

## Eindoordeel
kooproute-already-free: **AKKOORD**. kooproute-docs-gif: **AKKOORD**. kooproute-tt: **AKKOORD**. Niet samen met `pro-upgrade.patch` plaatsen.
