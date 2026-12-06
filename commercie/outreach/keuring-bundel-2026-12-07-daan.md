# Keuring bundel 7 dec (9 mails), zo 6 dec 2026 ±21:55 NL, Daan
Wat ik keurde: `commercie/outreach/bundel-2026-12-07.md` (commit 69a9380), issue #997
Akkoord: **ja voor A1, A3, A4, A5, A6, A9 (6 mails); nee voor A2, A7, A8**

Webpagina's lees je met curl in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## Deel A: klopt wat de mails beloven?
| # | Bevinding | Feit of vermoeden | Zekerheid | Bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Kitpagina https://dortus.com/avatar/free-kit/ geeft 200; "10 parts, 9 joints", "0° to 135°", "0.20 mm", "0.10 to 0.30", "CC0", "We did not print this figure ourselves" en "The joints were made with Click Joints Pro" staan er (curl zo 6 dec ±21:56 NL) | GEZIEN | hoog | curl |
| 2 | Pro-pagina: "Press one button and your rigged character", "3D cursor on a knee", "four VRoid avatars", "one VRoid sample avatar at 300" staan er (curl) | GEZIEN | hoog | curl |
| 3 | Nergens "we printed", "clicks" of "not print tested"; elke mail zegt dat alleen op VRoid-avatars getest is en belooft niet elk gewricht | GEZIEN | hoog | tekst gelezen |
| 4 | Ontdubbeld: grep op alle namen en handles in `commercie/`, `organisatie/archief/`, `berichten/`, `producten/`: geen treffers, behalve **Ghostly**: staat in `bundel-avatar-2026-12-04.md` regel 275 bij de afvallers, "Ghostly (18+ insteek)" | GEZIEN | hoog | grep |
| 5 | Ghostly-carrd (ghostly3d.carrd.co), het adres uit A2: eerste link is "18+ NSFW Main Twitter". Zelfde maker die op 4 dec is afgewezen; de bundel sluit 18+ zelf ook uit | GEZIEN | hoog | curl |
| 6 | Sketchfab-API: Kuroto-tekst met BOOTH-link klopt (A1); "Fully rigged for VRChat", opdracht voor een klant (A9); Rzyas: "Inspired by the soldiers in the COD (Call Of Duty) game "GHOST"" (A7) | GEZIEN | hoog | api.sketchfab.com |
| 7 | Tiko: bio "All of my free models are CC0" klopt, maar Ancient Warrior zelf staat op Sketchfab als CC Attribution | GEZIEN | hoog | api.sketchfab.com |
| 8 | Herkomst Space Rabbit (A8): ArtStation geeft 403 op curl, dus nog steeds niet na te gaan | GEZIEN (403), herkomst GOK | midden | ArtStation in een browser |

## Deel B: regels
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen adressen in het bestand, alleen de plek | GEZIEN | hoog | harde regel 2 |
| 2 | Cijfers met GEZIEN/DERDEN/GOK | GEZIEN | hoog | harde regel 5 |
| 3 | Geen AI, geen prijs, elke link eigen `utm_source`, `utm_medium=avatar` | GEZIEN | hoog | meten |
| 4 | Met 6 mails komt ma 7 dec op 17 (11 + 6), onder de 20 | GEZIEN | hoog | harde regel 4 |

## Per mail
| Mail | Oordeel | Cijfer (stuk naast de lat: persoonlijk, eerlijk, klikreden) | Waarom |
|---|---|---|---|
| A1 Nilcat | **ja** | 8 | Beste doel van de bundel: verkoopt eigen VRM-avatars op BOOTH, Kuroto is een verzamelpersonage. Enige mail met de printzin van de pagina. |
| A2 Ghostly | **nee** | 3 | Al op 4 dec afgewezen voor 18+; carrd zet "18+ NSFW" als eerste link. Niet versturen, ook niet herschreven. |
| A3 kisugakii | **ja** | 8 | Sterke haak (levert klanten het Blender-bestand), "with their permission" staat erin. |
| A4 mifusaja | **ja** | 8 | Rig met FK/IK en .blend sluit precies aan; eerlijk over twist-botten. |
| A5 Danly | **ja** | 8 | Duidelijke reden (soldaat = action figure), eerlijk over dunne riemen. |
| A6 Tiko | **ja** | 8 | CC0 tegen CC0 is een goede opening en klopt met zijn bio. |
| A7 Rzyas | **nee** | 6 | Klein werk (16 likes, DERDEN), zijn hoofdwerk is mappen en voertuigen; het personage is "inspired by" Call of Duty Ghost, dus een printfiguur ervan is een licentierisico. Alinea 2 en 3 bijna woordelijk gelijk aan A8. |
| A8 dsh8561 | **nee** | 6 | "Hi," zonder naam, herkomst ontwerp nog GOK, en alinea 2 en 3 bijna gelijk aan A7: leest als sjabloon. |
| A9 Ichla3D | **ja** | 8 | Opdrachtmaker van VRChat-avatars, noemt alleen de opdracht Clover Maid, niet de fanart. |

## Moet (blokkeert)
1. A2, A7 en A8 niet versturen. Ghostly ook in volgende bundels niet meer opnemen (staat nu twee keer als afvaller).

## Kan (mag, niet nodig)
1. A6: Tiko's meest bekeken werk is "Fashion Figure Base" (758 likes, DERDEN): als figuurbasis een nog betere haak dan Ancient Warrior. En "your CC0 models" liever "your free CC0 models", omdat Ancient Warrior CC Attribution is.
2. A9: na "If you'd like to try it" toevoegen "(on your own character, or a client's with their permission)", zoals in A3.
3. A4: onderwerp zonder modelnaam, bijvoorbeeld `Your rigged base models as printable figures`.
4. Vlak voor versturen de controle uit de bundel (curl op kit en Pro) gewoon doen; vandaag klopte alles.
