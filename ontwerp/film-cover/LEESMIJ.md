# Film als eerste cover op Gumroad (#1115, Beeldmaker, 7 dec 2026)

Waarom: Gumroad laat een film als cover toe; wij hebben er geen, CatPin 6 van 8 (bord, Voorrang hoofdchat 7 dec 20:40). Een stille lus op plek 1 laat in een paar tellen zien wat de add-on doet.

## Beelden
| Bestand | Wat |
|---|---|
| `beelden/pro-cover-lus-1920x1080.mp4` | Click Joints Pro, 12,8 s, 30 bps, H.264, geen geluid, ±1,2 MB. Avatar in pose, dan 1 Figure from rig, 2 Check the bend (knie tot de stop, rood voorbij), 3 Pose it. |
| `beelden/pro-cover-eerste-1920x1080.jpg` | eerste beeld van die film (blinde test). |
| `beelden/cuts-cover-lus-1920x1080.mp4` | Click Cuts, 13,1 s, 30 bps, H.264, geen geluid, ±1,1 MB. Paard in stukken, dan 1 Too big? (paard steekt boven het bed uit), 2 Split to fit, 3 Check and export (alles groen, uit elkaar). |
| `beelden/cuts-cover-eerste-1920x1080.jpg` | eerste beeld van die film (blinde test). |

Links de kop en drie stappen, de stap die je ziet licht geel op. Rechts alleen het 3D-venster van Blender. Kop Pro: "Your avatar as a poseable figure." Kop Click Cuts: "Too big to print? One click." (haak van het geslaagde Gumroad-vierkant). Onderaan: "Real Blender recording, sped up." plus het model met licentie.

## Hoe gemaakt (alles echt, geen nieuwe opname)
- Pro: opname van de Regisseur, release `regisseur-69-proef`, `opname-ruw.mp4` (Blender 5.3, Click Joints Pro 1.2.16, echte muis). Model AvatarSample_D, gratis VRoid-voorbeeldavatar, CC0, https://opengameart.org/content/vroid-studio-cc0-models. Metingen uit `film.json` van die release (GEZIEN): 8 gewrichten, 9 delen, knie stopt op 135,2°, rood tot 150°, pose 0 botsingen.
- Click Cuts: opname van de Regisseur, release `regisseur-32`, `opname-ruw.mp4` (Blender 5.3.0, Click Cuts van main). Model Horse Statue 01, Poly Haven, CC0, https://polyhaven.com/a/horse_statue_01. Uit `film.json` (GEZIEN): paard 520 mm hoog, Split to fit 12 stukken en 51 pennen, Check 13 van 13 groen, Export parts schreef piece_01 tot piece_13.stl plus pennen.
- Versneld (Pro 1,5 en 2 keer, Click Cuts 1,6 tot 3 keer), alleen geknipt, niets bijgekleurd. Rood en groen zijn de kleuren van de add-on zelf.
- Maken: release-bestanden `opname-ruw.mp4` in een map, dan `python3 bron/maak_pro.py <map> beelden` of `python3 bron/maak_cuts.py <map> beelden`. Letters Inter (OFL).

## Blinde test
Sets klaar in `blindtest/film-cover-pro.json` en `blindtest/film-cover-cuts.json` (eerste beeld tegen onze huidige eerste cover op Gumroad plus twee concurrenten). Nog NIET gedraaid: Gemini gaf vandaag de hele middag HTTP 429 (zie #1022). Ze staan bewust buiten `organisatie/blindtest/sets/`, want een push daar start meteen een run die nu alleen tegoed kost. Volgende Beeldmaker-run na 09:00: kopieer ze naar `organisatie/blindtest/sets/` en push, één tegelijk.

## Plakkaart voor de hoofdchat (pas na Daans ja)
- Pro: https://duinhouwer8.gumroad.com/l/click-joints-pro , Edit product > Cover > upload `pro-cover-lus-1920x1080.mp4`, sleep hem naar plek 1. De huidige eerste cover blijft daarna op plek 2.
- Click Cuts: https://duinhouwer8.gumroad.com/l/click-cuts , zelfde stappen met `cuts-cover-lus-1920x1080.mp4`.
- Niet zelf gecontroleerd: of Gumroad een mp4 direct als cover aanneemt of alleen een YouTube- of Vimeo-link (GOK: upload werkt, de hoofdchat zag het bij CatPin). Werkt upload niet, dan de film als niet-openbare YouTube-video en die link als cover; dat is plaatsen, dus aan de hoofdchat.
- Controle na plaatsen met curl: in de pagina moet bij de eerste cover `"type":"video"` (of oembed) staan in plaats van `"type":"image"`.
