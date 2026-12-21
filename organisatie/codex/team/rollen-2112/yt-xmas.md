# Superhive-kerstregel op dortus.com/yt/ (rol 2 Kooproute)

Gemaakt ma 21 dec 13:13 NL (date -u 12:13 plus 1 uur). Niets live gezet, niets gecommit. In dortus-site alleen `--check` gedraaid.
Patch: `organisatie/codex/team/rollen-2112/yt-xmas.patch` (`yt/index.html`: 1 regel erbij, niets weg).

## Live tegen bron: NIET gelijk
- Verse kopie: `curl -sL https://dortus.com/yt/`, 200, 6789 bytes, 21 dec 12:1x UTC, 0 CR.
- `dortus-site/yt/index.html` heeft een ongecommitte wijziging van iemand anders (`git status`: ` M yt/index.html`). Die zet `&amp;utm_campaign=sample_joint` achter beide Gumroad-links (r44 en r72). Dat is het enige verschil met live.
- Die wijziging heb ik niet aangeraakt. De patch raakt r44 en r72 niet, ook niet als context: hij past op live en op de bron.

## Plek
In de hero, direct onder `<p class="small vat-note">Pro: price excl. tax; ...</p>` (r48). Dat is net onder de koopknoppen (Gumroad $19, mail, gratis versie) en boven de afbeelding.

## Oud
Na r48 komt meteen `        <figure class="frame enter enter-3" ...>`.

## Nieuw (r49)
```
        <p class="small sale-xmas">Christmas sale, Superhive only: Click Joints Pro is 30% off, Dec 22 to Dec 26. <a href="https://superhivemarket.com/products/click-joints-pro?utm_source=youtube&amp;utm_medium=short&amp;utm_campaign=superhive-xmas-30&amp;utm_content=yt-note" data-umami-event="koop-superhive-pro" data-umami-event-pagina="yt" data-umami-event-plek="xmas-30">See it on Superhive</a></p>
```
- De tekst is gelijk aan de goedgekeurde regel in `superhive-banner.patch`. De stijl is hier `small`, zoals de vat-note eronder, omdat deze pagina geen klasse `note` heeft.
- "Superhive only": de Gumroad-knop "Get Click Joints Pro, $19" en "Personal license $19 once" blijven kloppen. Op deze pagina zegt geen knop "$19 op Superhive", dus geen knop aangepast.
- Er staat geen bedrag in en geen uur (zie `superhive-actie.md` §0 en §1).
- Meting: `utm_source=youtube`, `utm_medium=short`, `utm_campaign=superhive-xmas-30`, `utm_content=yt-note`. Umami `koop-superhive-pro` met `pagina=yt` en de plek `xmas-30`. Omdat `pagina` verschilt, is dit apart te tellen van de dortus-regel.

## Controle
- Losse git-map met `core.autocrlf=false` en de verse kopie als `yt/index.html`: `git apply --check -v` geeft "Checking patch yt/index.html..." zonder fout. Toegepast, daarna `git apply -R --check`: zonder fout.
- In `dortus-site` (met de wijziging van de ander erin): `git -c core.autocrlf=false apply --check`: zonder fout.
- Na het plaatsen: `curl -sL https://dortus.com/yt/` geeft `grep -c 'superhive-xmas-30'` 1.

## Wanneer live
Alleen na de controle van di 22 dec 00:30 NL, als `on_sale` true is GEZIEN op Superhive. Samen met `superhive-banner.patch`.

## Terugdraaien
- **Wie:** de hoofdchat.
- **Wanneer:** zo 27 dec 07:00 NL, met een wekker. Eerder, en meteen, als de actie niet aangaat of stopt.
- **Hoe:** in `dortus-site`: `git -c core.autocrlf=false apply -R <pad>/yt-xmas.patch`, daarna live zetten.
- **Controle:** `curl -sL https://dortus.com/yt/` geeft `grep -c 'superhive-xmas-30'` 0 en `grep -c 'Christmas sale'` 0.
- Eén regel in geplaatst.md.
