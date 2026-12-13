# Keuring bewijs-vraag (printfoto en beoordeling), 13 dec 2026, aparte keurder (agent)
Wat ik keurde: commercie/plaatsrij/2026-12-14-bewijs-vraag.md (werkkopie, nog niet gecommit)
Akkoord: nee

Webpagina's lees je met `curl` in Bash, nooit met WebFetch.

Bronnen die ik zelf las: commercie/geplaatst.md (regels 230-233, 295, 311, 368, 425-498, 547-669), commercie/antwoorden/2026-12-08-koper-feedback-pro.md, 2026-12-10-koper-knie-v2.md, 2026-12-12-jim-printvraag.md, 2026-12-13-dex-code.md, 2026-12-13-everret-tpose.md (kop), commercie/outreach/review-vervolg-2026-12-08.md, bundel-foto-vraag-2026-12-07.md, opvolg-2026-12-02.md (Valentin), commercie/plaatsrij/2026-12-11-bewijs-kopers.md, 2026-12-12-reviewvraag.md, meters/stand.md.
curl 13 dec (GEZIEN): dortus.com/click-joints/prints/?utm_source=bewijs-wooriya 200; gumroad.com/library 200 (stuurt door naar login, klopt voor een koper); extensions.blender.org/add-ons/click-joints/reviews/ 200; superhivemarket.com/products/click-joints-pro/ratings 200; gumroad.com/terms 200 met letterlijk "fail to disclose that they were purchased or incentivized".
Woorden (zelf geteld, tekstblokken): 1: 85, 2: 85, 3: 88, 4: 49, Everret-zin 20, Dex-zin 21. Klopt met de kaart, alles onder 90.
`python3 organisatie/controle/check.py` op het bestand: "Controle openbare repo: OK". Enige mailadres in het bestand is thijs@dortus.com (bedrijfsadres).

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | **Mail 1 (koper met feedbackdraad) gaat in tegen twee gekeurde besluiten.** `2026-12-11-bewijs-kopers.md` r. 15: "G1 en G2 ... **Geen nieuwe mail.** Antwoorden ze alsnog, dan in die draad verder." `2026-12-12-reviewvraag.md` r. 22: "koper met feedbackdraad: geen herinnering; een review alleen noemen als hij zelf meldt dat het werkt (plan 8 dec)". Ook `2026-12-08-koper-feedback-pro.md`: "Vraag om een review pas als de vriend het echt gebruikt." De koper antwoordde niet op ons bericht van 10 dec 08:19, dat al om een foto vroeg; de reviewvraag kreeg hij 8 dec 18:39. Mail 1 vraagt dus voor de derde keer, aan iemand die op de laatste niet reageerde. Dat botst ook met de eigen regel bovenaan de kaart ("Een tweede of derde vraag aan wie niet reageerde is zeuren"). "Zes updates" is geen nieuws van hun kant. | feit | hoog | de drie bestanden en geplaatst.md 8 dec 18:39, 20:09 en 10 dec 08:19 |
| A2 | **Jim: verzendtijd fout.** Jim (AMP Multi Media) zit in Utah: `geplaatst.md` 11 dec 15:38 "mail 3 (AMP Multi Media) ingepland 17:07 NL (09:07 Utah)". De kaart zegt "staat bij Thijs; onbekend: 15:00 NL". 15:00 NL is 07:00 in Utah. Moet zijn: do 17 dec 17:00 NL (09:00 MST). | feit | hoog | geplaatst.md r. 547 |
| A3 | **WOORIYA en de vriend van Valentin: is de code wel verzilverd?** Mail 2 zegt "the newest one is in your Gumroad library" en vraagt een Gumroad-beoordeling; mail 3 laat de vriend beoordelen "in their Gumroad library". Nergens in de repo staat dat WOORIYA of de vriend de Outreach Pro-code gebruikte (partner.md: één $0-verkoop 4-5 dec, "waarschijnlijk" togari, GOK). Zonder aankoop staat er niets in de bibliotheek en kan er geen beoordeling komen; dan klopt de zin niet. | vermoeden | midden | Gumroad > Sales, filter $0 / Discounts "Outreach Pro": wie verzilverde sinds 3 dec |
| A4 | WOORIYA: feiten kloppen (vroeg 1 dec om de licentie, kreeg 3 dec 20:43 de link, antwoordde dezelfde avond). Foto-vraag mail 3 (7 dec) en review-vervolg mail 3 staan niet als verstuurd in geplaatst.md (r. 368 noemt 1, 2, 5, 7-12, 17), dus hij is niet eerder gevraagd. Tijd: geplaatst.md r. 233 logt 21:40, r. 295 zegt dat hij "3 dec 20:47" antwoordde; de kaart noemt 21:40. Klein verschil. | feit | hoog | Gmail-draad |
| A5 | WOORIYA verzendtijd 09:00 KST = 01:00 NL: klopt (KST UTC+9, NL UTC+1). | feit | hoog | |
| A6 | Valentin: feiten kloppen (code 29 nov, zijn mail lag in spam, ons ja 5 dec 14:21, laatste bericht van ons). Foto-vraag mail 4 en review-vervolg mail 4 niet als verstuurd gelogd; opvolg 2 dec ook niet. Verzendtijd ma 14 dec 09:00 NL = Duitsland: klopt. | feit | hoog | |
| A7 | Jim: feiten kloppen (ja 12 dec 06:25, printvraag van ons 13:22, zijn antwoord 15:34 "foto's zodra het klaar is"). Geen nieuwe fotovraag, alleen toestemming en naam: goed. Geen reviewvraag: goed. Vijf dagen wachten en "alleen als er nog niets is": goed. | feit | hoog | |
| A8 | Everret: geen losse mail, één zin, alleen onder goed nieuws: goed. Hij kreeg 12 dec 11:01 al de foto- en reviewvraag; de zin herhaalt alleen de foto ("still"), geen review. Laatste bericht 13 dec 00:48 op zijn mail 12 dec 23:54: klopt met everret-tpose.md. | feit | hoog | |
| A9 | Dex: feiten kloppen (13 dec 02:01 / 03:35, code zonder einddatum). Nog niets geprobeerd, dus geen mail: goed. | feit | hoog | |
| A10 | Overgeslagen-lijst klopt met de bronnen: G3 (11 dec 15:54), stille G1/G2, S1/S2/Superhive 13 dec (Email Customers 0), togari (lichte mail 6 ligt al klaar), MetalBricks, Bela, Kenjutsu (7 dec), Guedin en 錫奏まい (geen printer, 12 en 13 dec), Noah, Nir, Donslife, VRelity. Ik vond niemand die ontbreekt. | feit | midden | grep op "zei ja / antwoordde" in geplaatst.md gaf geen andere positieve Click Joints-gebruiker |
| A11 | Mail 1, regel "Laatste bericht": noemt niet ons antwoord van 8 dec 20:09 (geplaatst.md r. 430, belofte "link naar docs sturen zodra live"). Die belofte is 10 dec ingelost (docs-link in knie-v2). Alleen onvolledig. | feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen persoonsgegevens: alleen thijs@dortus.com, namen zijn openbare kanaal- en voornamen die al in geplaatst.md staan; check.py OK. | feit | hoog | harde regel 2 |
| B2 | Gumroad-regel goed toegepast: wie het gratis kreeg (WOORIYA, Valentin) krijgt "please mention that you got it free / it was a free licence"; Jim en Dex geen reviewvraag; betalende koper (mail 1) hoeft niets te melden. Letterlijke tekst voorwaarden met curl GEZIEN. | feit | hoog | Gumroad terms xiv |
| B3 | Niets in ruil: geen korting of code in de mails. Wel: de gelinkte printpagina belooft voor een foto een gratis Pro-code (fit test strip) en maandelijks een Studio-licentie ($49). Dat is een beloning voor de foto, niet voor de beoordeling, en de mails noemen het niet. Mag, maar zie Kan 3. | feit | hoog | harde regel 5, Gumroad xiv |
| B4 | Eerlijk: geen bewering dat wij printten of dat het klikt, geen v1.3-functies, geen AI, "also if something went wrong / did not fit" staat erin. "Several free updates" klopt: 1.2.22 (11 dec) tot 1.2.27 (13 dec). | feit | hoog | harde regel 5 |
| B5 | Verzenden alleen door de hoofdchat, in bestaande draad, binnen 20 per dag, op het uur van de ontvanger: staat er. Behalve Jim (A2). | feit | hoog | harde regel 4 |
| B6 | Elke link heeft een eigen utm_source (bewijs-koper-feedback, -wooriya, -felder, -jim, -everret, -dex). | feit | hoog | Meten |
| B7 | Eén vraag per mail: de opdracht staat "foto en/of beoordeling" toe; mail 1 tot 3 vragen beide, met "only if it fits / no pressure". Binnen de opdracht. | feit | hoog | opdracht |
| B8 | Ondertekend Thijs, Engels, onder 90 woorden: alles klopt. | feit | hoog | opdracht |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Mail 1 voelt voor de koper als de derde keer "kun je iets voor ons doen?" na een technisch gesprek dat hij liet liggen. Dat kost goodwill bij onze enige betalende koper met echte feedback. | overslaan; verder alleen als hij zelf schrijft (dan in de draad een zin) | klein |
| C2 | Mail 2 (WOORIYA): warm en eenvoudig Engels, sluit aan op "I install and send feedback". Hij beloofde feedback en stuurde die niet; de mail vraagt er niet meer om, alleen een foto. Prettig. | | |
| C3 | Mail 3 (Valentin): sluit goed aan ("your friend", "one of you"). "licence" (Brits) terwijl het onderwerp "license" zegt. | één spelling | klein |
| C4 | Mail 4 (Jim): kort, vriendelijk, "a part that doesn't fit is just as welcome". Sterk. | | |
| C5 | Everret- en Dex-zin: licht en voorwaardelijk, goed. | | |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 7 | Mail 2 tot 4 en de twee zinnen zijn op het niveau van een goede solo-maker (persoonlijk, één verzoek, eerlijk, kort; vergelijkbaar met de korte "how did it go?"-mails van makers als Grant Abbitt). Mail 1 haalt het omlaag: hij gaat tegen twee gekeurde besluiten in, en Jim staat op het verkeerde uur. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 7 | Als WOORIYA, Valentin of Jim: ja, ik zou antwoorden. Als de koper van mail 1: ik zou me na drie vragen opgejaagd voelen. |
| Zou Thijs er trots op zijn? | 7 | Na Moet 1 tot 3 wel: 8 of hoger. |

