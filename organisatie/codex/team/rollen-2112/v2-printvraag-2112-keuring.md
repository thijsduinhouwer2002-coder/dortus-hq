# Keuring V2 printvraag aan houders kit D of Pro 1.2.28+, ma 21 dec 2026, aparte keurder (Claude-agent)
Wat ik keurde: `organisatie/codex/team/rollen-2112/v2-printvraag-2112.md` (werkkopie 21 dec, sectie 1 tot 4)
Akkoord: nee

Cijfers (deel C): 8 / 7 / 8. Akkoord is nee door de moet-punten in deel A, niet door de teksten.

## Deel A: doet het wat beloofd is?
Getoetst tegen: `commercie/geplaatst.md` r527, r767, r769, r781, r795, r798, r805, r821, r842, r848, r857, r879, r903 tot r906, r928, r931; `commercie/plaatsrij/2026-12-16-reviews-en-testers.md`; `commercie/plaatsrij/2026-12-17-reviewvraag.md`; `organisatie/codex/team/verkoop-2112/mail.md`; `PRO-2112-D-keuring.md`; de drie `vroid-makertest-*.md`; `vroid-makertest/protocol.md`; `meters/stand.md`.

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | R6-3 = C8, kit D op 15 dec 15:08 (r781), mail 3 in `verkoop-2112/mail.md` met foto-verzoek, gekeurd (PRO-2112-D-keuring: akkoord ja). Geen nieuwe mail: klopt. Kleine onjuistheid: mail 3 is niet "gepland di 22 dec 18:20"; `mail.md` noemt dat als vroegste moment (ma 21 dec 18:20 als de controle vandaag kan, anders di 22 dec). Er staat geen planning in `geplaatst.md`. | feit | hoog | Gmail Gepland bij Thijs |
| A2 | **Labelfout C1, C2, C3.** De tabel zegt "herinnering 16 dec (r857)" bij C1 en C2 en "herinnering 17 dec (r857)" bij C3. Maar r857 gebruikt de labels van outreach ronde 4 (C1, C2, C3 = drie ronde-4-mensen, zie r503 en r507), niet de codes van de reviewkaart. De C3 uit r857 is de BOOTH-maker die pas op 21 dec een Studio-code kreeg (r931) en valt dus onder "codes van 21 dec". Volgens de reviewkaart (r49 tot r51) kregen C1 en C2 een fotovraag op 7 dec, géén herinnering, en daarna de reeksmail 6 en 7 (17 dec). C3 (avatarmaker, verzilverd 5 dec) kreeg de fotovraag op 7 dec en reeksmail 8, gepland 18 dec. | feit | hoog | r857 naast r503/r507 en reviewkaart r49 tot r51 |
| A3 | **Laatste contact C3, C6, C7, C4, C5 niet nagekeken.** Reeksmail 8, 11 en 12 (C3, C6, C7) stonden gepland op vr 18 dec, mail 9 en 10 (C4, C5) op za 19 en zo 20 dec. `geplaatst.md` r906 (18 dec 13:05) noemt voor 18 dec maar 3 verzonden mails (01:00, 02:50, 03:05) en "er staat niets meer gepland". Of mail 8, 11, 12, 9 en 10 echt weg zijn, staat nergens in de repo. Bij C6 staat "reeks 16 dec": dat moet 18 dec (gepland) zijn. Dit raakt het besluit niet (C3, C6 en C7 hebben een eigen kaart), maar wel tekst L bij C4 en C5: hun "14 dagen niets van ons" telt vanaf een mail die misschien nooit ging. | feit (r906), vermoeden over de verzending | midden | Gmail Verzonden 18 tot 20 dec, hoofdchat |
| A4 | **Tekst L spreekt de tabel tegen bij C1, C2 en C5.** De tabel zegt bij C1 en C2 "alleen tekst P als ze zelf schrijven", maar sectie 3 sluit voor tekst L alleen R6-3, C3, C6 en C7 uit. Dan krijgen C1 en C2 op 4 jan een derde onbeantwoorde vraag, waarvan de tweede fotovraag (na 7 dec en de reeks van 17 dec). C5 kreeg op 14 dec al een bewijsvraag (reviewkaart r53) plus reeksmail 10. Dat is precies de druk die regel 4 wil voorkomen. | feit | hoog | reviewkaart r49, r50, r53 |
| A5 | G6 (Pro Personal, 16 dec, r847), reviewvraag 17 dec (r879), kaart zegt "geen eigen herinnering" en Gumroad stuurt zelf een herinnering rond 21 dec. "Nu niet": klopt. | feit | hoog | |
| A6 | G-F, G-S, G3, G4: reeks 16 tot 17 dec met "geen herinnering op deze mail" (reviewkaart r24). G5 alleen Click Cuts: valt terecht af. G7 (Click Cuts-koper, r879) ontbreekt in de tabel, maar valt om dezelfde reden af. | feit | hoog | |
| A7 | R9-2 (= H1), R17-22 (= C11), C9, C10: code niet opgehaald (curl 21 dec, `mail.md`). Valt af: klopt. Ook de codes van 21 dec (r930, r931) en het antwoord aan een tester op 21 dec (r928): geen Pro, valt af. | feit | hoog | |
| A8 | Superhive S1 tot S3: geen mailtoestemming (r527): klopt. `meters/stand.md` telt 2 Superhive-verkopen, de tabel noemt er 3 (13 dec, r769). Verandert het besluit niet. | feit | midden | Superhive-verkopen |
| A9 | V1 (gratis kit, 12 dec, oude kit) wordt geregeld door mail 3 van de reviewvraag-kaart, die wacht op de nieuwe zips (r877 "zips volgen"). Klopt. | feit | hoog | |
| A10 | Gat: kopers op itch en BOOTH Pro zijn onbekend (stand.md: geen API). De tabel noemt ze niet. Mailen kan daar toch niet, dus geen houder gemist voor deze vraag. | feit | midden | itch-dashboard |
| A11 | Besluit "nu geen losse mail": **terecht, niet te voorzichtig.** Bijna iedereen kreeg na 15 dec een mail met "geen herinnering" (reviewkaart r24, reviewvraag r26), de makertest-kaarten verbieden nasturen (protocol, volgorde punt 3) en het is kerst. Eén losse mail op 4 jan, door de hoofdchat besloten, is redelijk voor de betalende kopers G-F, G-S, G3 en G4: een nieuwe vraag na 2,5 week, geen herinnering op de reviewvraag. Niet voor C1, C2 en C5 (zie A4). | oordeel | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen namen, mailadressen of codes in het stuk; alleen labels. Ook de bronnen die het noemt zijn alleen paden. | feit | hoog | regel 2 |
| B2 | Tekst P en L: geen "fits", "clicks", "we printed", geen "not print tested". "a ball that won't go in" belooft niets en nodigt uit tot een eerlijke foto. | feit | hoog | regel 5 |
| B3 | Geen reviewvraag, geen prijs, geen kerstkorting (XMAS30 loopt sinds 22 dec: terecht niet genoemd), geen affiliate, geen versienummer. | feit | hoog | Gumroad xiv, sectie 4 |
| B4 | Datum: 21 dec 2026 is een maandag, 4 jan 2027 ook (nagerekend). 14 dagen na de laatste reeksmail (uiterlijk 20 dec) klopt ook. | feit | hoog | |
| B5 | Tekst L begint met "Hi," zonder naam. Regel 4 vraagt persoonlijke mails; de hoofdchat moet de naam uit de draad invullen en dat moet in de kaart staan. | feit | hoog | regel 4 |
| B6 | Telling in de 20 per dag en "één keer, daarna niets meer" staan erin. | feit | hoog | regel 4 |

