# X92: Japanse makerspagina (za 26 dec 2026)
1. `index.html` gaat naar `ja/click-joints/creators/index.html` op de site. Beelden, films en `creators.js` komen van `/click-joints/creators/`.
2. `engels.patch` en `sitemap.patch`: `patch -p1` vanuit de hoofdmap van de site. Gemaakt op de live bestanden van 26 dec 03:46; de lokale kopie `dortus-site` loopt achter, dus eerst bijwerken.
3. `engels.patch` zet hreflang en twee links naar het Japans op de Engelse pagina, en laat `creators.js` "コピーしました" tonen. Zonder die patch werkt de knop ook, maar dan staat er "Copied".
4. Getest: HTML-parser schoon, geen dubbele id's, alle links 200 behalve de pagina zelf (nog niet live), vier kopieerknoppen werken, 1200 en 390 breed zonder zijwaarts schuiven (Edge, localhost, zonder teller). X-tekst weegt 228 van 280.
5. Gumroad-hulp gelezen op 26 dec (GEZIEN): 30 dagen, laatste klik, 7 dagen, dinsdag voor Japan, controle 1 tot 3 weken, standaard 100 dollar.
6. Nieuw: Gumroad voert per land een minimum in; Japan staat op 15.000 yen, met 100 dollar als grens. De pagina noemt beide en verwijst naar de eigen instellingen.
7. Aanmeldlink: `utm_medium=creator-kit-ja`. Meten: `affiliate-aanmelden` met pagina `ja-creators`.
8. Nog doen: aparte keuring van het Japans en de inhoud, dan plaatsen en met curl nakijken.
