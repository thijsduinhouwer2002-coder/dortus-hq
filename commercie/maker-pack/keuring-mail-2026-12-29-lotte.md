# Keuring mail aan Creators First 3D, 29 dec 2026, Lotte
Wat ik keurde: `commercie/maker-pack/mail-overzichtssite.md` (concept, niet verstuurd)
Akkoord: **nee, cijfer 7.** Met de drie MOET-punten letterlijk erin: ja, 8, zonder nieuwe keuring. Een ja op de tekst is geen ja op versturen: dat wacht volgens het bestand nog op Thijs.

## Deel A: klopt het? (alles GEZIEN met curl, 29 dec)
| # | Bevinding | Oordeel |
|---|---|---|
| A1 | Uitgenodigd? About zegt: mail "with corrections, creator questions or listing requests". Het adres is een algemeen adres van de site. Geen eerder contact met deze site gevonden in de repo | Klopt |
| A2 | Verschil met hun lijst: de pagina noemt de tools "These websites" en "You do not need CAD skills". De onze draaien in Blender en vragen een eigen model | Klopt |
| A3 | Prijzen: Studio $49 en Click Cuts $19, beide eenmalig, zonder btw. Gratis versie bestaat | Klopt |
| A4 | Studio geeft verkooprecht op figuren, prints en STL's. Maar Pro van $19 is alleen voor eigen figuren ("Please do not sell"), en dat staat niet in de mail. De mail noemt Pro wel bij de 40%. Juist "wat mag je verkopen" is wat deze site per tool vermeldt | MOET 1 |
| A5 | "so the print can be posed" is te stellig. Onze pagina zegt "Results vary by model: some joints may be skipped" (VRoid: 9, 8, 6, 3, 3, 2 en 0) | MOET 2 |
| A6 | 40% staat op de productpagina, maar gaat via Gumroad en na aftrek van de kosten (`plak-studio-droom.md`, keuring D46: $6,30 bij $19, niet $7,60). Op Superhive geldt het niet voor iedereen | MOET 3 |
| A7 | "You label affiliate links": klopt. Commissie verandert daar de vermelding niet, en de mail koppelt die twee ook niet | Klopt |
| A8 | "with pins where they fit" klopt. 615 makersprofielen in de sitemap klopt. Beide links geven 200 | Klopt |

## Deel B: onze regels
Geen em dashes, geen claim dat wij printten, geen persoonsgegevens, elke link een eigen utm_source, `check.py` OK.

## Deel C: goed genoeg?
| Vraag | Cijfer | Waarom |
|---|---|---|
| Klinkt het als een gewoon persoon? | 8 | Direct en rustig, zegt zelf wat niet past. "One honest difference" mag gewoner |
| Kort genoeg? | 8 | In een minuut gelezen |
| Zou ik als beheerder erop ingaan? | 7 | Ja, maar ik moet zelf uitzoeken wat iemand met de versie van $19 mag |

## Moet
1. **Licentie van Pro erbij** en 2. **resultaat eerlijk.** Vervang de regel over Click Joints door:
   `- Click Joints adds ball joints and hinges to a 3D character, for a print you can pose. Results vary by model. There's a free version. Pro ($19, once) is for your own figures only. To sell the figures, prints and STL files you make, there's Studio ($49, once): https://dortus.com/click-joints/?utm_source=creatorsfirst3d`
3. **40% precies.** Vervang "If that is useful: we pay 40% on every Click Joints Pro or Studio sale." door:
   `If that is useful: we pay 40% of every Click Joints Pro or Studio sale through your Gumroad affiliate link, after Gumroad's fees.`

## Kan
1. "One honest difference from the tools you list now:" wordt `One difference from the tools you list now:`. De zin erna: `So they suit people who already have a model and use Blender.`
2. Achter Click Cuts: `Our licence doesn't limit selling the prints. That depends on the model's own licence.`
3. Openingszin: `two Blender add-ons that can help people who sell 3D prints or print files`. Click Joints is er ook voor mensen die alleen hun eigen avatar printen.
4. Vraagt de site of je met de gratis versie mag verkopen: de docs zeggen "GPL code; if you sell, we'd be glad if you chose Studio". Dus niet antwoorden dat het verboden is.

Buiten de mail: dortus.com/click-joints/ zegt zelf ook "40% of every sale" zonder de kosten te noemen.

Niet gecontroleerd: of de 40% nu aan staat in Gumroad (inloggen nodig; laatst GEZIEN 22 dec volgens `geplaatst.md`).
