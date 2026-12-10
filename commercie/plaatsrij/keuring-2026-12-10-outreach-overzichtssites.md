# Keuring outreach overzichtssites, 10 dec 2026, aparte keurder (agent)
Wat ik keurde: `commercie/plaatsrij/2026-12-10-outreach-overzichtssites.md` (4 Engelstalige mails, Click Joints)
Getoetst aan: de opdracht (reply-first, Studio gratis, 40% Gumroad mag, droom eerst, niets uit v1.3, nooit "wij printten" of "het klikt", geen concurrent bij naam), CLAUDE.md regel 2, 4 en 5, de gekeurde ronde 3 en de keuring daarvan. Gelezen met curl op 10 dec 2026 rond 18:40 NL. 3dnchu.com was vanaf deze machine niet bereikbaar (curl: geen verbinding, ook met IPv4); Fabbaloo gaf 403.
Akkoord: nee (mail 1 nee, mail 2 ja, mail 3 ja, mail 4 nee tot één zin is aangepast)

## Oordeel per mail
| # | Ontvanger | Akkoord | Kort waarom |
|---|---|---|---|
| 1 | InspirationTuts | **nee, niet versturen zoals het er staat** | Derde mail in dezelfde draad zonder enig antwoord: 23 nov de code (geplaatst.md regel 33), 7 dec de vervolgvraag "A short follow-up on Click Joints Pro" (`commercie/outreach/bundel-foto-vraag-2026-12-07.md` punt 10, verstuurd 7 dec 14:39, geplaatst.md regel 368). Die ene herinnering uit regel 4 is dus op. Deze mail bedankt, maar doet ook weer een aanbod (Studio) en stelt weer een vraag: voor de ontvanger is dat de derde vraag op rij. Bovendien is de verkoop waarschijnlijk een bijvangst van hun algemene Superhive-affiliatelink (bestand zegt zelf GOK; RSS: 0 keer "click joints"), dus het nieuws weegt licht. |
| 2 | Ryan King Art | ja | Feiten kloppen (zie A3). Contactpagina vraagt precies om een code en affiliate via Superhive of Gumroad; de mail biedt beide. Kort. Eén zin is te mooi gemaakt (zie Kan 2). |
| 3 | 3D人 (3dnchu.com) | ja | Productzinnen kloppen met Superhive (Pro: Figure from rig en VRoid-ondersteuning; vrij: los per gewricht). VRoid-zin valt precies binnen het feitenbestand punt 1. BOOTH-pagina bestaat (geplaatst.md 10 dec 08:25, BOOTH 9296907). Artikeldatums niet zelf kunnen nalopen (site onbereikbaar). |
| 4 | Fabbaloo | **nee, tot één zin is aangepast** | "reads a rigged character and places snap-fit ball joints and hinges ... The basic version is free" laat een journalist denken dat de gratis versie de rig leest en scharnieren plaatst. Dat is Pro: de gratis versie heeft "ball and pin joints, one at a time" (Superhive, extensions.blender.org). Een nieuwssite drukt zo'n zin letterlijk af. |

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Vorm zoals ronde 3: vraag, geen link, geen prijs, gratis Studio "reply and I'll send", ondertekening "Thijs, Dortus (dortus.com)". Droom staat er ("hold one of your characters in your hand", "poseable figure for your desk"). | feit | hoog | tekst gelezen |
| A2 | Niets uit v1.3 (geen standaard, dubbele knie, graden invullen, snedevoorbeeld, elastiek, wisselgezichten). Nergens "we printed" of "it clicks". | feit | hoog | tekst gelezen |
| A3 | Ryan: RSS van UCIXjev1_mJ1plJhF9lGarQg: "Urbanify: City Generator for Blender (Product Review)" 2 dec, 7.546 weergaven; "Sculpting a Superhero Bust in Blender (Full Tutorial)" 6 dec, 7.931 (bestand: 7.925, verschil door tijd). Contactpagina: "send me a discount code", "Adding me as an affiliate ... a great way to collaborate", "keep your message short", "If you don't get a reply within a week or two ... not interested". Klopt met het bestand. | feit | hoog | https://ryankingart.wordpress.com/contact/ |
| A4 | Ryan zegt ook: "I can't reply to all of them" en "download the content directly from the marketplace". Een reply-first mail ("reply and I'll send you a code") vraagt hem juist om te antwoorden. Kans op stilte groot. | vermoeden | midden | antwoord binnen 2 weken |
| A5 | InspirationTuts: RSS (laatste 15) bevat geen "click joints"; nieuwste video 9 dec. Klopt met het bestand. | feit | hoog | https://www.youtube.com/feeds/videos.xml?channel_id=UCDdv3C21EFv7MxBMu70OExw |
| A6 | Superhive: Free = "ball and pin joints, one at a time"; Pro = Figure from rig, scharnieren met eindstop, VRoid; Studio = zelfde download met commerciële licentie, tot 5 mensen. Gumroad toont Studio ook. Mail 2 ("Pro and Studio are on Superhive and Gumroad") en mail 3 kloppen. | feit | hoog | https://superhivemarket.com/products/click-joints-pro, Gumroad-pagina |
| A7 | Mail 2 heeft dezelfde volgorde als mail 4 (rig en scharnieren, dan "basic version is free"), maar zegt daarna dat Pro en Studio er ook zijn; minder misleidend dan mail 4, maar niet helemaal zuiver. | feit | midden | tekst naast Superhive |
| A8 | Mail 4: "Parts come out watertight, as STL or 3MF in millimetres" klopt met Superhive ("Watertight parts ... STL or 3MF in millimetres"). | feit | hoog | Superhive |
| A9 | Mail 3 noemt Easy-Print en CatPin, add-ons van anderen. Geen directe concurrent van Click Joints (de concurrenten in het feitenbestand zijn NB Figure Joints en FlexySliceSTL), maar wel producten van anderen bij naam. Wat CatPin precies doet kon ik niet nalezen. | vermoeden | laag | artikel op 3dnchu.com lezen |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen mailadressen in het bestand; alleen "rol-adres", adressen buiten de repo. `check.py`: "Controle openbare repo: OK". | feit | hoog | regel 2 |
| B2 | Mail 1 is het derde bericht zonder antwoord in één draad, na de ene herinnering van 7 dec. Met een nieuw aanbod en een nieuwe vraag. | feit | hoog | regel 4 (één herinnering na 5 dagen, geen spam) |
| B3 | Mail 4 belooft impliciet meer van de gratis versie dan erin zit. | feit | hoog | regel 5 (beloof niet meer dan getest is) |
| B4 | Ryan King Art, 3dnchu en Fabbaloo niet eerder gemaild: grep in `commercie/geplaatst.md`, `commercie/outreach/`, `commercie/plaatsrij/`; alleen Fabbaloo in `outreach/bundel-2026-11-28-twintig.md` regel 190 als "403 voor curl, adres niet te zien". | feit | hoog | regel 4 |
| B5 | Dagteller: geplaatst.md 10 dec 12:20 "12 van 20", daarna 18:05 ronde 3 nog 3 = 15 van 20. Ronde 3 heeft nog Helene Holz en Captain Creativity open. Met die 2 erbij blijven er 3 over vandaag; 3 mails (2, 3, 4) passen precies, of één ervan morgen. | feit | midden | regel 4 (hooguit 20 per dag) |
| B6 | Cijfers als GEZIEN, de affiliate-uitleg eerlijk als GOK. Geen AI in onderwerpen. Geen gedachtestreepjes. | feit | hoog | regel 5 en 8 |

