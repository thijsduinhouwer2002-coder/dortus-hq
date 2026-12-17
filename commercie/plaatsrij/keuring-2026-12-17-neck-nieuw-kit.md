# Keuring neck-Short met de nieuwe kit, 17 dec 2026, keurder-neck-nieuw-kit
Wat ik keurde: `commercie/filmpjes/codex-vroid-af/vroid-neck-nieuw-kit-stem.mp4` (GEZIEN 15,17 s, 1080x1920, 30 fps, met audio), bron `vroid-neck-nieuw-kit-stemtiming.mp4`, geluid uit `vroid-neck-1080.mp4`, `nieuw-kit.md`, `tijdlijn-neck.json`, kaart `2026-12-17-shorts-codex-vroid.md` en de keuring daarvan, teksten `organisatie/codex/shorts/plaatscontrole/vroid-neck-yt-short.txt` en `vroid-neck-tiktok-short.txt`.
Hoe: faster-whisper small.en woordtijden op nieuw en oud, correlatie van beide geluidssporen, contactbladen 2 en 6 beelden per seconde, losse beelden op 1080 (0,3 / 6,6 / 8,6 s) naast dezelfde tijden uit de gekeurde `vroid-neck-1080.mp4`, ffmpeg freezedetect (stil beeld langer dan 0,6 s).
Akkoord: nee

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Geluid is het gekeurde spoor: correlatie 0,9995 met `vroid-neck-1080.mp4`, whisper hoort dezelfde zinnen op dezelfde tijden (verschil hooguit 0,02 s, alleen "and" na "neck" schuift door een andere woordgrens). Laatste woord "Enjoy" eindigt op 14,82 s, film op 15,17 s: niets afgekapt. | Feit | hoog | |
| A2 | Synchroon: elke zin valt op zijn beeld. "What holds her head on?" (0,00 tot 1,30) op het zwevende hoofd; "Click the head" (1,72) net na het oplichten van de selectie (1,53); "G Z 36 Enter" (3,94 tot 5,60) op het optillen, toetsen in beeld vanaf 3,5 s; "There's a ball on the neck" (5,96 tot 7,08) op de kogel van dichtbij (vanaf 5,85); "And a socket under the head" (7,82 tot 9,38) op de kom (vanaf 7,80); "Alt G puts it back" (10,36 tot 11,52) op het terugzetten (hoofd zakt tussen 10,0 en 10,5 s); "Ten parts, all STL files. Enjoy" (12,20 tot 14,82) op de hele figuur. | Feit | hoog | contactbladen naast whisper |
| A3 | Twee lange stilstanden: 1,53 tot 3,53 s (2,0 s, "Click the head. It's a separate part") en 4,40 tot 5,87 s (1,47 s, "36, Enter"). De gekeurde versie had nergens meer dan 0,77 s. De tweede is precies moet-punt 3 van de vorige keuring, dat nu terug is. | Feit | hoog | freezedetect op beide films |
| A4 | Hook zwakker dan de gekeurde versie. Nieuw: 0 tot 1,53 s staat het hoofd bijna stil boven de nek met alleen "HEAD?". Oud: de vraag "WHAT HOLDS HER HEAD ON?" groot bovenin en het hoofd dat beweegt. Geen beweging en geen vraag in tekst in de eerste 2 s, dus wie zonder geluid scrollt weet niet waar het over gaat. | Feit (beeld), weging vermoeden | hoog | 6 beelden per seconde, 0 tot 2 s |
| A5 | Ondertitels per woord en de groene regels ("The ball", "The socket", "STL / separate parts") zijn weg; er staat alleen één groot woord per stuk. De gekeurde versie had ze wel. Zonder geluid valt de uitleg weg. | Feit | hoog | |
| A6 | Grote woorden passen bij de stem op twee na: "SELECT" onder "Click the head" en "RESET" onder "puts it back". Klein verschil, geen fout. "HEAD?", "LIFT", "BALL", "SOCKET", "PARTS" kloppen. | Feit | hoog | |
| A7 | Close-ups: geen open gat of losse scheur gezien, wel ruw. Kom-shot 8,0 tot 9,4 s (beeld 8,6 s): de zaagrand van het haar, een getande band onder het hoofd en donkere spleten in de snede. Kogel-shot (beeld 6,6 s): kartelrand onder de kin met twee donkere puntjes, rafel aan de kraag rechts. Deze camera staat dichterbij dan de oude opname, waardoor het ruwe meer opvalt dan in de gekeurde versie. Leest als "kapot gesneden", niet als "mooi stuk techniek". | Feit (zichtbaar), of het echte gaten zijn vermoeden | midden | kit-controle.json zegt nul open randen; de spleten zijn dan holtes, geen gaten |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen printclaim, geen klikclaim: "Digital files only; we did not print this kit ourselves." Geen "not print tested". | Feit | hoog | 5 |
| B2 | AI-stem staat in beide teksten ("Voice: AI text to speech (ElevenLabs)"); kaart zegt het label aan te zetten. Geen AI in de titel. Beeld is echte Blender-viewport. | Feit | hoog | 5 |
| B3 | "36 mm is just the viewing distance" staat erin; "ten parts" klopt met de release (tien delen). Geen hoek genoemd. | Feit | hoog | 5 |
| B4 | Geen merknaam in beeld of stem. Links met eigen utm_source (yt-short, tiktok-short), utm_medium=short, utm_campaign=vroid-neck. | Feit | hoog | meten |

