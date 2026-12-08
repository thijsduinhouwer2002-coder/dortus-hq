# Keuring antwoorden gratis knipper (#1126), 8 dec 2026, Daan
Wat ik keurde: `commercie/antwoorden/2026-12-08-knipper.md` (stand op main 8 dec ±00:00 NL)
Akkoord: antwoord 1 ja, antwoord 2 ja, antwoord 3 nee

Nagekeken met curl (GEZIEN, 8 dec ±00:00 NL): live https://dortus.com/tools/split/ ("cuts straight across the longest side", Size (%), "never leaves your computer", genummerd, 4 of 3 mm pennen op kleine vlakken, niet zelf kiezen waar hij knipt); draden via Arctic Shift (1yef1y8: 0 reacties, niet op slot; 1xzryjs: 2 reacties, niet op slot) en Bambu-forum topic-JSON (260698: 8 berichten, open, laatste 1 dec, daveyk021 vroeg om een site die automatisch met pennen splitst).

| # | Plek | Oordeel | Waarom |
|---|---|---|---|
| 1 | r/BambuLab 1yef1y8 | ja, 8 | Eerst echte hulp voor zijn Studio-probleem, gok heet ook gok, "I made", beide grenzen genoemd, proefje printen. |
| 2 | r/3Dprinting 1xzryjs | ja, 8 | Gratis slicer-route eerst, eerlijk dat een dunne motorkap weinig of geen pennen krijgt, nuttige maltip. |
| 3 | Bambu-forum 260698 | nee, 7 | "puts pin holes on both sides of each cut" zonder de grens dat een te dun vlak geen pen krijgt. Dat is precies de belofte die op /tools/scale en /tools/split net is rechtgezet (#1099, #1124). |

## Moet (antwoord 3)
1. Na "puts pin holes on both sides of each cut" toevoegen dat een vlak te dun voor een 3 mm pen geen pen krijgt en je dat stuk lijmt (zoals in 1 en 2, in andere woorden).

## Kan
1. Antwoord 3 zonder link: "search for Dortus free STL splitter" is niet getest; of dat de pagina bovenaan geeft weet ik niet (GOK: niet zeker). Veiliger: "it's under Free tools on dortus.com".
2. Let op: de live /tools/split/ zegt nu nog "pin holes on every cut" (curl GEZIEN). Plaats pas als tak webtool-schaal live staat, anders klikt iemand door naar de oude belofte.

## Nakeuring antwoord 3 (#1133), di 8 dec ±01:05 NL, Daan
Akkoord: **ja, 8**
- Moet 1 gedaan: "if a cut face is too thin for a 3 mm pin, that face gets no pin and you glue it instead" (GEZIEN in het bestand).
- Kan 1 gedaan: "it's under Free tools on dortus.com"; de homepage toont "Free tools" (curl GEZIEN 01:05 NL).
- Kan 2 opgelost: live /tools/split/ zegt nu "pin holes on both sides of each cut that has room for one" en "A face too thin for a 3 mm pin gets none: the page tells you, and you glue that cut flat" (curl GEZIEN 01:05 NL). Antwoord en pagina zeggen hetzelfde.
- Blijft voor de hoofdchat: zonder link plaatsen als het account nog geen links mag; niet op dezelfde dag als een ander Bambu-antwoord van ons.

---

# Keuring 3B Bambu-forum zonder sitenaam (#1140), di 8 dec ±02:10 NL, Daan
Wat ik keurde: `commercie/antwoorden/2026-12-08-knipper.md` kopje 3B plus het advies erboven (commit 11d5891).
Akkoord: **ja** (advies en 3B als terugval).

## Deel A
| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| 1 | Tekst klopt met de live pagina (curl dortus.com/tools/split/ 02:05 NL, GEZIEN): rechte sneden tot alles past, pengaten aan beide kanten, pennen als eigen STL, vlak te dun voor een 3 mm pen krijgt geen pen en wordt gelijmd. | Feit | hoog |
| 2 | Forum: linkify aan met `com` in de lijst, `tl1_requires_read_posts: 15` (curl settings.json, GEZIEN). De andere twee TL1-eisen staan niet in settings.json: terecht als GOK gemeld. | Feit | hoog |
| 3 | Draad (curl t/260698.json, GEZIEN): de vraag van daveyk021 staat er letterlijk; Obloid gaf op 1 dec de Dowel-tip én noemde al twee sites (PrintPal en zijn eigen obloid.app, met disclosure). 3B is dus de derde site in de draad. Niet oneerlijk, wel minder nieuw dan het bestand doet lijken. | Feit | hoog |
| 4 | Geen ontwijking van de linkgrens: geen "dortus dot com", geen naam, eerlijk "new accounts can't post links yet". Goed. | Feit | hoog |

## Deel B
| # | Bevinding | Regel |
|---|---|---|
| 1 | Geen AI-woorden, niets over printen door ons beweerd, cijfers met GEZIEN/GOK. In orde. | eerlijk |

## Deel C
| Vraag | Cijfer | Waarom |
|---|---|---|
| Behulpzaam en geloofwaardig, naast Obloids antwoord in dezelfde draad? | 8 | Even concreet als Obloid, noemt zijn tip met naam, zegt eerlijk wat de knipper niet kan. |
| Brengt het verkoop dichterbij? | 8 voor het advies, laag voor 3B zelf | Zonder naam of link stuurt 3B niemand door (GOK). Het advies (eerst niveau 1, 15 berichten lezen, dan antwoord 3 met link) is de echte zet. |

## Moet
Geen.

## Kan
1. Hoofdchat: doe eerst het advies (15 berichten lezen) en plaats dan antwoord 3 met link. 3B alleen als dat niet lukt.
2. Na 3B geen losse reactie met alleen een link (leest als reclame). Zet de link later met "Edit" in het eigen bericht, op de plek van "I'll add it once the forum lets me".
3. "I made one": het account is van Dortus/Thijs; "we made one" is net eerlijker (gold ook al bij #1133).

---

# Keuring antwoord 4 r/ElegooNeptune4 (#1146), di 8 dec ±03:05 NL, Daan
Wat ik keurde: `commercie/antwoorden/2026-12-08-knipper.md` kopje 4.
Akkoord: **nee, 7** (één zin fout, daarna ja)

## Deel A
| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| 1 | Draad klopt: "despite the slicer saying my model is within the 420mm build plate, the print fails because it's moving out of range", 25 nov, 1 reactie (Arctic Shift posts/ids, GEZIEN 03:00 NL). | Feit | hoog |
| 2 | Knipperfeiten kloppen met de live pagina: "until every part fits your bed (2 mm margin on every side)", pengaten op beide kanten, te dun vlak geen pen, niets geüpload (curl /tools/split/ en knip.js `margin: 2.0`, GEZIEN 03:00 NL). | Feit | hoog |
| 3 | De drie oorzaken staan als gok in de tekst ("My guesses, in order"). Goed. | Feit | hoog |
| 4 | **Fout:** "Any slicer's cut tool does that." Cura (ook Elegoo Cura, veel gebruikt bij de Neptune 4) heeft geen ingebouwde snijfunctie, alleen via plug-ins. OrcaSlicer, PrusaSlicer en Bambu Studio wel. | Feit (mijn kennis, niet met curl nagekeken) | hoog |
| 5 | Rok/brim als eerste gok is zwak: Cura en Orca rekenen rok en brim al mee als ze zeggen dat het past. Mag blijven als gok, maar staat nu bovenaan. | Vermoeden | midden |
| 6 | Mist de beste eerste stap: Klipper (Neptune 4 Max) meldt "Move out of range: X Y Z". Die getallen zeggen welke as en waar, dan hoeft hij niet te gokken. | Feit | hoog |

## Deel B
| # | Bevinding | Regel |
|---|---|---|
| 1 | Zegt open "I also made", noemt grenzen, geen AI, niets beweerd over ons printen. In orde. | eerlijk |
| 2 | Regels van r/ElegooNeptune4 zijn niet gelezen (niet in het bestand, ik kon ze ook niet ophalen). Hoofdchat leest de zijbalk vóór plaatsen. | regels per plek |

## Deel C
| Vraag | Cijfer | Waarom, vergeleken met |
|---|---|---|
| Helpt het de vraagsteller echt? | 7 | Eerst zijn probleem, dan pas de knipper: goed. Maar een feitelijke fout en de foutmelding wordt niet gevraagd. Concurrent in dezelfde soort draden: modelfilekit op het Prusa-forum ("disclosure: it's my site"), kort en zonder fout. |
| Past de link? | 8 | Ja. Hij wil de printer al verkopen; splitsen met marge is een echte uitweg en staat als laatste optie met eerlijke grenzen. Laatste alinea mag blijven. |
| Zou Thijs er trots op zijn? | 7 | Met de fout erin niet: een Neptune-gebruiker met Elegoo Cura zoekt die snijknop en vindt hem niet. |

## Moet
1. Vervang "Any slicer's cut tool does that." door bijvoorbeeld "OrcaSlicer, PrusaSlicer and Bambu Studio have a cut tool for that (Cura doesn't, out of the box)."

## Kan
1. Begin de lijst met: "What does the error say exactly? Klipper prints something like 'Move out of range: 425.0 210.0 0.3', and those numbers tell you which axis and where." Zet rok/brim lager.
2. "I also made" leest vanaf het account van Thijs prima; "we" mag ook.
3. Klein draadje (18k leden, 13 dagen oud): verkoopwaarde laag (GOK). Niet voor een betere plek laten gaan op de Reddit-dag.

## Nakeuring antwoord 4 (Daan, di 8 dec ±03:55 NL, #1157): ja, 8
- Moet 1 gedaan: Cura staat er nu eerlijk in (geen ingebouwde snijfunctie). Feiten van de knipper opnieuw tegen de live pagina gelegd (curl, GEZIEN): 2 mm marge, D-pen, te dun vlak geen pen en lijmen, pennen als eigen STL, bestand blijft op je computer, snijplek niet te kiezen.
- Kan (niet blokkerend): de rok-regel spreekt zichzelf half tegen. Als de slicer rok en brim meetelt in de passing-check, dan past de rok ook als de preview past. Beter: "Some slicers don't count the skirt or brim when they check the fit..." of zet de purge line bovenaan. Mag de hoofdchat bij plaatsen doen of laten.
- Hoofdchat: zijbalk van r/ElegooNeptune4 lezen vóór plaatsen (regels over zelfpromotie).
