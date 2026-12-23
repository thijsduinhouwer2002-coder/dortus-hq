# M43 · Shorts zonder computerstem · wo 23 dec 2026, 09:25 NL · VOORBEREID, wacht op ja van Thijs

**Uitslag:** alle vier zijn zonder stem te begrijpen. Knie, Schaal en Schaal Japans hebben geen extra tekst nodig: alleen de geluidsband eraf, beeld blijft gelijk. Arm krijgt één zin, omdat twee bijschriften daar maar 1,23 s staan.
**Script:** `bash ontwerp/winkelset/short_zonder_stem.sh knie` (of schaal, arm, schaal-ja, alles). Het stopt als de uitvoer al bestaat. Getest: schrijfwijze en tekstlaag. **Niet getest: het maken van de films**, want ffmpeg mocht nog niet.

## Wat staat er in beeld
Bron: `organisatie/codex/shorts/schaal-2112/` en `schaal-ja-2212/`. Wissels en tekstbreedtes GEZIEN met ffprobe. **Knie en Arm zag ik niet als beeld**, behalve de opening. * = woorden afgeleid uit gemeten breedte, stem en keuring (GOK).
| Film | Tijd | Tekst in beeld | Zonder stem |
|---|---|---|---|
| Knie `knie-r3` 15,2 s | 0 tot 2,80 | Print ten parts. / Which two first? | duidelijk |
| | 2,80 tot 5,07 | One knee.* / Thigh + shin* | antwoord staat er |
| | 5,07 tot 7,30 | See the hinge / between them. (+ Knee joint*) | duidelijk |
| | 7,30 tot 11,00 | Test the pair* / at full size.* + een regel van 727 px, **niet gelezen** (stem: "with your final print settings") | duidelijk |
| | 11,00 tot 15,23 | Click Joints Pro / for Blender / dortus.com/yt | duidelijk |
| Schaal `schaal-r3` 17,1 s | 0 tot 3,60 | Print it half size. / Same gap? | duidelijk |
| | 3,60 tot 10,27 | Shoulder gap, 100% tot 50%, 0.20 tot 0.10 mm, Can your printer keep that open? | duidelijk |
| | 10,27 tot 13,03 | Set the size first. / Then add the joints. | duidelijk |
| Schaal Japans `schaal-ja-r1` 17,1 s | hele film | zelfde opbouw, tekst in invulblad deel 2 | duidelijk |
| Arm `arm-r5` 15,4 s | 0 tot 3,00 | Print a moving arm. / Ball or hinge? | duidelijk |
| | 3,00 tot 7,53 | Shoulder* / Ball and socket*. Onderaan tot 5,07 een regel van 630 px, **niet gelezen** | duidelijk |
| | 5,07 tot 6,30 en 6,30 tot 7,53 | Up and down, daarna Forward and back | elk 1,23 s, kort |
| | **5,07 tot 7,53 NIEUW** | **The ball does both.** (groen, x 202 tot 828, onderkant y 1225, 2,47 s) | bindt de twee samen |
| | 7,53 tot 11,17 | Elbow* / Hinge* / Moves in one plane.* | duidelijk |

De nieuwe zin staat boven het bestaande bijschrift, hoger dan alle onderste tekst die er al stond. Er staat daar nu geen witte of gele tekst (gemeten); of hij over de arm valt, moet je bekijken. `TEKST=0` laat hem weg.

## Geluid
- **Nu:** alleen de stem. GEZIEN: in elke film zakt het geluid tussen de zinnen onder -120 dB, dus geen muziek, toon of klik eronder. Zonder stem zijn ze helemaal stil.
- **Geluid erbij via YouTube:** na plaatsing in Studio: video, Editor, Audio, nummer uit de Audio Library van YouTube. DERDEN ([YouTube](https://support.google.com/youtube/answer/3376882?hl=en)): die nummers worden niet geclaimd via Content ID. Kies er een zonder verplichte naamsvermelding. Kan alleen op een computer en is na opslaan niet terug te draaien ([YouTube](https://support.google.com/youtube/answer/94316?hl=en)). Of het bij onze Shorts werkt en hoe lang het duurt, is niet nagekeken. Geen hits uit de Shorts-app.
- Metricool heeft voor YouTube geen muziekveld (GEZIEN in de koppeling). De eerste minuten staat de Short dus stil live. `commercie/filmpjes/planning.md` raadt stil plaatsen af.
- **Beter voor Schaal, Arm en Japans:** hetzelfde nummer vooraf downloaden uit de Audio Library en in de film zetten; dan is er vanaf de eerste seconde geluid. Voor Knie is daar vandaag tijd voor als het ja voor 14:00 komt (GOK).

## In de bestaande planning
1. Ja van Thijs. Script draaien, film zelf helemaal bekijken; Arm ook laten keuren (nieuwe zin).
2. Onder een **nieuwe naam** online op dortus.com, in `click-joints/media/clips/`: `knie-r3-zonderstem.mp4`, `schaal-r3-zonderstem.mp4`, `arm-r5-zonderstem.mp4`, `schaal-ja-r1-zonderstem.mp4`. Adres: `https://dortus.com/click-joints/media/clips/<naam>`. Alleen het oude bestand vervangen helpt niet: Metricool bewaart een eigen kopie (geplaatst.md, 15 dec). De lokale dortus-site loopt 45 commits achter en heeft twee losse wijzigingen: eerst bijwerken.
3. `curl -I`: 200, video/mp4 en dezelfde grootte als lokaal.
4. Metricool: `getScheduledPosts`, dan `updateScheduledPost` met de **hele** post, alleen `media` anders. Tekst, titel, tijd, tags, `type: short` en `madeForKids: false` gelijk houden. Er is geen herstelknop. Het id verandert, de uuid niet: Knie -7416318740223537255, Schaal -695013350354825846, Arm -6270703258886520366, Japans 5994899376187916884.
5. Nog eens ophalen: nieuwe film, zelfde tijd, geen concept. Voor Knie uiterlijk 15:30; lukt dat niet, dan een andere dag of de oude film laten staan.

**AI-vinkje:** staat nu aan vanwege de stem. DERDEN ([YouTube](https://support.google.com/youtube/answer/14328491?hl=en)): melden moet bij realistische inhoud die met AI is gemaakt, niet bij duidelijk niet-realistische. Deze films zijn 3D-renders. Aan of uit is een besluit van de hoofdchat; ik wijzig niets.
