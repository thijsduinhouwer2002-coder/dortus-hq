# Keuring blender-gewrichten hero Click Joints Pro, 10-12-2026, automatische keurder
Wat ik keurde: commits 973219b..548cd34 (548cd34bd): `maak_hero.py`, `keuring-hero-2026-12-10.md`, `plak-hero.md`. De GIF's, mp4's en posters kreeg ik niet te zien.
Akkoord: nee

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | De kaart zet de droom eerst: kop "In 3 clicks", een zin over je eigen personage op je bureau, daarna "Rig in. Joints out.". De techniek (hinges, graden, overgeslagen gewricht) staat volgens de kaart lager op dezelfde pagina. | Feit (kaarttekst) | hoog | Live `curl` na plaatsen, de controle staat in sectie 4 van de kaart. |
| A2 | De tijden in `maak_hero.py` tellen op tot 9,4 s (1,5+1,6+0,65+0,85+1,9+1,4+1,5). Dat past bij de kaart: stil eind van 1,5 s, vijf stukken, stappen 1 tot 4. | Feit (som uit de code) | hoog | ffprobe op de gif's. |
| A3 | Wat de loop echt toont (groene boog, klik op Figure from rig, losse delen in kleur) kan ik niet zien. De kaart en een eerdere agent zeggen dat het klopt. Dat is hun waarneming, niet de mijne. | Vermoeden | laag | Read op de poster en op losse beelden bij 0, 3, 5 en 9 s. |
| A4 | "Works with ... models from tools like Meshy or Tripo". De kaart zegt zelf dat Tripo niet getest is (GOK). Meshy gaf volgens de eerdere keuring in 4.2 wisselend 1 of 2 gewrichten. "Works with" is dus ruimer dan het bewijs. | Feit (kaart) | midden | Een Tripo-model door de e2e, of "or Tripo" weglaten. |
| A5 | "No Blender experience needed" staat boven een pagina die voor .vrm vraagt om hernoemen naar .glb en schalen. De kaart laat die stappen eerlijk staan en Thijs keurde de zin goed. | Feit | midden | Een koper zonder Blender-ervaring die de stappen volgt. |
| A6 | De kaart noemt "de losse delen in kleur", dat is nu gelijk aan het beeld. Het zijn geen uitgeklapte delen en dat staat er ook niet meer. | Feit (kaarttekst, niet beeld) | midden | Beeld bij 6,5 tot 9,4 s bekijken. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Er is geen productcode of test gewijzigd en niets aangepast om te slagen. `architectuur.md` hoeft niet bij: het gaat om winkelbeelden en tekst. | Feit | hoog | tests en architectuur |
| B2 | De bestanden zijn kort: `maak_hero.py` 76 regels, de keuring 91, de kaart 99. | Feit | hoog | ±400 regels |
| B3 | Cijfers en beweringen op de kaart dragen GEZIEN of GOK, zoals het effect op verkoop (GOK) en of een winkel de GIF laat bewegen (GOK). | Feit | hoog | GEZIEN/DERDEN/GOK |
| B4 | De tekst bevat geen persoonsgegevens. In de schermopname kunnen paden of een gebruikersnaam in beeld staan. Dat kan ik niet zien. | Vermoeden | laag | geen persoonsgegevens |
| B5 | Het beeld is een echte Blender-opname met een CC0-avatar. Er zit geen AI-beeld in en er is geen print in beeld. Dat is de bewering van de kaart en niet door mij gezien. | Vermoeden | midden | geen AI-beeld |
| B6 | De kaart wil de GIF als eerste beeld bij GESLAAGD in de blinde test. Set en uitslag zitten niet in deze wijziging. Het commitbericht noemt de blinde test wel. | Feit | hoog | blinde test (organisatie/blindtest/) |
| B7 | `maak_hero.py` gebruikt vaste Windows-lettertypepaden (`C:/Windows/Fonts/`). Het script draait zo niet op een andere machine of in CI. | Feit | hoog | kan, geen regel |
| B8 | `keuring-hero-2026-12-10.md` zegt "nog niet gecommit" en noemt de voetregel "Blenderのリグ". Het script gebruikt al "リグ付きモデル". Het keuringsbestand is dus deels verouderd. | Feit | hoog | kan |
| B9 | De kaart gebruikt gewone woorden en geen gedachtestreepjes. | Feit | hoog | taalregel |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| C1 | De loop eindigt op de figuur in gekleurde delen, 1,5 s stil. Dat is een goede beloning (vermoeden uit de code en de kaart). De delen staan wel op hun plek en zijn niet uitgeklapt. | Een echte Exploded view-opname aan het eind. Het paneel heeft die functie. | midden |
| C2 | De kop zegt "3 clicks" en de loop toont vier genummerde stappen. Een koper telt mee. | Stap 3 zonder nummer, of vier stappen in de kop. | klein |
| C3 | Op BOOTH staat "Rig in. Joints out." in het Engels midden in de Japanse tekst, met een uitleg tussen haakjes. Dat kan stroef lezen. | Een Japanse lezer laten meelezen. | klein |
| C4 | De eerdere agent noemde Blender-rommel aan de rechterrand en zwarte botlijnen bij stap 1. Dat kan ik niet zien. | Uitsnede iets strakker, smalle paneelstrook weg. | klein |

## Deel C: is het goed genoeg?
Geen blindtestuitslag in de wijziging. Het eerste beeld van de loop (de poster) is bedoeld als hoofdbeeld, dus zonder GESLAAGD is het akkoord nee. Ik zag geen beeld en kan geen cijfer onderbouwen met een vergelijking naast een concurrent. De eerdere agent gaf 8, 8 en 8. Dat zijn precies de grenswaarden en ik heb ze niet kunnen controleren.
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | geen (niet gezien) | Ik kon het niet naast NB Figure Joints leggen. De kaart noemt dat de beste. |
| Zou ik het zelf kopen of bekijken op basis van dit? | geen (niet gezien) | De opbouw (droom, dan beeld, dan details) is verstandig, maar dat zegt niets over de uitvoering. |
| Zou Thijs er trots op zijn? | geen (niet gezien) | Daan of Iris moeten dit zien. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
1. De blinde-testuitslag voor de poster of het eerste beeld ontbreekt in de wijziging (B6). Laat `organisatie/blindtest/uitslag/click-joints-pro-hero-loop-<datum>.md` met GESLAAGD zien. Of zet in de kaart vast dat de GIF alleen als tweede beeld gaat, dan vervalt dit punt voor het hoofdbeeld.
2. Een mens (Daan of Iris) keurt het beeld zelf, met cijfers voor deel C naast NB Figure Joints. Ik kan dat niet, en 8, 8, 8 van een andere agent staat op de grens zonder dat ik het kon nalopen. Controleer ook of er paden of namen in de opname staan (B4).

**Kan**
1. Haal "or Tripo" weg zolang er geen Tripo-model door de e2e is gegaan, en wees voorzichtig met "Works with" voor Meshy (A4).
2. Zet een halve zin lager op de pagina bij de .vrm-stappen, zodat "No Blender experience needed" en "a little Blender" elkaar niet tegenspreken (A5).
3. Maak het script onafhankelijk van `C:/Windows/Fonts/`, bijvoorbeeld met een lettertypemap naast het script (B7).
4. Werk `keuring-hero-2026-12-10.md` bij: "nog niet gecommit" en de voetregel zijn verouderd (B8).
5. Overweeg een echte Exploded view als einde (C1) en stap 3 zonder nummer (C2).

---
Automatische keurder, model `claude-sonnet-5-5`, 33300 tokens in, 7582 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
