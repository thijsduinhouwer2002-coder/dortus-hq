# Gumroad: Click Joints Pro thumbnail, profielavatar en profielbanner (di 15 dec 2026)

STATUS: avatar en banner GEPLAATST 15 dec (plus bio en productvolgorde, zelf bekeken); GEKEURD (Daan, 8/8/8, `commercie/plaatsrij/keuring-2026-12-15-gumroad-thumbnail-profiel.md`). Thumbnail: Daan 8/8/8 maar NOG NIET GEKEURD: wacht op de blinde test (set `click-joints-pro-gumroad-thumbnail-droom`, run 49565681942 kreeg geen antwoord van een rechter, staat in `organisatie/blindtest/wachtrij.txt`, draait elk uur op minuut 23). Thumbnail pas plaatsen bij GESLAAGD in `organisatie/blindtest/uitslag/click-joints-pro-gumroad-thumbnail-droom-*.md`.

## Wat de hoofdchat in Gumroad doet
1. **Avatar:** Settings, Profile, Avatar: upload `avatar-1024.png`. Save. Controle: `curl -s https://duinhouwer8.gumroad.com/` toont een nieuwe `avatar_url`.
2. **Banner:** het profiel heeft geen apart bannerveld (DERDEN: broncode antiwork/gumroad, Profile/Layout.tsx: alleen avatar, naam, bio, kleuren). Open het profiel (duinhouwer8.gumroad.com, ingelogd), Edit profile, Add section, kies Text (rich text), voeg `banner-1920x800.jpg` toe als afbeelding, geen kop, zet de sectie bovenaan, boven de producten. Save. Controle met curl: het profiel bevat een `SellerProfileRichTextSection` met een public-files-url.
3. **Thumbnail (alleen na GESLAAGD):** Products, Click Joints Pro, Edit, blok Thumbnail: upload `thumbnail-600x600.jpg` (of de 1200-versie). Save. Controle: in `https://gumroad.com/products/search?query=click+joints+pro` (Accept: application/json) of op het profiel is de `thumbnail_url` van cswvkr niet meer `.../vpho9mknzclkjvrzreyru2933k6u`.
4. Eén regel per stap in `commercie/geplaatst.md`.

## Waarom
Meting van vandaag (`commercie/vindbaar/2026-12-15-plek-en-beelden.md`, actie 1 en 2): de Pro-thumbnail in profiel, Discover en bibliotheek is nog het oude oranje mannequin-beeld zonder label Render, en het profiel duinhouwer8.gumroad.com heeft het standaard gitaar-avatar en verder niets. Elke andere winkel toont al de droom.

## De bestanden (map `commercie/plaatsrij/2026-12-15-gumroad-thumbnail-profiel/`)
| Bestand | Waar | Wat |
|---|---|---|
| `thumbnail-600x600.jpg` (en `thumbnail-1200x1200.jpg`) | Click Joints Pro, Edit, blok Thumbnail | figuur groot op het bureau, "Your avatar. In your hand.", label Render |
| `avatar-1024.png` | Settings, Profile, Avatar | Dortus deur-D (zelfde als `ontwerp/merk/avatar-1024-v2.png`) |
| `banner-1920x800.jpg` | Profiel, bovenste sectie (tekstsectie met afbeelding) | figuur op het bureau, "Blender add-ons for 3D printing your characters", label Render |
| `toets-*.png` | niet uploaden | toetsen op 200 px, 576 px en avatar als cirkel op 64 px |
| `maak.py` | niet uploaden | maakt alles opnieuw uit de ruwe renders (staan bij Thijs) |

Alles is een Blender-render van de VRoid-voorbeeldavatar (CC0) uit Pro 1.2.25, dezelfde render als de goedgekeurde Gumroad-cover en het BOOTH-vierkant. Geen AI.
