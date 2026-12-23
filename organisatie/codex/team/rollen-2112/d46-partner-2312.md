# D46 · Partnerpagina dortus.com/partners/ opnieuw passend · wo 23 dec 2026, 23:17 NL
**Uitslag: patch klaar op site-HEAD 39bd2ea (gelijk aan origin/main), nog te keuren.** Niets live gezet of gecommit. Register: geen nieuw product.
Plaatsen: `git -c core.autocrlf=false apply d46-partner-2312.patch`. Volgorde D46, D49, D47. D49 past erna (getest); D47 was er nog niet.
Dit vervangt `d1-partners-2312.patch` en `keuring-d1-2312.patch`: die pasten niet meer op drie bestanden (Click Joints, voorpagina, sitemap).

## Wat er anders is dan de gekeurde versie van vanochtend
1. **Nieuw blok "The whole deal in one minute"**, 139 woorden: wat het is, voor wie, wat je krijgt, hoe je je link krijgt, wat je mag gebruiken, wat je zegt.
2. **Nieuw blok "Please don't promise":** niet dat het op elk personage werkt (9 van 9 op een VRoid-voorbeeld, 7 van 9 op onze Mixamo-testfiguur), niet dat de gewrichten meteen passen, geen render als print, niet dat elke avatar geprint of verkocht mag worden. Feiten van onze live pagina en perskit.
3. **Click Cuts eraf** (30%): staat in de vriezer en een campagne wacht op Thijs (agentregel 9). Ook de link op de pagina van Click Cuts vervalt.
4. Voorbeeldfilm met stem eraf. Erbij: drie korte films van 10 seconden zonder geluid en de zip met zes beelden. Alles stond al op de site.
5. Tabel met 10, 25 en 100 verkopen eraf, om het kort te houden.

## Bedragen (prijzen en percentages uit onze docs, uitkomst nagerekend)
40% van wat na Gumroads kosten overblijft: $6,30 bij Personal ($19), $16,75 bij Studio ($49). Tot en met 26 dec $4,31 en $11,63; die regel verdwijnt vanzelf via `sale-2212.js`. Uitbetaling vanaf $100, 30 dagen geldig, 2% bij PayPal: vandaag opnieuw GEZIEN in de hulp van Gumroad.

## Afgekeken bij (curl, 23 dec)
- [Cindori Backdrop](https://cindori.com/backdrop/affiliate): percentage groot bovenaan, drie stappen, eerlijke lijst van wat niet mag (geen verzonnen kortingscodes).
- [Tunabelly](https://tunabellysoftware.com/affiliates): heel kort, in gewone vragen. Zij betalen al uit na twee verkopen; Gumroad pas vanaf $100. Dat is ons zwakke punt en het staat eerlijk op de pagina.
- [BeLight](https://www.belightsoft.com/company/affiliate): drie stappen en concrete ideeën voor wat je kunt maken.

## Getest op een kopie
- HTML van alle acht gewijzigde pagina's sluit, geen dubbele id's. Op de partnerpagina bestaan alle ankers. Sitemap is geldige XML, 76 adressen, geen dubbele.
- Alle links en downloads op de partnerpagina 200. Alleen `/partners/` en `partners/demo-vertical.jpg` zijn nieuw en geven dat pas na plaatsing.
- Telefoon: uit de css beredeneerd, **niet bekeken**. Onder 900 px gaan de prijskaarten en tekstblokken naar een kolom, onder 640 px ook het minuutblok; lange links breken af.
- Kliks: Umami `affiliate-aanmelden`, `kit-download` en `naar-partners`, met pagina en plek. Aanmeldlink met `utm_medium=partners`.
- Niet getest: het aanmeldformulier invullen, en of een verkoop via de link zonder cookies meetelt (staat zo in de hulp van Gumroad).

## Wat Thijs nog moet goedkeuren
1. **De voorwaarden onder zijn naam:** partnerlink altijd melden, geen spam, je niet voordoen als Dortus, geen render als print, geen verzonnen kortingscodes. Advies: ja.
2. **Vrij gebruik van de beelden en films** in video's en posts over Click Joints. Makerspakket en perskit staan dat al toe; de drie korte films zijn daarbij nieuw. Advies: ja.

## Voor de hoofdchat
- Eerst een korte keuring van de nieuwe tekst en een blik op 375 px. Kijk in Gumroad of het formulier nog 40% op Click Joints Pro geeft (laatst GEZIEN 22 dec, `geplaatst.md`).
- Tegenspraak op de live site: Click Joints en het makerspakket beloven partners een gratis Pro-licentie, agentregel 8 zegt niet aanbieden. Deze pagina noemt hem niet. Graag een keuze.
- Deel altijd `dortus.com/partners/` met streep; zonder streep opent de oude Atlassian-pagina, met bovenaan een link.
- Meten op 6 januari: aanmeldingen in Gumroad en kliks op `affiliate-aanmelden` met pagina `partners`.
