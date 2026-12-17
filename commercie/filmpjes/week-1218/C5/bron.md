# C5: bron en controle (shorts reeks C, week 18 dec 2026), versie 17 dec in de studio (zelfde scène als C7)

Video: `c5.mp4`, GEZIEN 13,50 s, 1080x1920, 30 bps, stem Kokoro am_michael, geen muziek.
Titel: Her Neck Can't Be a Hinge: the Ball Joint on This 30 cm VRoid Figure, in Blender

| Tijd | Zin | Beeld |
|---|---|---|
| 0.00 s | A neck can't be a hinge. | s5draai 0-1,6 s: hele figuur op de sokkel, camera draait vanaf beeld 1, hoofd kantelt |
| 1.48 s | A head tilts, nods and turns. | s5draai 1,6-4,2 s: camera naar het hoofd, kantelen, knikken, draaien |
| 3.75 s | So the neck gets a ball joint. | s5los 0-1,7 s: hoofd gaat van de kogel omhoog uit beeld |
| 5.57 s | The ball sits on top of the neck. | s5los 1,6-3,2 s: camera draait om de kogel op de nek |
| 7.53 s | The socket is inside the head. | s5kom 0-2,6 s: doorsnede, de voorste helft van het hoofd is weg; de kom zakt om de kogel en het hoofd knikt |
| 9.45 s | Back on, and she can look around. | s5terug: heel hoofd terug, kijkt rond, camera van bovenlijf naar hele figuur (geen close-up van de kraag) |
| 11.50 s | All ten parts are in the free kit. | s5delen: de tien delen schuiven uit elkaar op de sokkel, camera draait |

Alleen de actuele kit: de tien STL's uit release printkit-d-30cm (README: Neck · Ball · ±15°). Geen graden in stem, beeld of tekst; het hoofd kantelt in Blender hooguit 13 graden om het middelpunt van de nekkogel. Geen tekst over de kogel heen.

## Feiten en bronnen
- Nek: kogel op de nek (romp-STL), kom in het hoofd (GEZIEN in de STL's; middelpunt kogel gemeten met een bolfit, straal 4,5 mm, `render-kit.json`).
- "Een hoofd kantelt, knikt en draait" is uitleg, geen meting. Het hoofd wordt in Blender om de kogel gedraaid; geen claim over hoe ver het geprint draait.
- De kit is gratis ($0+) op Gumroad (`producten/blender-gewrichten/winkel/plak-gratis-avatarkit.md`, slug free-vroid-figure).
- Niet geprint door ons; geen uitspraak dat iets klikt.

## Beeld
EEVEE-render in Blender 5.3.0 in de studioscène van C7: `c-bron/render_kit.py` scene kit met STUDIO=1 GLAD=1 SECTIE=2 (schaduw, sokkel op een groene snijmat, donkere wand, gladde schaduw op hoek; de doorsnede is een boolean van het hoofd in Blender, het snijvlak lichter geel), clips s5draai, s5los, s5kom, s5terug, s5delen; `c-bron/kit_mp4.py`. Montage: `c-bron/maak_c.py` met `c-bron/plan-C5-studio.json`. Contactblad 4 bps: `contactblad-studio.jpg`. De kleuren en de sokkel zitten niet in de printbestanden. Geen AI-beeld.
Avatar: VRoid AvatarSample_D (CC0).
