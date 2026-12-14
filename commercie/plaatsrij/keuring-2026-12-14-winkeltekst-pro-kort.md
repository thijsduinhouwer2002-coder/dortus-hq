# Keuring Click Joints Pro kortere winkeltekst Gumroad en Superhive, ma 14 dec 2026, aparte keurder (agent, niet de maker)
Wat ik keurde: `commercie/plaatsrij/2026-12-14-winkeltekst-pro-kort.md`, `2026-12-14-winkeltekst-pro-kort/gumroad.html`, `2026-12-14-winkeltekst-pro-kort/superhive.html` (niet gecommit, werkmap 14 dec)
Akkoord: nee (één moet-punt, klein; na die fix volstaat een nakeuring van dat punt)

Hoe gekeken: live pagina's met curl 14 dec (Gumroad `props.product.description_html`, Superhive tab About na `<!-- Content -->` en de tab `/faq`), woorden en utm's geteld met een script, Quick Start regel voor regel vergeleken met `2026-12-14-quick-start.md` (diff), alle 5 beelden met curl (200) gedownload en met Read bekeken, md5 van stap1/stap3 gelijk aan `2026-12-14-demo-pro/`, beide html's in headless Chrome gerenderd (760 px) en bekeken, Superhive-gids "anatomy of the perfect product page" met curl gelezen, Cleave (Superhive) en Hard Ops (Gumroad) met curl ernaast gelegd, `check.py` OK.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Woorden: Gumroad 735 (live 2078), Superhive 747 (live 1287, kaart zegt 1285: verschil is telwijze). Gumroad zit 135 boven ±600, volledig door het vaste Quick Start-blok (197); rest 538. Hard Ops 684 (GEZIEN). Aanvaardbaar, en in de kaart eerlijk uitgelegd. | feit | hoog | telscript |
| A2 | Quick Start Gumroad is letterlijk het gekeurde blok (diff leeg, alleen 2 `<img>` ertussen). Superhive is letterlijk de gekeurde Superhive-variant (slotregel met de Documentation tab en kale URL, utm `superhive-quickstart`). | feit | hoog | diff |
| A3 | Alle utm's van de live pagina's blijven: Gumroad `gumroad-pro-docs`, `gumroad-pro-free`, `gumroad-pro`/`free-kit`/`free-kit-link`, `gumroad-docs`; erbij `gumroad-quickstart`. Superhive `superhive-docs`, `superhive-pro-free`; erbij `superhive-quickstart`. | feit | hoog | grep |
| A4 | Behouden: "Pro demo"-mailregel (beide), Digital Production-citaat met link (beide), demo Yte--ysR1ZI met "Real screen recording in Blender. Processing time cut." (beide), titels ongewijzigd, VRoid/VRChat/Mixamo/ball joints/hinges in de tekst. "Ball joints" staat op Gumroad nu in de tweede alinea (live niet bovenaan): beter vindbaar. | feit | hoog | grep, render |
| A5 | Droomvideo aSZYpGMjmio: oembed 403 (zelf gecurld), privé sinds 13 dec 22:36 na ja Thijs (geplaatst.md regel 691, nep-rok). De opdracht "droomvideo bovenaan laten" rust op een verouderd feit. De kaart kiest terecht om hem weg te halen uit de About én het videoveld te vervangen door Yte--ysR1ZI: live toont Superhive nu bovenaan en in de galerij een "Video unavailable". Die vervanging is dus ook los van deze tekst dringend. | feit | hoog | curl oembed, geplaatst.md |
| A6 | Superhive volgt de gids: eerste alinea is een echte elevator pitch ("turns your VRoid, VRChat or Mixamo character into a poseable figure you can 3D print, with ball joints and hinges"), daarna drie voordelen met elk een kop en beeld (gids: "Focus on one or two main benefits", "add images"), citaat als sociaal bewijs. | feit | hoog | gids gelezen met curl |
| A7 | Beelden: alleen bestaande. Stap 1 en 3 = de gekeurde demo-frames (md5 gelijk, live op dortus.com 200). Galerij 2, 4 en 5 bestaan op de live pagina (productimage-id's in de html, curl 200), met eigen label "Rendered in Blender" / "Not a photo of a print" / "Renders in Blender, not prints". Geen nieuwe of AI-beelden. | feit | hoog | Read, curl |
| A8 | Kaart bevat per winkel volledige tekst, tabel "wat eruit gaat en waarheen", plaatsstappen (Gumroad tab Product, niet Content/Emails, kopers niet mailen; Superhive Summernote Code View, videoveld, FAQ-tab) en curl-controles. Compleet. | feit | hoog | kaart |
| A9 | De Superhive-About verwijst voor "Does it work with my character?" naar de FAQ-tab, maar die tab heeft nu alleen "Do I lose", "Will the joints fit" en de cookie-vraag (curl `/faq`). Plaatsstap 5 (twee vragen erbij) is dus nodig in dezelfde ronde, anders mist de koper op Superhive de compatibiliteitsinfo en de resultaten per model buiten het ene beeldblok. | feit | hoog | curl /faq |
| A10 | Kaart, tabel "Waarheen": "volledige lijst in `producten/blender-gewrichten/CHANGELOG.md`" klopt niet: dat bestand is de changelog van de gratis versie (0.1.x). Pro 1.2.x staat in `winkel/plak-1.2.x.md` en de keuringen. Alleen intern, geen klanttekst. | feit | hoog | grep 1.2.27 |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | **Gumroad "Does it work with my character?" laat twee eerlijke voorbehouden van de live tekst vallen:** live staat "CATS and Unity humanoid names for VRChat (tested on our own test figure, not yet on an avatar bought from BOOTH)" en "Blender 4.2 or newer ... Best in Blender 4.5 and newer; in 4.2 some joints may need to be placed by hand". Nieuw: "VRChat (CATS or Unity humanoid names) ... Blender 4.2 or newer." Daarmee belooft de pagina meer dan getest is, net nu 4.2 nog gerepareerd wordt (commits be281c3ee, 4091af991). Op Superhive blijven beide voorbehouden staan (FAQ-tab-blok). | feit | hoog | 5 Eerlijk: "Beloof niet meer dan getest is" |
| B2 | Cijfers nagelopen tegen live 14 dec: 9 van 9, 7 (Mixamo-testfiguur), "only the two elbows", 15 updates sinds 19 Nov, 1.2.27 op 13 Dec (Gumroad; klopt met geplaatst.md 13 dec 01:01; live Superhive zegt ten onrechte 12 Dec, verdwijnt nu), 0.10 tot 0.30 mm, 25 cm, ±30 cm, ±50 klikken, 90/115/135, $19/$49/$30, 5 mensen, 12 maanden, 14 dagen: allemaal GEZIEN in de live tekst. Geen nieuw cijfer. | feit | hoog | 5 |
| B3 | Geen bewering dat wij printten of dat het klikt; "Print and pose" is een stap voor de koper. Geen v1.3-functies (geen pin-standaard, dubbele knie, graden invullen, snede-voorbeeld, elastiek, wisselgezichten). Geen AI in titels; Meshy/Tripo alleen als soort model van de klant. | feit | hoog | 5, CLAUDE.md v1.3 |
| B4 | Geen persoonsgegevens buiten het bedrijfsadres dat al live staat; `check.py`: OK. | feit | hoog | 2 |
| B5 | Galerijbeeld 5 (VRoid 9 van 9, Pro 1.2.21) is van vóór 1.2.25; op de vooraanzicht-render lijkt de figuur een korte broek/zonder volle rok te hebben. De kaart laat beeld 3 juist weg om de rok; consequent zou zijn hetzelfde voor beeld 5 na te gaan. Onder beeld 5 staat geen rok-belofte (die staat onder beeld 4), dus geen leugen, wel een mogelijke tegenspraak. | vermoeden | laag | 5 |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Superhive leest nu als een echte productpagina: pitch, video, droom, prijs, stappen met beeld, drie voordelen met beeld, tabel. Veel rustiger dan de muur van 1287 woorden zonder beeld. | - | - |
| C2 | Gumroad blijft na de Quick Start een tekstpagina zonder beeld ("What you get" en "Free, Pro or Studio?" kaal). Hard Ops heeft 10 video's in 684 woorden. | Eén bestaand beeld onder "What you get" (bijv. galerij "Every joint and how far it bends") zou het ritme kop-beeld ook op Gumroad geven. | klein |
| C3 | Superhive-slotregel Quick Start heeft een kale, lange URL die in Summernote niet klikbaar is (zo gekeurd). | Dezelfde tekst als `<a>`-link maken, tekst blijft letterlijk. | klein |
| C4 | Kop "Honest when it can not": "cannot" is gewoon Engels. | "Honest when it cannot". | klein |
| C5 | Gumroad "Have Pro? Email your order number to upgrade for $30." zegt niet waarheen. | "Email thijs@dortus.com with your order number ..." zoals live. | klein |
| C6 | Superhive-pitch "in one click in Blender" direct boven een Quick Start van 7 stappen kan wringen. | "with one button in Blender" of "Figure from rig does the whole figure in one click". | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Superhive: kop-beeld-ritme zoals Cleave (https://superhivemarket.com/products/cleave, 1195 woorden, 42 beelden, GEZIEN); wij 747 woorden en 5 beelden, minder rijk maar schoon en elk beeld met label. Gumroad: lengte op het niveau van Hard Ops (https://masterxeon1001.gumroad.com/l/hardops, 684 woorden), maar kaler na de Quick Start (C2). |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Binnen één scherm weet je wat het is, voor wie, wat het kost en zie je de echte opname; de stappen met beeld halen de "kan ik dit wel?"-drempel weg. Eerlijke resultaten per model wekken vertrouwen. |
| Zou Thijs er trots op zijn? | 8 | Doet precies wat hij 14 dec vroeg (korter, patroon afgekeken, droom eerst), zonder iets te beloven wat niet getest is, op B1 na. |

## Moet (blokkeert akkoord)
1. **B1 Gumroad, "Does it work with my character?":** de twee voorbehouden van de live tekst terugzetten: na "VRChat (CATS or Unity humanoid names)" iets als "(tested on our own test figure, not yet on an avatar bought from BOOTH)", en "Blender 4.2 or newer" aanvullen met "best in 4.5 and newer; in 4.2 some joints may need to be placed by hand". Kaart en `gumroad.html` gelijk houden; woordtelling past dan nog (±760).

## Kan (mag later)
1. A9: FAQ-tab-stap 5 op Superhive in dezelfde ronde als de About doen (anders verwijst de About naar vragen die er niet staan); in de kaart als verplicht markeren.
2. A5: het Superhive-videoveld (privé droomvideo) zo snel mogelijk vervangen, ook als de rest van de tekst later komt.
3. C2: één bestaand beeld onder "What you get" op Gumroad.
4. C3, C4, C5, C6: link van de slot-URL, "cannot", mailadres bij de upgraderegel, "one click" verzachten.
5. B5: galerijbeeld 5 bekijken op rok en zo nodig dezelfde keuze maken als bij beeld 3.
6. A10: in de kaart het changelog-pad verbeteren (Pro staat niet in `CHANGELOG.md`).

## Nakeuring (alleen moet-punt 1), ma 14 dec 2026, dezelfde aparte keurder
Akkoord: ja

| # | Nagegaan | Uitslag |
|---|---|---|
| N1 | Moet 1 (B1): Gumroad "Does it work with my character?" | Beide voorbehouden staan er weer: "VRChat (CATS or Unity humanoid names, tested on our own figure, not yet on an avatar bought from BOOTH)" en "Blender 4.2 or newer, best in 4.5 and newer; in 4.2 some joints may need to be placed by hand." (grep: 1 keer in gumroad.html, ook in de kaart). Opgelost. |
| N2 | Kaart en html gelijk | Beide codeblokken in de kaart gelijk aan gumroad.html en superhive.html (diff zonder regeleinden; de html's hebben CRLF, dat maakt voor plakken niet uit). |
| N3 | Quick Start nog letterlijk | Gumroad-blok zonder `<img>` gelijk aan het gekeurde blok (diff leeg). Superhive-slotregel bewust ongewijzigd, zoals gekeurd. |
| N4 | utm's | Gumroad: gumroad-docs, gumroad-pro (free-kit), gumroad-pro-docs, gumroad-pro-free, gumroad-quickstart. Superhive: superhive-docs, superhive-pro-free, superhive-quickstart. Niets verloren. |
| N5 | Woorden | Gumroad 765, Superhive 746 (eigen telling, gelijk aan wat de maker meldt). |
| N6 | Kan-punten | "Honest when it cannot" (0 keer "can not"), upgraderegel Gumroad noemt nu thijs@dortus.com, changelog-pad in de kaart verbeterd (plak-1.2.*.md; CHANGELOG.md als gratis versie benoemd). |
| N7 | check.py | "Controle openbare repo: OK". |

Cijfers blijven 8 / 8 / 8. Open kan-punten blijven: FAQ-tab Superhive in dezelfde ronde (A9), videoveld Superhive meteen vervangen (A5), beeld onder "What you get" op Gumroad (C2), klikbare slot-URL Superhive (C3), "in one click" (C6), galerijbeeld 5 op rok nakijken (B5). Klaar om te plaatsen door de hoofdchat.
