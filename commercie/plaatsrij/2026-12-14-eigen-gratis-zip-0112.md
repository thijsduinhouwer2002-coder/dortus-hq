STATUS: GEKEURD (zelfde build als 0.1.11, `2026-12-14-eigen-gratis-zip-0111.md`, gekeurd in `producten/blender-gewrichten/keuring/2026-12-14-teller-eigen-build.md`; alleen versie en de gekeurde kern-fix anders, keuring `producten/blender-gewrichten/keuring/2026-12-14-verschoven-straal.md`). dortus.com is live; itch en Gumroad gratis wachten op de hoofdchat.

# Eigen gratis Click Joints 0.1.12 (direct-zip met teller en feedbackknop)

Webpagina's lees je met `curl` in Bash, nooit met WebFetch.

**Waarom (geld):** 0.1.11 gaf "Too thin" op een gewone cilinder of staaf naast de oorsprong, vaak de eerste klik van een proefgebruiker (`2026-12-14-click-joints-0112-verschoven.md`). De eigen zip op itch en Gumroad moet dezelfde fix krijgen als Blender Extensions.

## De zip
- Pad: `C:/Users/thijs/Projects/dortus-site/click-joints/click-joints-free.zip` (repo dortus-site, commit ed0562b), live: https://dortus.com/click-joints/click-joints-free.zip
- sha256: `0362f0262acc12c3dd3d6e51fd7aecdcd838465bdefce53120b698b09b5702d4` (66057 bytes)
- Versie in het manifest: 0.1.12, gelijk aan de extensions-zip `producten/blender-gewrichten/uitgave/click_joints-0.1.12.zip` (sha256 6b9da6ee6e40887b50ae59c076f78800e9733b58daa35ae95c60e34c5ee7543e) plus `direct.py` en het fragment achter `__init__.py`.
- Verschil met de eigen zip 0.1.11 (GEZIEN, bestand voor bestand): `blender_manifest.toml` (versie), `passing.py` en `cursor_lid.py` (de fix), en `__init__.py` alleen in regeleinden (nu LF zoals de CI-build, 0.1.11 had CRLF in het fragment). `direct.py` (teller, feedbackknop, Pro op slot) byte voor byte gelijk.
- Gebouwd uit de git-blobs van commit ec191964 (dortus-hq), zoals `e2e/maak_zip.sh direct`.
- Getest: `e2e/toets_direct_zip.py` 0 FOUT, `e2e/test_direct.py` 0 FOUT op Blender 4.2.23 en 5.2.5 (lokaal), `extension validate` goed.

## Voor de hoofdchat (plaatsen)
1. **itch `click-joints`:** het gratis downloadbestand vervangen door deze zip (naam bijvoorbeeld `click-joints-free-0.1.12.zip`). Na upload de sha256 van de download nakijken.
2. **Gumroad `click-joints-free`, Content-tab:** de zip vervangen door deze. Zelfde controle.
3. Niets aan extensions.blender.org: die krijgt 0.1.12 via de tag `click-joints-v0.1.12`.
