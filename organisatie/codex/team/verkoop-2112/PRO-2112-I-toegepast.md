# PRO-2112-I: controle na toepassen (keurder, ma 21 dec 2026, 14:13 NL)

Onafhankelijke controle van commit `8ed89f8f81` ("Meter: verkochte licentie per verkoop en demo-linkcode"). Let op: HEAD is inmiddels `e28f4854de` (Rollen: claims-scan ...); die raakt meters/, organisatie/controle/, organisatie/meten/ en groei/ niet (`git diff --stat 8ed89f8f81 HEAD` op die mappen: leeg). Alles hieronder is getoetst op kopieën in een kladmap (`git archive` van `8ed89f8f81~1` = oud en `8ed89f8f81` = nieuw). Niets in de repo gewijzigd behalve dit bestand.

## 1. Toegepaste wijziging bytegelijk aan het diff-blok: JA
- `git show 8ed89f8f81 --stat`: 5 bestanden, de vier uit het voorstel plus één regel in `organisatie/codex/van-claude.md` (logregel, hoort niet bij de diff).
- Het blok uit `demo-meting.md` (r34 tot r148) als bytes geknipt met python en vergeleken met `git diff 8ed89f8f81~1 8ed89f8f81` op de vier bestanden: gelijk, op de lengte van de afgekorte hashes in de `index`-regels na (7 tegen 10 tekens, zelfde voorvoegsels).
- Tegenproef: het blok met `git apply` (geen whitespace-opties, `core.autocrlf=false`) op de oude bytes gezet: `--check` OK, toepassen OK, alle vier bestanden met `cmp` bytegelijk aan de commit.
- Regeleinden (python, niet grep): `meters/bronnen.py` 351 van 351 regels CRLF (git: i/crlf); `scorebord_bronnen.py` 0 van 401, `scorebord_herkomst_test.py` 0 van 144, `toets_licentiemeting.py` 0 van 57 CRLF (LF).

## 2. Bron- en licentieregels niet bij elkaar opgeteld: JA
Proef: oude en nieuwe `meters/bronnen.py` en `scorebord_bronnen.py` naast elkaar geladen, met de echte `meters/bronnen.csv` en `organisatie/meten/verkopen.csv` uit de commit (bronnen.csv bytegelijk aan de werkmap), plus twee fictieve Pro-verkopen in /v2/sales-vorm via `verkoop_rij`: 21 dec `pro-demo`/`demo-personal`/Personal 19.00, en 20 dec `yt`/Studio 49.00 zonder utm_content. Daarna `gumroad_dagen`, `superhive_dagen`, `lees_oud` en `maak_md` (Amami niet, dat is netwerk). Uitvoer (GEZIEN):
- Export nieuw: `utm_content` `demo-personal` en leeg, `licentie` `personal` en `studio`. Oud: beide kolommen ontbreken.
- `verkopen Gumroad` en `omzet Gumroad USD` per bron: oud gelijk aan nieuw voor elke bron (True, True). pro-demo 1 en 1, yt 1 en 1.
- Bronnamen oud gelijk aan nieuw; geen enkele gedeelde sleutel heeft een andere waarde.
- Alleen nieuw: `(2026-12-20, yt, verkopen Gumroad licentie studio)` en `(2026-12-21, pro-demo, verkopen Gumroad licentie personal)`.
- bronnen.md: secties "Per bron" en "Per knop" gelijk. Enige verschil, in "Per dag":
  `+| 2026-12-20 | yt | verkopen Gumroad licentie studio | 1 |` en `+| 2026-12-21 | pro-demo | verkopen Gumroad licentie personal | 1 |`
- Zonder fictieve verkopen (alleen echte data): bronnen.md oud en nieuw volledig gelijk, geen extra sleutels (verkopen.csv heeft nog geen kolom licentie).
- Code: `som()` telt op exacte maat (`k[2] == m`), dus "verkopen Gumroad licentie ..." telt niet mee in "verkopen Gumroad"; de licentieregel komt pas na de bron-telling `t[0] + 1` en raakt `tel` niet.

## 3. Toetsen: JA
| Toets | Oud | Nieuw |
|---|---|---|
| scorebord_herkomst_test + scorebord_codes_test | 19 tests OK | 20 tests OK |
| toets_licentiemeting.py | exit 0, oude wachter "Drie varianten leveren dezelfde exportrij op" | exit 0, "Export geeft voor alle 12 gevallen dezelfde licentie als de toets; varianten verschillen alleen daarin." |
| toets_bronretour.py | exit 0, `tt-neck-d vast True bezoek bij retour False [(1.0, 19.0), (1.0, 19.0), (0.0, 0.0)]` | gelijk |
| toets_deelretour.py | exit 0, 16 proeven goed | gelijk |
| toets_verkoopdag.py | exit 0, 14 proeven goed, 4 afwijkende exportdagen | gelijk (bestond al) |

## Eindoordeel: AKKOORD
