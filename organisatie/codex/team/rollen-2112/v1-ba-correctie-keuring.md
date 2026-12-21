# Keuring V1 correctie bericht 48 Blender Artists, ma 21 dec 2026, aparte keurder (Claude, niet de maker)
Wat ik keurde: `organisatie/codex/team/rollen-2112/v1-ba-correctie.md` (werkkopie, nog niet gecommit), tegen de live tekst van https://blenderartists.org/t/1637109/48
Akkoord: nee (één moet-punt, klein; nakeuring alleen op dat punt)

Alles met curl gelezen op 21 dec, niets geplaatst, niet ingelogd, niets gedownload.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | De drie oude zinnen staan letterlijk zo in `/raw/1637109/48` (zin 1 aan het eind van bullet 2, "tend to snap at the neck" in bullet 3, de Printables-regel als eigen alinea). | Feit | hoog | curl `/raw/1637109/48` |
| A2 | Het blok "zo ziet het bericht eruit" is precies de live tekst min zin 1, min de Printables-regel, met alleen "snap" naar "break". Met een script nagerekend: identiek, geen andere wijziging. | Feit | hoog | difflib op raw tegen het blok: geen verschil |
| A3 | Postgegevens kloppen: post-id 5890239, Thijs-Dortus, created_at = updated_at = 2026-12-03T08:05:32.528Z, version 1, trust_level 0. | Feit | hoog | `/t/1637109/48.json` |
| A4 | Geen verboden zin gemist in de nieuwe tekst: geen "snap", "holds a pose", "it clicks", "any pose", "we printed", "print tested", "Make watertight fixes", geen strip. "click" komt alleen voor als "Click Joints" en "click Place joint" (knopnaam, staat zo in de docs). | Feit | hoog | zoekopdracht op het blok |
| A5 | Citaten forumregels kloppen letterlijk: guidelines ("bookmarks, likes, flags, replies, edits, and so forth. Use these tools to improve your own experience"), t/1285286 post 2 bartv (staf, 19 feb 2021), t/1586521 post 2 joseph (staf, 29 mrt 2025), t/1598841 post 1 joseph (staf, 24 jun 2025). | Feit | hoog | curl van de vier bronnen |
| A6 | Gevolg bij R4 is onvolledig: de AI-regel zegt zelf wat er gebeurt: "Sharing AI generated work won't result in account restrictions ... the thread will simply be closed and unlisted ... the content will just be removed", en de grens is "51% AI generated ... it's not allowed" (post 8). Dat maakt punt 4 (Thijs laten beslissen over verwijderen) sterker; het account loopt volgens de staf geen straf op. | Feit | hoog | t/1598841 post 1 en 8 |
| A7 | R2/R3: of de bewerkknop er is, is van buiten niet te zien (`can_edit` in anonieme JSON zegt niets). Terecht als GOK gemarkeerd; het plan (niet als nieuw antwoord plaatsen, blokkade melden) is juist. | Feit (dat het onbekend is) | hoog | in Chrome ingelogd kijken |
| A8 | Zinnen die blijven, getoetst aan de docs (curl https://dortus.com/click-joints/docs/): "two watertight parts" staat er letterlijk; "Step 2: Joint (ball and pin)"; "Clearance (mm) Default 0.20 mm Range 0.05 to 1.00 mm" dekt "clearance you set in millimetres"; "Shift + right click ... then click Place joint" dekt de 3D-cursorzin; "thinnest wall around the joint is 1.5 mm or more" dekt de wandzin. "turns ... without wobble" is dezelfde maat als de docs ("the one that turns without wobble"). | Feit | hoog | docs |
| A9 | De zin "For a figure around 15 cm, balls of 6 to 10 mm are a good place to start." botst met ons eigen product en met de bullet erna. Op 15 cm schaal is een pols rond 5 mm en een enkel rond 6 mm breed (menselijke maten x 15/170, GOK); een bal van 6 mm plus 1,5 mm wand rondom vraagt minstens 9 mm. Onze docs zeggen dat Auto begint bij "60% of the narrowest width of the mesh at the cut", standaard 5.0 mm. Een lezer die 6 mm in pols of enkel zet, krijgt een te dunne wand, terwijl hetzelfde bericht 1,5 mm wand eist. Bovendien geen bron (GOK). **Besluit keurder: weghalen** (paste ook bij de lijn "alleen weghalen" van R4). | Feit (docs, eigen bericht) en vermoeden (lichaamsmaten) | midden-hoog | docs #Diameter; maten nameten op een 15 cm figuur |
| A10 | Beide links in het bericht hebben 0 kliks (`link_counts`: extensions 0, printables 0). Er is geen antwoord op bericht 48 (reply_count 0), dus weghalen breekt geen citaat of reactie van een ander. | Feit | hoog | `/t/1637109/48.json` |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Elke wijziging heeft de juiste regel: "holds a pose" en "snap" C3, de strip B3 (ingetrokken 21 dec 18:39, docs tonen "The free fit test strip is being updated"). | Feit | hoog | claimlijst C3, B3 |
| B2 | Het is een correctie, geen nieuw antwoord: alleen weghalen en één woord. Geen nieuwe belofte erbij. | Feit | hoog | opdracht, CLAUDE.md regel 5 |
| B3 | Bewerken laat de hoofdchat doen in Chrome; maker plaatst niets. Punt 4 legt verwijderen bij Thijs. | Feit | hoog | CLAUDE.md regel 4 en 6 |
| B4 | Geen persoonsgegevens in het voorstel; accountnaam Thijs-Dortus is openbaar. | Feit | hoog | regel 2 |
| B5 | Cijfers met bron: "18 dagen" (3 tot 21 dec) klopt; GOK netjes benoemd bij R2 en bij de 6-10 mm-zin. | Feit | hoog | regel 5 |
| B6 | De link naar extensions.blender.org heeft geen utm_source. Bij een bewerking die alleen moet weghalen hoort hij niet aangepast te worden; noteren voor de volgende nieuwe post. | Feit | hoog | CLAUDE.md "Meten" |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Na het weghalen eindigt bullet 2 op "let friction come from a tight spot" zonder uitleg; leest nog goed, iets korter. | Niets toevoegen (R4). | klein |
| C2 | Bullet 1 zonder de 6-10 mm-zin blijft bruikbaar advies ("bigger than looks necessary"). | Weghalen is genoeg. | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 7 | Nette, precieze correctie, maar met de 6-10 mm-zin blijft er advies staan dat botst met de 1,5 mm-wand en met Auto in onze eigen docs. Vergeleken met de beste forumantwoorden in dezelfde draad (DinoReplicas, eigen printervaring): die noemen geen maten die ze niet zelf gebruikten. Zonder die zin een 8. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Eerlijk, geen verkooptaal, disclosure vooraf, werkende link (200). |
| Zou Thijs er trots op zijn? | 8 | Ruimt drie fouten op zonder nieuw lawaai; punt 4 eerlijk over de AI-regel. |

## Moet (blokkeert akkoord)
1. Zin "For a figure around 15 cm, balls of 6 to 10 mm are a good place to start." ook **weghalen** (tabel als vierde rij met regel "CLAUDE.md regel 5: niet meer beloven dan getest; botst met 1,5 mm wand en Auto 60% in de docs", en het blok "zo ziet het bericht eruit" bijwerken).

## Kan (mag later)
1. Bij R4 het gevolg uit de regel zelf noemen: geen accountstraf, de inhoud wordt weggehaald of de draad gesloten en unlisted; grens 51% AI (t/1598841 post 1 en 8).
2. Bewerkreden: "removed outdated link" is eerlijk (de strip wordt bijgewerkt); leeg laten is ook goed.
3. Het Printables-model 1929497 zelf: de eigenaar van de strip-pauze nagaan of die pagina ook gepauzeerd of aangepast is (buiten deze keuring).
4. Voor een volgende nieuwe post: utm_source op de extensions-link.

## Nakeuring 21 dec
Nakeuring 21 dec 21:19 NL, aparte keurder (Claude, niet de maker). Alleen moet 1 en of de wijziging iets nieuws stuk maakt. Live tekst opnieuw met curl gelezen (`/raw/1637109/48`), niets geplaatst, niet gecommit.
Akkoord: ja

| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| N1 | Moet 1 opgelost: ja. Tabel rij 3: "For a figure around 15 cm, balls of 6 to 10 mm are a good place to start." met regel "CLAUDE.md regel 5: niet meer beloven dan getest. Het botst met de wand van 1,5 mm en met Auto (60% van de smalste breedte) in de docs (keuring, moet 1)" en nieuwe zin "**Weghalen.**" | Feit | hoog |
| N2 | Blok "Zo ziet het bericht eruit": bullet 1 eindigt nu op "so it wears far slower." "6 to 10" komt in het hele bestand alleen nog voor als oude zin in de tabel. | Feit | hoog |
| N3 | Regel voor regel vergeleken (difflib, live raw tegen het blok): precies vier verschillen en niets anders: (1) 6-10 mm-zin weg uit bullet 1, (2) "holds a pose"-zin weg uit bullet 2, (3) "snap" wordt "break" in bullet 3, (4) Printables-regel met lege regel weg. Alle andere regels letterlijk gelijk. | Feit | hoog |
| N4 | Geen nieuwe fout: blok bevat geen "snap", "holds a pose", "printables", "clicks", "strip". Chrome-stappen zeggen "vier wijzigingen: rij 1 tot 4", klopt met de tabel. Kan-punt 1 (gevolg AI-regel) is bij R4 ook verwerkt. `check.py`: "Controle openbare repo: OK". | Feit | hoog |

| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | De botsende maat is weg; wat blijft is algemeen advies dat klopt met onze docs, net als de beste antwoorden in de draad (geen maten die niet zelf gebruikt zijn). |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Ongewijzigd: eerlijk, disclosure vooraf, werkende link. |
| Zou Thijs er trots op zijn? | 8 | Ruimt nu vier zwakke plekken op met alleen weghalen en één woord. |

Open moet-punten: geen. Kan-punten 2 tot 4 uit de eerste keuring blijven staan.
