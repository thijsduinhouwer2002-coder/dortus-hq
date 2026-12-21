# Keuring PRO-2112-E forum, ma 21 dec 2026 rond 12:20, keurder (aparte Claude)
Wat ik keurde: `organisatie/codex/team/verkoop-2112/forum.md` (Engels antwoord onder de naam van Thijs op de itch-reactie "Too thin here for a ball joint"), tegen rij PRO-2112-E in `organisatie/codex/aan-claude.md`.
Webpagina's gelezen met `curl` in Bash, nooit met WebFetch. Niets gewijzigd aan forum.md, niets geplaatst.

**Eindoordeel: NIET AKKOORD** (één moet-punt, klein werk; daarna nakeuring alleen op dat punt).

## De vijf toetsen
| # | Toets | JA/NEE | Bewijs (GEZIEN met curl 21 dec, 11:14 UTC) |
|---|---|---|---|
| 1 | Vraag staat echt open en onbeantwoord, datum klopt | JA | De reacties staan gewoon in de HTML van https://thijs-dortus.itch.io/click-joints (geen aparte URL nodig). Precies 1 post (`post-18176607`), `post_date title="2026-12-08 03:46:55"`, "13 days ago", direct daarna sluit de lijst; geen reply eronder. Ook https://itch.io/post/18176607 toont 1 post. Tekst letterlijk gelijk aan forum.md. Datum "rond 8 dec" klopt (8 dec 03:46 itch-tijd). |
| 2a | 0.1.14 is live | JA | API extensions.blender.org: `click_joints 0.1.14`; productpagina noemt 0.1.14 (11 keer). itch-download heet `click_joints_direct-0.1.14.zip`. Tag `click-joints-v0.1.14` manifest `version = "0.1.14"`. |
| 2b | Stap 1 "Edit > Preferences > Get Extensions, then update Click Joints" klopt met de docs | NEE | De docs noemen geen updatepad; alleen installeren: zip via "Install from Disk", of zoeken en Install vanuit Blender Extensions. De vrager reageert op de itch-pagina en heeft dus vrijwel zeker de itch-zip via Install from Disk geïnstalleerd (GOK, sterk). Zo'n installatie krijgt in Get Extensions geen updateknop; de zin stuurt hem dan naar een knop die er niet is. Zie moet 1. |
| 2c | "Too thin" = wand onder 0.8 mm of steekt uit, niets gesneden, rode draadbol | JA | Docs: "Too thin Wall under 0.8 mm, or the joint sticks out of the mesh. Not cut." en "nothing is cut: a red wire sphere marks the spot". |
| 2d | Op elke plek: maat is de oorzaak, kijk naar de maatregel in stap 1 | JA | Docs: "Every joint says Too thin here: check the size line in step 1 first; a wrong unit is the most common cause." |
| 2e | Convert to mm | JA, met kanttekening | Docs: "If the Click Joints panel shows Convert to mm, click it." In de docs komt dat ná het schalen naar 0.3 m; forum.md draait de volgorde om (eerst Convert, dan schalen). Werkt beide kanten op omdat Dimensions de eenheidschaal meeneemt, maar het is niet "letterlijk de docs". De rig-fout van Convert to mm (17,48 m werd 17,5 mm) is in de gratis versie hersteld sinds 0.1.10 (`schaal.py` in tag v0.1.14, `met_rig`), dus de knop is in 0.1.14 veilig. |
| 2f | Schalen naar 30 cm, S, 0.3 m, N > Item > Dimensions Z | JA | Docs letterlijk: "Select the armature, press S and scale it until the mesh is about 0.3 m tall ... press N and read Dimensions Z in the Item tab." |
| 2g | Diameter in stap 2, kleiner of Auto | JA | Docs: Diameter staat in "Step 2: Joint"; "Too thin with a typed diameter: make it smaller or turn Auto on." |
| 2h | Eerst een dikke plek (schouder, heup) | JA | Docs: "Move the cursor to a thicker part of the limb". Schouder en heup als voorbeeld is uitleg, geen belofte. |
| 3 | Kort, behulpzaam, eerlijk, betrokkenheid, geen verkooppraat, geen link, geen "we printed"/"it clicks"/beloftes | JA | 5 stappen plus 3 korte alinea's; eerste zin "I make Click Joints"; geen link, geen Pro, geen korting; geen print- of klikclaim. "I'll take a look" is een supportbelofte die we waarmaken (meerdere mails aan deze persoon), geen productbelofte. |
| 4 | Botst niet met eerdere privé-mails | JA, met kanttekening | Deze persoon kreeg 10 tot 13 dec zes gekeurde mails (`commercie/geplaatst.md` r.498 tot 657, `commercie/antwoorden/2026-12-1*`), en kocht Studio. In de mail van 12 dec stond juist dat Convert to mm bij zijn rig-figuur de oorzaak was (bug) en dat hij Unit Scale terug op 1.0 moest zetten. Het openbare antwoord zegt nu "click it". Geen echte tegenspraak, want hersteld in 0.1.10 en stap 1 is updaten, en het antwoord noemt niets uit de mails. Wel kan een lezer die vóór 0.1.10 al op Convert drukte met een verkeerde Unit Scale blijven zitten; zie mag 2. |
| 5 | itch-regels eigen belang en AI | JA | https://itch.io/docs/creators/quality-guidelines: AI-regels gaan over geüploade inhoud en tags; reclameverbod geldt voor "other projects' comments". Dit is onze eigen pagina en antwoord op een vraag, zonder reclame. Bij vragen naar AI: eerlijk ja (harde regel 5). |

