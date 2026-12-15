# Keuring tester-ronde printmakers (do 17 dec), di 15 dec 2026 ±19:55 NL, Lotte
Wat ik keurde: `commercie/plaatsrij/2026-12-17-tester-ronde.md` (6 reply-first mails onder de naam van Thijs, aanbod gratis Pro voor feedback en eventueel een printfoto). Adressen nagekeken in `dortus-uitgaven/outreach/2026-12-17-tester-ronde.md` (niet overgenomen).
Akkoord: nee (eerste keuring). **Nakeuring ±20:00 NL: ja voor mail 1, 2, 3 en 5; mail 4 niet op vr 18 dec** (zie onderaan).

Nagekeken met curl op 15 dec ±19:15 tot 19:55 NL: MakerWorld design-API (3187486, 3086531, 1874363, 2551323), profiel-API 4251060146, zoek-API (luu0898 en Proto 9), YouTube-kanaalpagina's en feeds (3D-MakerWorld UCwzRBCzzNI_N-Er3mdHC-1Q, Toymakr3D UCfg5iOxrYwWg47k8hsryLcA, Rust Studio UCGUrt5BI0w2K7zM0i0ReSDQ), bitsofdreams.com (order, content.js, contact), ruststudio.co (home, contact), toymakr3d.com (home, contact-us), soniaverdu.es, Bluesky api.bsky.app (bitsofdreams.bsky.social). `check.py` op de kaart: OK.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | **Mail 6, land en uur fout.** Op toymakr3d.com/contact-us staat onderaan "Magelang, Indonesia", de valuta is IDR/USD (GEZIEN). YouTube zegt wel "United States" (GEZIEN), maar het bedrijf zit dus in Indonesië. 18:00 NL is daar 00:00 WIB, middernacht. De kaart zegt "VS (GEZIEN, YouTube-land)". | feit | hoog | moet 2 |
| A2 | **Mail 6, er staat ook een adres.** Onder dezelfde contactpagina staat een (door Cloudflare verborgen) mailadres naast het formulier. Het formulier zelf vraagt om een "problem category" en is duidelijk voor klantenservice (verlopen downloadlinks). | feit | hoog | kan 3 |
| A3 | **Mail 2 en mail 1, maat past niet bij het werk.** Proto 9 is "approximately 150mm tall" (GEZIEN, design 1874363). Dummy 13 en Carbon 13 zijn van dezelfde orde (GOK, rond 15 cm). Onze meting R9b (taken.md, 12 dec): op 150 mm zet Pro 5 van 9 gewrichten op een slank figuur. De mail zegt eerlijk "works best from about 25 cm", maar dan leest de maker: dit is niet voor mijn figuren. Kans op een printfoto met Click Joints is zo klein. | feit (maten), vermoeden (reactie) | hoog / midden | moet 3, kan 1 |
| A4 | **Mail 2, luu0898 maakt geen eigen personage.** Al zijn modellen zijn TPU-gewrichten voor Dummy 13 en Carbon 13 van anderen (GEZIEN, zoek-API: 9 modellen, alleen Dummy/Carbon plus een bij en een printsteun). Pro gaat over een eigen personage in Blender; Blender niet gezien. Hij schrijft alleen Chinees, de mail is Engels. | feit | hoog | moet 3 |
| A5 | **Blender niet aangetoond bij 4 van 6.** Alleen bij Sonia Verdu staat het letterlijk: "'Robótica' es una muñeca articulada, esta modelada con Blender e impresa con una Prusa i3" (GEZIEN, soniaverdu.es). Dat is meteen ook de zin "ik print zelf" die de kaart niet vond. Bij GREATESTMOON, luu0898, Bits of Dreams ("3D programs") en Toymakr3D niet gezien; bij Rust Studio ook niet (de zoekterm "blender" in youtube-gezien.csv is geen bewijs). Eerdere bundels stelden "Blender aantoonbaar" als eis (#1011, `bundel-2026-12-09.md`) en lieten GREATESTMOON juist daarom vallen. Een tester zonder Blender kan Pro niet proberen. | feit | hoog | kan 2 |
| A6 | Mail 1 klopt: kanaalbeschrijving "I create and model figures, print them with a 3D printer, and share assembly videos" en "my English is limited", Zuid-Korea, 772 abonnees (GEZIEN; kaart 773, verschil van één). Feed: "Spiderman action figure assembly" en "How to make a Spider-Man action figure with a 3D printer", 13 dec 2026 (GEZIEN). Proto 9 New Action figure prototype 3.924 likes (GEZIEN). | feit | hoog | |
| A7 | Mail 2 feiten kloppen: bio "中年大叔玩3D" met Email-regel, 959 volgers, Carbon 13 TPU 20 mrt 2026 569 likes, "dummy 13升级全TPU骨架关节" 7 mrt 2024 (GEZIEN). Maar "for two years now": het eerste TPU-model is van maart 2024, dus bijna drie jaar. Er is ook een apart heupmodel (胯部), de vraag naar heupen past dus. | feit | hoog | moet 3 (als de mail blijft) |
| A8 | Mail 3 klopt: Lantea 18 aug 2026, nsfw false, "31 individual articulated parts", drie achterhoofden "two versions with sculpted hair and one bald version, ready for you to customize with your own wig", "I worked for several years creating handmade articulated dolls ... Nowadays, I enjoy designing them for 3D printing" (GEZIEN). Blogger 'adultContent': false, ContactForm1 in de zijbalk (GEZIEN). | feit | hoog | |
| A9 | Mail 4 klopt: "Waitlist for 1/6 scale 3D prints is closed", "Shipping is free within the US", "After breaking many clay pieces while attempting to make molds ... Tina thought creating the doll in 3D programs and printing it in resin might work better", "magnetic face that can be taken off for face swaps" (GEZIEN). Bluesky: "This is Duck, sculpted while watching some ducks and now the name has stuck" 13 mei 2026, "Risu in 3d printed resin bronze" 5 mei, 0 labels (GEZIEN). Laatste post 13 mei: zeven maanden stil op Bluesky. Duck is zelf de naam van een sculpt, dus "Was Duck ... made for a new doll?" is een wat vreemde vraag. | feit | hoog | kan 4 |
| A10 | Mail 5 klopt letterlijk: "my very first 3d printed action figure", "super articulate ... primarily designed for stop motion animation", "four 6x2mm Neodymium magnets", "print this model in PETG, as PLA will loosen over time", "NO Ai was used", nsfw false, 23 jul 2026 (GEZIEN). Laatste upload YouTube 30 nov 2026 (GEZIEN). Shopify-formulier met hCaptcha (GEZIEN). | feit | hoog | |
| A11 | Mail 6 feiten kloppen verder: 22,4K abonnees, "3D PRINTED REXIMO KNIGHT" 28 sep 2026, "3D PRINTED G1 TRANSFORMERS OMEGA SUPREME" 10 dec 2026 (GEZIEN). Op 17 dec is Omega Supreme "last week": klopt. reCAPTCHA op het formulier (GEZIEN). | feit | hoog | |
| A12 | Productzin klopt met de lat en eerdere gekeurde teksten: "reads the character's rig and places the joints and hinges for you" (Fabbaloo 10 dec, social-film 10 dec), twee armen en twee benen, vanaf ±25 cm (R9b). Niets uit v1.3, geen prijs, geen link behalve dortus.com in de ondertekening. | feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | **Telling do 17 dec klopt niet.** De kaart rekent ronde 9 als 2 mails. Ronde 9 zegt zelf: "INGEPLAND door hoofdchat 11 dec: do 17 en vr 18 dec om 02:22 (Japans) en 15:22 (VS/EU)", mail 1 tot 5 op do 17. Ronde 23 telt do 17 zelf al op 20: ronde 9 (5), ronde 18 (5), herinneringen ronde 8 (4), foto-herinnering Jim 17:00 (`2026-12-14-bewijs-vraag.md`), plus ronde 23 (5). Daar kunnen nog tot 3 herinneringen van ronde 5 en 6 bij (ronde 9, regel 10). De kaart mist ook Jim en de 15:22-groep. Met mail 1, 2 en 4 erbij wordt het 23 tot 26 (GOK, hoofdchat telt in Gmail Ingepland). Vr 18 dec zit ook al rond 17 (ronde 23, punt 5). | feit (bestanden), GOK (Gmail) | hoog | harde regel 4: hooguit 20 per dag; moet 1 |
| B2 | **"Niemand eerder benaderd" klopt in de uitkomst, niet in de tekst.** Grep -rilI: Toymakr3D staat wel in `bundel-2026-11-28-twintig.md` en `bundel-2026-11-29-codes.md` (als "geen openbaar adres" en "alleen formulier"); de kaart zegt 0 treffers. Rust Studio staat in `bundel-2026-11-29-codes.md`, `2026-12-09-clickjoints-makers.md` en youtube-gezien.csv, Sonia Verdu in vijf bestanden, GREATESTMOON in vijf; overal als niet verstuurd of afgevallen. In `geplaatst.md` staat geen van de zes (GEZIEN). Dus niemand is gemaild. Gmail Verzonden kan ik niet lezen: blijft voor de hoofdchat. | feit | hoog | kan 5 |
| B3 | Eerlijk: "I don't own a 3D printer myself" is waar (Thijs heeft geen printer); nergens "wij printten" of "het klikt". Geen AI in de tekst, geen horror, geen 18+ (MakerWorld nsfw false bij 3187486, 3086531, 1874363, 2551323; sites zonder nsfw/18+/adult/nude; Bluesky 0 labels). | feit | hoog | harde regel 5 |
| B4 | Geen persoonsgegevens in de kaart; adressen alleen in dortus-uitgaven. `check.py`: OK. Voornamen Helen en Tina en Sonia staan zelf openbaar op hun site. | feit | hoog | harde regel 2 |
| B5 | Cijfers in de kaart hebben GEZIEN of GOK. "1/6 is rond de 27 cm (GOK)" is netjes gemarkeerd. | feit | hoog | |
| B6 | Tijden: 01:00 (20 min na 00:40, 20 min voor 01:20), 04:20, 10:40 (20 min na 10:20), 17:20 (20 min na 17:00), 17:40, 18:00 houden 20 minuten afstand. Alleen mail 6 valt bij de ontvanger om middernacht (A1). | feit | hoog | moet 2 |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Mail 1 aan iemand die zelf schrijft "my English is limited": alinea 2 en 3 zijn de standaardblokken met lange zinnen. Ronde 23 schreef Korea in het Koreaans. | Korte Koreaanse versie met de Engelse eronder, of de Engelse tekst inkorten tot 5 korte zinnen. | klein |
| C2 | Mail 2 in het Engels aan iemand die alleen Chinees schrijft, over een maat die hij niet print, voor een eigen personage dat hij niet maakt. Kans op antwoord laag, kans op een printfoto met Click Joints bijna nul. | Schrappen, of vervangen door een maker met eigen personage boven 25 cm. | klein |
| C3 | Mail 3 is de sterkste: eerste zin precies haar werk, vraag makkelijk en echt, ze werkt in Blender en print zelf. | Haar Blender-zin gebruiken: "You model your dolls in Blender, so Click Joints works where you already are." | klein |
| C4 | Mail 4: warme opening, maar de vraag over Duck is een beetje vreemd (Duck is de sculpt zelf) en ze zijn zeven maanden stil op Bluesky. | Vraag naar iets uit hun werk dat speelt, bv. "How do the magnetic faces hold up after many face swaps?" | klein |
| C5 | Mail 5: sterk, de PETG-zin laat zien dat we echt gelezen hebben. Let op: Rust Studio is fel tegen AI en onze site noemt Meshy en Tripo. Als hij doorklikt, kan dat schuren. | Bij een antwoord meteen eerlijk zijn; niets aan de mail veranderen. | klein |
| C6 | Mail 6: robots van Toymakr3D hebben eigen mechanische scharnieren, en Pro is gemaakt voor personages met een rig. De vraag "Which joint gives you the most trouble" is goed. | Na moet 2 laten staan, maar Blender eerst nagaan (kan 2). | klein |
| C7 | Alle zes: ±170 woorden, langer dan ronde 12 en 13 (±110). De derde alinea (aanbod) is lang. | "Honest feedback is all I ask, good or bad. A photo of a print would make my day. No obligation." scheelt een zin. | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 7 | Mail 3 en 5 op het niveau van gekeurde ronde 13 (`2026-12-29-outreach-ronde13.md`, nakeuring 8): echt gelezen, makkelijke vraag. Mail 2 en 6 halen dat niet (verkeerde maker, verkeerd uur). |
| Zou ik het zelf kopen of bekijken op basis van dit? | 6 | Als Sonia of Rust Studio: ja, ik zou antwoorden. Als luu0898: ik lees het niet. Als GREATESTMOON: "25 cm, mijn figuren zijn 15 cm", en de Engelse blokken zijn zwaar. |
| Zou Thijs er trots op zijn? | 7 | Niet met een dag van 23 tot 26 mails onder zijn naam, en niet met een mail om middernacht. Na moet 1 tot 3: 8. |

Elk cijfer onder 8, dus **Akkoord: nee**.

## Moet (blokkeert akkoord)
1. **Telling (B1).** Do 17 dec zit al op ±20 (ronde 23 telt zelf 20; ronde 9 heeft 5 mails op do 17, niet 2, plus Jim 17:00). Mail 1 en 4 (en 2 als die blijft) naar een dag onder 20, op het uur van de ontvanger, met 20 minuten afstand tot wat daar al staat; telling op de kaart herstellen.
2. **Mail 6 land en uur (A1).** Toymakr3D zit in Magelang, Indonesië (GEZIEN, contactpagina). Land op de kaart naar Indonesië (GEZIEN site; YouTube zegt VS) en tijd naar ±09:00 tot 11:00 WIB (03:00 tot 05:00 NL), met 20 minuten afstand.
3. **Mail 2 schrappen of vervangen (A3, A4, A7, C2).** Geen eigen personage, Blender niet gezien, Engels aan een Chinese schrijver, figuren rond 15 cm. Blijft hij toch: Chinees (vereenvoudigd) met Engels eronder, "almost three years" in plaats van "two years", en een eerlijke zin over de maat.

## Kan (mag later)
1. Mail 1: één eerlijke zin over de maat ("Your Proto 9 is about 15 cm; Pro works best on bigger figures, so it would mean a new one at 25 cm or more") en een korte Koreaanse versie (C1).
2. Blender nagaan bij GREATESTMOON, Bits of Dreams, Rust Studio en Toymakr3D voor het versturen (A5); wie het niet gebruikt, kan Pro niet proberen.
3. Mail 6 via het mailadres op de contactpagina in plaats van het klantenserviceformulier (A2); dan telt hij wel mee voor de 20.
4. Mail 4: andere vraag dan over Duck (C4).
5. Kaart punt 3: "toymakr3d: 0 treffers" klopt niet (twee bundels noemen hem, nooit gemaild); en bij Sonia de zin "modelada con Blender e impresa con una Prusa i3" als bewijs opnemen (A5).
6. Aanbodalinea een zin korter (C7).

## Nakeuring di 15 dec 2026 ±20:00 NL, Lotte
Wat ik keurde: de herschreven kaart (5 makers, STATUS IN NAKEURING) en het adressenbestand (niet overgenomen). Alleen de moet-punten en de verwerkte kan-punten.
Akkoord: **ja voor mail 1, 2, 3 en 5. Mail 4 (Bits of Dreams) niet op vr 18 dec:** de eigen schuifregel van de kaart ("boven 17: mail 4 naar de eerste dag na 20 dec onder 20, 16:40 NL") geldt al, zie N1. Geen nieuwe nakeuring nodig voor die verschuiving.

| # | Punt | Uitslag | Bewijs |
|---|---|---|---|
| N1 | Moet 1, telling | **Bijna.** Do 17 dec: geen mail meer, alleen de twee formulieren (10:40 en 17:40, 20 min van 10:20 en 17:00): goed. Vr 18 dec: de 11 nieuwe kloppen met de kaarten (ronde 9 mail 6 tot 10, ronde 23 mail 6, ronde 18 mail 7 tot 9, affiliates-ronde mail 6 en 7). Maar de herinneringen van 13 dec zijn er **7, niet ±6**: in `geplaatst.md` ging op 13 dec vanaf thijs@ ronde 14 mail 2, 3, 4, 5, 6 (Wyatt), 7 (Leash Kid) en ronde 7 mail 4 (Johnny Rampant); Renato (ronde 7 mail 5) zei ja, mail 1 was een formulier met nee. Geen antwoord van de andere zeven in `geplaatst.md`. Dus vr 18 = 18 (GOK, Gmail), met deze 3 = 21. Mijn keuring van de affiliate-ronde telde vr 18 ook al op ±19. Mail 1 en 5 erbij geeft 20: past. | `geplaatst.md` regel 667 tot 690, 719 |
| N2 | Moet 2, Toymakr3D | **Goed.** Indonesië met bron, vr 18 dec 03:20 NL = 09:20 WIB. Het adres in dortus-uitgaven is precies het ene (Cloudflare-)adres op toymakr3d.com/contact-us (GEZIEN, ontsleuteld en vergeleken, niet overgenomen). Afstand: 02:42 is 38 min eerder. | curl contactpagina |
| N3 | Moet 3, luu0898 | **Goed.** Geschrapt in de kaart (punt 7) en in het adressenbestand ("GESCHRAPT, niet mailen"). Geen mail meer aan hem. | kaart, adressenbestand |
| N4 | Kan 1, Koreaans mail 1 | **Goed, beleefd en duidelijk** (존댓말, 님, 는 na "9" klopt). Twee zinnen kunnen natuurlijker (kan N-a). De maatzin staat in beide talen en is eerlijk. | gelezen |
| N5 | Kan 2, Blender | **Goed.** Eerlijk in de kaart: alleen Sonia aantoonbaar. Haar mail noemt het ("You already model your dolls in Blender") op grond van "Robótica ... modelada con Blender e impresa con una Prusa i3" (GEZIEN). | soniaverdu.es |
| N6 | Kan 3 en 4 | **Goed.** Toymakr3D via het mailadres, niet het klantenserviceformulier. Mail 4: nieuwe vraag "How do the magnets hold up after many face swaps?" past bij "magnetic face ... face swaps and easier restringing" (GEZIEN). | |
| N7 | Kan 5 en 6 | **Goed.** Kaartfout over toymakr3d hersteld; aanbodalinea een zin korter ("Honest feedback is all I ask, and a photo of a print would make my day. No obligation."). Mails 156 tot 175 woorden (Engels deel). | |
| N8 | Regels | `check.py` OK. Geen nieuwe beweringen dat wij printten of dat het past; geen AI, geen prijs, geen v1.3. | |

### Deel C na de nakeuring
| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | De zwakke mail (luu0898) is weg; mail 2, 3 en 1 lezen nu als ronde 13 na de nakeuring: echt gelezen, één makkelijke vraag, eerlijk over maat en printer. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Als Sonia: ja, het werkt in mijn eigen programma. Als GREATESTMOON: in mijn eigen taal, en eerlijk dat het om een groter figuur gaat. Toymakr3D blijft de zwakste (robots, Blender niet gezien), maar de vraag is goed. |
| Zou Thijs er trots op zijn? | 8 | Geen dag boven 20 meer, zolang mail 4 schuift; geen mail om middernacht. |

### Moet (blokkeert)
- Geen nieuw moet-punt dat tekst raakt. Wel voor de hoofdchat: **mail 4 gaat niet op vr 18 dec** (N1, de schuifregel van de kaart zelf), en op de kaart "±6 herinneringen" lezen als 7 (vr 18 = 18 + mail 1 en 5 = 20).

### Kan
- a. Koreaans mail 1: "모델에서 완성까지" wordt "모델링부터 완성까지"; "Proto 9는 약 15cm라서, 25cm 이상의 새 피규어에 맞습니다" wordt "Proto 9는 약 15cm라서, 쓰시려면 25cm 이상의 더 큰 새 피규어가 필요합니다"; "의무는 없습니다" wordt "부담 갖지 않으셔도 됩니다".
- b. Mail 5 (03:20) en de herinneringen aan ronde 14 mail 2 tot 5 (Japan, op 13 dec verstuurd tussen 03:30 en 04:31): de hoofdchat houdt ook daar 20 minuten afstand.
