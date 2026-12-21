# V2 Klantrelaties (TIEN-2112): breekt de figuur bij montage? Intern antwoord uit anonieme feedback, ma 21 dec 2026
Rol-verkoper (ook V2), 21 dec ±21:25 NL. Alleen intern, niets verstuurd, geen mailbox gebruikt. Bronnen zijn bestanden in deze repo; geen namen, alleen "maker A" en "koper 1".

## De twijfel
Maker A (feedback 21 dec, `commercie/antwoorden/2026-12-21-greatestmoon.md`, kop "Aanleiding"): op de beelden lijken de gewrichten fragiel; andere FDM-Dummy-13-modellen hebben dikkere gewrichten; meer bewegingsbereik nodig. Kort: "breekt dit bij het in elkaar zetten?"

## Wat iemand alleen ZAG (geen print)
| # | Waarneming | Van wie | Status |
|---|---|---|---|
| Z1 | Gewrichten lijken fragiel op de beelden | maker A, 21 dec | oordeel op renders; in de mail staat niet dat er een figuur van ons geprint is |
| Z2 | Dummy-13-modellen voor FDM hebben dikkere gewrichten | maker A | vergelijking op zicht, niet door ons gemeten (GOK of het klopt per maat) |
| Z3 | Te weinig bewegingsbereik | maker A | klopt met de docs: kogel "30, 25 and 20 degrees", "Never more than the smallest measured direction" (curl 21 dec) |
| Z4 | Op 15 cm worden de gewrichten klein | docs: "make it about 30 cm tall" en "We test figures at about 30 cm and have not tested smaller ones yet." (curl 21 dec); "±25 cm" komt alleen uit onze eigen mails, niet uit de docs | afgeleid, niet geprint |

## Wat met een PRINT bewezen is
| # | Feit | Bron | Versie |
|---|---|---|---|
| P1 | Eén print door een koper (koper 1, 14 dec, Bambu X1C, PLA, gratis VRoid-kit D): de kogels van schouders en hoofd gingen niet in de kom, hij durfde niet harder te duwen, en de nekkogel brak af | `commercie/antwoorden/2026-12-14-jim-printfeedback.md` r7 (foto GEZIEN in Gmail door de hoofdchat, niet bewaard) | komrand 85% van de kogel (gratis tot 0.1.12) |
| P2 | Bij dezelfde print waren de scharnieren in knieën en ellebogen "really good" | zelfde bestand r6 | idem |
| P3 | Meer prints van onze gewrichten: geen bekend | geen printfoto of printmelding na 14 dec in `commercie/antwoorden/` of `commercie/geplaatst.md` (grep 21 dec) | n.v.t. |

Dus: **bij de enige bekende print gingen kogels niet in de kom en brak de nek** (de bron zegt niet of de nek bij het duwen brak), met de oude kom (85%). Het scharnier hield.

## Wat daarna veranderd is, alleen in Blender gemeten (NIET geprint)
- 0.1.13 (15 dec): komrand opent tot 98% van de kogel in plaats van 85%, "after the first customer print, where the ball would not go into the socket"; nek dikker bij dezelfde kogelmaat waar de wand het toelaat; schuif Opening 0.90 tot 1.00 (`producten/blender-gewrichten/CHANGELOG.md` r15 tot r21).
- 0.1.14 (15 dec): kogel dieper in de kom met een kraagspleet waar het deel breed genoeg is (CHANGELOG r8 tot r13).
- Wandregel in de docs: "Good fit: The thinnest wall around the joint is 1.5 mm or more", Tight 0.8 tot 1.5 mm, onder 0.8 mm wordt niets gesneden (curl 21 dec).
- Of de nieuwe kom en nek bij montage heel blijven: **GOK**. Geen print gezien. De docs noemen de schuif Opening niet; dus niet aan klanten beloven.

## Het antwoord (intern standaardantwoord, één alinea)
Als iemand vraagt of de figuur breekt bij het in elkaar zetten: de enige print die we kennen, met een oudere versie, had kogels die niet in de kom gingen en een nek die afbrak; de scharnieren van knie en elleboog waren goed. Daarna is de kom wijder gemaakt (98% in plaats van 85%) en de nek dikker waar de wand het toelaat. Van die nieuwe versie hebben we nog geen print gezien, dus we beloven niet dat hij heel blijft. Wat we wel kunnen zeggen, uit de docs: Click Joints snijdt geen gewricht met een wand onder 0.8 mm, en meldt Tight onder 1.5 mm. Advies aan de klant: eerst één gewricht van het eigen model printen, en bij een kogel die vastzit meer clearance nemen (docs). Of meer clearance helpt als de kogel niet in de kom gaat, is een GOK: bij koper 1 was de komrand het probleem, niet de speling. Kleine figuren (zoals 15 cm) geven kleine gewrichten; groter schalen (ongeveer 30 cm, zoals de docs) geeft meer wand.

Formulering naar buiten (Engels, alleen woorden uit de docs en de claimlijst; geen "snap", "clicks", "holds a pose", geen "not print tested", geen "we printed"):
> One early customer print, with an older version, had ball joints that would not go into the socket and a neck that broke. Since then the socket opens wider and the neck is thicker where the wall allows it. Click Joints won't cut a joint with a wall under 0.8 mm and says Tight under 1.5 mm. Print one joint from your own model before the whole figure, and adjust the clearance to your printer. We test figures at about 30 cm and have not tested smaller ones yet.

(Alleen aan Pro-gebruikers mag erbij: "the knee and elbow hinges were fine"; scharnieren met eindstop zijn Pro, claimlijst B2.)

Gebruik: alleen in een antwoord aan iemand die er zelf naar vraagt, na keuring per gebruik als het onder de naam van Thijs gaat (CLAUDE.md regel 4). Niet als winkeltekst.

## Wat ontbreekt (volgende meting)
- Een print van de versie 0.1.13 of later (gratis) of Pro 1.2.28 of later, door een koper of codehouder, met foto uit mail of winkel (geheugen "beeld: bron checken"). Pas dan mag "breekt niet" of "gaat erin" ergens staan, en dan alleen over die maat en dat materiaal.
- Koper 1 kreeg op 15 dec de nieuwe kit D (`commercie/geplaatst.md` r781); een reactie daarop is de snelste bron. Navragen doet de hoofdchat (geen mailboxrechten hier).
