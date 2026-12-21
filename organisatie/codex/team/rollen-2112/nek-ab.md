# Nek-A/B: A 128f62314 (zonder schil) tegen B 25fe59494 (met schil)

Rol 4 Product, ma 21 dec 12:57 NL (date -u 11:56). Niets gestart, niets gepusht, geen productcode gewijzigd, geen Blender lokaal.

## 1. Kan de e2e-workflow een ref als invoer krijgen? NEE (GEZIEN)

- `.github/workflows/blender-gewrichten-e2e.yml:7` `workflow_dispatch:` heeft geen invoervelden; `blender` en `week` bestaan alleen onder `workflow_call` (r9 tot 17).
- `actions/checkout@v4` (r38) heeft geen `ref:`, dus hij pakt altijd de commit van het event.
- `organisatie/controle/opdracht.py:120` en r137: een opdrachtbestand start altijd op `main` (`"tak"` anders dan main geeft een fout).
- Daarom geen opdrachtbestanden gestart. Een opdracht nu zou alleen main draaien, en main is B (zie 3).

## 2. Toch al een A/B in bestaande runs (GEZIEN)

A en B verschillen in de add-on, e2e, kern en de workflow alleen in `click_joints/gesloten.py` (+47, de schil van d6b13b70a) en de hash in `e2e/toets_zips.py` (`git diff --stat 128f62314 25fe59494`). `python3 organisatie/codex/samenwerking/groei/toets_reis_paar.py 25fe59494`: "62 overige add-onbestanden en reis identiek. Schilwijziging in beide richtingen bytegelijk." (exit 0).

Per run de commit en hoe die zich tot A of B verhoudt (lijst via `api.github.com/.../workflows/blender-gewrichten-e2e.yml/runs?created=2026-12-15T19:00Z..2026-12-16T20:30Z`, stappen via `actions.py <run>`):

| Run | Commit | Gelijk aan | Stap 14 (bevat de reisproef) 5.2.3 / 5.3.0 |
|---|---|---|---|
| 49632296952 | bacb2b21 | A min `betaald/glad.py` (nergens geïmporteerd) | OK / OK (run rood door job beeldbericht) |
| 49633920898 | 321a71c5c | A min `betaald/glad.py` | OK / OK, hele run groen |
| **49653299805** | **b3e3ddd3d** | **A precies**: `git diff --stat b3e3ddd3d 128f62314 -- producten/blender-gewrichten .github/workflows` is leeg | **OK / OK** (run geannuleerd, maar alleen job 4.2.23 in stap 14; 5.2.3 en 5.3.0 waren al voorbij stap 15) |
| 49893642990 | d6b13b70a | de schilcommit zelf (b3e3ddd3d tegen d6b13b70a: alleen gesloten.py en toets_zips.py) | FOUT / FOUT, `[cj-reis] KLAAR 6 FOUT` |
| **49894228522** | **1ace7855** | **B precies**: `git diff --stat 1ace7855 25fe59494 -- producten/blender-gewrichten .github/workflows/blender-gewrichten-e2e.yml` is leeg | **FOUT / FOUT**, `[cj-reis] KLAAR 6 FOUT` |

Main is nu ook gelijk aan B op deze paden (`git diff --stat 128f62314 origin/main` geeft alleen gesloten.py en toets_zips.py); week-test 50698169906 (21 dec, 5.2.6, 5.3.1, 5.4.0-alpha) geeft hetzelfde beeld als B (reis-d/uitslag.md).

Waarom stap 14 OK betekent dat de nek er zit: stap 14 eindigt met `grep -q "KLAAR 0 FOUT" /tmp/reis_vroid.log || ... exit 1` (workflow r276), en vanaf Blender 4.5 is `(a) <maat>: de nek is geplaatst en niets is overgeslagen` een harde eis per maat (`e2e/toetsen_reis_vroid.py`, al zo in bacb2b21, laatst gewijzigd in b20179ad0e, voor alle runs hierboven). De drie maten (Body 300, hele figuur 300, Body 280 mm) staan in `MATEN` in dezelfde versie.

## 3. Neck per maat

**A (run 49653299805, b3e3ddd3d = A):** Neck geplaatst in alle 3 maten, op 5.2.3 en 5.3.0. GEZIEN via stap 14 OK en de harde eis. Logregel: geen. `actions_log.py:95` bewaart alleen jobs met `conclusion == failure`, dus van een geslaagde reis staat geen `cj-maat Neck`-regel en geen kogelmaat op de tak actions-logs. Kogelmaat bij A: onbekend.

**B (run 49894228522, 1ace7855 = B), uit `origin/actions-logs:organisatie/actions-logs/blender-gewrichten-e2e-49894228522.txt`, op 5.2.3 en 5.3.0 gelijk:**

| Maat | Neck geplaatst | Logregel (GEZIEN) |
|---|---|---|
| Body 300 mm | nee | `[cj-reis] Figure from rig (Body 300 mm): {'FINISHED'}, 8 gewrichten, 9 delen, overgeslagen Neck (only a tiny ball fits here (the bone sits near the skin), place it by hand), 291 s`; `cj-maat Neck: kogel 4.50 mm, breedte 19.52 mm, verhouding 0.23, ... overgeslagen` |
| hele figuur 300 mm | nee | `[cj-reis] Figure from rig (hele figuur 300 mm): ... 8 gewrichten, 9 delen, overgeslagen Neck (...)`; `cj-maat Neck: kogel 3.00 mm, breedte 20.05 mm` en `kogel 3.00 mm, breedte 19.75 mm`, beide overgeslagen |
| Body 280 mm | nee | `[cj-reis] Figure from rig (Body 280 mm): ... 8 gewrichten, 9 delen, overgeslagen Neck (...)`; `cj-maat Neck: kogel 2.50 mm, breedte 18.93 mm` en `kogel 3.00 mm, breedte 18.67 mm`, beide overgeslagen |

