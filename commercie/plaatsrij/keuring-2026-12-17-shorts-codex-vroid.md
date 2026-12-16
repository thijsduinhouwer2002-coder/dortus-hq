# Keuring twee VRoid Shorts (Codex, afgemaakt met stem), 16 dec 2026, keurder-shorts-codex-vroid
Wat ik keurde: `commercie/filmpjes/codex-vroid-af/vroid-neck-1080.mp4` (16,5 s) en `vroid-explode-1080.mp4` (18,9 s), kaart `commercie/plaatsrij/2026-12-17-shorts-codex-vroid.md`, bron `organisatie/codex/shorts/VRoid-Neck.mp4`, `VRoid-Explode.mp4`, `vroid-d.md`, montage `maak.py`, `voorlees.md`, `tijdlijn-*.json`.
Hoe: storyboard 1 en 4 beelden per seconde naast `voorbeeld-blendervitals/elke-seconde.jpg`, losse beelden op 1080x1920 (neck 7,6 s en 9,8 s, explode 4,6 s en 9,6 s), transcript met faster-whisper small.en, ebur128 en volumedetect, curl op de link, `check.py` op de kaart.
Akkoord: nee (drie kleine moet-punten, alle drie in `maak.py` op te lossen zonder nieuwe opname; daarna nakeuring)

## De vijf afkeurpunten van Thijs (15 dec)
| Punt | Oordeel | Waarom |
|---|---|---|
| Ad-achtig | Nee, op één ding na | Het is een Blender-truc met echte toetsen, geen prijs, geen merknaam in de stem. Maar beide Shorts tonen 3 tot 4 s een opvallende groene balk **"Click Joints Pro"** bovenin (neck 13,0 tot 16,5 s, explode 13,0 tot 15,1 s). Die zit ingebrand in de bron van Codex. Dat is precies het reclame-element; BlenderVitals en Cleave hebben het niet. Moet weg. |
| Stem | Ja, goed | Echte stem (ElevenLabs Max) praat de hele Short door; whisper leest elke zin terug zoals het script (alleen "bounds" als "bounce", bekend). Klinkt als iemand die een truc laat zien, niet AI-achtig voorgelezen. Muziek zit 7 tot 10 dB onder de stem (stem -18 tot -20 dB, muziek in de pauzes -26 tot -30 dB), totaal -15,0 en -15,4 LUFS. |
| Tempo | Neck bijna, explode nee | Elke 1,5 tot 2,5 s een nieuwe zin met een nieuw beeld, dat is goed. Maar: neck staat 5,5 tot 6,8 s stil op "Lift it 36 mm" (vastgehouden 1,17 s) terwijl de stem traag "G, ... Z, ... 36, ... Enter" zegt (woorden op 4,14 / 4,54 / 5,18 / 6,26 s). Explode eindigt met **2,4 s stilstaand beeld** (16,5 tot 18,9 s, "Back together", 1,07 s vastgehouden plus 0,8 s stilte voor "Enjoy" op 18,30 s). Dat is het "statisch en sloom" van 15 dec, op de plek waar de kijker beslist of hij nog eens kijkt. |
| AI-achtig | Nee | Alles is de echte Blender-viewport (menubalk, gereedschapsbalk, gizmo, F3-zoekvenster, F9-paneel, Options-vinkjes), geen AI-beeld of AI-persoon. De stem is synthetisch en staat zo in de beschrijving en het label. |
| Lijkt op Blender | Ja | Grijs Solid-model, donker raster, UI van Blender rondom, cursor die echt klikt. Komt dichter bij BlenderVitals dan alles wat we eerder hadden. Verschil: onze toetsen staan als kleine groene pilletjes onderin ("G Z 36 Enter", "S / drag"), bij BlenderVitals als grote witte toetsknoppen bovenin. |

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Elke zin valt op zijn beeld. Neck: "Click the head" bij de klik (1,6 s), "There's a ball" bij de inzoom op de kogel (6,8 s), "socket under the head" bij het kijken onder het hoofd (8,9 s), "Alt G" bij het terugzetten (11,3 s). Explode: "A", "F3", "F9", "Options" vallen elk op het menu dat op dat moment open gaat; "Now S, and drag" op het uit elkaar gaan. Ondertitels per woord volgen de whisper-tijden binnen 0,1 s. | Feit | hoog | storyboard 4/s naast transcript |
| A2 | "36" is in stem, bovenschrift ("Lift it 36 mm"), toetspil ("G Z 36 Enter") en beschrijving steeds de afstand van het optillen, nergens een maat van de kit. | Feit | hoog | |
| A3 | Geen enkele hoek in stem, beeld, titel of beschrijving; dus niets dat na de nek-fix (±15°) niet meer klopt. | Feit | hoog | |
| A4 | "Ten parts": de nieuwe kit heeft ook 10 delen en 10 STL (`kit-uitslag-na.json`: delen 10, stl 10). Klopt nog. | Feit | hoog | |
| A5 | De opnames tonen de kit van vóór de watertight-fix. Op 1080 goed zichtbaar in de neck-close-ups 7 tot 11 s: rafels en gaatjes aan de onderkant van het hoofd, onder de kin en bij de kraag (beeld 9,8 s). De nieuwe kit heeft die gaatjes bij strik en kin dicht; de getekende ooglijnen en de streperige haren zitten er in beide versies. Voor een kijker leest het als "ruw model", niet als "kapot". Explode is breed in beeld, daar valt het niet op. Geen blokkade, wel een minder mooi beeld van wat Pro maakt. | Feit (zichtbaar), weging vermoeden | midden | nieuwe neck-opname met de release `printkit-d-30cm` |
| A6 | De explode-stappen kloppen met Blender: zonder Origin to Geometry staan alle oorsprongen op 0 en doet S met Affect Only Locations niets; Bounds Center en het weer uitzetten van Locations staan erin. | Feit | hoog | |
| A7 | Hook "Ten parts. One drag." zegt één beweging, daarna volgen vier instellingen. Gangbare Shorts-truc en de sleep zelf is echt één beweging; geen bezwaar. | Vermoeden | midden | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Nergens dat wij printten of dat het klikt; beschrijvingen zeggen "Digital files only; we did not print this kit ourselves." De zin "not print tested" staat er niet. | Feit | hoog | 5 Eerlijk |
| B2 | Geen AI in de titels. Synthetische stem staat in de beschrijving ("Voice: AI text to speech (ElevenLabs)") en de kaart zegt het YouTube- en TikTok-label aan te zetten. | Feit | hoog | 5 Eerlijk |
| B3 | Merknaam in beeld ("Click Joints Pro", 3 tot 4 s per Short) gaat tegen de lat in (`voorbeeld-blendervitals/LEESMIJ.md` punt 7, en Thijs: informatieve filmpjes zonder merknaam). In de stem staat hij niet. | Feit | hoog | lat Shorts |
| B4 | Link geeft 200 (`curl -L`, utm_source=yt-short, utm_campaign=vroid-neck en vroid-explode, TikTok met utm_source=tiktok-short). Eigen campagne per Short, goed te meten. | Feit | hoog | Meten |
| B5 | Model-bron eerlijk genoemd (AvatarSample_D, VRoid Studio alpha via OpenGameArt, CC0). `check.py` op de kaart: OK. Geen persoonsgegevens. | Feit | hoog | 2, 5 |

