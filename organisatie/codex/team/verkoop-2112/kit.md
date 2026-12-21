# PRO-2112-A: lokale variant gratis kit

Patch: `organisatie/codex/team/verkoop-2112/kit.patch` (paden a/avatar/free-kit/index.html en b/avatar/free-kit/index.html). Niets geplaatst, niets live gewijzigd, geen checkout.

Basis: verse curl van https://dortus.com/avatar/free-kit/ op ma 21 dec 2026 10:39 UTC (11:39 NL), 106 regels, sha256 `da05ce3a92a5859ae32d36a8dd633603ad871229ac21b02236b282a6c897352e`. Live staat nog de oude tekst: geen van de drie Codex-patches is toegepast.

## 1. Toepasbaar op een verse kopie

In een nieuwe lege map buiten de repo, met een tweede verse curl (zelfde sha256):

```
git apply --check -v kit.patch   -> Checking patch avatar/free-kit/index.html...  check=0
git apply kit.patch              -> apply=0
```

Resultaat is byte voor byte gelijk aan de lokaal gebouwde variant (`cmp`, met `core.autocrlf=false`; deze HP staat op autocrlf=true en maakt anders CRLF van het bestand, dat is alleen de regeleinde-instelling van git, geen verschil in inhoud).

## 2. Terugdraaien

```
git apply -R --check kit.patch   -> terug=0
git apply -R kit.patch           -> sha256 da05ce3a...352e, gelijk aan live
```

## 3. De vier licentielinks na de patch

Gecontroleerd met dezelfde `keuze()` als `organisatie/codex/samenwerking/groei/toets_licentiekeuze.py`, tegen de live Gumroad-opties van click-joints-pro (gelezen 21 dec: Personal `1mHrvgaPRTHFGYM4QWZSCA==` +0, Studio `Lzd8uGgbNKd3Wcu8rV1RBQ==` +3000 cent, Supporter uitverkocht). Bestemming van alle vier: `https://duinhouwer8.gumroad.com/l/click-joints-pro`.

| Regel | Event | Plek | Exacte URL (href na unescape) | Kiest |
|---|---|---|---|---|
| 55 | koop-gumroad-pro | onder-download | https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=dortus-free-kit-top&utm_medium=conversie&utm_campaign=gratis-kit-d&option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D | Personal |
| 55 | koop-gumroad-studio | onder-download | https://duinhouwer8.gumroad.com/l/click-joints-pro?option=Lzd8uGgbNKd3Wcu8rV1RBQ%3D%3D&utm_source=dortus-free-kit-top&utm_medium=conversie&utm_campaign=gratis-kit-d&utm_content=studio | Studio (commercial licence, up to 5 people) |
| 88 | koop-gumroad-pro | geen | https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=dortus-free-kit&utm_medium=free-kit&utm_campaign=gratis-kit-d&option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D | Personal |
| 89 | koop-gumroad-studio | geen | https://duinhouwer8.gumroad.com/l/click-joints-pro?option=Lzd8uGgbNKd3Wcu8rV1RBQ%3D%3D&utm_source=dortus-free-kit&utm_medium=free-kit&utm_campaign=gratis-kit-d&utm_content=studio | Studio (commercial licence, up to 5 people) |

Uitslag: 4 links, 0 fout. Op de live pagina nu: 3 links, waarvan 2 zonder voorkeuze (regel 55 en 88 kiezen niets). Regel 89 blijft ongewijzigd.

## 4. De diff kort

Twee regels, verder niets.

- **Regel 55 (onder de downloadknop), de botsing.** kit-opties en kit-studio veranderen allebei deze regel (optie Personal, extra Studio-link), kit-belofte niet, maar de tekst zelf beloofde nog "all 9 joints" en "Pro tells you why". Opgelost in één regel: de droom eerst ("Want this figure of your own avatar?"), dan het feit over deze kit ("placed the 9 joints of this kit with one button"), dan de eerlijke beperking uit kit-belofte en de docs-patch ("Results vary by model: some joints may be skipped, so check every joint, even if you see no warning"). Daarna de keuze uit kit-studio: Pro Personal ($19, optie Personal) en "Selling prints? Studio ($49)" met de Studio-optie, plus de beginnersgids-link ongewijzigd.
- **Regel 88 (licentielijst), de botsing.** kit-belofte verandert de tekst, kit-opties de link op dezelfde regel. Samengevoegd: tekst uit kit-belofte ("make your own figures for personal use. Figure from rig placed nine joints on this sample. Results vary by model.") en de link uit kit-opties met `&option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D` achteraan.

Ongewijzigd en nagekeken: downloadknop (`download-gratis-kit`, zelfde GitHub-zip), beginnersgids (`/click-joints/docs/#first-figure`, `beginnersgids`), alle overige hrefs (diff leeg), alle utm-waarden en data-umami-attributen. Telling events voor en na: alleen `koop-gumroad-studio` gaat van 1 naar 2 (de nieuwe Studio-link naast Personal). Geen garantie van negen gewrichten voor de klant, geen belofte van meldingen, geen "we printed it", geen "it clicks". `check.py` op de patch: OK.

Open: keuring van de tekst (kit-belofte-regel en Studio-zin) en plaatsing door de hoofdchat.
