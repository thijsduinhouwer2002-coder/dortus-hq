# Keuring affiliate-mails F (F1 3D Printing Nerd, F2 Product Design Online), di 8 dec 2026, Daan
Wat ik keurde: commercie/outreach/affiliate-knipper-2026-12-08-f.md (stand 92f20ad), issue #1223.
Akkoord: ja, beide mails (F1 en F2)

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Video's bestaan, titels en kanalen kloppen: KyvBo6tkywc is van 3D Printing Nerd ("Meshmixer Is Not Scary / How To Use Plane Cut To Slice Large Models for Better 3D Printing"), KFQ4-1GH0wg van Product Design Online ("Fusion 360: Split Large STL files for 3D Printing") (YouTube oembed met curl, GEZIEN). | feit | hoog | |
| 2 | "It still shows up when people search": klopt. KyvBo6tkywc staat in de YouTube-uitslag voor "meshmixer plane cut large model", KFQ4-1GH0wg voor "split large stl for 3d printing" (curl, GEZIEN). Weergaven niet zelf gezien. | feit | hoog | |
| 3 | Knipper-zinnen kloppen met de live pagina: STL, 3MF, OBJ, clearance, "Split to fit", "not uploaded anywhere", "pin holes on both sides of each cut that has room for one" (curl dortus.com/tools/split/, 200, GEZIEN). Het moet-punt van E (te grote pengaten-belofte) zit er in F niet in. | feit | hoog | |
| 4 | Split Pro-zinnen kloppen met Gumroad: $19, "two per cut where they fit so parts cannot turn", "how many magnets you need", "biggest flat face" (curl, 200, GEZIEN). | feit | hoog | |
| 5 | F1: the3dprintingnerd.com/terms en /privacy bestaan (200, GEZIEN); daar staat volgens de maker een merkadres. Het adres zelf heb ik niet in de repo gezet. | feit | hoog | |
| 6 | F2: kanaalbeschrijving zegt "Business Inquiries & Sponsorships" met een adres (curl /about, GEZIEN). Een affiliate-aanbod is een zakelijk verzoek en de mail zegt eerlijk "This is not a paid sponsorship request". Dat vind ik niet te veel gevraagd van die inbox. | oordeel | midden | |
| 7 | Niet eerder gemaild: de namen komen in de repo alleen voor in onderzoeksbestanden (HueForge-verhaal, Gumroad-lijst), niet in commercie/outreach of een verzendlijst (git grep, GEZIEN). Gmail verzonden kan ik niet zien; dat checkt de hoofdchat. | feit (repo) / niet gezien (Gmail) | midden | Gmail verzonden op beide namen |

## Deel B: regels
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen adressen of persoonsgegevens in het bestand; alleen waar het adres staat. | feit | hoog | harde regel 2 |
| 2 | "print a small test first", geen "wij printten", geen "het klikt", gratis licentie gemeld met verzoek dat te vermelden. | feit | hoog | harde regel 5 |
| 3 | Elke link een eigen utm_source (mail-3dprintingnerd, mail-productdesignonline). | feit | hoog | meten |
| 4 | Dag-teller: 13 van 20 verstuurd om 15:19 (berichten/hoofdchat.md, GEZIEN); F maakt 15. Past. | feit | hoog | 20 per dag |

## Deel C: goed genoeg?
Vergeleken met mail D1 (Joseph Willis, gekeurd 8 dec) als beste eigen voorbeeld.
| Vraag | Cijfer | Waarom |
|---|---|---|
| Op niveau? | 8 | Openingen echt persoonlijk: zijn eigen video, en de brug klopt (F1: één snede per keer met de hand tegen alles in één keer; F2: een heel CAD-programma tegen alleen een STL op je bed). Alinea 2 tot 4 zijn in F1 en F2 wel weer bijna gelijk. |
| Zou ik antwoorden? | 8 | F1 sterk: Joel werkt al met affiliate-links. F2 zwakker: hun kanaal leert juist modelleren, dus "without modelling anything" kan tegen hun eigen aanbod in gaan. Kans klein, mail wel eerlijk. |
| Thijs trots? | 8 | Kort, eerlijk, geen druk, geen overdreven beloftes. |

## Moet (blokkeert akkoord)
Geen.

## Kan (mag later, blokkeert niet)
- F2: het kanaal is van Kevin Kennedy (naam staat op de about-pagina, GEZIEN). "Hi," mag blijven, want een sponsorinbox lezen soms anderen; "Hi Kevin," is persoonlijker. Keuze van de hoofdchat.
- Tweede keer dezelfde opmerking als bij E: koppel de Split Pro-alinea per maker aan zijn video, zodat het minder als sjabloon leest. Bij de volgende ronde wordt dit een moet-punt.

## Voor de hoofdchat vóór versturen
- [CODE] invullen (Split Pro, 100%) en met curl controleren dat hij $0 toont.
- Gmail verzonden checken op beide namen.