## Deel C: zou een ontvanger het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Mail 2 opent met de droomvraag en een echt detail (bust, Urbanify). Goed. | geen | |
| C2 | Mail 3 is de sterkste haak: Japans publiek, VRoid, BOOTH, en een feit dat lezers raakt (VRoid-printdienst gestopt). | Japanse begroetingsregel erboven (staat al als optie) | klein |
| C3 | Mail 4: de openingsvraag aan een nieuwsredactie ("what do your readers ask most") is zwak; redacties antwoorden zelden op zo'n vraag. | Oké zo; het aanbod (licentie, beelden, tekst) doet het werk. | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Op niveau van een goede reply-first mail? | 1: 5, 2: 8, 3: 8, 4: 6 (8 na fix) | Vergeleken met de gekeurde mails 3 tot 6 van ronde 3 (8 tot 9). Mail 1 is netjes geschreven, maar het is de derde. |
| Zou ik als ontvanger antwoorden? | 1: 4, 2: 6, 3: 7, 4: 6 | Ryan zegt zelf dat hij weinig antwoordt; zie Kan 1. |
| Zou Thijs er trots op zijn? | 1: 5, 2: 8, 3: 8, 4: 6 (8 na fix) | Mail 1 kan als aandringen overkomen bij een kanaal van 344K dat twee keer niets terugzei. |

