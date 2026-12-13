# Plakkaart gratis Click Joints 0.1.11 (kapitein Click Joints, zo 13 dec 2026)

**Gekeurd: akkoord ja, geen moet (`keuring/2026-12-13-gratis-0111.md`; kan 2 verwerkt: de laatste zin van de CHANGELOG is weg). Pas plakken als de e2e van de commit met deze kaart groen is in 4.2.23, 5.2.3 en 5.3.0.** Prijzen en andere teksten niet aanraken. Eerst de hoofdchat; niets naar een winkel zonder haar. De tag zet de hoofdchat.

**Waarom (geld):** extensions.blender.org: 967 downloads, 0 reviews (GEZIEN, curl op 13 dec, opdracht hoofdchat). Zonder reviews staat Click Joints onderaan elke tag. Sinds 0.1.9 vroeg de gratis versie alleen met een tekstregel na de eerste export, zonder knop; 0.1.6 had een knop. Masterplan stap 2: vraag om een beoordeling.

## Wat de gebruiker ziet
Na het eerste gewricht met Good fit (ook zonder export) staat onderaan het paneel, boven "Report a problem":
- "Happy with it?" met daaronder de knop "Rate Click Joints" en een kruisje.
- De knop opent https://extensions.blender.org/add-ons/click-joints/reviews/ (curl 13 dec: 200). Tooltip: "Open the reviews on Blender Extensions". Kruisje: "Don't ask again".
- Na een klik op de knop of het kruisje is de regel weg, ook in andere bestanden (merkje `rating_asked` in de gebruikersmap van de extensie).
- Geen venster, geen Pro, geen prijs, geen winkellink om te kopen (regels 6.1 en 6.3 gaan over kopen en reclame). De tekstregel van 0.1.9 ("Enjoying Click Joints? ...") is weg.
- Schermen (GEZIEN, buiten de repo): `C:\Users\thijs\Projects\dortus-uitgaven\click-joints-0.1.11\paneel-5.3.0-na-good-fit.png`, `paneel-4.2.23-na-good-fit.png`, `paneel-5.3.0-na-kruisje.png`.

## 1. De zips
| | Extensions-zip | Direct-zip |
|---|---|---|
| Bestand | `click_joints-0.1.11.zip` | `click_joints_direct-0.1.11.zip` |
| Klaargezet (buiten de repo) | `C:\Users\thijs\Projects\dortus-uitgaven\click-joints-0.1.11\` | zelfde map |
| Bestanden | 21 | 22 |
| Inhoud-hash (sha256 over gesorteerde regels "pad sha256", zelfde manier als 0.1.10) | `26f6e3a1a8f63f2f5bcc80ee869b17e89fd68c82851998975910e2d9837bda44` | `add71013d668ad057a90d1966de25ea255ae78d014ab0a4352458f8979902420` |
| zip-sha256 | `6213fb5b9f9ebec46b9cff6369d4e6ad45d2c60c99843e833c9aa61cc09a2047` | `2e200101a0e6fc22cde074be69f8698674554099647abac395d67e6300bd077d` |
| Waar naartoe | extensions.blender.org (tag-route) | dortus.com, Gumroad gratis, itch gratis, BOOTH gratis, Printables, Superhive Free |
| Pro-knoppen | geen (regels 6.1 en 6.3) | drie op slot plus "Get Pro", zoals 0.1.10; beoordeelknop was hier al |

Gebouwd uit de git-inhoud (LF) met `e2e/maak_zip.sh gratis` en `direct`; beide `blender --command extension validate` geslaagd (GEZIEN, 4.2.23). Verschil met de 0.1.10-extensions-zip, bestand voor bestand (GEZIEN): alleen `meld.py` en `blender_manifest.toml` (versie 0.1.11). De uitgave-workflow bouwt zelf opnieuw uit de tag; de inhoud-hash moet dan gelijk zijn. `click-joints-uitgave.yml` staat in dezelfde commit als deze kaart op 0.1.11 (zip `uitgave/click_joints-0.1.11.zip`, gelijk aan die in dortus-uitgaven). De tag `click-joints-v0.1.11` zet de hoofdchat op die commit.

Voor de direct-zip verandert voor de gebruiker niets (die had de knop al sinds 0.1.9); alleen het versienummer. Vervangen mag, hoeft niet.

## 2. extensions.blender.org
Via de tag `click-joints-v0.1.11` (skill `uitbrengen`). Notes uit de sectie 0.1.11 van `CHANGELOG.md` (één regel, onder 1024 tekens):
```
After your first joint with a Good fit, a small "Rate Click Joints" button at the bottom of the panel opens the reviews on Blender Extensions. No pop-up. Click it or the X and it stays away, also in other files.
```

## 3. De andere plekken (alleen als de hoofdchat dat wil, direct-zip)
- dortus.com `click-joints/click-joints-free.zip`, Gumroad gratis, itch gratis, BOOTH gratis, Printables, Superhive Free: oude zip vervangen, versieregel `0.1.11`. Geen andere tekst aanraken, kopers niet mailen.

## Tests (GEZIEN, lokaal Windows)
- Echte installatie van de extensions-zip in 4.2.23 en 5.3.0, Place joint op een testpop (Good fit, geen export): `vraag_beoordeling` True, knop zichtbaar (schermen hierboven); na het kruisje weg en merkje geschreven.
- `e2e/toetsen_paneel.py` (vanuit `test_betaald.py`): nieuwe stappen "beoordelen gratis: ..." (knop na Good fit zonder export, via `click_joints.beoordeel`, geen Pro of winkel, weg na het kruisje) OK in 4.2.23 en 5.3.0.
- Lokaal Windows falen in `test_betaald.py` alleen stappen die niets met deze knop te maken hebben en die op Windows niet kunnen: `vang` in `toetsen_teksten.py` (ctypes-libc, Linux), het Knight-bestand dat alleen in CI staat, en een tijdgrens van 10 s (10,1 s met twee Blenders tegelijk). De CI-e2e (Linux) is de maat.
- `e2e/test_direct.py` op de direct-zip: 0 FOUT in 4.2.23 en 5.3.0. `e2e/toets_zips.py` (nieuwe sha's) en `e2e/toets_direct_zip.py`: 0 FOUT.

**Niet beweren:** dat er al reviews zijn, dat het meer downloads geeft, "print tested", AI. Gebruikers niet mailen.