## Deel C: zou een kijker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Neck-hook is sterk: eerste beeld toont al het zwevende hoofd boven een kogel; de vraag "What holds her head on?" wordt in 10 s beantwoord. | niets | |
| C2 | Explode is de beste van de twee: een truc die Blender-gebruikers echt kunnen gebruiken (exploded view), elke seconde gebeurt er iets in het menu, en het uit elkaar vliegen op 11 tot 14 s is mooi. | eind loopt nu dood (zie moet 2) | klein |
| C3 | Geen naadloze lus zoals BlenderVitals: neck eindigt op een rustige draai, explode op een stil beeld. | explode: onder "Enjoy" weer naar het uit-elkaar-beeld van 0 s, dan loopt hij rond | klein |
| C4 | Toetsen zijn klein en groen onderin; bij BlenderVitals zijn ze het grootste ding in beeld. | grote witte toetsknoppen bovenin, op het moment van indrukken | midden |
| C5 | Tekst na opschalen 720 naar 1080 is scherp genoeg: ondertitels en pillen zijn op 1080 getekend, Blender-UI is iets zacht maar leesbaar (beeld 9,6 s: "Affect Only / Origins / Locations / Parents" goed te lezen). | niets | |

## Deel C: is het goed genoeg?
Geen hoofdbeeld of thumbnail, dus geen blinde test nodig. Vergeleken met BlenderVitals ([a1OIIMqWC6M](https://www.youtube.com/shorts/a1OIIMqWC6M), `elke-seconde.jpg` naast mijn storyboards) en de goedgekeurde blender-bal-Short.
| Vraag | Neck | Explode | Waarom |
|---|---|---|---|
| Ziet het er top uit, op het niveau van de beste? | 7 | 7 | Blender-look, stem en ondertitels zitten nu op de lat. Neck verliest op de ruwe close-ups en de stilstand bij "36, Enter"; explode op het dode eind. Beide op de reclamebalk. |
| Zou ik het zelf kijken of bewaren? | 7 | 8 | Explode leert een echte truc; neck is vooral een "kijk eens"-moment. |
| Zou Thijs er trots op zijn? | 7 | 7 | Met de balk erin herkent hij "ad"; met 2,4 s stilstand herkent hij "sloom". Zonder die twee: 8. |
Elk cijfer onder 8, dus Akkoord: nee. Na de drie moet-punten verwacht ik 8 voor beide.

## Moet (blokkeert akkoord)
1. **Balk "Click Joints Pro" weg uit beide Shorts** (neck 13,0 tot 16,5 s, explode 13,0 tot 15,1 s). Zit ingebrand in de bron van Codex. In `maak.py` af te dekken met een vlak in de grijze viewport-kleur, of te vervangen door een gewoon bovenschrift zoals de andere stukken ("10 STL parts" / "Back together"). Merknaam alleen in de beschrijving.
2. **Explode: geen stilstaand eind.** Nu 2,4 s hetzelfde beeld (16,5 tot 18,9 s). Haal de stilte van ±0,8 s voor "Enjoy" uit de stem en laat onder "Untick Locations. Enjoy." beeld lopen (bijvoorbeeld terug naar het uit-elkaar-beeld van 0 s, dan loopt de Short rond). Doel: nergens meer dan 1 s stil beeld.
3. **Neck: "G, Z, 36, Enter" sneller.** De stem doet er 2,9 s over met pauzes tussen de toetsen, het beeld staat daardoor 1,2 s stil. Knip de pauzes tussen G, Z, 36 en Enter in de mp3 (zelfde stem, geen nieuwe opname) zodat het stuk zonder vasthouden past.

## Kan (mag later)
- Neck opnieuw laten opnemen door Codex met de nieuwe kit `printkit-d-30cm`: de close-ups onder het hoofd (7 tot 11 s) tonen nog de gaatjes van vóór de watertight-fix. Geen blokkade: geen kijker leest het als fout, wel als ruw.
- Grote witte toetsknoppen bovenin in plaats van kleine groene pillen onderin (dichter bij BlenderVitals).
- Kaart: zet bij de beschrijving van neck nog "36 mm is just the viewing distance" (stond in `vroid-d.md`), zodat niemand 36 mm als maat leest.

## Gekozen titels
- **Neck:** kandidaat 2, met één woord erbij: **"What Holds a 30 cm VRoid Figure's Head On? #Blender #3DPrinting"**. Cleave-vorm (figuur + maat + probleem), dezelfde vraag als de stem op 0 s, en "VRoid" is de zoekterm van onze kopers. Kandidaat 1 is een klikvraag zonder figuur of maat; kandidaat 3 zegt "My", terwijl het een CC0-voorbeeldmodel is.
- **Explode:** kandidaat 3, met VRoid in plaats van Anime: **"A 30 cm VRoid Figure, Pulled Apart in Blender #Blender #3DPrinting"**. Zegt precies wat je ziet, Cleave-vorm, geen "My" en geen "One Drag" (er zitten vier instellingen voor de sleep). Wil de maker kandidaat 1 houden, dan "My" vervangen door "A".

## Nakeuring, 16 dec 2026, keurder-shorts-codex-vroid
Wat ik keurde: `vroid-neck-1080.mp4` (15,3 s, sha256 begint met 5f2588f30356) en `vroid-explode-1080.mp4` (18,2 s, sha256 begint met 5630d8facb5c), kaart `2026-12-17-shorts-codex-vroid.md`. Opnieuw: storyboard 4 beelden per seconde, losse beelden op 1080 (neck 14,0 s, explode 13,6 s), whisper small.en, ebur128, ffmpeg freezedetect (stil beeld langer dan 0,8 s).
Akkoord: ja

| Moet | Opgelost? | Bewijs |
|---|---|---|
| 1. Balk "Click Joints Pro" weg | ja | In beide Shorts nergens meer de merknaam in beeld. Neck 12,2 tot 15,3 s heeft de witte kop "10 STL parts", explode 14,0 tot 18,2 s "Back together". Het grijze vlak is op 1080 alleen met moeite te zien als een iets andere tint achter de kop. |
| 2. Explode geen stil eind | ja | Onder "Untick Locations. Enjoy." zoomt het beeld langzaam in; freezedetect vindt in het eind geen stil stuk. De langste stilstand in de hele Short is 0,83 s (4,9 tot 5,7 s, "geometry"), onder de grens van 1 s. |
| 3. Neck "G, Z, 36, Enter" sneller | ja | Stem nu G/Z op 3,96 s, 36 op 4,48 s, Enter op 5,12 s (was 4,14 tot 6,26 s). Freezedetect vindt in de hele neck-Short geen stil stuk van meer dan 0,8 s. |

Niets nieuws fout:
- Stem en ondertitels blijven gelijk lopen, ook na het inkorten en 1,1x tempo; whisper hoort elke zin zoals in het script. De stem klinkt niet opgejaagd.
- Luidheid: neck -14,9 LUFS, explode -15,4 LUFS, de muziek blijft onder de stem.
- Kaart: de gekozen titels staan erin, en "(36 mm is just the viewing distance)" in de neck-beschrijving. De links en utm zijn ongewijzigd en goed.
- Geen merknaam meer in beeld of stem, geen hoeken, geen printclaim, geen "not print tested", het AI-stemlabel staat erin.

| Vraag | Neck | Explode |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste? | 8 | 8 |
| Zou ik het zelf kijken of bewaren? | 8 | 8 |
| Zou Thijs er trots op zijn? | 8 | 8 |

Blijft kan (geen blokkade): neck opnieuw opnemen met de watertight-kit (de close-ups van 7 tot 10 s tonen nog de gaatjes van de oude kit); grote witte toetsknoppen zoals BlenderVitals; de nieuwe koppen "10 STL parts" en "Back together" (aan het eind) staan in een andere letter dan de andere koppen (gewone schreefloze tegen de smalle vette), dat valt alleen op als je het zoekt.
