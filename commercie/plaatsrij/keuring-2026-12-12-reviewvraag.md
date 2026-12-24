# Keuring reviewherinnering kopers Click Joints Pro, 12 dec 2026, aparte keurder (agent)
Wat ik keurde: `commercie/plaatsrij/2026-12-12-reviewvraag.md` (H-G, H-E, H-S en de kopertabel)
Akkoord: nee

## Deel A: doet het wat beloofd is?
(toets tegen de opdracht van de hoofdchat: één korte persoonlijke vraag per betalende koper, juiste winkel en link, fotovraag, niets beloven, geen beloning, hooguit 80 woorden, per koper winkel, datum en eerder contact)

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Aantal kopers klopt: 6. Gumroad 4 (22 nov $19, 3 dec $12 INTRO12, 10 dec $19, 12 dec $36.75 CJT[code staat bij Thijs], `organisatie/meten/verkopen.csv`), Superhive 2 (26 nov, 10 dec, `verkopen-superhive.csv`). Datums in de tabel kloppen met `geplaatst.md` 3 dec 20:43, 11 dec 15:54, 12 dec 10:59. | Feit | hoog | |
| A2 | **Eerder contact bij G1/G2 is onvolledig.** Eén van de twee antwoordde op de reviewmail A1 met uitgebreide feedback (`commercie/antwoorden/2026-12-08-koper-feedback-pro.md`: hinges snijden te veel weg, wil docs). Daarop volgden mails van Thijs op 8 dec 20:09 (`geplaatst.md` regel 430) en 10 dec 08:19 knie-antwoord v2 (regel 472, "draad nu 7 berichten"). De tabel noemt voor G1 en G2 alleen "3 dec feedbackmail; 8 dec A1". In die levende draad een mail sturen die begint met "One last short note, then I'll stop asking" leest alsof Thijs het gesprek vergeten is. Het eigen plan van 8 dec zegt bovendien: "Vraag om een review pas als de vriend het echt gebruikt." | Feit | hoog | De draad in thijs@dortus.com; welk label (G1 of G2) bij deze koper hoort staat bij Thijs. |
| A3 | **Gumroad stuurt zelf al een reviewherinnering.** Help-artikel 344 (curl 12 dec): "If you haven't left a review in the first 5 days after a purchase ... we will send you a reminder email", tenzij de maker dat uitzette. De kaart noemt dit nergens. Gevolg: G3 (kocht 10 dec) krijgt rond 15 dec de herinnering van Gumroad en op 16 dec die van ons; Everret (12 dec) rond 17 dec Gumroad en op 19 dec ons. Dan is onze mail de tweede herinnering, niet "de ene" uit harde regel 4. | Feit (tekst Gumroad), vermoeden (of de herinnering bij ons aan staat) | hoog / midden | Gumroad, Settings of het product: staan "review reminders" aan? |
| A4 | Harde regel 4 voor de stille koper uit G1/G2: A1 (8 dec) was de vraag, een herinnering na 5 dagen mag naar de letter. Maar die koper kreeg dan 3 mails van Thijs zonder antwoord in één draad (3 dec, 8 dec, nu), plus waarschijnlijk de Gumroad-herinnering. De gekeurde kaart van 11 dec (`2026-12-11-bewijs-kopers.md`) besloot voor G1 en G2 juist "Geen nieuwe mail". De nieuwe kaart draait dat om zonder het te noemen. | Feit | hoog | |
| A5 | **Link `https://gumroad.com/reviews` werkt alleen met een Gumroad-account.** curl: 302 naar `/login?next=%2Freviews%3Futm_source...`, dus na inloggen kom je wel op "Your Reviews" en de utm blijft in `next`. Wie als gast kocht (zonder account) kan daar niet inloggen; die kan alleen via de content-pagina uit de bon beoordelen. G3 kreeg 11 dec de productpagina, Everret de bibliotheek. Er is geen uitwijk voor gastkopers in H-G en H-E. | Feit (redirect), vermoeden (hoeveel kopers gast zijn) | hoog / midden | Gumroad Customers: heeft de koper een account? |
| A6 | Superhive-link `.../products/click-joints-pro/ratings?utm_source=review-superhive&utm_medium=mail` geeft 200 en toont "Purchase this item to leave a review!". H-S wordt alleen gebruikt als S1/S2 zelf schrijven; dat volgt het besluit van 8 dec (Superhive-kopers alleen via Superhive). | Feit (curl) | hoog | |
| A7 | Citaat Gumroad-voorwaarden punt (xiv) klopt woordelijk (curl 12 dec). Help 344 "a rating on its own counts as a review" klopt. Superhive Terms of Service: geen regel over reviews tegen beloning (curl, gezocht op review, rating, incentiv, exchange); conclusie klopt. De Creator-overeenkomst van Superhive is niet nagekeken. | Feit | hoog | Superhive creator agreement lezen. |
| A8 | Geen beloning, geen sneeuwbal, geen korting in de teksten; Everret's korting wordt niet genoemd en was niet voor een review. Klopt met (xiv). | Feit | hoog | |
| A9 | Fotovraag zit in alle drie de teksten. Geen belofte over functies of werking. | Feit | hoog | |
| A10 | Woorden (eigen telling, spaties): H-G 61, H-E 56, H-S 47; alle onder 80. | Feit | hoog | |
| A11 | utm_source per Gumroad-koper uniek (review-g1, -g2, -g3, -everret). S1 en S2 delen `review-superhive`. Gumroad telt utm alleen op productpagina's, niet op `/reviews`; deze utm's meet je dus niet. | Feit / vermoeden | midden | Gumroad Analytics na verzending. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen namen of adressen van kopers behalve de voornaam "Everret", die al in `geplaatst.md` staat. `{voornaam}` blijft een veld. | Feit | hoog | harde regel 2 |
| B2 | `python3 organisatie/controle/check.py`: "Controle openbare repo: OK". | Feit | hoog | harde regel 2 |
| B3 | Geen gedachtestreepjes in de mails of de kaart. | Feit | hoog | regel 8 |
| B4 | Cijfers met GEZIEN in de kaart; nulmeting en regels met bron. | Feit | hoog | harde regel 5 |
| B5 | "Eén vriendelijke herinnering na 5 dagen": zie A3 en A4. Met de herinnering van Gumroad erbij is het voor G3 en Everret de tweede, en voor de koper met de feedbackdraad geen herinnering maar een breuk in een gesprek. | Feit | hoog | harde regel 4 |

