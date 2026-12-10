# Plakkaart gratis Click Joints 0.1.9 (kapitein Click Joints, do 10 dec 2026, masterplan stap 2)

**Niet plakken voor de hoofdchat de tak `claude/blender-stap2` heeft laten mergen (beslissing Thijs) en de tag-route uit de skill `uitbrengen` loopt.** Live op extensions.blender.org is 0.1.8 (GEZIEN met curl, 10 dec).

**Waarom (geld):** stap 2 van het masterplan. Een nieuwe gebruiker ziet bovenaan "Load sample character" en daarna wat hij moet doen; na de eerste export staat onderaan één rustige regel om een beoordeling (meer reviews, dus hoger in de lijst op Extensions; effect GOK). De direct-build voor onze eigen winkels heeft drie Pro-dromen met "Get Pro" (`utm_source=free-addon`, per droom een eigen `utm_content`), zodat de Meter ziet welke droom tot een klik leidt. Daarbij drie punten uit de Mixamo-proef van een koper (organisatie/voorraad/bevindingen-mixamo-2026-12-10.md): het paneel zegt vooraf waar het kogelmidden landt, een groot model krijgt een waarschuwing, en Blender toont voortgang.

**Gekeurd:** keuring, nakeuring en nakeuring 2 in `keuring/2026-12-10-stap2.md` (aparte keurder, 10 dec): M1 tot M4, K1 en M6 (gratis deel) akkoord. M5 = de groene e2e-run hieronder.

## 1. De zips
| | Extensions-zip | Direct-zip |
|---|---|---|
| Bestand | `click_joints-0.1.9.zip` | `click_joints_direct-0.1.9.zip` |
| Klaargezet (buiten de repo) | `C:\Users\thijs\Projects\dortus-uitgaven\click-joints-0.1.9\` | zelfde map |
| Bestanden | 21 | 22 (plus `direct.py`, `__init__.py` met het fragment) |
| zip-sha256 | `b79f81338b534b0c2d521f6a32fc9424fa49077f7e52a0e225f3a518b4c24fe7` | `ee58cf2937f6a7622aa4ad69131767b1d3afdb814d1daf60a29bf547588cf687` |
| Inhoud-hash (sha256 over gesorteerde regels "pad sha256") | `4e3c74d9ea67d0006cbfe2d0a25f1739780ca076864a1edb4679d33be75038b7` | `d0def4852598990408accf7b3e1b978b6da91ab8e28c12a8a52c98da5ccc36ee` |
| Waar naartoe | extensions.blender.org (via de tag-route) en Superhive Lite | dortus.com, Gumroad gratis, Printables, Superhive Free |
| Pro-knoppen | geen; geen hele woord "Pro" in de .py-bestanden (regels 6.1 en 6.3) | drie op slot plus "Get Pro" en een beoordeelknop |

Gebouwd uit commit `4b8803eb4` (git-inhoud met LF, zoals `e2e/maak_zip.sh`), beide `blender --command extension validate` geslaagd (GEZIEN, 4.2.23). De uitgave-workflow bouwt zelf opnieuw uit de tag; de inhoud-hash moet dan gelijk zijn.

## 2. extensions.blender.org
Via de tag `click-joints-v0.1.9` na de merge (skill `uitbrengen`, workflow `click-joints-uitgave.yml`); de releasenotes komen uit de sectie 0.1.9 van `CHANGELOG.md` (5 regels, onder 1024 tekens).

## 3. De andere plekken (direct-zip, naam van het bestand daar houden)
- dortus.com: `click-joints/click-joints-free.zip` in repo `dortus` vervangen.
- Gumroad gratis (https://duinhouwer8.gumroad.com/l/click-joints-free): Content, oude zip vervangen, kopers niet mailen.
- Printables: bij Other files de oude direct-zip vervangen.
- Superhive Free-variant van Click Joints Pro: direct-zip. Lite-variant (als die er nog is): extensions-zip.

## 4. Niet in deze kaart
- Pro: de Pro-kant van deze tak (melding bij een los lid na Figure from rig, voortgang, Pro-kogelcode in `betaald/kogel_lid.py`) zit in de betaalde build als die opnieuw uitkomt (dan 1.2.22, met een eigen plakkaart). `PRO_VERSIE` staat nog op 1.2.21.
- Het echte koper-model met het losse onderbeen is nog niet opnieuw geprobeerd; de melding is getoetst op een eigen mesh met een los stuk (`e2e/toetsen_mixamo_stap2.py`).
