# Keuring mailreeksen en vergelijkingssectie Click Joints, 12 dec 2026, aparte keurder (agent)
Wat ik keurde: (1) `commercie/plaatsrij/2026-12-12-mailreeksen.md` (G0 tot G4, K1 tot K3, blok D, terugval); (2) sectie `id="compare"` in dortus-site `click-joints/index.html` (git diff, niet gecommit) en de screenshot `dortus-uitgaven/concurrentie/2026-12-12/mail-betaling/lokaal-compare.png`.
Nagelopen: gratis zip `uitgave/click_joints_direct-0.1.9.zip` en Pro-zip `click_joints_pro-1.2.24.zip` (python zipfile), `sneeuwbal/figuur_beeld.py` en `kleur_over.py`, en met curl op 12 dec: Gumroad Pro en gratis, Superhive Pro, dortus.com/click-joints/ en /docs/, Gumroad-help Workflows, Kit Ops FAQ.

Akkoord mailreeksen: nee
Akkoord vergelijkingssectie: nee (één Moet-zin, verder goed)

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | "Load sample character", "Place joint", "Reset bend", de tip "Shift + right click on a knee", de eigenschap "Bend" en tab "Click Joints" (bl_category, N-paneel) bestaan in de gratis zip 0.1.9. "Red means too far" klopt: voorbij het gemeten bereik worden de botsende delen rood (`pose_graden`, beweeg.py). | Feit (zip gelezen) | hoog | |
| A2 | Pro zet de gratis uit zonder iets weg te halen: `zet_gratis_uit` roept `addon_utils.disable(n, default_set=True)` aan, geen verwijdering. Melding in Blender: "Free Click Joints was turned off; Pro includes everything in it." | Feit (Pro 1.2.24) | hoog | |
| A3 | Pro-functies kloppen: Figure from rig, Place hinge met eindstop (elleboog en knie 135, enkel 90), body part buttons (Shoulder, Elbow, Hip, Knee, Ankle, Neck), Fit test strip, Make figurine met gat voor schijfmagneet (6 x 3 mm standaard). Overgeslagen gewrichten komen in "Skipped: ..." met reden (K1 klopt). | Feit | hoog | |
| A4 | Winkelfeiten kloppen: Studio voor het verschil ($30) met ordernummer (Gumroad), 14-day money back guarantee (Gumroad), "all Pro 1.x updates" (Gumroad), 12 maanden plus verlenging voor 25% (Superhive, ook in de support-box), Blender 4.2 of nieuwer en "Best in Blender 4.5 and newer; in 4.2 some joints may need to be placed by hand" (beide winkels letterlijk), Studio tot 5 mensen, Personal 1. Free en Pro manifest: `blender_version_min = "4.2.0"`. | Feit (curl) | hoog | |
| A5 | Gratis Pro-code voor een foto van de teststrip bestaat op dortus.com/click-joints/#fit-test: "Email a photo to thijs@dortus.com (subject: Fit test photo) and get a free Pro code." De STL is daar gratis te downloaden, dus G0 "print the fit test strip first" werkt ook voor gratis gebruikers. G3 noemt het onderwerp "Fit test photo" niet. | Feit | hoog | |
| A6 | $14,25 = 75% van $19, rekenkundig goed. Maar dortus.com zegt overal "Price excl. tax; VAT or sales tax is added at checkout where required". G4 zegt "$14.25 instead of $19" zonder die toevoeging: een EU-klant betaalt meer dan in de mail staat. | Feit | hoog | |
| A7 | G2 belooft "Every part in its own colour". Het huidige sneeuwbalbeeld (`kleur_over.py`) zet de eigen kleuren van het personage op de delen, met de gewrichtsvlakken in een accentkleur; de gekeurde aanbodtekst zegt "in your character's own colors, with the joints in green". De mail beschrijft dus een ander beeld dan de klant krijgt. | Feit | hoog | |
| A8 | G2, blok D en de FAQ "Will Pro work on my character?" beloven altijd "a render of it as a figure". `figuur_beeld.py` stuurt bij minder dan 6 gewrichten (MIN_GEWRICHTEN) GEEN beeld, alleen het lijstje; dat gebeurde in 1 van de 3 proeven (Mixamo van een koper, 4 van 9). Belofte gaat verder dan getest. | Feit | hoog | |
| A9 | G2 mist "we delen niets zonder jouw ja". Het aanbod zegt: dat staat in elke tekst. (Wissen van het model staat er wel.) | Feit | hoog | |
| A10 | Terugval is er en klopt met de bron: Gumroad-help letterlijk "You cannot send emails until you've earned $100 after fees and received a payout", "you cannot update any of its settings once a workflow has been published", en "Has not yet bought" met maar één product. | Feit (curl) | hoog | |
| A11 | Terugval punt 3: G2, G3 en G4 gaan persoonlijk vanaf thijs@dortus.com naar iedereen die gratis downloadde. Dat zijn drie verkoopmails aan mensen die daar niet om vroegen, en geen enkele mail heeft een zin om af te melden. Regel 4: "Geen spam". | Feit | hoog | |
| A12 | De docs-anker `#first-figure` bestaat live; affiliates-pagina en docs geven 200; de reviewlink van Blender Extensions stuurt naar inloggen (normaal). | Feit (curl) | hoog | |
| A13 | Kortingscode via `/l/click-joints-pro/{CODE}` is de goede Gumroad-vorm. Of de code ook op Studio werkt (25% van $49) staat nergens; beslis het bij het maken van de code. | Vermoeden | midden | instelling van de code in Gumroad |
| A14 | Site-HTML: de sectie is netjes gesloten (section, div, table, thead, tbody, tr, 6 keer details; mijn parser vond niets open of verkeerd gesloten). Entiteiten (&rsquo;, &amp;) goed. | Feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | `check.py`: "Controle openbare repo: OK". Alleen het zakelijke thijs@dortus.com, geen klantadressen ("staan bij Thijs"). | Feit | hoog | 2 |
| B2 | Geen "clicks", "snap", "print tested" of "we printed"; geen functies uit v1.3; render heet "a render, not a print". | Feit (grep) | hoog | 5 |
| B3 | De vaste zinnen staan erin: "one joint at a time in your own sculpt" (G0, site) en "your whole avatar as a figure in one click" (G2, G4, blok D, site). | Feit | hoog | opdracht |
| B4 | utm's in de mails: mail-gratis-d0, receipt-gratis, mail-gratis-d1, -d3, -d6, -d9, mail-koop-d2, mail-koop-d14 zijn allemaal verschillend. Maar: blok D gebruikt `utm_source=gumroad-download` voor twee links (fit test en Pro), en K2 (`https://app.gumroad.com/library`) heeft geen utm. | Feit | hoog | Meten, opdracht |
| B5 | Site-knop: `utm_source=dortus&utm_medium=click-joints&utm_campaign=compare`. Eigen campaign en eigen umami `plek=compare`, maar dezelfde utm_source als zes andere knoppen op de pagina. Past bij de bestaande gewoonte van de site; te volgen via campaign. | Feit | hoog | Meten |
| B6 | GEZIEN/DERDEN/GOK staan bij de cijfers in het werkstuk ($85 tot $90 netto is GOK). | Feit | hoog | 5 |
| B7 | Elke link in de site en de knop gaat naar de Personal-variant (`option=1mHrv...`, zelfde id als de andere zes knoppen). | Feit | hoog | |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | G0 opent met techniek ("clearance in mm") direct na het bedankje; de droom staat alleen in het onderwerp. | Eerste zin: "Picture your own character standing on your desk as a figure you can pose." daarna pas de uitleg. | klein |
| C2 | "Red means too far" in G1 botst met de fitkleur rood = "Too thin" uit hetzelfde paneel. | "If parts turn red while you drag Bend, that's past how far it can bend." | klein |
| C3 | Tabelregel "Sell the figures...": Free "What the GPL allows", Personal "No". Leest alsof upgraden rechten afpakt, en "What the GPL allows" zegt een koper niets. | Free: "GPL code; Studio if you sell, please". Of de rij op de site laten zeggen wat de Gumroad-tekst zegt. | klein |
| C4 | Het FAQ-antwoord "Do I lose anything" herhaalt bijna letterlijk het blok "Coming from the free version" dat twee keer hoger op dezelfde pagina staat. | Kan blijven; FAQ is waar mensen het zoeken. | klein |
| C5 | In de FAQ is thijs@dortus.com geen klikbare link. | `mailto:` met onderwerp "Studio upgrade". | klein |
| C6 | G4 "You've had Click Joints for a week" op dag 9. | "for over a week". | klein |