## Deel C: zou een koper het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | H-G is eerlijk ("or not", "A star on its own is enough", "then I'll stop asking") maar droger dan de G3-mail van 11 dec, die een echte vraag stelde ("what are you making with it?"). Als losse herinnering is kort goed. | Laten zo, alleen voor wie echt alleen de vraag kreeg en niet antwoordde. | klein |
| C2 | "If Click Joints Pro has been useful to you, or not, an honest rating" leest wat houterig. | Bijvoorbeeld: "Whether Click Joints Pro worked for you or not, an honest rating on Gumroad helps other Blender users decide." | klein |
| C3 | H-E opent met "I hope the cross sections helped with your MakeHuman figure". Het bedankje van 12 dec 11:01 had al dezelfde haak naar de doorsneden, en hij kocht Studio na die doorsneden. Twee keer dezelfde opening. | Haak naar iets nieuws, of zonder haak. | klein |
| C4 | Voor de koper met de hinge-feedback voelt een "laatste herinnering" kil: hij meldde problemen, kreeg een fix, en dan komt "rate us". | Geen H-G; alleen een review noemen als hij zelf terugschrijft dat het werkt. | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste? | 7 | Kort, eerlijk, geen beloning: op niveau van een goede indie-maker. Maar de link werkt niet voor gastkopers en het eerdere gesprek ontbreekt. Vergeleken met de gekeurde G3-tekst van 11 dec (`2026-12-11-bewijs-kopers.md`). |
| Zou ik het als koper fijn vinden? | 6 | G3 en Everret: twee herinneringen binnen een paar dagen (Gumroad plus Thijs). Koper met feedbackdraad: voelt als vergeten. Stille koper: derde mail zonder antwoord. |
| Zou Thijs er trots op zijn? | 6 | Thijs wil geen spam (regel 4, "dit moet weg"). De kaart rekent zelf "de ene herinnering" en mist dat Gumroad die al stuurt. |

Elk cijfer onder 8, dus **Akkoord: nee**.

