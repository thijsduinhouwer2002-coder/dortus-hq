# Keuring affiliate-mails 3 (C1 Carlos 3D World, C2 Lost In Tech), 8 dec 2026, Daan
Wat ik keurde: `commercie/outreach/affiliate-knipper-2026-12-08-c.md` (#1197)
Akkoord: ja voor C1 en C2

## Deel A: klopt elke bewering?
Alles met curl, di 8 dec ±09:00 NL, GEZIEN.
| # | Bevinding | Feit of vermoeden | Zekerheid | Bron |
|---|---|---|---|---|
| 1 | Alle drie video's bestaan met deze titel en maker (YouTube oEmbed): Iron Man helmet en Green Goblin (Carlos 3D World), "Why your 3d printed stuff doesn't fit together..." (Lost In Tech). | feit | hoog | oEmbed |
| 2 | Knipper: STL, 3MF of OBJ, genummerde delen, pengaten aan beide kanten waar plek is, pennen om te printen, bestand gaat de computer niet uit. Klopt met de live pagina. | feit | hoog | dortus.com/tools/split/ |
| 3 | Pennenmaker: testblok met gaten 0,1 mm nauwer en ruimer. Klopt. | feit | hoog | dortus.com/tools/pins/ |
| 4 | Split Pro $19, magneetgaten, twee per snede waar ze passen, elk deel op zijn grootste platte vlak. Klopt met Gumroad. | feit | hoog | gumroad split-pro |
| 5 | Affiliate 30%: besluit Thijs 7 dec 16:58. De Gumroad-pagina zelf toont geen percentage zonder JavaScript, dus niet op de pagina gezien. | feit (besluit) | hoog | besluiten.md |
| 6 | C1 "Your site says you work with partners": contactpagina vraagt "Would you like to sponsor an upcoming video or become a partner?". Adres op zijn eigen domein. | feit | hoog | carlos3dprint.com/contact |
| 7 | C2 adres: link met titel "email" bij zijn kanaallinks op YouTube, door hem zelf gepubliceerd. Gratis mailadres, maar hij zet het zelf als kanaalcontact. Niet in de repo. | feit | hoog | youtube about |
| 8 | Geen van beiden eerder gemaild: grep op naam en kanaal in commercie/ en berichten/ vindt alleen deze bundel. | feit | hoog | grep |
| 9 | Of Carlos nog actief upload kon ik met curl niet zien (YouTube-videolijst laadt via JavaScript); de helmvideo's zijn 1 jaar oud. | vermoeden | laag | GOK |

## Deel B: regels
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen adressen of persoonsgegevens in het bestand, alleen waar het adres staat. | feit | hoog | regel 2 |
| 2 | Niets over printen of "klikt" beweerd; "Every printer is different, a small test print first". Geen AI. | feit | hoog | regel 5 |
| 3 | Vraagt om te melden dat het gratis was. Eigen utm_source per mail. | feit | hoog | eerlijk, meten |
| 4 | Persoonlijk: C1 haakt in op helmen (te groot voor het bed) en zijn partnerpagina; C2 op zijn video over speling, met de pennenmaker als tweede tool. Geen sjabloon met alleen een andere naam. Het slot (Pro, licentie, affiliate) lijkt op bundel A en B; dat mag, het begin draagt de mail. | feit | hoog | opdracht |

## Deel C: is het goed genoeg?
Lat: de beste affiliate-mails die we eerder goedkeurden (bundel B, B1/B2/B4, Lotte 8).
| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit? | 8 | kort, concreet, één duidelijke reden per maker |
| Zou ik reageren? | 8 | C2 vooral: zijn eigen onderwerp, twee gratis tools die erop aansluiten |
| Zou Thijs er trots op zijn? | 8 | eerlijk, geen druk, geen overdrijving |

## Moet
Geen.

## Kan
- C1: één korte zin die laat zien dat je meer zag dan twee titels (bijv. iets uit de video zelf), dan voelt hij nog persoonlijker.
- Hoofdchat: vóór versturen de [CODE] per maker invullen en met curl $0 controleren, zoals in het bestand staat.
