# Keuring gratis tegen Pro (onderzoek en voorstel), 14 dec 2026, aparte keurder (agent)
Wat ik keurde: `producten/blender-gewrichten/gratis-tegen-pro-2026-12-14.md` (niet gecommit, werkmap 14 dec ±10:28 NL)
Akkoord: nee (drie kleine tekstpunten, geen nieuw onderzoek nodig)

Zelf nagekeken met curl op ma 14 dec 2026 ±09:27 UTC (10:27 NL): terms-of-service, listing click-joints, dortus.com/click-joints/, Gumroad gratis, de eigen zip op dortus.com, listing UniV. Repo: `meters/stand.md`, `commercie/plaatsrij/2026-12-12-gratis-tegen-pro-tijd.md` en de keuring ervan, `platformen/blender/verwijzing-pro.md`, `organisatie/besluiten.md` r. 103 en 105, `architectuur.md` sectie Direct-zip, knoplabels in `click_joints/*.py`.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Alle onderdelen van de opdracht zijn er: advies in 5 regels, tabel gratis tegen Pro, hoe ver je komt, letterlijke regels, 5 vergelijkbare add-ons, 3 nerf-opties met goodwill en regels, 8 ideeën gerangschikt, 2 gekozen. | feit | hoog | |
| 2 | Citaten 3.1, 3.3, 3.10, 6.1, 6.2 en 6.3 zijn letterlijk gelijk aan de pagina, "Last updated: 10 August 2026" klopt. | feit (curl) | hoog | |
| 3 | De Pro-alinea staat echt op de listing ("Click Joints Pro Want the whole figure at once ... cuts it into printable parts ... hinges that stop where your rig stops. It also makes a Fit test strip ... Get Click Joints Pro on Superhive or Gumroad"). Downloads 1007, versie 0.1.11, "Be the first to review". Besluit 11 dec 17:58 staat op r. 103. Advies regel 5 klopt en is terecht als moet. | feit (curl) | hoog | |
| 4 | dortus.com: in het blok bovenaan komt na "Get Click Joints Pro, $19" eerst "Try it free on Blender Extensions", daarna "Download the zip". De eigen zip is de direct-build (heeft `direct.py`) en is versie 0.1.10, Extensions 0.1.11. Klopt met het stuk. | feit (curl, zip uitgepakt) | hoog | |
| 5 | Gumroad gratis: "25% off Pro with code FREE2PRO, until December 17" staat er. Gumroad gratis 0 en Printables add-on 2 kloppen met `stand.md` r. 71 en 97. UniV-zin en 118621 downloads kloppen. | feit (curl) | hoog | |
| 6 | Tabel A1 steekproef: Load sample (117 mm), Convert to mm, Make watertight, 3MF en pen zitten in de gratis code; Figure from rig, Place hinge, Fit test strip, Make figurine alleen in `betaald/`. Klopt. | feit (grep) | hoog | |
| 7 | **Advies regel 2 en N1 zijn geen nerf.** "Bevriezen, v1.3 alleen in Pro" is al besluit van Thijs op 12 dec (`besluiten.md` r. 105: "Nieuwe waarde (v1.3) komt in Pro en Studio"). Thijs vraagt nu om "ietsje nerfen"; het stuk zegt in A2 zelf "gratis is te goed" en antwoordt dan met wat al besloten was, verpakt als "nerf licht". Thijs leest dan dat er iets verandert, terwijl er niets verandert. Het eerlijke antwoord is: "nerfen raden we nu af; N1 is al zo; de enige echte nerf is N2, en die kost dit en dit". | feit (besluit r. 105) | hoog | |
| 8 | **De 14-dagenregel voor N2 meet niets.** Beide gekozen ideeën werken alleen in de eigen build, en het stuk zegt zelf dat die bijna niemand bereikt (Gumroad gratis 0, Printables 2, dortus.com-bezoekers onbekend). Na 14 dagen is "geen klik naar Pro" dan bijna zeker, ook als de ideeën goed zijn, en dan volgt volgens het advies de zware nerf op 1007 gebruikers. De drempel moet een minimum aan bereik hebben (bijvoorbeeld pas oordelen na N downloads van de eigen zip) of een andere maat. | vermoeden (redenering) | hoog | aantal downloads van `click-joints-free.zip` per week (serverlog of tellerlink) |
| 9 | Lezing van 3.10 is redelijk: een grens die met betalen weggaat is "payments or keys ... blocking functionality". Een vaste grens zonder koopweg in Blender is strikt genomen niet 3.10 maar wel 3.3 ("fully functional"); het stuk noemt beide bij N3. Goed. De lezing "functie weghalen mag als de beschrijving het zegt" is ook redelijk, met de kanttekening dat het een lezing is en geen uitspraak van een moderator. | vermoeden (redelijk) | midden | schriftelijk antwoord moderator |
| 10 | Keuze idee 1 is goed (klein werk, en het verklaart waarom de eigen build niemand bereikt). Keuze idee 2 is zwak als tweede: het hangt helemaal aan idee 1 en raakt dus nu bijna niemand. Als tweede had idee 3 (listing) of een idee dat het kanaal van 1007 raakt meer verhouding gehad; idee 3 staat er wel als "moet, los van de keuze", dus het verschil is klein. | vermoeden | midden | bezoekers dortus.com/click-joints/ per week |
| 11 | Gemist: een gratis listing op Superhive (eigen build, naast Pro, met kruisverwijzing). Superhive is een van onze winkels en heeft eigen zoekverkeer van Blender-gebruikers die gewend zijn te kopen; het stuk noemt bij "eigen winkels" Superhive, Jinxxy en ArtStation niet. Of Superhive gratis producten met een slotknop toestaat is niet nagekeken. | vermoeden | midden | regels en zoekpositie Superhive voor gratis add-ons |
| 12 | Gemist: dortus.com linkt in de installatie-uitleg nog naar de Extensions-download van v0.1.10 (werkt, 200, maar oud; live is 0.1.11). Klein, maar het is precies het pad van idee 1. | feit (curl) | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen persoonsgegevens, geen geld uitgegeven, niets gebouwd of uitgebracht, besluiten bij Thijs gelegd (N2, prijs idee 6). | feit | hoog | 1, 2, 4 |
| 2 | Geen gedachtestreepjes, Nederlands, gewone woorden. 118 regels. | feit | hoog | 8 |
| 3 | **A2 Oordeel:** "iemand met geduld maakt met gratis in een half uur een complete poseerbare figuur" staat er als feit. De half uur is GOK (niet met een mens gemeten, de meting was een script), en "compleet" klopt niet: 8 van 9, nek geweigerd, knieën zonder eindstop. Zelfde fout als in de keuring van 12 dec ("by hand"). | feit | hoog | 5 |
| 4 | B2: "6 verkopen in totaal" is alleen Click Joints Pro; `stand.md` zegt 7 betaald totaal (plus Click Cuts 1). Noem het product. | feit | hoog | 5 (cijfers exact) |
| 5 | Teller-tekst "3 joints placed by hand" is hier wel eerlijk: het gaat om wat de gebruiker zelf deed, niet om onze test. | feit | hoog | 5 |
| 6 | Geen belofte van functies die er niet zijn: v1.3 wordt alleen als plan genoemd, niet als klanttekst. | feit | hoog | masterplan |

