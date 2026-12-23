# M18, 23 dec 2026: opname van Short C, de hond "cute or creepy?" (klaar om te draaien, nog niets in Blender geprobeerd)

**Uitslag:** alles staat in nieuwe bestanden `ontwerp/winkelset/short_c*`; aan `short_a*` is niets veranderd. Getest: syntax, plus een droge proef buiten Blender met nagebouwde hond, echte camerasommen en de echte posefunctie van Pro. Alle 30 knippen vallen binnen hun scene en het eerste beeld is de hond (825 van de 1080 px breed). Blender en ffmpeg zijn niet gedraaid.

## Opdrachtregels, in deze volgorde (vanuit de repo, een voor een)
| # | Opdracht | Duur |
|---|---|---|
| 1 | `bash ontwerp/winkelset/short_c.sh controle` (moet eindigen met GOED; maakt `figuren/hond-rig.blend`) | 2 tot 4 min, GOK |
| 2 | `BEELDEN=10 bash ontwerp/winkelset/short_c.sh buigen` (proef op de al gesneden hond) | 3 min, GOK |
| 3 | `BEELDEN=10 bash ontwerp/winkelset/short_c.sh begin` (kleur en eerste beeld bekijken) | 2 min, GOK |
| 4 | `BEELDEN=30 bash ontwerp/winkelset/short_c.sh begin` | 4 min, GOK |
| 5 | `BEELDEN=30 bash ontwerp/winkelset/short_c.sh knop` | 3 min plus rekentijd; robot rekende 600 s (GEZIEN 22 dec), hond 5 tot 20 min (GOK) |
| 6 | `BEELDEN=30 bash ontwerp/winkelset/short_c.sh buigen` | 8 min, GOK (proef A: 745 beelden in 7 min 20, GEZIEN) |
| 7 | `bash ontwerp/winkelset/short_c.sh plank-proef`, dan `plank-beweging`, dan `plank` | 3, 6 en 13 tot 20 min, GOK (proef A: 2,0 tot 2,6 s per beeld, GEZIEN) |
| 8 | `bash ontwerp/winkelset/short_c.sh montage` | 3 min (proef A) |

Stap 4 tot 7 duren langer dan een gewone opdracht: op de achtergrond starten. Uitvoer in `winkelset-2212/short-c`; de film heet `short-c.mp4`, met `blad.jpg` (een beeld per knip) en `eerste.png` ernaast.

## De twee fouten van proef A
- **Leeg eerste beeld:** de hond zit al in het bestand dat Blender opent, de eerste scene draait meteen. Tel 1 van M10 (leeg venster) is dus de hond geworden. De opname start pas als een schermafdruk een bruine hond toont, en `montage` kijkt het eerste beeld van de film nog eens na.
- **Verkeerde kleur:** ECHT=1 staat overal aan, met kleurweergave Standard, en de hond heeft in beide weergaven hetzelfde bruin. Lege materiaalvakken (het grijze snijvlak) worden bruin, alleen in de weergave. Komt de kleur toch raar uit: `ECHT=0` ervoor zetten; de hond heeft geen textuur, dus dat is hier ook juist. Dan bij alle drie de opnames.

## Gegevens van de hond (GEZIEN in `hond.log` en `logs-n4-4/paneel-hond-900x2400.log`)
51 x 189 x 172 mm (M10 schreef 150 hoog), kijkt naar -y, 10 delen, 5 kogels (20 graden) en 4 scharnieren (120 graden). De romp heet `body`, niet `torso`: het script van proef A was daarop gestopt. De beschrijving van M10 (10 delen, 5 en 4) klopt hiermee.

## Waar het mis kan gaan
1. **Controle zegt FOUT:** niet doorgaan, de regel zegt wat er afwijkt. Er wordt dan geen `hond-rig.blend` bewaard.
2. **Stap 5:** er staat nog geen geslaagde `knop`-opname van proef A in `short-a`; deze stap is dus in deze vorm nieuw. Lukt hij niet: geen film, want `montage` heeft een echte klik nodig.
3. **Niet precies 10 delen na stap 5:** het log meldt het; dan de beschrijving aanpassen.
4. **"Dog" of "Figuur" in het paneel:** de oude `hond.blend` heeft Nederlandse namen. Stap 6 daarom altijd na stap 5, dan pakt hij vanzelf de nieuwe.
5. **Kop kantelt te weinig:** het log noemt het aantal graden. Onder 8 zie je het nauwelijks; gebruik dan voor tel 24 ook `geheel`.
6. **Bezet:** er draaide om 07:03 al een Blender. Het script stopt dan met een melding en wacht niet. Het scherm mag niet vergrendeld zijn.
7. **Montage meldt "30 knippen, bedoeld zijn er 20 tot 25":** hoort hier zo, elke tel is een knip van 0,6 s.
8. **Voorste ellebogen:** in `blad.jpg` bij tel 18, 19 en 22 kijken of het vlakke snijvlak stoort. In het eindbeeld krijgen snijvlakken de kleur van hun deel; `SNIJKLEUR=1` zet de donkere terug.

**Voor de beschrijving:** de kop en poten beweegt het script. "The camera is scripted" wordt dus eerlijker als "The camera and poses are scripted". Laten keuren samen met de rest.
