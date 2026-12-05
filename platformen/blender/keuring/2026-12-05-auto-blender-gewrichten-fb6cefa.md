# Keuring blender-gewrichten, keuring #962 (plakkaart Pro 1.2.16), 05-12-2026, automatische keurder
Wat ik keurde: commit fb6cefad2, bestand `producten/blender-gewrichten/keuring/962/keuring.md` (het oordeel van Lotte over de plakkaart, geen code en geen winkelbeeld)
Akkoord: ja

## Deel A: doet het wat beloofd is?
Opdracht: een keuring volgens het vaste formulier, met een beslissing die uit de bevindingen volgt.

| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Het formulier is goed gevolgd: kop, "Wat ik keurde", Deel A, B en C, en een moet/kan-lijst. Akkoord "nee" past bij het moet-punt en bij de cijfers 7 onder de 8. | feit (uit de tekst) | hoog | |
| 2 | Moet 1 is concreet en herstelbaar: de zin "and in README.txt" weghalen en een vervangende zin voorstellen. Dat kan de bouwer direct oppakken. | feit | hoog | |
| 3 | De claims zelf (README.txt staat niet in `click_joints/`, de zip heeft 52 bestanden zonder README, de zip is gelijk aan de geteste) kan ik niet nalopen. Ik zie alleen de keuring, niet de repo. Ze zijn wel met bron en commit benoemd. | vermoeden | midden | `git grep README` op 8facd57 en `unzip -l` op de zip |
| 4 | Lotte schrijft dat ze de live pagina's met curl las om 22:30 NL. Mijn opdracht is van 22:26 NL. Dat is een kleine tijdsafwijking, waarschijnlijk klokverschil of een typfout. | vermoeden | laag | de tijd in het log van die curl |
| 5 | In rij 2 van Deel A staat een bevinding met zekerheid "midden" ("list is vaag"). In de moet-lijst wordt die toch een moet (punt 2). Dat is strenger dan nodig, maar het raakt dezelfde zin als moet 1. | feit | midden | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er staan geen persoonsgegevens, sleutels of wachtwoorden in het bestand. | feit | hoog | geen persoonsgegevens |
| 2 | Het bestand is 34 regels, ruim onder de ±400. Er zijn geen tests of code aangepast. | feit | hoog | bestanden onder ±400 regels, tests niet aangepast |
| 3 | Het is geen code, dus `architectuur.md` hoeft niet bij. Cijfers hebben GEZIEN en bron (`proeven/953-kit/`, commit en zipcontrole). | feit | hoog | cijfers met GEZIEN/DERDEN/GOK |
| 4 | In Deel B verwijst Lotte naar "harde regel 2 en 5". Die staan niet in mijn regels, dus ik kan ze niet nalopen. | vermoeden | laag | de lijst met harde regels |

## Deel C: is het goed genoeg?
Het gekeurde stuk is een intern keuringsbestand, geen beeld of tekst die een klant ziet. De cijferdrempel van 8 en de blinde test gelden daarom niet voor dit bestand. Hieronder staat mijn oordeel over de keuring zelf.

| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | n.v.t. | Intern document. Het formulier is netjes en kort. Lotte vergelijkt de plakkaart met [Cleave](https://superhivemarket.com/products/cleave), maar ik kan die vergelijking niet controleren. |
| Zou ik het zelf kopen of bekijken op basis van dit? | n.v.t. | Geen koopbeeld. |
| Zou Thijs er trots op zijn? | n.v.t. | De keuring houdt een belofte tegen die niet klopt, en dat is wat hij van een keurder wil. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
1. De bouwer lost de twee moet-punten van Lotte op, "README.txt" weg en "in the list" concreet, en laat Lotte of een agent die zinnen opnieuw keuren. Dat hoort bij de plakkaart, niet bij dit bestand.
2. Controleer de tijd van de curl (22:30 tegen 22:26) en laat de lijst met "harde regels" in het bestand of in `organisatie/` staan, zodat de verwijzing te controleren is.
3. Moet 2 komt uit een bevinding met zekerheid "midden" (vage woorden). Overweeg dat als kan te noemen, tenzij het door moet 1 toch al wordt aangepast.

---
Automatische keurder, model `claude-sonnet-5-5`, 20154 tokens in, 3395 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
