# V19 · Japanse hulppagina en uitleg over benen · do 24 dec 2026 · CONCEPT, eerst keuren
**Uitslag:** `v19-ja-hulp.patch` past schoon op c6f3078 (nu live, met curl vergeleken). Niets geplaatst of gecommit.
**Wat erin zit**
- **`/ja/click-joints/free/`** (nieuw): de Engelse pagina van nu, dus met de drie knoppen, negen stappen, hulp bij vastlopen, gewrichtencheck en broeken. Uit D57 en D89 bleef staan wat klopt. Extra voor Japan: installeren via Blender of BOOTH, en een regel "toets doet niets? zet de Japanse invoer uit" (uit kennis, niet getest).
- **`/ja/click-joints/vroid/#legs`** (nieuw blok in stap 5) met een verwijzing in stap 1.
- **Links:** hreflang en taalknop heen en terug, sitemap en `llms.txt`. Vanaf de Japanse check, `/ja/avatar/`, de docs en de VRoid-gids nu naar het Japans. In de uitslag van de check gaat "gratis" naar deze pagina in plaats van BOOTH; onderaan blijft BOOTH staan.
- **Menunamen** Japans met Engels erachter, opgezocht in de taalbestanden van Blender 4.2.23 en 5.3.0 en daar gelijk. Knoppen van Click Joints blijven Engels, behalve Bend (ベンド) en Export STL (STLをエクスポート).

**Per versie**
- Klopt nu voor 0.1.14 en blijft waar na de uitgave: stap 6 (Exploded view uit) mag altijd, en "0.1.14以前" staat alleen bij de hulp voor de tweede knie.
- Op 29 dec, na `d47-wissel.py site1`, deze regel (Engels krijgt hem vanzelf). Getest op een kopie; `site1` liep daar goed:
`sed -i 's#が、元の位置に戻ります。</li>#が、元の位置に戻ります。無料版0.1.15以降は、オンのままでも大丈夫です。</li>#' ja/click-joints/free/index.html`

**Getoetst (GEZIEN):** `d57-controle.py links`: 176 pagina's, 5.676 links, 0 fouten. `test-ja.js`: alles goed. D45 en beide partnerpatches passen er nog op.
**Niet gedaan:** niet in een browser gezien, niet door een moedertaalspreker gelezen.
**Let op:** gebruik `d57-japans.patch`, de D74-versie en `d89-ja-gratis-na-japans.patch` niet meer. `d57-gidsen.patch` past niet meer en moet opnieuw; `d57-plaats.sh` met `japans` of `gidsen` stopt dus.

**De drie nieuwstips**
| Tip | Wanneer |
|---|---|
| Real Sound | **Zodra de patch live is**, met de tekst hieronder (nieuw, nog keuren). Rubriek is elke dinsdag. reCAPTCHA: Thijs |
| 窓の杜 | Wacht op 0.1.15 op Blender Extensions; tekst uit D60, 7 jan |
| メタカル | Wacht ook op 0.1.15; tekst uit D60, 14 jan |

Real Sound: bericht 8 uit `v3-berichten.md`, met vier wijzigingen. Titel: `【情報提供】ズボン姿のVRoidアバター1体で、関節が3か所から7か所に。Blenderで先に脚を開く手順を公開`. Weg: `手順のページは英語です。` en de beeldregel (toont een rok). Link: `https://dortus.com/ja/click-joints/vroid/?utm_source=realsound&utm_medium=nieuws&utm_campaign=broek#legs`
