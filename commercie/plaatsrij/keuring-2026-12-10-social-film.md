# Keuring socialpakket staande film gratis tegen Pro, 10 dec 2026, aparte keurder (keur7)
Wat ik keurde: `commercie/plaatsrij/2026-12-10-social-film.md` en de film `commercie/plaatsrij/beelden/2026-12-10-gratis-vs-pro/gratis-vs-pro-staand-geluid.mp4` (= https://dortus.com/click-joints/media/gratis-vs-pro-staand-geluid.mp4)
Akkoord: **nee**

| Kanaal | Akkoord |
|---|---|
| YouTube Shorts @Dortusapps | **nee** (stem of besluit, eerste beeld, blinde test omslag) |
| TikTok @dortusstudio | **nee** (zelfde, plus eigen omslag mag niet en 4 hashtags) |
| Instagram Reels | **nee**, staat terecht op "pas na besluit"; kanaal niet toegestaan (REGELS) |
| X | **nee**, idem |

Wat ik zelf deed: frames op 0; 0,7; 1,4; 2; 3; 4; 4,5; 6; 8; 10; 11 en 11,9 s met ffmpeg uit de film gehaald en met Read bekeken. `geluid_check.py`: **GOED** (gemiddeld -17,4 dB, piek -2,0 dB). ffprobe: 1080x1920, 12,07 s, video en geluid. curl: film 200, `dortus.com/tt` 200, `dortus.com/yt/` 200, `/yt/?utm_source=social-gif&utm_content=youtube` 200. `marketing/STOP` bestaat niet.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Film klopt met de beschrijving: boven "Free: one joint at a time / Click where it bends", houten pop, groene ring die oplicht en het gewricht buigt; onder "Pro: the whole figure / One click on your rigged character", robot met rig, daarna groene wiggen en graden per gewricht (±30°, 140°, 120°, ±22°), aan het eind "Left knee: bends 0° to 120°". "Recorded in Blender" rechtsonder. | feit | hoog | frames 0 tot 11,9 s |
| A2 | "cuts one joint where you click" (links) en "reads your rig and places the joints and hinges for you" (rechts) kloppen met wat in beeld staat. De les uit verkeer-film (geen buighoek-claim voor gratis) is gevolgd. | feit | hoog | frames 2, 4, 8, 11 s |
| A3 | "A joint that doesn't fit is skipped, and the panel tells you why" staat niet in de film. De plaatsrij noemt dortus.com/avatar als bron; daar staat alleen "with the neck skipped", niet dat het paneel de reden toont. De bron is wel /click-joints/docs/: "a joint it skipped shows the reason" (GEZIEN curl). Bewering klopt, bronverwijzing niet. | feit | hoog | curl /avatar/ en /click-joints/docs/ |
| A4 | "Your character as a poseable figure on your desk": droomzin, de film toont geen print. Beweert niet dat wij printten of dat het klikt; mag volgens de droom-eerst-koers. | feit | midden | lezer kan denken dat de film een print laat zien; doet hij niet |
| A5 | `#vroid` terwijl er geen VRoid-figuur in beeld is (houten pop en robot). Wie op die tag komt, ziet niet zijn soort model. | feit | midden | frames |
| A6 | Tijden: YouTube vr 11 dec 16:00 (10.698) en TikTok za 12 dec 10:00 (852) volgens de plakkaart; Metricool niet zelf geopend (opdracht). Beide in de toekomst. Let op: Shorts plaatst volgens REGELS de hoofdchat zelf in YouTube Studio, niet Roep via Metricool; de kopregel "Inplannen doet alleen Roep via Metricool" klopt alleen voor TikTok. 16:00 wijkt af van de vaste Short-tijden (12:00, 17:00, 20:00) maar dat is een voorbeeld, geen regel. | feit (regels), cijfers niet nagegaan | midden | `getBestTimeToPostByNetwork` |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | **Geen stem.** De lat van 24 nov (REGELS): "niets online zonder de stem van Max". Het besluit van 8 dec 18:23 zegt: de stem **hoeft niet Max te zijn**, Kokoro mag (en CLAUDE.md v5: "Stem: ElevenLabs of Kokoro"). Het schrapt de eis van een stem niet; het vervangt alleen Max door Kokoro. De plaatsrij leest "die max stem boeit niet" als "geen stem nodig"; dat is een rekking van het besluit. Zonder stem mag deze film volgens de lat niet uit, tenzij de hoofdchat dat met een ## Oranje-besluit zegt. | feit | hoog | REGELS lat 24 nov, besluiten 8 dec 18:23 |
| B2 | **Eerste beeld (0 s):** boven een donkere close-up van een houten staafje met groene ring (onduidelijk wat het is), onder een kleine robot met oranje botlijnen op grijs vlak, veel grijze ruimte rond de robot. Geen "mooi stuk techniek"; ik zou niet stoppen met scrollen. Pas op 4 s komt het sterke beeld (graden en wiggen). In de Shorts-feed en op TikTok speelt de film vanaf 0 s; een omslag op 4,5 s helpt alleen in de kanaalraster, niet in de feed. | vermoeden (oordeel) | midden-hoog | REGELS lat 24 nov, vraag 7 en 9 (hook in 1,5 s) |
| B3 | Omslag op 4,5 s: zonder blinde test GESLAAGD is een beeld dat de klant als eerste ziet altijd nee (skill keuren). Op TikTok mag geen eigen omslag (techniek-check TikTok: "geen eigen omslag"). | feit | hoog | skill keuren, REGELS TikTok |
| B4 | TikTok: 4 hashtags, regel 5 tot 7. Na "desk" ontbreekt een punt. Verder goed: `dortus.com/tt` zonder https, geen "link in bio", geen eerste reactie genoemd. | feit | hoog | REGELS TikTok |
| B5 | TikTok-eis van 30 nov: pas uit na nalopen door de Regisseur in #704 (hook eerste 2 s) en Daan "lijkt door een mens gemaakt" 8 of hoger. Niet in het pakket. | feit | hoog | REGELS "Kwaliteit eerst" |
| B6 | YouTube Short: geen Gumroad-link, alleen `dortus.com/yt` met utm (200), schrijft als "we" ("our free Blender add-on"), geen `<` of `>`, geen AI in titel, geen prijs, geen naam van Thijs, niets over printen door ons. Goed. | feit | hoog | REGELS vraag 2, 6, 10; CLAUDE.md regel 5 |
| B7 | Short-vorm: titel begint niet met waar het over gaat (REGELS vraag 7: "Blender hinge ..."); de vaste slotregel "Click Joints Pro, on Gumroad" zit niet in film of tekst; 12 s in plaats van 40 tot 60 s (recept v2). De vraagvorm zelf werkt wel (lcUBuWMaJ_A). | feit | hoog | REGELS YouTube Short, vorm |
| B8 | Instagram en X staan correct als "pas na besluit"; X- en Instagram-teksten zijn goed maar Instagram noemt "Link in bio" met https-loze url; pas relevant na besluit. | feit | hoog | REGELS kanalen |
| B9 | Niet bijna gelijk aan een post op YouTube of TikTok in de laatste 14 dagen (`geplaatst.md`: dezelfde film staat alleen op docs, itch en Gumroad gratis). | feit | hoog | vraag 8 |
| B10 | Beeld echt uit Blender, geen AI-beeld of AI-persoon; geluid met code, geen AI-geluid, dus Altered content op false klopt. | feit | hoog | vraag 5, 9 |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | De eerste 3 seconden gebeurt bijna niets: pop en robot staan stil, alleen een ring licht op en de botlijnen kleuren. Op een telefoon is de bovenhelft donker en klein. | Begin met het beeld van 4 s (robot met alle wiggen en graden) of met de knieknik groot, en laat daarna pas zien hoe het ontstaat. | midden |
| C2 | Aan het eind (10 tot 12 s) zoomt Pro in op de knie en zweven labels (±30°, ±20°) los in de lege ruimte naast de robot; ziet rommelig uit. | Laatste beeld: hele figuur met graden, plus slotkaart "Click Joints Pro, on Gumroad / dortus.com/yt". | midden |
| C3 | Twee filmpjes tegelijk op één scherm: het oog weet niet waar het moet kijken; tekst klein (ondertitels 30 px op 1080 breed). | Eerst gratis 3 s groot, dan Pro groot (na elkaar in plaats van boven elkaar), of een stem die het oog leidt. | midden |
| C4 | Geen VTuber/VRoid/printfiguur in beeld, terwijl de doelgroep (VRoid, Meshy, VTuber) daar op reageert; de Japanse VRoid-Short was onze beste link (4,1%). | Zelfde vergelijking met een VRoid-avatar. | groot |

## Deel C: is het goed genoeg?
Blinde test voor eerste beeld en omslag: **niet gedaan**, dus akkoord nee ongeacht de cijfers.

| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 6 | Het middenstuk (4 tot 8 s) is netjes en echt, maar het eerste beeld is donker en klein en het einde rommelig. Vergeleken met onze beste Shorts zvXOQ5GpgF4 "From rig to poseable figure" (1.282 na 48 uur) en lcUBuWMaJ_A "How far can a 3D printed knee bend?" (1.260), `organisatie/meten/wat-werkt.md`: die hadden één figuur en één belofte, deze heeft twee halve schermen. CatPin/Cleave-recept (REGELS): één figuur, één belofte. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 6 | Ik begrijp na 4 s het verschil gratis/Pro, maar in de feed ben ik dan al weg. Geen slot met waar je het koopt. |
| Zou Thijs er trots op zijn? | 6 | Eerlijk en schoon, maar niet "een mooi stuk techniek gelijk" (lat 24 nov) en zonder stem, terwijl de lat een stem vraagt. |

Alle drie onder 8: **Akkoord nee**.

## Moet (blokkeert akkoord)
1. **Stem of besluit:** een Kokoro- (of ElevenLabs-)voice-over door de hoofdchat, of een ## Oranje-besluit van de hoofdchat dat deze film zonder stem mag (het besluit van 8 dec 18:23 schrapt de stem niet, alleen Max). [B1]
2. **Eerste beeld:** de film moet openen op een sterk beeld (bijv. het beeld van 4 s, robot met alle gewrichten en graden groot), niet op 0 s zoals nu; een omslag op 4,5 s lost de hook in de feed niet op. [B2, C1]
3. **TikTok: geen eigen omslag** (REGELS) en **5 tot 7 hashtags** (nu 4), punt na "desk". [B3, B4]
4. **Omslag YouTube** pas na blinde test GESLAAGD (`organisatie/blindtest/LEESMIJ.md`), of geen eigen omslag. [B3]
5. **TikTok:** nalopen door de Regisseur (#704, hook eerste 2 s) en Daan "lijkt door een mens gemaakt" 8 of hoger vóór inplannen. [B5]
6. **Slot:** "Click Joints Pro, on Gumroad" in het laatste beeld of als laatste zin (REGELS Short-vorm). [B7]

## Kan (mag later)
- Bronverwijzing voor "skipped ... tells you why" aanpassen naar `/click-joints/docs/` (niet /avatar). [A3]
- `#vroid` vervangen door een tag die past bij wat in beeld is (`#b3d`, `#poseable`), of de film met een VRoid-figuur maken. [A5, C4]
- Titel laten beginnen met het onderwerp, bijv. "Blender: one joint at a time, or the whole figure?". [B7]
- Kopregel aanpassen: Shorts plaatst de hoofdchat in YouTube Studio, niet Roep via Metricool. [A6]
- Rommelige zwevende labels aan het eind wegsnijden (eind op 9,5 s). [C2]
- Overweeg gratis en Pro na elkaar te tonen in plaats van boven elkaar. [C3]

## Nakeuring (10 dec 2026, zelfde keurder)
Wat ik keurde: nieuwe versie van `2026-12-10-social-film.md` en de film (lokaal en https://dortus.com/click-joints/media/gratis-vs-pro-staand-geluid.mp4: curl 200, md5 gelijk d367afc8...). 12,07 s, `geluid_check.py` GOED (gemiddeld -17,2 dB, piek -2,0 dB). Frames 0, 1, 6, 10 en 11,9 s zelf bekeken.

| Moet | Oordeel | Bewijs |
|---|---|---|
| 1 Stem of besluit | **open, terecht als voorwaarde** | STATUS noemt nu Kokoro door de hoofdchat of een ## Oranje-besluit; stemtekst staat erbij, past bij het beeld, eindigt op het slot, geen AI-vermelding; Altered content/isAigc op true bij een AI-stem staat erbij. Kan niet door de maker worden opgelost. |
| 2 Eerste beeld | **opgelost** | 0 s: robot groot met alle wiggen en graden (±30°, 140°, 120°, ±22°), boven de groene ring op de arm. Dit stopt het scrollen wel. Einde (10 tot 12 s): robot zonder gewrichten, kaal en met oranje omtrek, zodat de lus rond loopt. |
| 3 TikTok | **opgelost** | geen eigen omslag, `firstCommentText` leeg, 6 hashtags, punt na "desk", `dortus.com/tt` zonder https, geen "link in bio". |
| 4 Omslag YouTube | **opgelost** | geen eigen omslag; het eerste beeld is nu zelf het sterke beeld. |
| 5 Nalopen TikTok | **opgelost als voorwaarde** | staat boven de TikTok-tekst: Regisseur #704 en Daan 8 of hoger vóór inplannen. |
| 6 Slot | **opgelost** | "Click Joints Pro, on Gumroad" in YouTube-beschrijving, TikTok-tekst en stemtekst. |

Kan-punten: #vroid weg, titel "Blender: ...", Shorts via hoofdchat in YouTube Studio, bron docs genoemd: verwerkt. Klein: de zin "staat ook op dortus.com/avatar" klopt maar half (daar staat alleen "with the neck skipped"); de docs dekken het. Zwevende labels bij de knie-zoom zitten nu rond 7 tot 8 s, midden in de film; storen minder dan aan het eind.

Deel C opnieuw: ziet er top uit 8 (opent nu op het mooiste beeld, vergelijkbaar met zvXOQ5GpgF4 dat met het eindresultaat opende); zou ik kijken 8 met stem, 7 zonder; trots 8. Zonder stem dus onder de lat, met stem erover.

**Akkoord nakeuring: nee zolang moet 1 open is; ja voor YouTube Shorts en TikTok zodra er een Kokoro-stem onder ligt (nieuw bestand `-geluid.mp4` met geluid_check GOED, tekst zoals in het pakket) of de hoofdchat een ## Oranje-besluit schrijft dat deze film zonder stem mag.** Geen nieuwe keuring nodig voor alleen het toevoegen van de stem; TikTok blijft daarnaast wachten op #704 en Daan. Instagram en X: nee (pas na besluit).