## Deel C: is het goed genoeg? (advies scherp en bruikbaar voor Thijs)
| Vraag | Cijfer 1 tot 10 | Waarom |
|---|---|---|
| Is het advies scherp? | 7 | De kern (het lek is het kanaal, niet de kracht) is goed en goed onderbouwd. Maar op de eigen vraag van Thijs ("nerfen?") geeft het een besluit dat al bestond als antwoord. |
| Kan Thijs er meteen op beslissen? | 7 | Ja voor idee 1 en de listing. Nee voor N2: de 14-dagenregel zou de zware nerf laten afgaan op een meting zonder bereik. |
| Zou Thijs er trots op zijn? | 8 | Onderzoek en bronnen zijn netjes en nagekeken; alle steekproeven klopten. |

## Moet (blokkeert akkoord)
1. Advies regel 2 en B1: zeg eerlijk dat N1 al besluit van 12 dec is (r. 105) en dus geen nerf; geef Thijs een rechte keuze: "nu niet nerfen" of "N2 (pen en gat alleen Pro), kost ...".
2. Advies regel 3 en B1: de 14-dagenregel voor N2 krijgt een minimum aan bereik (bijvoorbeeld pas oordelen na een vast aantal downloads van de eigen zip, met een teller die dat meet), anders gaat de zware nerf af op een lege meting.
3. A2 Oordeel: "in een half uur een complete figuur" wordt "8 van 9 gewrichten, zonder eindstops, naar schatting 20 tot 30 minuten (GOK)".

## Kan (mag later)
1. B2: "6 verkopen" wordt "Click Joints Pro: 6 (Gumroad 4, Superhive 2)".
2. Een gratis listing op Superhive (eigen build) als idee toevoegen, na nakijken van hun regels.
3. Een basiscijfer voor idee 1 toevoegen: bezoekers van dortus.com/click-joints/ per week, of eerlijk "onbekend".
4. Bij idee 1 noemen: de oude v0.1.10-downloadlink in de installatie-uitleg op dortus.com, en wat er gebeurt als iemand zowel de eigen build als de Extensions-versie installeert.
5. Overweeg idee 3 (listing) als eerste gekozen en idee 2 pas als idee 1 bereik heeft.

## Nakeuring (alleen de moet-punten), 14 dec 2026 ±10:35 NL
Akkoord: ja
| # | Moet | Uitslag |
|---|---|---|
| 1 | N1 geen nerf, rechte keuze | Opgelost. Advies r. 2 en 3: N1 is besluit van 12 dec (r. 105), keuze "nu niet nerfen of N2", advies "nu niet". B1-tabel zegt "geen echte nerf". |
| 2 | 14-dagenregel zonder bereik | Opgelost. B1-advies: oordeel over N2 pas na minstens 100 downloads van de eigen zip (drempel als GOK gemerkt), 0 kliks `utm_source=free-addon` als signaal. |
| 3 | A2 "half uur, complete figuur" | Opgelost. Nu GOK, script en geen mens, 8 van 9 zonder eindstops en zonder nek, "bijna complete" figuur, 20 tot 30 minuten als schatting. |
Ook kan 1 (Click Joints Pro: 6 verkopen) verwerkt. Geen gedachtestreepjes erbij gekomen.
Nieuw kan-punt: er is nog geen teller voor downloads van `dortus.com/click-joints/click-joints-free.zip` (niet in `meters/stand.md`). Zonder die teller is de drempel van 100 niet te zien; regel hem mee bij idee 1 (tellerlink of serverlog).
