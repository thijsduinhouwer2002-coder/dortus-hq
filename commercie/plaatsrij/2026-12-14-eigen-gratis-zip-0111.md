STATUS: GEKEURD (keuring producten/blender-gewrichten/keuring/2026-12-14-teller-eigen-build.md, akkoord ja, kan-punten 1 tot 3 verwerkt). dortus.com is al live; itch en Gumroad gratis wachten op de hoofdchat.

# Eigen gratis Click Joints 0.1.11 (direct-zip met teller en feedbackknop)

Webpagina's lees je met `curl` in Bash, nooit met WebFetch.

**Waarom (geld):** gekozen ideeën 1 en 2 uit `producten/blender-gewrichten/gratis-tegen-pro-2026-12-14.md`. De eigen build toont de Pro-dromen in Blender; Extensions mag dat niet (regels 6.1, 6.3). Nieuw in deze build: na het derde gewricht met de hand "3 joints placed by hand. Pro reads your character's rig and places the joints it can in one click." boven "Get Pro" (`utm_source=free-addon&utm_content=teller`), en na de eerste export "Did you get a print? Tell us (opens browser)" naar `dortus.com/click-joints/feedback/?utm_source=free-addon-feedback`.

## De zip
- Pad: `C:/Users/thijs/Projects/dortus-site/click-joints/click-joints-free.zip` (repo dortus-site), ook live: https://dortus.com/click-joints/click-joints-free.zip
- Versie in het manifest: 0.1.11 (gelijk aan Blender Extensions; kern byte voor byte gelijk aan de uitgebrachte extensions-zip, sha256 6213fb5b9f9ebec46b9cff6369d4e6ad45d2c60c99843e833c9aa61cc09a2047).
- sha256 eigen zip: `fd2c2a9c5fe9d8df4e64c42efd6417875e31706bcacee78e52b674395c94f900`
- Getest: `e2e/toets_direct_zip.py` 0 FOUT, `e2e/test_direct.py` 0 FOUT op Blender 4.2.23 en 5.3.0 (drie gewrichten, regel na het derde, export 6 STL, feedbackknop na export).

## Voor de hoofdchat (plaatsen)
1. **itch `click-joints`:** het gratis downloadbestand vervangen door deze zip (naam bijvoorbeeld `click-joints-free-0.1.11.zip`). Na upload de sha256 van de download nakijken.
2. **Gumroad `click-joints-free`, Content-tab:** de zip vervangen door deze. Zelfde controle.
3. Niets aan extensions.blender.org: die build blijft de uitgebrachte 0.1.11.

## Meten
`meters/LEESMIJ.md`, kopje "Eigen gratis zip en teller in de eigen build".