Tegenproef in dezelfde B-job (GEZIEN, r25): `[cj-vroid-heup]` (Body zonder "+ 2 parts") geeft `cj-maat Neck: kogel 9.00 mm ... geplaatst`.

## 4. Conclusie: is d6b13b70a de oorzaak?

**Ja, aangetoond met CI-runs** (niet meer alleen "sterk verdacht"). Dezelfde reisproef, dezelfde Blender-versies (5.2.3 en 5.3.0), dezelfde workflow en een bytegelijke add-on op één bestand na: zonder de schil (49653299805, A) zit de nek er in alle 3 maten, met de schil (49893642990 op d6b13b70a zelf en 49894228522, B) wordt de nek in alle 3 maten overgeslagen met een kogel van 2,5 tot 4,5 mm.

Wat dit niet uitsluit (GOK, klein): de runs liggen een dag uit elkaar (15 dec 21:35 UTC tegen 16 dec 20:11 UTC), dus een ander runner-image of een andere download van AvatarSample_D kan in theorie meespelen. Dat beide kanten op twee Blender-versies elk hetzelfde gaven, maakt toeval onwaarschijnlijk. Gevolg voor de actie (superhive-actie.md punt 5): blijft staan, geen Pro uit main uploaden; de verkochte 1.2.30 heeft de schil niet.

Volgende productstap (voorstel, niet uitgevoerd): de schil alleen houden waar hij hoort, bijvoorbeeld de schil niet toepassen op de delen die tegen een nekbot liggen, of `SCHIL_VOXELS = 0` voor de tak `samen_mesh` (keuring A11 stelde 0 al voor), en dan de reisproef groen krijgen zonder de haarwinst van d6b13b70a te verliezen. Dat is werk voor de bouwer met Codex.

## 5. Kleinste zuivere route voor een echte A/B-run met nekmaat (voor hoofdchat en Codex, NIET uitgevoerd)

Nodig alleen als we de kogelmaat bij A willen zien of later een tussenversie willen toetsen. Drie dingen: een `ref`-invoer naar checkout, publicatie naar een eigen map zodat de beelden en referenties van main niet overschreven worden, en de nekregels als openbare annotatie (geslaagde logs worden niet bewaard). Invoer gaat in `run:`-stappen alleen via `env:`. `ref:` onder `with:` van checkout is geen shellstap. Opdracht.py staat al hex toe (letters en cijfers).

```diff
--- a/.github/workflows/blender-gewrichten-e2e.yml
+++ b/.github/workflows/blender-gewrichten-e2e.yml
@@
   workflow_dispatch:
+    inputs:
+      ref:
+        description: "Commit of tak om te toetsen (leeg = de commit van main). Beelden gaan naar map ref-<ref>, nooit naar main."
+        type: string
+        required: false
+        default: ""
@@
     steps:
       - uses: actions/checkout@v4
+        with:
+          ref: ${{ inputs.ref }}
@@
             grep -q "KLAAR 0 FOUT" /tmp/reis_vroid.log || { echo "FOUT: kopersreis VRoid (nek)"; exit 1; }
+            # Nekmaat ook bij groen leesbaar zonder sleutel (actions_log bewaart alleen mislukte jobs).
+            grep -E "^\[cj-reis\] Figure from rig|^cj-maat Neck" /tmp/reis_vroid.log | cut -c1-240 | sed "s/^/::notice title=Reis nek ${{ matrix.blender }}::/" || true
@@ (stap Beeldvergelijking, Referentiebeelden bijwerken: env NAAM; stap Schermafbeeldingen openbaar: env TAK)
-          NAAM: ${{ inputs.week && 'week' || github.ref_name }}
+          NAAM: ${{ inputs.ref != '' && format('ref-{0}', inputs.ref) || inputs.week && 'week' || github.ref_name }}
@@
-          TAK: ${{ inputs.week && 'week' || github.ref_name }}
+          TAK: ${{ inputs.ref != '' && format('ref-{0}', inputs.ref) || inputs.week && 'week' || github.ref_name }}
@@
   beeldbericht:
     needs: e2e
-    if: always() && github.ref_name == 'main' && !inputs.week
+    if: always() && github.ref_name == 'main' && !inputs.week && !inputs.ref
```

Let op bij de grep: de `||`-tak van de nekeis staat al eerder op de regel, dus de notice komt alleen als de eis slaagt; voor B staat de maat al in het foutlog. Wil je hem in beide gevallen, zet de notice-regel vóór de `grep -q "KLAAR 0 FOUT"`. GOK: `actions.py` toont alleen fout-annotaties; notices zijn zonder sleutel te lezen via `api.github.com/repos/<repo>/check-runs/<job_id>/annotations` (niet nagekeken).

Daarna: twee opdrachtbestanden `{"workflow": "blender-gewrichten-e2e.yml", "invoer": {"ref": "128f62314cbe4c4d87ab57846125f5c549a53ca8"}, ...}` en idem met `25fe594948...`. Elk draait 3 jobs (ook 4.2.23, die de reis overslaat, ±60 tot 80 min); een `blender`-invoer kan niet via een opdracht (`[` en `"` zijn niet toegestaan).

Alternatief zonder workflowwijziging (ook niet uitgevoerd): takken `claude/blender-nek-a` op 128f62314 en `claude/blender-nek-b` op 25fe59494 pushen; de push-trigger (r5) draait dan op die commit en publiceert onder de taknaam, niet onder main. Nadelen: nekmaat bij groen blijft onzichtbaar, en of een nieuwe tak met dezelfde inhoud als main (B) door het padfilter komt is GOK.

Ruflo: zie eindreactie.