## Moet (blokkeert akkoord)
1. **Mail 1 (koper met de feedbackdraad) eruit en naar "Overgeslagen"**, met als reden: kreeg 8 dec de reviewvraag en 10 dec de fotovraag, reageerde niet op 10 dec; besluit kaart 11 dec "Geen nieuwe mail. Antwoorden ze alsnog, dan in die draad verder" en kaart 12 dec "een review alleen noemen als hij zelf meldt dat het werkt". Wil de maker toch iets, dan alleen als zin in een antwoord als hij zelf schrijft, zonder reviewvraag tot hij meldt dat het werkt.
2. **Jim: verzendtijd do 17 dec 17:00 NL (09:00 Utah, MST)**, niet 15:00 NL; bron geplaatst.md 11 dec 15:38 ("09:07 Utah").
3. **Vooraf-check toevoegen voor mail 2 en 3:** hoofdchat kijkt in Gumroad (Sales, $0, of Discounts "Outreach Pro") of WOORIYA en de vriend van Valentin de code verzilverden. Niet verzilverd: in mail 2 de zin "the newest one is in your Gumroad library" en de beoordelingsalinea weglaten, in mail 3 de beoordelingsalinea weglaten (alleen de fotovraag blijft).

## Kan (mag later)
1. Mail 1 "Laatste bericht": ook ons antwoord van 8 dec 20:09 noemen (als de mail toch in de kaart blijft als overgeslagen, voor de volledigheid van de draad).
2. WOORIYA: tijd van zijn antwoord rechtzetten of beide noemen (geplaatst.md r. 233 log 21:40, r. 295 "20:47").
3. Bij een gestuurde foto (vooraf-stap 2): vermelden dat de maandprijs en de Pro-code voor de foto los staan van een beoordeling, zodat het bedankje nooit als ruil leest.
4. Mail 3: "licence" gelijk trekken met "license" in het onderwerp (of andersom), één spelling per mail.