## Deel C: zou een kijker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Grote witte toetsen bovenin (G Z 36 Enter, Alt G) zijn beter dan de oude groene pillen: dit was een kan-punt en is goed opgelost. | niets | |
| C2 | Hele figuur aan het eind (12 tot 15 s) is een mooi slotbeeld, beweegt licht. | | |
| C3 | Zonder ondertitels en kopvraag voelt het kaler dan de gekeurde versie; de nieuwe kit wint niets zichtbaars terug in de close-ups. | zie moet | midden |

## Deel C: is het goed genoeg?
Geen hoofdbeeld, geen blinde test nodig. Vergeleken met de gekeurde `vroid-neck-1080.mp4` (beelden naast elkaar) en BlenderVitals (`voorbeeld-blendervitals/`).
| Vraag | Cijfer | Waarom |
|---|---|---|
| Eerlijkheid | 9 | Alles klopt, AI-stem vermeld, geen print- of klikclaim. |
| Kwaliteit | 6 | Synchroon goed, toetsen beter, maar 2,0 s en 1,47 s stilstand, geen ondertitels, ruwe close-ups dichterbij dan voorheen. |
| Verkoopkracht | 6 | Hook staat stil en zegt zonder geluid niets; de kom-close-up laat Pro ruw zien. De gekeurde oude versie is op dit moment sterker. |

## Moet (blokkeert akkoord)
1. **Hook:** zet de vraag "WHAT HOLDS HER HEAD ON?" groot bovenin vanaf beeld 0 (zoals de gekeurde versie) en geef 0 tot 1,6 s beweging: langzame inzoom 100 naar 110 procent, of open met het optillen uit bron 3,53 tot 5,0 s zodat het hoofd in de eerste seconde omhoog komt.
2. **Geen stilstand boven 1 s:** 1,53 tot 3,53 s en 4,40 tot 5,87 s een langzame inzoom geven (zoompan) of inkorten. Controle: freezedetect n=0.001 d=1 vindt niets.
3. **Ondertitels per woord terug** uit `tijdlijn-neck.json` "woorden", plus de groene regels "The ball" / "The socket", zoals in `maak.py`.
4. **Kom-close-up minder dichtbij:** 7,8 tot 9,4 s uitzoomen of de camera op de afstand van de oude opname (hoofd en kogel samen in beeld, hoofd hooguit de halve breedte), zodat de zaagrand van het haar en de spleten niet het hele beeld vullen. Lukt dat niet zonder nieuwe opname, dan nieuwe opname door Codex.

Tot dit klaar is: de gekeurde `vroid-neck-1080.mp4` blijft de te plaatsen versie.

## Kan (mag later)
- "SELECT" vervangen door "CLICK" en "RESET" door "BACK", dan staat er wat de stem zegt.
