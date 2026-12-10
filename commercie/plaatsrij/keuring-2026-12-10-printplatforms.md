# Keuring printplatforms gratis VRoid-figuur (kit D), do 10 dec 2026, aparte keurder (Claude, niet de maker)
Wat ik keurde: `commercie/plaatsrij/2026-12-10-printplatforms.md` (niet gecommit, stand do 10 dec avond)
Akkoord: nee

Bronnen die ik zelf bekeek: `producten/blender-gewrichten/winkel/plak-gratis-avatarkit.md`, `ontwerp/pro-avatar-kit-d/LEESMIJ.md`, de drie beelden (Read), Printables-API model 1944474, GitHub-API release `printkit-d-30cm`, de MakerWorld-wiki (curl, 200), `organisatie/besluiten.md` met archief 24 nov t/m 3 dec, `commercie/geplaatst.md`, `producten/blender-gewrichten/proeven/kit-d-slicer.md`, `keuring/1000/keuring.md`, blinde test `click-joints-kit-d-vierkant-printables-2026-12-06-1441.md`. `check.py`: OK.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Release klopt: 10 losse `AvatarSample_D_Body_*.stl` (1,09 tot 9,41 MB, elk 6 dl), fit_test.zip 1,37 MB (8), gratis zip 14,56 MB (9), README (8), exploded.jpg (10). Romp is 8,9 MB, hoofd 9,4 MB: "9,4 MB (hoofd, romp)" is afgerond maar eerlijk genoeg. | feit (GitHub-API) | hoog | |
| A2 | Feiten van de kit (30 cm, 10 delen, 9 gewrichten, 0 tot 135°, heupen 0 tot 60°, kogels ±20°, 0,20 mm, fit test 0,10 tot 0,30) zijn gelijk aan de gekeurde kaart en aan Printables 1944474. | feit | hoog | |
| A3 | Slicerregel (PrusaSlicer 2.7.2, MK4, 7,5 uur, 134 g) klopt met `proeven/kit-d-slicer.md` (7h 32m, 134 g), keuring #1000 en het schermbeeld (Total 7h32m). Staat als schatting met "we did not print this figure ourselves". | feit | hoog | |
| A4 | Printables-cijfers: API geeft downloadCount 5 en dezelfde titel. Likes, 43 keer getoond en de zoekplekken kon ik niet nakijken (alleen die drie velden opgevraagd). | feit (deels) | midden | volledige API-query op views/likes |
| A5 | MakerWorld-citaten letterlijk GEZIEN op de wiki: "at least three real printed images from different angles", "Missing Real Printed Images", "removal, reduced visibility", "Failure to Meet CC0 Model Requirements: Publishing a model under the CC0 license without including photos of a personally printed physical object", "advertising or marketing content". **Besluit "niet plaatsen" is juist** en past bij geplaatst.md 3 dec 16:03 (het formulier vroeg toen al 3 echte printfoto's). | feit | hoog | |
| A6 | Beelden: alle drie echt render of schermbeeld, geen AI, geen foto van een print. Op het vierkant staat "Rendered in Blender"; inhoud klopt met de tekst (10 parts, 9 joints, 30 cm, scharnieren, kogels). Hoofdbeeld kit-d-1200x1200 is GESLAAGD in de blinde test (6 dec 14:41, plek 1,0). | feit | hoog | |
| A7 | Nergens "wij printten", "klikt", "not print tested", "in one click", v1.3 of nepcijfers. "turns your own VRoid avatar ... into a figure like this": rokpanelen weghalen zit sinds Pro 1.2.19 (live 9 dec) in de winkelversie, dus het verbod uit de oude kaart ("geen Pro does the same with yours") geldt niet meer. | feit | hoog | |
| A8 | **Thingiverse botst met een vastgelegde lijn**: geplaatst.md 3 dec 16:03 (hoofdchat): Thingiverse weigert sinds maart 2026 door AI gemaakte content (DERDEN, all3dp) en "Geen nieuwe uploads op Thingiverse en MyMiniFactory." De kaart zet Thingiverse in plakkaart A mét het AI-vinkje ja en noemt die lijn niet. Gevolg: kans op weghalen, en werk tegen een staand besluit in. | feit | hoog | all3dp-artikel in Chrome (curl 403); een latere regel die het terugdraait (niet gevonden) |
| A9 | De kaart doet alsof Thangs, Cults3D en Thingiverse onbekend terrein zijn ("niet te lezen (GOK)", "inloggen met het Dortus-account als dat er is", "Een nieuw account aanmaken is gratis (GOK)"). In geplaatst.md staat: Thangs-account (model 1672874, eigen licentie aanmaken nodig, AI-instelling), Cults3D thijs_dortus ("Made with AI"-vinkje, links als tekst), Thingiverse (3 things, sinds 28 nov). Besluiten 4 dec 12:50: "Thangs en Cults stonden op geen AI (fout); nu AI aan". | feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | **AI staat in de beschrijving zelf.** Besluit 3 dec 15:48 (Thijs, "wees gewoon eerlijk"): "waar een site vraagt of AI is gebruikt, vinken we eerlijk ja aan ... **In titels en teksten zelf blijft AI weg.**" Ook besluiten.md (19 nov, 24 nov): "Nergens AI vermelden in titels, teksten of mails". De gekeurde kaart van de kit: "Niet in de tekst: ... AI." Printables 1944474 heeft ook geen AI-regel in de tekst. | feit | hoog | besluit 3 dec 15:48; harde regel 5 |
| B2 | Het advies over het vakje ("AI-assisted" kiezen; bij alleen "AI-generated" ja aanvinken) is in lijn met besluit 3 dec 15:48, dat Thingiverse "AI Generated Content" uitdrukkelijk noemt. Op zich eerlijk en niet misleidend als het vinkje staat en de tekst zwijgt. Maar op Thingiverse betekent dat vinkje juist dat het model geweerd kan worden (A8). | feit | hoog | harde regel 5 |
| B3 | GEZIEN/DERDEN/GOK overal gezet; GOK eerlijk genoemd bij categorieën en regels. | feit | hoog | |
| B4 | Geen persoonsgegevens (`check.py` OK). De GitHub-gebruikersnaam staat al overal openbaar. | feit | hoog | harde regel 2 |
| B5 | Geen gedachtestreepjes in het Nederlands; het enige streepje staat in een geciteerde Printables-titel. | feit | hoog | regel 8 |
| B6 | Lengtes (python): titel 90 tekens, samenvatting 138, beschrijving 2.245 tekens. Limieten per platform onbekend (GOK); de kaart zegt wat te doen als het niet past, behalve bij de titel. | feit | hoog | |
| B7 | Eigen utm per platform (thangs, cults3d, thingiverse; utm_medium=free-kit, campaign gratis-kit-d). Goed. | feit | hoog | |
| B8 | Zelfpromotie: één regel naar dortus.com/avatar, geen prijzen, geen winkellinks. Goed voor gratis-modelsites. | feit | hoog | |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Opening "An anime figure on your desk that you can pose" verkoopt de droom en staat in titel, samenvatting en eerste zin; zoekwoorden zitten erin. Niet braaf. | | |
| C2 | Bijschrift "Render in Blender, not a photo of a print." past niet onder `kit-d-slicer.png` (dat is een schermbeeld van PrusaSlicer). | eigen bijschrift: "PrusaSlicer preview: all 10 parts on one bed." | klein |
| C3 | Titel zegt "from a VRoid Avatar", de rest zegt "VRoid sample avatar". | "from a VRoid Sample Avatar" als de titel dat toelaat (97 tekens) | klein |
| C4 | Licentie-terugval: bij CC BY zegt de tekst nog steeds "License: CC0, like the original. Use it however you like." | voor dat geval één vervangzin klaarzetten | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Hoofdbeeld won de blinde test tegen Dummy 13 Joints+ (Printables 872458) en twee andere; tekst is helder en compleet. Een echte printfoto mist, dat is eerlijk zo. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Gratis, CC0, duidelijke gewrichten en fit test; de VRoid-zoeker vindt precies wat hij wil. |
| Zou Thijs er trots op zijn? | 8 | Ja, na het weghalen van de AI-alinea en de Thingiverse-kwestie. |

## Moet (blokkeert akkoord)
1. **AI-alinea uit de beschrijving.** Exacte zin: "AI-assisted: the add-on that cut these joints was written with help from AI coding assistants. The avatar is a VRoid sample, and the pictures are Blender renders; no generative image or 3D model was used." Waarom: besluit 3 dec 15:48 van Thijs zegt "In titels en teksten zelf blijft AI weg"; alleen het vakje eerlijk aanvinken. Dezelfde reden: weghalen in de AI-vraag-regel "met in de tekst de regel uit de beschrijving hieronder" en "zet dan de uitleg in de tekst". Wil de maker die uitleg toch, dan is dat een nieuw besluit voor de hoofdchat of Thijs, niet iets voor deze kaart.
2. **Thingiverse eruit, of het staande besluit noemen en de keuze bij de hoofdchat leggen.** Exacte zin in de kaart: "**Thingiverse** | 403 op zoek en beleid | niet te lezen (GOK) | plakkaart A". Waarom: geplaatst.md 3 dec 16:03 (hoofdchat): Thingiverse weert sinds maart 2026 door AI gemaakte content en "Geen nieuwe uploads op Thingiverse en MyMiniFactory." Met het AI-vinkje ja (dat we eerlijk moeten zetten) loopt het model kans op weghalen. De kaart zwijgt hierover.

## Kan (mag later)
1. Deel 3 en 5 bijwerken met wat we al weten (A9): accounts bestaan (Thangs, Cults3D thijs_dortus, Thingiverse), Thangs vraagt een eigen licentie aan te maken, Cults3D zet links als tekst, en beide hebben een AI-instelling die sinds 4 dec op "AI" staat. Stap 2 ("account aanmaken") vervalt dan.
2. Bijschrift apart voor het slicerbeeld (C2).
3. "VRoid Sample Avatar" in de titel (C3); zeg wat te doen als een titelveld korter is dan 90 tekens.
4. Vervangzin voor de licentie als een platform geen CC0 heeft (C4).
5. Na plaatsen ook een regel in de besluiten of geplaatst.md over Thangs en Cults3D en AI-regels die de hoofdchat in stap 1 leest, zodat de volgende kaart het niet als GOK hoeft te schrijven.

## Nakeuring (do 10 dec 2026, zelfde aparte keurder)
Akkoord: ja

- Moet 1, opgelost: de beschrijving heeft geen AI-regel meer (python: 0 regels met "AI" in het codeblok). De AI-vraag-regel zegt: vakje eerlijk ja, laat het aan op Thangs en Cults3D, geen AI in de tekst, met besluit 3 dec 15:48. Eerlijk en volgens de regel.
- Moet 2, opgelost: Thingiverse staat op "Niet plaatsen" in deel 3 en deel 6, met het besluit van 3 dec 16:03 en de bron van all3dp (DERDEN). Plakkaart A, de utm-lijst en stap 5 noemen alleen Thangs en Cults3D.
- Kan-punten goed verwerkt: deel 3 en stap 2 gebruiken de bestaande accounts en wat geplaatst.md weet (licentie op Thangs, links als tekst op Cults3D, AI-instelling). Het slicerbeeld heeft een eigen bijschrift. De titel is 97 tekens (geteld) en wordt korter in twee stappen, 84 en 77 tekens (klopt). Er is een vervangzin voor CC BY. Stap 4 zet de gelezen regels in geplaatst.md.
- `check.py`: OK.
- Kan (klein, blokkeert niet): "daar staat nu alleen Printables" in de inleiding gaat over deze kit. Dortus heeft al andere modellen op Thangs en Cults3D. Eventueel "staat deze kit nu alleen op Printables".
