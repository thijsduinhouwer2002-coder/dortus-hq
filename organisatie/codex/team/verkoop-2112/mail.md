# PRO-2112-D: drie toegestane vervolgmails (gratis codehouders eerst)

STATUS: CONCEPT, nog niet gekeurd, niets verstuurd. Geleverd ma 21 dec 2026 12:11 NL door de mailspecialist (geen inbox). Versturen alleen door de hoofdchat binnen OUTREACH-DAG, na keuring en na de controle hieronder.

Webpagina's lees je met `curl` in Bash, nooit met WebFetch.

Geen namen, adressen of kortingscodes in dit bestand. Welke draad bij welk label hoort, staat bij Thijs (Gmail thijs@dortus.com, Gumroad Discounts). Labels volgen de kaart en het mailnummer van de eerste mail.

## Controle per geval vóór verzenden (hoofdchat)
1. Draad openen in Verzonden, Gepland en Inbox (ook archief en spam). Kwam er na ons laatste bericht iets van hen: geen herinnering, eerst op hun bericht antwoorden. Staat er al een herinnering of iets gepland: niets sturen.
2. Code opnieuw met curl op de eigen codelink: `valid true` = nog niet opgehaald, tekst zoals hieronder. `sold_out` = ze hebben Pro: herinnering vervalt, geen verkooppraat; hooguit later een eigen vraag hoe het gaat.
3. Telt mee in de 20 per NL-dag, inclusief antwoorden en planning. Minstens 20 minuten tussen mails.
4. Eén herinnering per draad, daarna niets meer (harde regel 4).

## De drie gevallen

| # | Label | Wat ze hebben | Aanleiding (bron) | Ons laatste bericht | Code nu (curl 21 dec 12:10 NL) | Vroegste moment NL | Bij hen |
|---|---|---|---|---|---|---|---|
| 1 | maker R9-2 (printwinkel VS, Studio-code) | Studio-code, niet opgehaald | Antwoordde ja op ronde 9 mail 2: willen Studio eerst op eigen personages testen, partner maakt gewrichten nu met de hand; vroeg toegang en licentie (`commercie/geplaatst.md` 17 dec 19:31, regel 904; antwoordkaart van 17 dec in `commercie/antwoorden/`, GEKEURD) | 17 dec 19:34, code en licentie-uitleg | `valid true` (GEZIEN) | di 22 dec 19:40 (5 dagen na 19:34) | 13:40 VS-oost |
| 2 | maker R17-22 (spelmaker VS, held is een beer, Studio-code) | Studio-code, niet opgehaald | Antwoordde ja op ronde 17 mail 22: wil het proberen, belooft een Instagram-story als een print lukt (antwoordkaart 15 dec in `commercie/antwoorden/`, GEKEURD en VERSTUURD; `geplaatst.md` regel 813) | 15 dec 16:13, code en eerste stappen | `valid true` (GEZIEN) | ma 21 dec 18:00, alleen als de controle vandaag kan; anders di 22 dec 18:00 (wachttijd 5 dagen liep af op 20 dec 16:13) | 12:00 VS-oost |
| 3 | maker R6-3 (C8 in de reviewkaart, eigen speelgoed-IP VS) | Studio-code, niet opgehaald; printte de gratis figuur D | Eerste klantprint: kogels van schouders en hoofd gingen er niet in, nek brak; wij stuurden 15 dec de nieuwe delen (update-kaart 15 dec in `commercie/antwoorden/`, GEKEURD en VERSTUURD; `geplaatst.md` regel 781) | 15 dec 15:08, nieuwe kit D | `valid true` (GEZIEN) | ma 21 dec 18:20, alleen als de controle vandaag kan; anders di 22 dec 18:20 | 12:20 VS-oost |

Niemand van de drie bezit Pro (code niet opgehaald), toch geen verkooppraat: geen prijs, geen kerstkorting, geen affiliate. Alleen hun eigen vraag en de droom. Geen afmelding of "geen herinnering" gevonden bij deze drie (grep op `geplaatst.md`, de rondekaarten en hun keuringen).