---

## Nakeuring, 13 dec 2026, dezelfde aparte keurder (alleen Moet 1 tot 3 en Kan 4)
Akkoord: ja

| Punt | Uitkomst |
|---|---|
| Moet 1, mail 1 eruit | Gedaan. De koper met de feedbackdraad staat bovenaan "Overgeslagen" met de reden (8 dec 18:39 reviewvraag, 8 dec 20:09 ons antwoord, 10 dec 08:19 fotovraag, besluiten kaart 11 en 12 dec). Schrijft hij zelf: alleen een fotozin, geen reviewvraag tot hij meldt dat het werkt. Klopt met de bronnen. |
| Moet 2, Jim 17:00 NL | Gedaan: "do 17 dec, 09:00 Utah (MST) = do 17 dec 17:00 NL", met bron geplaatst.md 11 dec 15:38. Klopt (MST is UTC-7, NL UTC+1). |
| Moet 3, vooraf-check verzilvering | Gedaan bij WOORIYA (mail 1: zin over de bibliotheek en de beoordelingsalinea weg als niet verzilverd) en Valentin (mail 2: beoordelingsalinea weg). Wat overblijft is in beide gevallen een lopende mail met alleen de fotovraag. |
| Kan 4, spelling | Gedaan: "free license" in mail 2, gelijk aan het onderwerp. |

Opnieuw geteld: mail 1: 85, mail 2: 88, mail 3: 49 woorden, losse zinnen 20 en 21; check.py: "Controle openbare repo: OK". Kan 1 en 3 zijn ook verwerkt; Kan 2 deels (de kaart zegt nu "logregel 21:40"). Geen nieuwe punten.