## Moet (blokkeert akkoord)
1. **Tabel G1/G2 aanvullen en H-G niet naar de koper met de feedbackdraad.** Vervang in de tabel "3 dec feedbackmail; 8 dec 18:39 review- en fotovraag A1" voor de koper die antwoordde door "3 dec feedbackmail; 8 dec A1; 8 dec 18:50 en 19:32 zijn feedback; 8 dec 20:09 en 10 dec 08:19 antwoorden van Thijs (draad 7 berichten)", en zet bij "Wat nu": "geen herinnering; review alleen noemen als hij zelf meldt dat het werkt (plan 8 dec)". Welke van de twee dit is, zoekt de hoofdchat op in de draad.
2. **Herinnering van Gumroad meetellen.** Zet onder "Belangrijk vooraf" dat Gumroad zelf na 5 dagen een reviewherinnering stuurt (help 344, GEZIEN 12 dec), en laat de hoofdchat in Gumroad nakijken of die aan staat. Staat hij aan: geen H-G aan G3 en geen H-E aan Everret (Gumroad deed de ene herinnering al). Staat hij uit: dan pas H-G vanaf 16 dec en H-E vanaf 19 dec. De zin "Deze mail is daarom **de ene vriendelijke herinnering** uit harde regel 4" moet dit noemen.
3. **De stille koper uit G1/G2: niet sturen, of het besluit van 11 dec expliciet omdraaien.** De gekeurde kaart van 11 dec zei "Geen nieuwe mail" voor G1 en G2. Of de rij wordt "geen herinnering (besluit 11 dec)", of de kaart zegt waarom we dat nu anders doen; dan nog: één herinnering is het maximum en de Gumroad-herinnering telt mee (Moet 2).
4. **Link voor gastkopers.** In H-G en H-E de regel `https://gumroad.com/reviews?utm_source=...` aanvullen zodat een koper zonder account ook kan beoordelen, bijvoorbeeld: "You can rate it from your Gumroad library, or from the link in your purchase receipt:" gevolgd door de productpagina `https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source={bron}&utm_medium=mail` (daar meet Gumroad de utm ook echt).

## Kan (mag later)
1. H-G zin "If Click Joints Pro has been useful to you, or not, an honest rating on Gumroad helps other Blender users decide." vloeiender: "Whether Click Joints Pro worked for you or not, an honest rating on Gumroad helps other Blender users decide."
2. H-E: "I hope the cross sections helped with your MakeHuman figure." vervangen door een haak die nieuw is, of weglaten; die haak stond al in het bedankje van 12 dec.
3. S1 en S2 elk een eigen utm_source (`review-s1`, `review-s2`), al meet Superhive het waarschijnlijk niet.
4. De creator-overeenkomst van Superhive ook nalezen op een regel over reviews.
5. Na verzending in `geplaatst.md` ook noteren of de Gumroad-herinnering aan of uit stond, zodat volgende kopers niet dubbel gevraagd worden.

## Nakeuring
12 dec 2026, dezelfde aparte keurder, alleen Moet 1 tot 4 en de verwerkte Kan-punten.

- **Moet 1 (koper met feedbackdraad): opgelost.** De tabel noemt nu de feedback van 8 dec 18:50 en 19:32, de antwoorden van 8 dec 20:09 en 10 dec 08:19 en de 7 berichten, met bron. "Wat nu": geen herinnering, review alleen noemen als hij zelf meldt dat het werkt. H-G gaat alleen nog naar G3.
- **Moet 2 (herinnering van Gumroad): opgelost.** "Belangrijk vooraf" citeert help 344, zegt dat Gumroad dan de ene herinnering al deed, en dat de hoofdchat eerst in Gumroad kijkt en dat noteert. "Nu gaat er niets weg"; H-G en H-E alleen als de Gumroad-herinnering uit staat.
- **Moet 3 (stille koper G1/G2): opgelost.** "Stille koper: geen nieuwe mail (besluit kaart 11 dec)".
- **Moet 4 (gastkopers): opgelost.** H-G en H-E noemen productpagina, bibliotheek en de link in de bon; de link is nu de productpagina met utm (curl 200).

Verwerkte Kan-punten, geen nieuwe fout gevonden:
- Kan 1: zin "Whether Click Joints Pro worked for you or not" staat in H-G en H-E; leest goed.
- Kan 2: haak over de doorsneden weg uit H-E.
- Kan 3: H-S gebruikt `review-s1` of `review-s2`.
- Kan 5: staat onder Meten.

Woorden (eigen telling, link meegeteld): H-G 78, H-E 65, H-S 47; alle 80 of minder. Geen gedachtestreepjes. `check.py`: OK.

Nog een Kan (blokkeert niet): H-S gebruikt nog de oude zin "If it has been useful to you, or not, an honest rating there helps other Blender users decide"; voor gelijke toon kan die "Whether Click Joints Pro worked for you or not, an honest rating there helps other Blender users decide" worden. De STATUS-regel bovenaan kan naar GEKEURD.

Cijfers opnieuw: niveau 8, zou ik het als koper fijn vinden 8 (er gaat alleen iets als Gumroad zelf niet herinnerde, en nooit in een levend gesprek), Thijs trots 8.

Akkoord: ja
