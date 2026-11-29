# Keuring blender-gewrichten plakkaart 1.2.11 (Daans vaste wijziging), 29-11-2026, automatische keurder
Wat ik keurde: commit e9f6f02f4 (`producten/blender-gewrichten/KAART.md`, `winkel/plak-1.2.11.md`)
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De update log in blok 3a verliest alleen het woord "always" bij Shoulder, Hip en Neck. Dat is een zwakkere belofte dan eerst, dus veiliger voor de koper. | Feit (diff) | Hoog | Niets nodig. |
| 2 | De wijziging wordt gepresenteerd als Daans vaste wijziging (#484). Ik zie dat oordeel zelf niet. | Vermoeden | Midden | Keuringsbestand of bericht van Daan over #484 met "ja" en precies deze wijziging. |
| 3 | De KAART zegt "klaar om te plakken gemeld in hoofdchat (29 nov 06:15)". Het berichtenbestand zit niet in deze wijziging, en de tijd ligt na de commit (06:11). | Vermoeden | Midden | Een regel in `berichten/hoofdchat.md` met die melding. |
| 4 | De overige tekst van blok 3a is niet veranderd. De drie bewoordingen van de fixes komen overeen met wat het ontwerp en de eerdere keuringen noemen (#419, #455). | Feit voor de diff, vermoeden voor de code | Midden | De e2e-run 46210418038 die de gedragingen toetst. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er zijn geen tests of code aangepast. Alleen twee markdownbestanden zijn gewijzigd. | Feit | Hoog | Tests niet aangepast om te slagen |
| 2 | Geen persoonsgegevens, sleutels of wachtwoorden in de wijziging. De hash staat afgekort (`757bbb09...`). | Feit | Hoog | Geen persoonsgegevens |
| 3 | De tekst blijft in het bestaande plakkaartformat. Cijfers zijn gemarkeerd (GEZIEN, GOK). | Feit | Hoog | Cijfers met GEZIEN/DERDEN/GOK |
| 4 | `architectuur.md` hoefde niet mee: er is geen gedrag veranderd. | Feit | Hoog | architectuur.md bijgewerkt |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De update log is één lange zin met vijf fixes. Een koper leest dat in een versiegeschiedenis snel over. | Per fix een korte regel, als dat op Superhive past. | Klein |
| 2 | De datum "30 Nov 2026" ligt een dag na vandaag. Dat klopt alleen als het plakken morgen gebeurt. | Bij het plakken de datum nog eens vergelijken met die van blok 2a. | Klein |

## Deel C: is het goed genoeg?
Er is geen beeld, video of spel. Het enige wat de klant ziet is één regel update log. Een blinde test is hier niet van toepassing. Uit alleen tekst kan ik geen cijfers geven die echt iets zeggen, dus ik geef ze niet en vergelijk niet met concurrenten.

| Vraag | Cijfer 1 tot 10 | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | n.v.t. | Alleen een tekstregel, geen beeld. De wijziging maakt de belofte voorzichtiger, niet slechter. |
| Zou ik het zelf kopen of bekijken op basis van dit? | n.v.t. | Een update log is geen koopreden. |
| Zou Thijs er trots op zijn? | n.v.t. | Niet uit tekst te beoordelen. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Controleer vóór het plakken dat Daans ja (#484) en de melding in de hoofdchat echt bestaan. Ik kon ze hier niet zien.
- Splits de update log eventueel in korte regels (Deel C, 1).
- Controleer bij het plakken of de datum van blok 3a gelijk is aan die van blok 2a (Deel C, 2).

---
Automatische keurder, model `claude-sonnet-5-5`, 19945 tokens in, 2582 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
