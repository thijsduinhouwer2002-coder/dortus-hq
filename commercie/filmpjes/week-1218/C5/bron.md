# C5: bron en controle (shorts reeks C, week 18 dec 2026), versie 17 dec in de huisstijl

Video: `c5.mp4`, GEZIEN 11,53 s, 1080x1920, 30 bps, stem Kokoro am_michael, geen muziek.
Titel: Her Neck Can't Be a Hinge: the Ball Joint on This 30 cm VRoid Figure, in Blender

| Tijd | Zin | Beeld |
|---|---|---|
| 0.00 s | A neck can't be a hinge. | k-kantel 0,0-1,5 s: hoofd kantelt opzij |
| 1.48 s | A head tilts, nods and turns. | k-kantel 1,5-3,7 s: opzij, knikken, draaien |
| 3.75 s | So the neck gets a ball joint. | k-nekuit 0,1-1,9 s: hoofd gaat omhoog, kogel komt vrij |
| 5.57 s | The ball sits on top of the neck. | k-nekuit 2,25-3,4 s: kogel op de nek van dichtbij |
| 7.53 s | The socket is inside the head. | k-nekuit 4,1-5,15 s: kom onder in het hoofd (crop) |
| 9.45 s | Back on, and she can look around. | k-nekuit 6,2-9,6 s: hoofd terug, kijkt rond |

## Wat er anders is dan de vorige versie (Codex hield die tegen)
- Alleen de actuele kit: de tien STL's uit release printkit-d-30cm (lokaal `dortus-lokaal/printkit-d-30cm-2026-12-16`, README: Neck · Ball · ±15°). Geen nek.mp4, geen d-figuur, geen Pro-labels in beeld.
- Geen graden in stem, beeld of teksten. In de opname kantelt het hoofd hooguit 13 graden om het middelpunt van de nekkogel (binnen de ±15 uit de README).
- Kraag- en haarranden: de camera blijft van voren of boven bij het optillen, de kom is uitgesneden zonder de rafelige kraagrand.

## Feiten en bronnen
- Nek: kogel op de nek (romp-STL), kom in het hoofd (GEZIEN in de STL's; middelpunt kogel gemeten met een bolfit, straal 4,5 mm, `render-kit.json`).
- "Een hoofd kantelt, knikt en draait" is uitleg, geen meting. Het hoofd wordt in Blender om de kogel gedraaid; geen claim over hoe ver het geprint draait.
- De kit is gratis ($0+) op Gumroad (`producten/blender-gewrichten/winkel/plak-gratis-avatarkit.md`, slug free-vroid-figure).
- Niet geprint door ons; geen uitspraak dat iets klikt.

## Beeld
Workbench-render in Blender 5.3.0 (matcap basic_side, elk deel een eigen filamentkleur, sokkel, doorzichtig) op de paarse gradiënt: `c-bron/render_kit.py` (scene kit, clips kantel en nekuit), `c-bron/kit_mp4.py`. Montage: `c-bron/maak_c.py` met `c-bron/plan-C5-kit.json`. Geen AI-beeld.
Avatar: VRoid AvatarSample_D (CC0).
