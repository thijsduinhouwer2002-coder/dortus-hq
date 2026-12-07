# Film als eerste cover op Gumroad (#1115, Beeldmaker, 7 dec 2026)

Waarom: Gumroad laat een film als cover toe; wij hebben er geen, CatPin 6 van 8 (bord, Voorrang hoofdchat 7 dec 20:40). Een stille lus op plek 1 laat in een paar tellen zien wat de add-on doet.

## Beelden
| Bestand | Wat |
|---|---|
| `beelden/pro-cover-lus-1920x1080.mp4` | Click Joints Pro, 10,65 s, 30 bps, H.264, geen geluid, ±1,1 MB. Figuur van voren in gekleurde printdelen, dan 1 Figure from rig, 2 Check the bend (knie tot de stop, onderbeen rood voorbij), 3 Pose it (licht pas op als de figuur gaat poseren). |
| `beelden/pro-cover-eerste-1920x1080.jpg` | eerste beeld van die film (blinde test). |
| `beelden/cuts-cover-lus-1920x1080.mp4` | Click Cuts, 13,9 s, 30 bps, H.264, geen geluid, ±1,4 MB. 14,1 s. Opent 2,2 s met onze geslaagde Gumroad-cover (zie ronde 4), vloeit dan in de opname: 1 Too big? (paard steekt boven het bed uit), 2 Split to fit, 3 Check and export (alles groen, uit elkaar). |
| `beelden/cuts-cover-eerste-1920x1080.jpg` | eerste beeld van die film (blinde test). |

Links de kop en drie stappen, de stap die je ziet licht geel op. Rechts alleen het 3D-venster van Blender. Kop Pro: "Your avatar as a poseable figure." Kop Click Cuts: "Too big to print? One click." (haak van het geslaagde Gumroad-vierkant). Onderaan: "Real Blender recording, sped up." plus het model met licentie.

## Nakeuring (7 dec 22:45, punten Daan #1117)
- Venster groter: Pro 960 breed (was 700), figuur 1,4 keer zo groot; Click Cuts 1080 breed, paard 1,3 keer zo groot (was 1,04).
- Pro: het rode label "15° past limit" ligt in de opname zelf (Blender) half onder het witte label, zodat er "5°" staat. Dat kunnen we niet eerlijk herstellen, dus stuk 2 is zo uitgesneden dat de labels eronder vallen; het rode onderbeen laat de stop zien. "Right hip 0-60°" staat nu heel in beeld.
- Pro: stap 3 licht pas op vanaf 19,2 s in de opname, als de figuur begint te poseren.
- Kan (losse delen van dichtbij): niet gedaan, er is geen opname met de delen los.

## Ronde 3 Click Cuts (7 dec 23:45, blinde test 22:46 niet geslaagd: rauwe viewport, te veel tekst, bedkader niet te zien)
- Nieuw eerste beeld en eerste 2 s van de lus: één kop "Too big to print? One click." en twee vakken uit dezelfde echte opname. Links (12,0 s): grijs paard, 520 mm hoog, ver boven het oranje bedkader, "Before: sticks out of the bed". Rechts (96,0 s): Check alles groen, Exploded view, 13 delen en de pennen, "After: 13 parts that fit, pins added". Alleen uitgesneden en geschaald, zonder vervorming.
- Geen stappenlijst meer op het eerste beeld; de drie stappen komen pas daarna in de film.

## Ronde 4 Click Cuts (8 dec 00:00): opent met de geslaagde cover
- Het voor/na-bord van ronde 3 haalde in de blinde test ook 2,5 (Gemini, `organisatie/blindtest/uitslag/film-cover-cuts-2026-12-07-2351.md`): beide rondes won onze eigen Gumroad-cover. Die cover is hetzelfde idee (paard boven het bed, dan de delen) als render, met drie regels.
- Daarom opent de film nu 2,2 s met precies dat beeld (`ontwerp/cuts-hoofdbeeld/beelden/paard-1920x1080.jpg`, render via de echte Split to fit, blinde test GESLAAGD 25 nov: `organisatie/blindtest/uitslag/click-cuts-hoofdbeeld-2026-11-25-0059.md`), en vloeit in 0,3 s in de echte opname. Het eerste beeld van de film is dus gelijk aan het geslaagde beeld (pixelverschil 0,7 van 255, alleen jpg-ruis, GEZIEN). Geen nieuwe blinde test nodig: het zou ons beeld tegen zichzelf testen.
- Let op: de cover zegt "12 parts, 48 pins" (render van 25 nov), de opname daarna eindigt op 13 delen en 51 pennen (andere run, ook een Draw cut). Beide kloppen voor hun eigen run; de cover zegt niet dat het dezelfde is.

## Hoe gemaakt (alles echt, geen nieuwe opname)
- Pro: opname van de Regisseur, release `regisseur-69-proef`, `opname-ruw.mp4` (Blender 5.3, Click Joints Pro 1.2.16, echte muis). Model AvatarSample_D, gratis VRoid-voorbeeldavatar, CC0, https://opengameart.org/content/vroid-studio-cc0-models. Metingen uit `film.json` van die release (GEZIEN): 8 gewrichten, 9 delen, knie stopt op 135,2°, rood tot 150°, pose 0 botsingen.
- Click Cuts: opname van de Regisseur, release `regisseur-32`, `opname-ruw.mp4` (Blender 5.3.0, Click Cuts van main). Model Horse Statue 01, Poly Haven, CC0, https://polyhaven.com/a/horse_statue_01. Uit `film.json` (GEZIEN): paard 520 mm hoog, Split to fit 12 stukken en 51 pennen, Check 13 van 13 groen, Export parts schreef piece_01 tot piece_13.stl plus pennen.
- Versneld (Pro 1,5 en 2 keer, Click Cuts 1,6 tot 3 keer), alleen geknipt, niets bijgekleurd. Rood en groen zijn de kleuren van de add-on zelf.
- Maken: release-bestanden `opname-ruw.mp4` in een map, dan `python3 bron/maak_pro.py <map> beelden` of `python3 bron/maak_cuts.py <map> beelden`. Letters Inter (OFL).

## Blinde test
Sets klaar in `blindtest/film-cover-pro.json` en `blindtest/film-cover-cuts.json` (eerste beeld tegen onze huidige eerste cover op Gumroad plus twee concurrenten). Na de nakeuring gekopieerd naar `organisatie/blindtest/sets/` (7 dec 22:50); uitslag in `organisatie/blindtest/uitslag/film-cover-*`.

## Plakkaart voor de hoofdchat (pas na Daans ja)
- Pro: https://duinhouwer8.gumroad.com/l/click-joints-pro , Edit product > Cover > upload `pro-cover-lus-1920x1080.mp4`, sleep hem naar plek 1. De huidige eerste cover blijft daarna op plek 2.
- Click Cuts: https://duinhouwer8.gumroad.com/l/click-cuts , zelfde stappen met `cuts-cover-lus-1920x1080.mp4`.
- Niet zelf gecontroleerd: of Gumroad een mp4 direct als cover aanneemt of alleen een YouTube- of Vimeo-link (GOK: upload werkt, de hoofdchat zag het bij CatPin). Werkt upload niet, dan de film als niet-openbare YouTube-video en die link als cover; dat is plaatsen, dus aan de hoofdchat.
- Controle na plaatsen met curl: in de pagina moet bij de eerste cover `"type":"video"` (of oembed) staan in plaats van `"type":"image"`.