## Deel C: zou een ontvanger het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Tekst L is kort, vraagt maar één ding, en "If you haven't printed anything yet, no need to reply." haalt de druk weg. Dat is prettig. | | |
| C2 | "in your hand or on the desk" maakt de foto makkelijk: geen mooie opstelling nodig. Goed. | | |
| C3 | Zonder naam en zonder iets uit hun eigen draad voelt L als een rondmail. Eén halve zin over hun eigen figuur (G4: de heup; G-F: de knie) maakt het een gesprek. | naam en één verwijzing naar hun eigen draad | klein |
| C4 | Tekst P "One small question:" na een antwoord op hun punt is natuurlijk en kort. | | |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste? | 8 | Zelfde toon als de gekeurde mail 3 aan R6-3 (`verkoop-2112/mail.md`): kort, eerlijk, vraagt ook om wat misging. |
| Zou ik er zelf met een foto op antwoorden? | 7 | P zeker (ze schrijven toch al). L zonder naam en zonder eigen haakje: twijfel. Met moet 4 erbij een 8. |
| Zou Thijs er trots op zijn? | 8 | Geen spam, geen verkooppraat, vraagt ook om mislukte prints. |

## Moet (blokkeert akkoord)
1. **Tabel C1, C2 (A2).** Vervang de cel "Laatste contact" in rij C1, C2 door:
   `fotovraag 7 dec, geen herinnering; reeksmail 6 en 7 do 17 dec (reviewkaart r49 en r50; r857 gaat over andere mensen uit outreach ronde 4)`