## Deel C: is het goed genoeg?
Vergeleken met Kit Ops 4 op Superhive (FAQ: https://superhivemarket.com/products/kit-ops/faq, screenshot naast lokaal-compare.png gelegd). Kit Ops heeft zes losse vragen in platte tekst; "If I start with Free, do I lose anything when I upgrade?" en "Is PRO a subscription?" met de 25%-verlenging zijn bijna gelijk aan onze FAQ. Onze sectie heeft daarbovenop een tabel en inklapbare vragen; netter dan Kit Ops. Kit Ops is wel scherper in één zin per verschil.

| Vraag | Cijfer | Waarom |
|---|---|---|
| Sectie: ziet het er top uit, op het niveau van de beste? | 8 | Rustig, leesbaar, past in de huisstijl; tabel is wat smal naast de volle breedte van de FAQ. Beter geordend dan Kit Ops. |
| Sectie: zou ik op basis hiervan kopen? | 8 | Alle twijfels voor een upgrade beantwoord, met eerlijke Blender-grens. |
| Sectie: zou Thijs trots zijn? | 8 | Ja, na de Moet-zin over de render. |
| Mails: op het niveau van de beste? | 7 | Kort en persoonlijk, goed. Maar G0 opent met techniek, G2 beschrijft een ander beeld dan de klant krijgt, en er is geen afmeldzin. Kit Ops-niveau vraagt één scherpe droomzin vooraan. |
| Mails: zou ik kopen of antwoorden? | 8 | G2 en G4 zijn sterk: gratis render als drempelverlager, korting met echte deadline, geld-terug. |
| Mails: zou Thijs trots zijn? | 7 | Niet zolang een mail meer belooft dan het script levert. |

Mails onder 8: Akkoord nee.

## Moet (blokkeert akkoord)
Mailreeksen:
1. G2, zin "Every part in its own colour, a short turntable clip, and an honest list of the joints Pro placed and the ones it skipped." wordt: "In your character's own colours with the joints in green, a short turntable clip, and an honest list of the joints Pro placed and the ones it skipped. If Pro places too few joints for a good picture, you get the honest list instead."
2. G2, zin "It's a render, not a print. We delete your model afterwards." wordt: "It's a render, not a print. We delete your model afterwards and never show your picture anywhere without your yes."
3. G4, zin "Pro is 25% off for you until {DATE}: $14.25 instead of $19." wordt: "Pro is 25% off for you until {DATE}: $14.25 instead of $19 (plus VAT or sales tax where required)."
4. G2, G3 en G4 (de persoonlijke terugval naar gratis downloaders): onder "Thijs" één regel toevoegen: "Rather not get these? Reply 'stop' and I won't email you again." En in de terugval, punt 3, erbij: wie "stop" zegt, gaat van de lijst.
5. Blok D, de tweede link `...click-joints-pro?utm_source=gumroad-download&...` krijgt een eigen bron, bijvoorbeeld `utm_source=gumroad-download-pro`.
6. K2, link `https://app.gumroad.com/library` wordt `https://app.gumroad.com/library?utm_source=mail-koop-d7&utm_medium=email&utm_campaign=reeks`.
7. Blok D, zin "Send us your character and we send back a render of it as a figure, free: thijs@dortus.com, subject \"Figure picture\". It's a render, not a print." krijgt erbij: "If Pro places too few joints for a good picture, you get an honest list of what it placed instead."

Vergelijkingssectie:
8. FAQ "Will Pro work on my character?", zin "Send us your character (VRM, FBX or a VRoid export) and we send back a render of it as a figure, free, with an honest list of the joints Pro placed and the ones it skipped." wordt: "Send us your character (VRM, FBX or a VRoid export) and we send back a render of it as a figure, free, with an honest list of the joints Pro placed and the ones it skipped. If Pro places too few joints for a good picture, you get the list instead."

## Kan (mag later)
- G0: begin met de droom (C1). G1: "Red" verduidelijken (C2). G3: onderwerp "Fit test photo" noemen, zoals op de site. G4: "for over a week".
- Kortingscode: beslis of hij ook op Studio werkt (A13) en zet dat in G4.
- Site: tabelrij verkopen duidelijker (C3); mailto in de FAQ (C5); op termijn een eigen utm_source voor de compare-knop (B5).
- De Moet-punten 1, 7 en 8 gelden ook voor de al gekeurde aanbodteksten (sneeuwbal-aanbod, docs-blok, #pro-demo): zelfde belofte, zelfde gat.

## Nakeuring
Nagekeken: mailreeksen.md opnieuw gelezen, git diff van dortus-site click-joints/index.html, HTML-parser op de sectie (niets open, 6 details open en dicht), `check.py` OK.

| Moet | Uitslag |
|---|---|
| 1 G2 kleuren en "too few joints" | opgelost |
| 2 G2 "never show your picture anywhere without your yes" | opgelost |
| 3 G4 "(plus VAT or sales tax where required)" | opgelost |
| 4 Afmeldzin onder G2, G3, G4, en "stop" in terugval punt 3 | opgelost |
| 5 Blok D tweede link `gumroad-download-pro` | opgelost |
| 6 K2 library-link met `mail-koop-d7` | opgelost |
| 7 Blok D "too few joints" | opgelost |
| 8 Site-FAQ "too few joints" | opgelost |

Verwerkte Kan-punten, geen nieuwe fout gevonden:
- G0 "Picture your own character standing on your desk, as a figure you can pose. That's what Click Joints is for." Droom eerst; zegt niet dat wij printten en niet dat het klikt; belooft geen functie die er niet is. Goed.
- G1 Red-zin, G3 "Fit test photo" (gelijk aan de site), G4 "over a week": goed.
- Tabelrij verkopen: "GPL code; if you sell, we'd be glad if you chose Studio" komt overeen met de Gumroad-tekst. Goed.
- FAQ-mailto met onderwerp "Studio upgrade" en eigen umami-event: goed.

Kan (blokkeert niet): blok D zegt nog "Red means too far" (G1 is wel aangepast); de koopreeks K1 tot K3 heeft geen afmeldzin (kopers, minder nodig).

Mailreeksen: Akkoord: ja
Vergelijkingssectie: Akkoord: ja
