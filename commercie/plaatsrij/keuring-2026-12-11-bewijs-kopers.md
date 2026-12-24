# Keuring bewijs-kopers (review- en fotovraag), 11 dec 2026, aparte keurder (agent)
Wat ik keurde: `commercie/plaatsrij/2026-12-11-bewijs-kopers.md` (mails aan 5 betalende kopers, regel voor Everret, vaste fotovraag), de koperslijst buiten de repo (`dortus-uitgaven/klanten/kopers/2026-12-11-reviewvraag.md`), blok `#your-prints` in de lokale site-clone (scratchpad `site/click-joints/index.html`, regel 309) met schermbeeld `your-prints.png`.
Akkoord: nee

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | **G1 en G2 kregen deze vraag al.** 3 dec: feedbackmail "Did Click Joints Pro work on your character?" aan de 2 Gumroad-kopers (`commercie/geplaatst.md` regel 230). 8 dec 18:39: review-mail A1 ("How is Click Joints Pro working for you?", met ratingvraag, fotovraag en "You were one of the very first") verstuurd vanaf thijs@dortus.com als antwoord in die gesprekken (`geplaatst.md` regel 425, tekst in `commercie/outreach/review-kopers-2026-12-08.md`). De kaart noemt dit nergens, opent met "Thanks for getting Click Joints Pro" alsof het de eerste mail is, en zegt "geen herinnering". Voor G1 en G2 is dit de derde mail en de tweede review- en fotovraag: dat is wel een herinnering, en het leest alsof Thijs zijn eigen eerdere mails vergeten is. | Feit | hoog | De twee draden in thijs@dortus.com (hoofdchat ziet 2 berichten per draad op 8 dec). |
| A2 | **Superhive-kopers mailen buiten Superhive botst met een eerder besluit.** Kaart 8 dec, deel A2: "Geen adres overnemen en buiten Superhive mailen", alleen via een eigen kanaal van Superhive. Superhive heeft een tab "Email Customers" (`commercie/outreach/bundel-2026-11-27.md` regel 15). De nieuwe kaart laat de hoofdchat adressen uit het dashboard halen en vanaf thijs@dortus.com mailen, zonder dat besluit te noemen of op te heffen. Ook onbekend of S1 de vraag van 8 dec (A2) al via Superhive kreeg. | Feit (botsing), vermoeden (of S1 al gevraagd is) | hoog / midden | `geplaatst.md` rond 8 dec op "A2" of Superhive Email Customers; het Superhive-dashboard. |
| A3 | **"one of the first five people to buy it"**: klopt met de bestanden. Betaald Gumroad: 22 nov $19, 3 dec $12 (INTRO12), 10 dec $19 = 3; Superhive: 26 nov en 10 dec = 2; samen 5. De 4 gratis codes (26 nov, 1 dec, 5 dec, 7 dec) en Split Pro tellen terecht niet. Maar `meters/stand.md` zegt dat verkopen op itch.io en BOOTH **onbekend** zijn (geen API). Was er één betaalde Pro-verkoop op itch, BOOTH, Jinxxy of ArtStation vóór 10 dec, dan is G3 of S2 nummer 6 en is de zin onwaar. | Feit (5 in de csv's), vermoeden (rest) | hoog / midden | Verkoopmails van itch, BOOTH, Jinxxy, ArtStation in de inbox van Thijs. |
| A4 | **Everret-regel klopt niet zolang hij Pro niet kocht.** "a rating on the page where you bought Pro": hij is een itch-klant van de gratis versie; in de mail van 10 dec kreeg hij de Pro-link en CJT[code staat bij Thijs] om Pro te kopen (`dortus-uitgaven/klanten/everret/antwoord.md` regel 36, `commercie/antwoorden/2026-12-10-everret-019.md`). Zonder aankoop kan hij op Gumroad en Superhive geen beoordeling geven ("Purchase this item to leave a review!", GEZIEN). Bovendien zit de vraag dan in dezelfde draad als zijn kortingscode, wat kan lezen als korting voor een review. | Feit | hoog | Een Pro-verkoop met CJT[code staat bij Thijs] in Gumroad. |
| A5 | Links in de mail: Gumroad `...click-joints-pro?utm_source=koper-review&utm_medium=mail` en Superhive `.../ratings?utm_source=koper-review&utm_medium=mail` geven allebei HTTP 200 (curl 11 dec, GEZIEN). Gumroad Pro staat op `"ratings":{"count":0` (GEZIEN). | Feit | hoog | |
| A6 | Reviewregels: Gumroad help 344 (curl 200, GEZIEN): reviewen kan op "Your Reviews page", de content-pagina en de productpagina; "a rating on its own counts as a review". Superhive `/ratings` (GEZIEN): "Purchase this item to leave a review!". De kaart geeft dit goed weer. "(or from your Gumroad Library)" klopt via de content-pagina. | Feit | hoog | |
| A7 | Aanhef in de koperslijst: G1 "Hi Delio," (voornaam uit de ingevulde naam), G2 "Hi Lucas," ("lucas mart"), G3 "Hi," bij "jon doe": goed gekozen. S1 en S2 leeg (hoofdchat vult in). | Feit | hoog | |
| A8 | Pro-demo-aanbod staat los in woorden ("Free, with or without anything below") en komt vóór de vraag. Geen korting, cadeau of iets anders in ruil voor een review. Wel vreemd voor iemand die Pro al heeft: hij kan Pro zelf op zijn model draaien. | Feit | hoog | |
| A9 | Fotovraag en blok `#your-prints`: belooft "we'll show it on dortus.com" / "show it here", met toestemming. Er is nog geen galerij; de belofte is voorwaardelijk en de kaart zegt dat een galerij pas komt bij de eerste foto. Acceptabel, mits er dan ook echt een plek komt. | Feit | midden | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen namen, adressen of saleno's van kopers in de repo-kaart; die staan in `dortus-uitgaven`. `check.py` op de kaart: "Controle openbare repo: OK". Alleen de voornaam Everret, die al in eerdere repo-bestanden staat. | Feit | hoog | 2 |
| B2 | Nergens "we printed", "it clicks", "not print tested", geen v1.3, geen AI in titels. | Feit | hoog | 5 |
| B3 | Niets op extensions.blender.org: staat er uitdrukkelijk (niet in beschrijving, niet in UI). | Feit | hoog | 6.1, 6.3 |
| B4 | Cijfers met GEZIEN/GOK gelabeld (0 reviews GEZIEN, effect GOK). "Vijf betaalde kopers ... GEZIEN" klopt voor Gumroad en Superhive; itch en BOOTH ontbreken in die telling (zie A3). | Feit | hoog | 5 |
| B5 | "Eén mail per koper, geen herinnering" is voor G1 en G2 niet waar (zie A1): derde contact, tweede vraag. Regel 4 staat één vriendelijke herinnering toe, maar dan moet de mail dat ook zijn en zo heten. | Feit | hoog | 4 |
| B6 | Superhive-adressen buiten Superhive gebruiken gaat in tegen de eerdere eigen regel (A2). | Feit | hoog | 6 (niet iemands besluit stil overschrijven) |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | De mail is warm en kort; één echte vraag ("what are you making with it?") is goed. Voor G1 en G2 voelt een nieuwe "Thanks for getting..." als een massamail. | G1 en G2: niet opnieuw vragen, of één korte zin in de bestaande draad. | klein |
| C2 | Het demo-aanbod aan iemand die Pro al heeft voelt als verkooptekst. | Draai het om naar hulp: "Stuck on a character? Send it to me and I'll look at it." | klein |
| C3 | Twee vragen plus een aanbod plus een vraag om te antwoorden is veel voor een bedankmail. | Overweeg: bedankje, één vraag, één regel review en foto samen. | klein |
| C4 | Blok `#your-prints`: kop en tekst helder. Twee witte banden met dezelfde lijn erboven direct na elkaar (Pro demo, dan Your prints) ogen als één lange lap; de knop is op het schermbeeld niet te zien. | Schermbeeld met de knop erop maken; eventueel een andere achtergrond of een klein voorbeeldbeeld (bijv. de eigen robot met "your print here"). | klein |
| C5 | Knop mist `data-umami-event-pagina="click-joints"`, anders dan de knoppen ernaast. | Toevoegen voor gelijke metingen. | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit? | 7 | Tekst netjes en eerlijk; maar voor 2 van de 5 ontvangers is het een herhaling, en dat is het eerste wat zij zien. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 7 | Als nieuwe koper (G3, S2) ja; als G1/G2 zou ik me afvragen of Thijs weet dat hij me al schreef. |
| Zou Thijs er trots op zijn? | 6 | Niet bij een derde mail aan dezelfde koper, of als "first five" niet blijkt te kloppen. |

## Moet (blokkeert akkoord)
1. **G1 en G2 niet opnieuw deze mail sturen** (A1). Ofwel overslaan, ofwel alleen een korte, eerlijk als vervolg geschreven zin in de bestaande draad van 3/8 dec, en dat dan als herinnering noteren. Pas de kaart en de koperslijst hierop aan.
2. **Superhive (S1, S2) via het kanaal van Superhive** (tab "Email Customers" of berichten), niet met een uit het dashboard overgenomen adres vanaf thijs@dortus.com, tenzij de hoofdchat het besluit van 8 dec (A2) uitdrukkelijk opheft met reden. Ga ook na of S1 op 8 dec al gevraagd is; zo ja, S1 overslaan.
3. **"one of the first five people to buy it"**: alleen houden als de hoofdchat in de inbox nagaat dat er geen betaalde Pro-verkoop op itch, BOOTH, Jinxxy of ArtStation was vóór 10 dec. Anders: "one of the very first people to buy it".
4. **Everret-regel alleen na een echte Pro-aankoop**, en dan niet in hetzelfde bericht als de kortingscode. Zonder aankoop: alleen de fotovraag ("If you get to print it, I'd love to see a photo.").

## Kan (mag later)
1. Demo-aanbod voor kopers ombouwen naar hulp (C2), of na de review- en fotovraag zetten zodat het niet als voorschot leest.
2. Mail inkorten tot bedankje, één vraag, één regel review en foto (C3).
3. `#your-prints`: schermbeeld met knop, `data-umami-event-pagina` erbij, en een plek klaar hebben zodra de eerste foto met ja binnenkomt (A9, C4, C5).
4. In de kaart onder "Regels die we nagingen" de eerdere mails van 3 en 8 dec en de eerdere Superhive-regel opnemen, zodat de volgende ronde ze ziet.

## Nakeuring (11 dec, zelfde keurder, alleen de vier moet-punten)
Wat ik keurde: de aangepaste kaart `commercie/plaatsrij/2026-12-11-bewijs-kopers.md`, de koperslijst buiten de repo en blok `#your-prints` in de lokale clone.
1. **G1 en G2:** opgelost. De sectie "Eerder gevraagd (niet nog eens)" noemt de mails van 3 en 8 dec; de kaart zegt "Geen nieuwe mail", en de koperslijst zegt "G1 en G2: NIET mailen". Feit, hoog.
2. **Superhive:** opgelost. S1 en S2 gaan alleen via Superhive (Email Customers of berichten), "nooit vanaf thijs@dortus.com", en S1 alleen als hij A2 niet kreeg. In de koperslijst staat bij naam en mail "via Superhive". Feit, hoog.
3. **De eerste kopers:** opgelost. In beide teksten staat nu "one of the very first people". Dat klopt, ook als er onbekende verkopen op itch of BOOTH waren. Feit, hoog.
4. **Everret:** opgelost. Hij krijgt alleen de fotozin; een reviewvraag pas na een echte aankoop, in een nieuw bericht los van CJT[code staat bij Thijs]. Feit, hoog.

Meegenomen kan-punten gezien: het demo-aanbod is hulp geworden ("Stuck on a character? ...") en staat vóór de vraag; de mail is korter; `#your-prints` heeft `data-umami-event-pagina="click-joints"` (regel 317). Superhive /ratings geeft nog 200 met curl; `check.py` op de kaart: OK.
Kleine opmerking, blokkeert niet: "yesterday" in G3 alleen als hij op 11 dec weggaat; de kaart zegt dat al. Een schermbeeld van `#your-prints` met de knop erop staat nog open (kan-punt).

Akkoord: ja