2. **Tabel C3 en C6 (A2, A3).** Vervang de cel "Laatste contact" in rij C3 door:
   `fotovraag 7 dec, geen antwoord; reeksmail 8 gepland vr 18 dec 01:40, verzending niet in geplaatst.md (r906): hoofdchat kijkt in Verzonden`
   en in rij C6 "15 dec updatemail; reeks 16 dec" door:
   `15 dec updatemail (r767); reeksmail 11 gepland vr 18 dec 00:20, verzending niet in geplaatst.md (r906)`
3. **Tekst L niet aan wie al een fotovraag kreeg (A4).** Vervang in sectie 3 de zin "Niet aan R6-3, C3, C6 en C7 (eigen kaarten)." door:
   `Niet aan R6-3, C3, C6 en C7 (eigen kaarten) en niet aan C1, C2 en C5: die kregen al een fotovraag (7 dec en 14 dec) plus de reeks; voor hen alleen tekst P als ze zelf schrijven. Bij C4: alleen als de hoofdchat in Verzonden ziet dat reeksmail 9 echt ging, en dan pas 14 dagen na die datum.`
4. **Tekst L persoonlijk (B5, C3).** Vervang in tekst L de regel "Hi," door:
   `Hi [voornaam uit de draad],`
   en zet direct onder het codeblok:
   `Hoofdchat: vul de naam in en zet, als hun draad een eigen punt had (G-F knie, G4 heup), één korte zin daarover vóór de vraag. Zonder naam niet versturen.`

## Kan (mag later)
1. A1: "gepland di 22 dec 18:20" wordt "vroegste moment di 22 dec 18:20 (`mail.md`), nog niet in geplaatst.md".
2. A6: G7 (Click Cuts, r879) als "valt af" in de tabel zetten, zodat niemand denkt dat hij vergeten is.
3. A10: één regel "itch en BOOTH Pro-kopers: onbekend, mailen kan daar niet" voor de volledigheid.
4. A8: Superhive-aantal gelijktrekken met `meters/stand.md` of de bron noemen.
5. Tekst P en L: een Japanse versie klaarzetten voor als C6 of C7 zelf schrijft over iets anders dan de makertest.

## Nakeuring
Akkoord: ja
Cijfers: 8 / 8 / 8 (met de naam en de eigen zin in tekst L is "zou ik met een foto antwoorden" nu een 8).

| Moet | Opgelost | Waar |
|---|---|---|
| 1. C1, C2 label | ja | rij C1, C2: vervangzin letterlijk |
| 2. C3 en C6 laatste contact | ja | rij C3 en rij C6: vervangzinnen letterlijk |
| 3. tekst L niet aan C1, C2, C5; C4 pas na controle | ja | sectie 3, zin letterlijk |
| 4. tekst L persoonlijk | ja | "Hi [voornaam uit de draad]," plus regel voor de hoofdchat onder het codeblok |

Kan 1, 2 en 3 ook verwerkt (R6-3 "vroegste moment", G7 en itch/BOOTH als eigen rij).
Restpunten (kan, blokkeert niet): de zin "Uitkomst" zegt nog "naast de geplande mail 3"; liever "naast mail 3 (vroegste moment di 22 dec)". Rij C4, C5 zegt nog "reeks, geen herinnering" zonder de toevoeging dat de verzending van mail 9 en 10 niet in geplaatst.md staat; sectie 3 dekt dat voor tekst L al af.
