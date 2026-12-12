# Keuring outreach ronde 20 (4 mails, zo 20 en ma 21 dec 2026), za 12 dec 2026, aparte keurder
Wat ik keurde: `commercie/plaatsrij/2026-12-20-outreach-ronde20.md` (onvastgelegd concept), naast `plak-1.2.25.md`, ronde 19 en de twee adresbestanden in dortus-uitgaven (adressen hier niet overgenomen).
Akkoord: nee (2 moet-punten, beide klein; na verwerken alleen die punten nakeuren)

## Deel A: klopt wat de mails zeggen?
Alles met curl op de eigen site, za 12 dec ±19:00, 1 aanvraag per 1 tot 2 seconden, geen 403/429/captcha.
| # | Bevinding | Feit of vermoeden | Zekerheid | Bewijs |
|---|---|---|---|---|
| 1 | Luminary: naam Charles Luminary (ook "Charles Lu") GEZIEN; adres staat openbaar in de sitegegevens als "commission inquiries". Custom figurine commissions, 12K-hars, "VTuber Figures" in het menu. Kerstwachtrij: "nine full commission slots ... seven are already reserved", bijgewerkt 19 okt 2026. Collectors in 6 landen genoemd. Actief 2026: ja (commissie sept 2026, © 2024–2026). Geen 18+ gezien. | feit | hoog | /, /custom-figurines, /christmas-sculpture-commission/ |
| 2 | Statuae: "Premium handmade VTuber figures without MOQ", het verhaal van de 3D-printer en de vriend, testimonial ShuuSakurai noemt "Alessandro and the team". Actief: © 2026, privacybeleid bijgewerkt 9 dec 2026. Italië (ATLANTIX Srl, Milaan). "Germany" op de pagina is alleen de landkiezer, geen Impressum. Het adres staat **alleen** in het privacybeleid (voor privacyverzoeken); /pages/contact heeft alleen een formulier, /policies/contact-information geeft 404. | feit | hoog | /, /pages/contact, /policies/privacy-policy |
| 3 | My Music Minis: Davide Candotto (eenmanszaak, Italië) GEZIEN; adres op /contact, /about en de homepage. "Custom VTuber Avatar, Rigged VRM Model with Face Tracking" en "We sculpt your piece in 3D and send you a preview to approve before anything is made ... High-detail resin printing" kloppen met de mail. Actief: reviews 11 en 20 nov 2026. Geen 18+ gezien. | feit | hoog | /, /contact, /about, /gallery, /products/custom-vtuber-avatar |
| 4 | OstanesKids: "We sculpt your character in 3D in ZBrush and Blender" en "14K resolution resin printers" GEZIEN; adres op /contact/ en homepage; Sheffield, VK. Uploads uit 2026 (feb, mei). Geen naam van een persoon gezien, dus "Hi OstanesKids team" is juist. Geen 18+ gezien. | feit | hoog | /, /contact/, /products/custom-oc-figurine/ |
| 5 | Nooit benaderd: `grep -rilF` op namen en domeinen (luminarystudios, Luminary Studios, Charles Luminary, statuae, mymusicminis, My Music Minis, Candotto, ostaneskids) in `dortus-hq/commercie` en `dortus-uitgaven/outreach`: 0 treffers buiten de ronde-20-bestanden. Ook over beide hele repo's op de domeinen: alleen de ronde-20-bestanden. | feit | hoog | grep |
| 6 | Verzendtijden: 03:00 NL = 10:00 PHT, 10:00 CET, 10:00 CET, 11:00 NL = 10:00 GMT. Klopt, en steeds ruim meer dan 20 minuten ertussen. | feit | hoog | rekensom |
| 7 | **Rokzin te ruim.** Alle vier zeggen zonder voorbehoud "a skirt stays in the parts instead of being lost". De plakkaart: getest op één VRoid-avatar (D, 9 van 9), op E/F met jurk 8 van 9 (nek met de hand), "niet beweren dat het voor elke VRoid werkt". In de Gumroad-tekst en de pixivFACTORY-gids staat het bewijs direct na de algemene zin (daarom toen goedgekeurd); in de mails ontbreekt dat. De twee sneden in de voorzoom staan er wel eerlijk in. | feit | hoog | plak-1.2.25.md, keuring pixivFACTORY 12 dec r.19 en 21 |
| 8 | De reparatie gaat over **dunne kleding zonder dikte** (VRoid-vellen). Luminary en OstanesKids beeldhouwen in ZBrush; hun rokken hebben vrijwel zeker al dikte, dus voor hen is "instead of being lost" geen echt haakje en kan het suggereren dat eerdere versies rokken in het algemeen kwijtraakten. Bij Statuae en My Music Minis (VTuber/VRM) past het wel. | vermoeden | midden | plak-1.2.25.md "Waarom" |