### 1. maker R9-2, in hun eigen draad (Re: van de bestaande onderwerpregel)
Hun echte vraag: Studio-toegang en de commerciële licentie, eerst zelf proberen zonder contentafspraak. Beide al beantwoord; deze mail zegt alleen dat de link er nog is en vraagt niets nieuws.
```
Hi,

Just a short check that my last mail reached you: the free Studio licence link in it still works, and it still covers what I wrote, selling the figures, prints and STLs you make, for up to 5 people.

No rush, and no need to plan any content. I'd love to see one of your own characters as a poseable figure. If your husband tries it and something works worse than doing the joints by hand, that's exactly what I'd like to hear.

Thijs
Dortus
```

### 2. maker R17-22, in de draad "Biggie as a poseable figure?"
Hun echte situatie: wil het proberen, story alleen als een print lukt. Geen druk op de story, hulp bij de eerste stap aanbieden.
```
Hi,

A short follow-up on Biggie. The free Studio license from my last mail is still waiting for you; the link in that mail works as before.

If you get stuck on the first step, or Pro doesn't recognise Biggie's rig, just reply with a screenshot and I'll help you through it. And no pressure about the story, I'm just curious to see him standing on a desk.

Thijs
Dortus
```

### 3. maker R6-3, in de draad "Your character IP as a poseable figure?"
Hun echte situatie: de eerste print paste niet, wij stuurden nieuwe delen. Zijn vragen van 14 dec niet herhalen (update-kaart 15 dec). Niet zeggen dat het nu past of niet meer breekt; de nieuwe delen zijn alleen in Blender getest. Geen zin T (testersaanbod): die hoort alleen in een antwoord dat positief eindigt.
```
Hi,

A short follow-up on figure D. Did you get a chance to look at the new parts I sent on the 15th, with the wider ball opening and the thicker neck?

If they still don't fit on your printer, a photo of the spot where it goes wrong helps me most. And if you'd rather wait until after the holidays, that's completely fine too.

Thijs
Dortus
```

## Uitgesloten, met reden (totaal 25 personen plus een groep)
| Wie (label uit `commercie/plaatsrij/2026-12-16-reviews-en-testers.md`) | Aantal | Reden |
|---|---|---|
| G-F, G-S, G3, G4, G5 (betalende kopers) | 5 | Bezitters; kregen de reviewreeks 16 tot 20 dec, en de kaart zegt: geen herinnering op die mail |
| C1, C2, C4, C5 (verzilverde codes) | 4 | Zelfde reeks, geen herinnering; C4 en C5 bovendien onzeker wie de code gebruikte |
| C3, C6, C7 (VRoid-makers) | 3 | Bezitters (C6 en C7 curl `sold_out` 21 dec, GEZIEN); hun VRoid-testmails staan op STOP volgens `organisatie/codex/team/vroid-makertest/protocol.md` |
| C9 (beeldhouwer, Studio-code 11 dec) | 1 | Twijfel: codestatus niet in de repo, hij zei zelf later te installeren; kaart geeft alleen zin T bij een volgend antwoord |
| C10 (miniaturenmaker) | 1 | Vroeg zelf om een herinnering in januari (code nog niet opgehaald, curl 21 dec) |
| S1, S2, S3 (Superhive) | 3 | Geen mailtoestemming (`geplaatst.md` regel 527) |
| Z17-B mail 1 en Z17-C mail 5 | 2 | Nooit verzonden, 18 dec 13:05 terug naar concept: er is geen vervolg, en Pro-werving voor onbewezen toepassingen staat op pauze |
| Z17-B mail 2 tot 5 | 4 | Nooit verzonden, zelfde pauze; mail 5 mag bovendien alleen via een formulier |
| Ronde 6 andere ontvangers van 12 dec | 2 | Kregen hun ene herinnering al rond 17 en 18 dec volgens de planning; niet te bevestigen zonder Verzonden, dus twijfel |
| Groep: koude mails van 17 en 18 dec (ronde 9, Z17-A, Z17-C en losse) | aantal alleen in Verzonden (GOK ruim 12) | Wachttijd loopt af op 22 en 23 dec, maar het zijn geen codehouders, de limiet hier is drie, en het gaat om Pro-werving die pauzeert. Kan een latere ronde zijn na de reacties op deze drie |

## Wat dit niet bewijst
- Of een van de drie inmiddels zelf schreef, of op 20 of 21 dec al iets kreeg: onbekend (geen inbox, Verzonden voor 20 en 21 dec onbekend volgens OUTREACH-DAG).
- Code `valid true` zegt alleen dat de code niet gebruikt is; kochten ze los Pro, dan zie je dat alleen in Gumroad /customers.