## Moet (blokkeert akkoord)
1. **Mail 1 (InspirationTuts): niet versturen in deze vorm.** Het is het derde bericht zonder antwoord, na de ene herinnering van 7 dec (regel 4). Kies één: (a) niets sturen en wachten op een antwoord of een tweede verkoop via hen; of (b) als de hoofdchat het bedanken toch wil, alleen een kale dank van twee zinnen in de eigen draad, zonder vraag en zonder aanbod, bijvoorbeeld: "A quick thank-you: on 10 December someone bought Click Joints Pro on Superhive through your affiliate link. For a small add-on like ours that really matters, so thank you." Dan opnieuw kort laten keuren.
2. **Mail 4 (Fabbaloo): de productzin zuiver maken.** Bijvoorbeeld: "Click Joints is a Blender add-on that places snap-fit ball joints, so a character can be 3D printed as a poseable figure. The basic version is free on Blender Extensions; Pro reads the character's rig and places all the joints and hinges in one click." Daarna is mail 4 akkoord zonder nieuwe keuring.

## Kan (mag later, maakt het beter)
1. Mail 2 (Ryan): hij vraagt om een code waarmee hij direct van de winkel kan downloaden en zegt dat hij niet iedereen antwoordt. Overweeg voor hem de Studio-code (100%, 1 keer, Superhive) meteen in de eerste mail te zetten in plaats van "reply and I'll send". Dat wijkt af van reply-first, maar volgt zijn eigen instructie; besluit van de hoofdchat.
2. Mail 2: "Your contact page says a code is the best way to try something" wordt "Your contact page says a discount code is a great way to try something" (zijn woorden zijn "a great way", niet "the best way").
3. Mail 2: zelfde zuivering als Moet 2, kort: "The basic version is free on Blender Extensions; Pro reads the rig and adds hinges."
4. Mail 3: Easy-Print en CatPin vervangen door "your articles on Blender add-ons for 3D printing", zodat er geen producten van anderen bij naam staan (A9); en de Japanse begroetingsregel erboven.
5. Volgorde: let op de dagteller (B5). Gaan Helene Holz en Captain Creativity uit ronde 3 vandaag nog, dan is er plek voor precies 3 mails.

## Nakeuring, 10 dec 2026, zelfde keurder
Gelezen: de nieuwe versie van `commercie/plaatsrij/2026-12-10-outreach-overzichtssites.md`.
| Moet | Opgelost | Waarom |
|---|---|---|
| 1. Mail 1 InspirationTuts | ja | Nu alleen een kale dank van twee zinnen in de eigen draad, zonder vraag en zonder aanbod; letterlijk de tekst uit optie (b). Aanbod en vraag staan apart, alleen na een antwoord van hen. Of een derde bericht toch past, blijft het besluit van de hoofdchat (regel 4); als kale dank is het geen herinnering en geen aandringen. |
| 2. Mail 4 Fabbaloo productzin | ja | "places snap-fit ball joints ... The basic version is free on Blender Extensions; Pro reads the character's rig and places all the joints and hinges in one click." Klopt met Superhive (Free: ball and pin joints; Pro: Figure from rig, scharnieren). |

Ook verwerkt: kan 2 ("a discount code is a great way", zijn eigen woorden), kan 3 (Ryan: gratis en Pro zuiver gescheiden), kan 4 (3D人 noemt geen add-ons van anderen meer). Dagteller: met Helene Holz en Captain Creativity geschrapt staat het op 15 van 20, dus alle 4 passen vandaag.

Eindoordeel per mail:
| # | Ontvanger | Akkoord |
|---|---|---|
| 1 | InspirationTuts (kale dank) | ja, als de hoofdchat het derde bericht wil sturen |
| 2 | Ryan King Art | ja |
| 3 | 3D人 (3dnchu.com) | ja |
| 4 | Fabbaloo | ja |

Akkoord: ja (alle 4)