## Cijfers
| Vraag | Cijfer | Waarom |
|---|---|---|
| Behulpzaam | 7 | Juiste diagnose en goede stappen, maar stap 1 werkt niet voor wie de itch-zip heeft, en dat is precies wie deze pagina leest. Na moet 1: 9. |
| Eerlijk | 9 | Elke zin heeft een bron in de docs; geen claims over printen of klikken; betrokkenheid in zin 1. |
| Toon | 9 | Vriendelijk, excuus voor het late antwoord zonder te kruipen, geen verkoop. |

## Moet (blokkeert akkoord)
1. **Stap 1 vervangen door een updatepad dat klopt voor itch-gebruikers.** Voorstel (bron: docs, installatiedeel): "Update to the latest free version (0.1.14): download the zip from this page and in Blender go to Edit > Preferences > Get Extensions, click the arrow at the top right, Install from Disk. If you installed it from Blender Extensions instead, you can update it there." Daarna alleen dit punt nakeuren.

## Mag (later of nu, blokkeert niet)
1. Volgorde stap 2 en 3 omdraaien zodat het letterlijk de docs volgt: eerst schalen naar ongeveer 0.3 m, dan Convert to mm als die knop er nog staat.
2. Eén zin voor wie vóór 0.1.10 al op Convert to mm drukte: "If you clicked Convert to mm in an older version, set Scene properties > Units > Unit Scale back to 1.0 first." (zelfde stap als de gekeurde mail van 12 dec, en de melding `klein_noot` in `schaal.py` wijst ook naar Unit Scale).
3. Zin 2 "A red wire sphere shows where it tried" eventueel "A red wire sphere marks the spot", letterlijker uit de docs.

Geen persoonsgegevens in dit bestand of in forum.md (de naam van de vrager staat niet in forum.md; check.py niet gedraaid, ik commit niet).

## Nakeuring, ma 21 dec 2026, keurder (dezelfde aparte Claude, enige nakeuring)
Wat ik keurde: het nieuwe antwoord in `forum.md` (6 stappen). Docs opnieuw gelezen met `curl` (https://dortus.com/click-joints/docs/).

| Punt | JA/NEE | Bewijs |
|---|---|---|
| Moet 1: stap 1 updatepad | JA | Docs letterlijk: "Free version: download the free zip. In Blender, open Edit > Preferences > Get Extensions, click the arrow at the top right, choose Install from Disk and pick the zip. Also on Blender Extensions". Stap 1 volgt dat woord voor woord; "download the zip from this page" klopt, want de itch-download is `click_joints_direct-0.1.14.zip` (GEZIEN eerder vandaag). "Update it there" voor Blender Extensions is gewoon Blender-gedrag, geen belofte van ons. |
| Mag 1: volgorde | JA | Nu eerst schalen (stap 3), dan Convert to mm "if it still shows" (stap 4), zoals in de docs. |
| Mag 2: nieuwe stap 2 (Unit Scale terug op 1.0) | JA, bron is genoeg | (a) Docs: "The button changes the unit scale of the scene ... The mesh itself is not scaled." Terugzetten van die ene waarde is dus precies het omgekeerde van de knop. (b) Dezelfde stap is getest en gekeurd in de mail van 12 dec (`commercie/antwoorden/2026-12-12-everret-42.md`, bron `ev42/p25_terug42/log.txt`: na Unit Scale 1.0 hetzelfde resultaat als vers geïmporteerd). (c) De add-on zelf wijst in 0.1.14 naar dezelfde plek (`schaal.py`, `klein_noot`: "set Unit Scale in Scene properties > Units"). Onschuldig voor wie de knop terecht gebruikte: stap 4 laat hem de knop in 0.1.14 opnieuw drukken. Stap 2 mag blijven. |
| Mag 3: rode draadbol | JA | "A red wire sphere marks the spot", letterlijk uit de docs. |
| Regels opnieuw | JA | Betrokkenheid in zin 1, geen link, geen verkoop, geen print- of klikclaim, geen persoonsgegevens, niets uit de privé-mails genoemd. |

Cijfers na nakeuring: behulpzaam 9, eerlijk 9, toon 9.

**Eindoordeel nakeuring: AKKOORD** (met stap 2 erin).
