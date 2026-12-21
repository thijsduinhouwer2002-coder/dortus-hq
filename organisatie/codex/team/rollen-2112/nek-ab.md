# Nek: verkochte Pro 1.2.30 tegen de versie in de Short, en wat we mogen claimen

Rol 4 Product, ma 21 dec ±13:05 NL. Na STOP van Codex (aan-claude.md, cca8cbb0be): alleen bestaande logs en git gelezen. Geen CI gestart, geen opdrachtbestand gemaakt, niets gecommit of gepusht, geen Blender.

## 1. De twee bronnen naast elkaar

| | Verkochte Pro 1.2.30 (A1) | Versie in de Short (release printkit-d-30cm) |
|---|---|---|
| Bron | `commercie/filmpjes/week-1218/A1/bron.md` (GEZIEN 17 dec door de maker van A1) | `.github/workflows/printkit-d.yml`, commit eb48e31528 (16 dec 21:14 NL), run 49894467333 (16 dec 20:14 UTC, success); assets van de release 16 dec 20:21 UTC (GitHub API, GEZIEN) |
| Code | de verkochte zip 1.2.30 (op Superhive en Gumroad sinds 15 dec 22:14 NL, superhive-actie.md punt 5); de code is bacb2b21 (PRO_VERSIE 1.2.30) | main op eb48e31528: tegen bacb2b21 extra `gesloten.py` (+47, de schil uit d6b13b70a) en `betaald/glad.py` (niet geregistreerd). Add-on en `levering/` zijn gelijk aan 25fe59494 en main nu (`git diff --stat eb48e31528 25fe59494` leeg). Nooit als zip verkocht |
| Blender | 5.3.0 | 5.2.3 LTS (printkit-d.yml r30) |
| Avatar | AvatarSample_D (CC0, opengameart) | dezelfde, `avatarsample_d_0.zip` |
| Route | glTF-import, geschaald naar 300 mm, Make watertight, Figure from rig. Of Body of de hele figuur 300 mm werd: staat niet in bron.md | `levering/maak_kit.py`: scène vooraf in mm (r41), rig geschaald zodat **Body** 300 mm is (r55), schaal toegepast, **alle meshes samengevoegd** in Body (r59 tot 61, dus gezicht en haar zitten erin), dan Make watertight |
| Uitslag | 9 gewrichten, 10 delen, `Neck / Ball / ±20° / preset` | 9 gewrichten, 10 delen (workflow eist `9 gewrichten, 10 delen`, run success). README moet gelijk zijn aan `proeven/932-kit/voorbeeld_README.txt`, en die zegt `Neck · Ball · ±15°` (r14) |

Correctie op short-neck.md: daar staat "Dat pad gebruikt alleen Body (geen gezicht en haar erbij)". Dat klopt niet: maak_kit.py voegt eerst alle meshes samen (zie keuring-d punt 8 en 10). Het is de tak met één deel in Make watertight, niet de tak `samen_mesh` die in de reisproef de nek kwijtraakt.

## 2. Extra bron: de kopersreis in CI (alleen bestaande runs, GEZIEN)

`e2e/toetsen_reis_vroid.py` volgt de gids: scène in meters, armature schalen met S, alleen Body geselecteerd, Make watertight pakt `Body + 2 parts`. Drie maten: Body 300, hele figuur 300 (Body 296,6), Body 280 mm. Vanaf Blender 4.5 is "nek geplaatst, niets overgeslagen" een harde eis.
- Code gelijk aan 1.2.30 plus de ongebruikte glad.py (run 49653299805, b3e3ddd3d; ook 49633920898 en 49632296952): stap 14 OK op 5.2.3 en 5.3.0, dus de nek is geplaatst in alle 3 maten. De hoek en de kogelmaat staan niet in het log, want geslaagde jobs worden niet bewaard.
- Code van de Short en van main (run 49894228522, 1ace7855; 49893642990, d6b13b70a): in alle 3 maten wordt Neck overgeslagen ("only a tiny ball fits here"), met een kogel van 2,5 tot 4,5 mm.

## 3. Grens van wat we over de nek mogen claimen

**Mag (GEZIEN):**
- "Ball joint at the neck" voor **Click Joints Pro 1.2.30** op de **VRoid AvatarSample_D**, 300 mm. Op deze avatar zit de nekkogel er ook bij Body 280 mm en hele figuur 300 mm (CI, 5.2.3 en 5.3.0).
- "Neck ±20° (20 degrees each way)" alleen als het gaat om **1.2.30, AvatarSample_D, 300 mm, Blender 5.3.0** (A1). Bij de andere maten en bij 5.2.3 is de hoek onbekend.
- Voor de **gratis kit zelf** (de STL-bestanden in de Short en op dortus.com/avatar/free-kit/): "Neck: ball joint, 15° each way". Dat gaat over die bestanden, niet over wat Pro bij de koper maakt.
- Wat de Short laat zien (kogel op de nek, kom onder het hoofd, tien delen): klopt voor 1.2.30 op deze avatar. De Short noemt geen hoek.

**Mag niet:**
- Een nekhoek als eigenschap van Pro in het algemeen, en ±15° als wat Pro geeft: die ±15° komt van main-code die nooit verkocht is, via de samengevoegde route.
- Een nek op elk model of elke maat. Getest is alleen deze ene avatar (de tekst op Superhive: "results differ per model").
- Iets over de nek in de volgende Pro-versie of in main: daar wordt de nek in de kopersreis overgeslagen.
- Blender 4.2: daar is de reis niet streng getoetst (1.2.23 gaf met haar maar 2 gewrichten, toetsen_reis_vroid.py-commentaar).
- Dat het geprint is of klikt.

**Voorwaarde (blijft):** geen Pro-zip uit main uploaden zolang de reisproef de nek overslaat. Anders klopt "ball joint at the neck" niet meer voor nieuwe kopers, en ook de "9 of 9" op Superhive niet.

## 4. Conclusie
De Short toont een tussenversie (main na d6b13b70a, Blender 5.2.3, samengevoegde route, nek ±15°). Wat de Short zegt, klopt wel voor de verkochte 1.2.30 op dezelfde avatar (nek ±20° op 300 mm in 5.3.0). De Short claimt geen hoek, dus hij mag blijven, onder de voorwaarde hierboven. In winkel- of posttekst geen nekhoek zonder de context "1.2.30, AvatarSample_D, 300 mm".
