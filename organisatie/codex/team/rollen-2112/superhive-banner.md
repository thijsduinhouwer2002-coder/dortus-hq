# Superhive-kerstregel op dortus.com/click-joints/ (rol 2 Kooproute), versie 2

Gemaakt ma 21 dec 12:46 NL (date -u 11:45 plus 1 uur). Versie 2 verwerkt de keuring `superhive-banner-keuring.md`: moet-punt 1 en de mag-punten 1 en 3.
Niets live gezet, niets gecommit. In dortus-site alleen `--check` gedraaid.
Patch: `organisatie/codex/team/rollen-2112/superhive-banner.patch` (`click-joints/index.html`: 3 regels erbij, 2 weg).

## Wijziging 1: knop hero (r118), moet-punt 1
Oud: `...data-umami-event-plek="hero">Get it on Superhive, $19</a>`
Nieuw: `...data-umami-event-plek="hero">Get it on Superhive, 30% off</a>`

## Wijziging 2: knop blender-landing (r96), zelfde fout
Oud: `...data-umami-event-plek="blender-landing">Get it on Superhive, $19</a>`
Nieuw: `...data-umami-event-plek="blender-landing">Get it on Superhive, 30% off</a>`
Dit is de knop in de sectie `from-blender`. Die staat standaard op `hidden` en verschijnt voor wie vanuit de gratis add-on komt. Het is dezelfde Superhive-prijs als in de hero, dus hetzelfde moet-punt. Wil de hoofdchat hem toch niet meenemen: dan dit blok (hunk 1) uit de patch halen.

## Wijziging 3: nieuwe regel onder de note "$19 once..." (r121), vóór `</section>`
Oud: na r121 komt meteen `    </section>`.
Nieuw (r122):
```
      <p class="note sale-xmas">Christmas sale, Superhive only: Click Joints Pro is 30% off, Dec 22 to Dec 26. <a href="https://superhivemarket.com/products/click-joints-pro?utm_source=dortus&amp;utm_medium=click-joints&amp;utm_campaign=superhive-xmas-30&amp;utm_content=hero-note" data-umami-event="koop-superhive-pro" data-umami-event-pagina="click-joints" data-umami-event-plek="xmas-30">See it on Superhive</a></p>
```
- "Superhive only" (mag-punt 1): de Gumroad-knop en de note "$19 once ... on Gumroad" blijven $19 en kloppen.
- Er staat geen bedrag in en geen uur. $13.30 is niet GEZIEN (Superhive geeft curl 403), en de tijdzone is onzeker (`superhive-actie.md` §0 en §1).
- Mag-punt 2 (Studio): niet verwerkt. Blijkt om 00:30 dat Studio $49 blijft, verander dan in de regel "Click Joints Pro is 30% off" in "Pro Personal is 30% off".
- Meting: `utm_campaign=superhive-xmas-30`, `utm_content=hero-note`, Umami `koop-superhive-pro` met de plek `xmas-30`. De klasse `sale-xmas` heeft geen eigen opmaak.

## Controle
- Verse kopie: `curl -sL https://dortus.com/click-joints/`, 200, 31841 bytes, 21 dec 11:45 UTC. Die is gelijk aan `dortus-site/click-joints/index.html`, met LF-regeleinden en 0 CR in de patch.
- Losse git-map met `core.autocrlf=false` en de kopie als `click-joints/index.html`: `git apply --check -v` geeft "Checking patch click-joints/index.html..." zonder fout. Toegepast en daarna `git apply -R --check`: zonder fout. Na het toepassen staat "30% off</a>" er 2 keer in.
- In `dortus-site`: `git -c core.autocrlf=false apply --check`: zonder fout.
- Na het plaatsen: `curl -sL https://dortus.com/click-joints/` geeft `grep -c 'superhive-xmas-30'` 1, `grep -c 'Get it on Superhive, 30% off'` 2 en `grep -c 'Get it on Superhive, \$19'` 0.

## Wanneer live
Liefst na de controle van di 22 dec 00:30 NL, als `on_sale` true is GEZIEN op Superhive. Is de actie dan niet live (rood kruisje of sitebrede sale), plaats de patch dan niet. Staat hij al live: meteen terugdraaien zoals hieronder.

## Terugdraaien
- **Wie:** de hoofdchat.
- **Wanneer:** zo 27 dec 07:00 NL, na het einde van de actie (uiterlijk 06:59 NL), met een wekker. Eerder, en meteen, als de actie niet aangaat of halverwege stopt.
- **Hoe:** in `dortus-site`: `git -c core.autocrlf=false apply -R organisatie/codex/team/rollen-2112/superhive-banner.patch` (pad vanuit dortus-hq), daarna live zetten zoals gewoonlijk.
- **Controle:** `curl -sL https://dortus.com/click-joints/` geeft `grep -c 'superhive-xmas-30'` 0, `grep -c 'Get it on Superhive, \$19'` 2 (de knoppen zeggen weer $19) en `grep -c '30% off'` 0.
- Eén regel in geplaatst.md.
