# Keuring D46 partnerpagina dortus.com/partners/, do 24 dec 2026, 00:12 NL, aparte keurder
Wat ik keurde: `d46-partner-2312.patch` op een kopie van site 39bd2ea. **Akkoord: nee, cijfer 7.** Met moet 1 tot en met 3 letterlijk erin: ja, 8, zonder nieuwe keuring.
## Moet
1. **Kerstscript m61 loopt erop vast (GEZIEN).** Met deze pagina eindigt het op "NIET SCHOON" (code 1), door "up to 40% off". Vervang door: `In some countries buyers get a lower price on Gumroad, up to 40% less, and then your share is lower too.` Daarmee: SCHOON, code 0 (GEZIEN).
2. **Ontbrekend antwoord: moet ik Pro zelf kopen?** Idee 1 vraagt "press Figure from rig" en dat zit alleen in Pro. De pagina zegt dat niet, terwijl het makerspakket een gratis licentie belooft. Zet onder Questions, na "Can they try it before they buy?":
   `<details><summary>Do I need Pro myself?</summary><p>To show Figure from rig on your own character, yes. Want a free Pro licence for your video? Write to <a href="mailto:thijs@dortus.com?subject=Partner%20program" data-umami-event="affiliate-mail" data-umami-event-pagina="partners">thijs@dortus.com</a> after you sign up. You can also use the free version and our films.</p></details>`
   Dit herhaalt wat al live staat, geen nieuw aanbod. Zegt Thijs nee, dan wordt het: `To show Figure from rig on your own character, yes. Without Pro, you can place one joint with the free version and use our films for the rest.`
3. **"40% of every sale" is niet overal hetzelfde.** 40% van $19 is $7,60; de partner krijgt $6,30. De patch raakt deze twee pagina's toch al. Click Joints #creators: `Get 40% of every Pro or Studio sale, after Gumroad&rsquo;s fees, through your own Gumroad affiliate link,` en makerspakket: `You get 40% of every Pro or Studio sale through your link, after Gumroad&rsquo;s fees.`
## Kan
- Sitemap: `lastmod` op de plaatsdag zetten (24 dec of later). Plaatsen voor 27 dec 07:00 NL; daarna eerst de regel `sale-xmas` en `sale-2212.js` uit de pagina halen, want dat script is dan weg.
- "May I be critical?" is sterk en mag hoger.
## Gratis Pro-licentie: wat staat er en is het besloten?
- Live sinds 10 dec 11:50 op `/click-joints/#creators` ("plus a free Pro licence to show it", 73a09d4), sinds 11 dec 20:43 op `/click-joints/creators/` (616b4e5). De perskit biedt hem sinds 11 dec 10:21 aan recensenten aan (c56e937).
- In `besluiten.md` staat geen besluit voor alle partners: Thijs zei op 9 dec ja op 40%, zonder licentie. Zijn ja op gratis Pro gold 11 makers (20 nov). Agentregel 8 (22 dec 11:06, hoofdchat) verbiedt agents het aan te bieden, maar trok de site niet in.
- Ook per mail beloofd: ronde 9, zes mails verstuurd op 17 dec (`geplaatst.md` 884 tot 891), volgens de kaart vier keer gratis Pro en twee keer gratis Studio. Die belofte blijft staan.
- **Advies:** belofte houden, overal dezelfde, alleen na aanmelding en per mail. Kost niets per stuk en zonder Pro kan een partner het product niet laten zien. Wil Thijs stoppen: op alle pagina's tegelijk weg, en wie zich al meldde krijgt hem gewoon.
## Goed (GEZIEN)
- Binnen een minuut duidelijk: wat, voor wie, wat je krijgt, wat niet mag. Gewone taal, geen opschepperij.
- Bedragen nagerekend: $19 min $3,25 = $15,75, 40% = $6,30. $49 min $7,12 = $41,88, 40% = $16,75. Met korting $4,31 en $11,63. 16 of 6 verkopen tot $100. Gumroad-hulp vandaag gelezen: kosten, 30 dagen, laatste klik, 7 dagen, $100, 2% PayPal en terugbetaling kloppen. Gumroad toont $13,30.
- Printen en testen: geen bewering dat wij printten, beelden heten render, 9 van 9 en 7 van 9 staan ook op de productpagina en perskit. Geen namen of adressen behalve Thijs en zijn openbare zakelijke adres.
- Alle interne bestanden en ankers bestaan, geen dubbele id's, sitemap geldig (76, geen dubbele). Films 10 en 30 s, zonder geluidsspoor; zip heeft zes beelden. D49, D47-1, D47-2 en D45 passen er in die volgorde na.
- 375 px, uit de css: menu weg, kaarten, minuutblok en tekst in een kolom, knoppen vol breed, lange links breken af. Beelden staan twee naast elkaar, de brede eronder.
## Niet gecontroleerd
Echt scherm op 375 px, het aanmeldformulier en of het nu 40% geeft (inloggen nodig), aantal aanmeldingen (laatst genoteerd 12 dec: geen), of een verkoop via `affiliate_id` meetelt.