## Deel B: regels
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen link, geen prijs, niets uit v1.3, geen concurrent, geen "we printed", niet "it clicks", "for you" (niet all/every), twee armen en twee benen, ±20 cm: alle vier in orde. | feit | hoog | lat outreach |
| 2 | 40%-zin: één voorwaardelijke zin ("if you ever want to recommend it" / "If it ever fits your shop"), zonder link. Eerlijk en niet opdringerig. | feit | hoog | lat |
| 3 | Geen gedachtestreepjes (grep op lange en halve streep: 0). `check.py`: OK. | feit | hoog | regel 8, 2 |
| 4 | Geen DE/AT, geen Impressum: Filipijnen, Italië (2x), VK. | feit | hoog | UWG-regel |
| 5 | **Statuae via het privacy-adres is niet verantwoord.** Dat adres is gepubliceerd voor privacyverzoeken, niet voor zakelijk contact; hun contactpagina wijst bewust naar een formulier. Een aanbod naar het privacy-adres oogt als adressen schrapen. Het formulier op https://statuae.com/pages/contact is wel hun gekozen kanaal. | feit (bron) / oordeel | hoog | regel 4: persoonlijk, geen spam |
| 6 | Italië is streng op ongevraagde commerciële mail, ook zakelijk (Codice Privacy art. 130, Garante). Onze regel sluit alleen DE/AT uit; de mails zijn persoonlijk en zonder link, dus het risico is klein, maar het is er wel bij Statuae (Srl) en My Music Minis. | vermoeden | midden | voor de hoofdchat om te wegen |
| 7 | "Waarom maar 4" is eerlijk en klopt met de adresbestanden (5 VTuber-kandidaten waarvan 1 zelf geschrapt; 1 zwakke winkel geschrapt; afvallers en blokkades correct samengevat). Kleine onvolledigheid: udesigngift, Jinxbot, JLS en Txarli Factory ontbreken in de opsomming; niet misleidend. Bij Statuae staat "geen recente datum gezien": er is wel activiteit in 2026 (© 2026, privacybeleid 9 dec 2026). | feit | hoog | regel 5 |

## Deel C: zou de ontvanger het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Zondag-mails 1 en 2 zijn qua opbouw en slot vrijwel gelijk; maandag-mails 3 en 4 ook (slotalinea woord voor woord gelijk). De dag-variant werkt alleen tussen de dagen, niet binnen een dag. Met 2 per dag geen bulkprobleem, maar de rokzin en de 40%-zin staan in alle vier bijna gelijk. | Per mail één zin in het slot laten verschillen. | klein |
| 2 | Mail 1 gaat uit op 20 dec en zegt "a Christmas 2026 queue already filling up": op dat moment is de wachtrij waarschijnlijk vol of dicht (7 van 9 al op 19 okt). "already" leest raar vijf dagen voor kerst; "so many countries" is er zes. | "...your Christmas 2026 queue (seven of nine slots gone by October) and pieces in collections from the USA to Japan." | klein |
| 3 | Mail 2 "Hi Statuae team": de site noemt Alessandro. | "Hi Alessandro and team," | klein |
| 4 | Luminary zit midden in de kerstdrukte; Statuae krijgt een zakelijke mail op zondag. | Overweeg Luminary en Statuae op ma 28 dec (zelfde uur), of Statuae op ma 21. | klein |
| 5 | Luminary heeft "VTuber Figures" in het menu; dat is een sterker haakje dan de kerstwachtrij. | Eventueel noemen. | klein |

| Vraag | Cijfer | Waarom |
|---|---|---|
| Persoonlijk en natuurlijk Engels? | 8 | Echte details per maker, één vraag, droom eerst, kort. Gelijk aan de gekeurde vorm van ronde 14 tot 17 en 19. |
| Zou ik antwoorden? | 7 tot 8 | Mail 3 (My Music Minis) het sterkst: rigged VRM plus printen is precies de brug. Mail 1 en 4 zwakker (statische ZBrush-beelden). |
| Zou Thijs er trots op zijn? | 8 | Na de twee moet-punten wel. |

## Moet (blokkeert akkoord)
- **M1, alle vier: rokzin begrenzen tot wat getest is.** Bijvoorbeeld: "Since the latest update, thin clothing like a VRoid skirt stays in the parts instead of being lost (tested on a VRoid sample avatar); where the hip joints meet it, they cut two small notches into the front hem." Bij mail 1 en 4 (ZBrush-beeldhouwers) mag de zin ook helemaal weg (zie A8).
- **M2, mail 2 (Statuae): niet naar het privacy-adres.** Versturen via het formulier op https://statuae.com/pages/contact (zelfde tekst), en in de plaatsrij punt 3 en de kop van mail 2 "Formulier" zetten in plaats van "Mail (of formulier)".

## Kan (mag later)
- Mail 1: "already filling up" en "so many countries" aanpassen (C2); eventueel "VTuber Figures" als haakje (C5).
- Mail 2: "Hi Alessandro and team" (C3).
- Slotzinnen binnen een dag laten verschillen (C1).
- Luminary en Statuae na de kerst (C4); herinneringen sowieso pas 28 dec, zoals voorgesteld.
- "Waarom maar 4": de vier ontbrekende afvallers noemen en bij Statuae "actief 2026 GEZIEN (© 2026, privacybeleid 9 dec)" zetten.
- Hoofdchat: het Italiaanse risico (B6) wegen; klein bij een persoonlijke mail zonder link.

## Nakeuring (za 12 dec 2026, zelfde keurder, alleen M1 en M2 plus de verwerkte Kan-punten)
Akkoord: ja
- M1 opgelost: mail 2 en 3 hebben de begrensde zin "thin clothing like a VRoid skirt ... (tested on a VRoid sample avatar)" met de twee sneden in de voorzoom; mail 1 en 4 noemen geen rok meer (grep op skirt/notch: alleen r.60 en r.81). "Vorm en aanbod" klopt daarmee. Feit, hoog.
- M2 opgelost: kop van mail 2 en punt 3 zeggen formulier op https://statuae.com/pages/contact, niet het adres uit het privacybeleid. Feit, hoog.
- Kan C2 en C3 verwerkt: "a Christmas 2026 queue on your contact page, and figures going to collectors in several countries" klopt (wachtrij in het menu van elke pagina, zes landen); "Hi Alessandro and team" klopt met de testimonial. C1: slotzin mail 2 verschilt nu van mail 1. Mail 3 en 4 delen nog dezelfde slotalinea (Kan, niet blokkerend).
- Geen gedachtestreepjes, check.py OK, geen link, prijs of v1.3 erbij gekomen.
