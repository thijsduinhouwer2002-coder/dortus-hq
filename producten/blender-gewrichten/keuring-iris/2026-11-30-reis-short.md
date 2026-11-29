# Kopersreis vanuit een Short (#557)

Iris, zo 29 nov 2026 ±18:45 NL. Gespeeld als kijker die de Short tegenkomt, op telefoon (390 px, mobiele YouTube-pagina) en op desktop.

**Hoe gekeken:** paginadata van `m.youtube.com/shorts/<id>` en `youtube.com/shorts/<id>` met curl (wat de speler onder de Short toont: kanaalbalk, titel, beschrijving, knoppen), de echte geüploade films uit `marketing/wachtrij/` (eerste, middelste en laatste beeld op 390 px breed, zie `2026-11-30-reis-short-beelden.jpg`), en elke pagina op de weg naar de winkel met curl. Een schermafdruk van de live speler lukte deze run niet (browser niet beschikbaar); de vastgezette reactie kon ik daardoor niet zien (GOK: er staat er geen, de Short-tekst zegt "Eerste reactie: leeg").

## Stand van de twee Shorts (GEZIEN, paginadata 18:45)

| Short | Weergaven | Likes | Gerelateerde video onder de Short | Link in beschrijving |
|---|---|---|---|---|
| zvXOQ5GpgF4 Pro (sale) | 1.029 | 8 | **geen** (onder de Short alleen kanaal @Dortusapps en titel) | "Get it at dortus.com/yt" als gewone tekst, niet aanklikbaar |
| lpwzHKMwZ-s Click Cuts (Draw cut) | 202 | 2 | **geen** | volledige Gumroad-link als gewone tekst, niet aanklikbaar |

Kanaal: 6 abonnees, 8.651 weergaven in totaal, kanaalkop linkt naar `dortus.com` (de voorpagina, niet /yt) (GEZIEN).

## Wat de kijker ziet in de film zelf

- **Pro:** 0 tot 9 s Blender met "This changes how you 3D print poseable figures:", 10 tot 17 s de geprinte robot, laatste beeld "Click Joints Pro, add-on for Blender". **Nergens in de film: korting, prijs of waar je hem koopt** (GEZIEN, beeld per 2 s). Een "sale-Short" waarin de sale alleen in de ingeklapte beschrijving staat.
- **Click Cuts:** eerste beeld "No seam through the face? Draw your own cut:", laatste beeld "Click Cuts 1.1, add-on for Blender". Ook geen prijs en geen "link in related video" (GEZIEN).

## Tikken tot de koop

### Pro, zvXOQ5GpgF4 (nu)

Telefoon, weg 1 (de beschrijving, de enige plek waar de sale staat):
1. tik op titel of "..." om de beschrijving te openen
2. lees "dortus.com/yt", kan niet tikken; verlaat YouTube, open een browser
3. typ dortus.com/yt, ga
4. pagina zegt "Get Click Joints Pro, **$19**" (geen woord over korting, GEZIEN): tik toch
5. Gumroad toont **$14.25** met CYBER25 (GEZIEN): tik "I want this!"

**5 tikken plus app wisselen plus 13 tekens typen.** Wie het typen overslaat, haakt bij stap 2 af. Dat past bij 0 bezoeken op dortus.com/yt (GEZIEN stand.md).

Telefoon, weg 2 (het kanaal, staat niet in de Short en niet in `shorts-naar-winkel.md`): tik @Dortusapps, tik link dortus.com in de kanaalkop (GOK: YouTube kan een tussenscherm "je verlaat YouTube" tonen), scroll naar Click Joints, tik "Pro on Gumroad", "I want this!". **4 tot 5 tikken**, maar de kijker moet het zelf bedenken, en de voorpagina zegt ook "$19 once" zonder korting (GEZIEN).

Desktop: beschrijving via het menu van de Short (2 klikken), link ook daar niet aanklikbaar (GEZIEN: geen link in de paginadata). Kopiëren en plakken kan, dan dezelfde weg: **±5 handelingen**.

Met de gerelateerde video 4-3l3MZZWPc eraan: tik de gerelateerde video, tik de beschrijving open, tik de salelink (regel 3), "I want this!": **4 tikken zonder typen** (GOK tot hij er echt aan hangt).

### Click Cuts, lpwzHKMwZ-s (nu)

Telefoon: beschrijving openen (1), Gumroad-link van 61 tekens niet aanklikbaar, overtypen (`duinhouwer8.gumroad.com/l/click-cuts?...`), browser, Gumroad $19 (GEZIEN), "I want this!" (1). **2 tikken plus 30+ tekens typen**: in de praktijk 0 kopers. Weg via het kanaal: dortus.com voorpagina, Click Cuts moet je daar zoeken (de bovenste productblokken zijn Click Joints, Ebb, Rollwright; GEZIEN). Een lange Click Cuts-video als gerelateerde video is er nog niet (#332; stille versie klaar om te plaatsen, #527).

## Klopt `marketing/shorts-naar-winkel.md` met wat de kijker ziet?

- **Klopt:** de link in de beschrijving is niet aanklikbaar (bij beide Shorts GEZIEN in de paginadata).
- **Klopt niet (nog):** de tabel noemt 4-3l3MZZWPc als gerelateerde video bij zvXOQ5GpgF4, maar er hangt nog niets aan (GEZIEN). Het is een plan, geen stand.
- **Mist:** de kanaalkop is een tweede aanklikbare weg (2 tikken naar dortus.com). Die wijst nu naar de voorpagina, waar geen korting staat.
- **Let op, tegenspraak:** onderaan `berichten/hoofdchat.md` (punt 3 van de lijst) staat dat de lange **Click Cuts**-video ook als gerelateerde video bij zvXOQ5GpgF4 moet. Dat is de Pro-Short; die hoort bij 4-3l3MZZWPc (Pro), anders landt een Pro-kijker bij Click Cuts.

## De 3 zwaarste drempels

1. **Geen enkele aanklikbare weg vanaf de Short naar de winkel.** Geen gerelateerde video, beschrijving niet klikbaar. Dit alleen verklaart 1.029 kijkers en 0 kliks. **Wie:** hoofdchat in YouTube Studio: zvXOQ5GpgF4 > Details > Related video = 4-3l3MZZWPc (vandaag, de sale loopt tot di 1 dec 23:59); lpwzHKMwZ-s pas na de lange Click Cuts-video (#527/#332). Geen open issue voor het plakken zelf.
2. **De film zegt niet wat je krijgt of waar.** Geen "25% off", geen prijs, geen pijl naar de gerelateerde video in het laatste beeld. Een kijker die niet in de beschrijving tikt, weet niet dat er iets te koop is. **Wie:** Regisseur in de film: het eindbeeld "link in related video" (proef `commercie/filmpjes/regisseur-36/`) voor elke nieuwe Short, en bij een sale-Short de korting groot in beeld. Geen open issue voor het eindbeeld (#513 is dicht); #543 (nieuwe Regisseur-Short met gerelateerde video) kan het meenemen.
3. **De landingspagina bevestigt de korting niet.** De Short belooft 25% off; dortus.com/yt en de voorpagina zeggen "$19", pas op Gumroad staat $14.25. Wie toch typt, twijfelt op stap 4. **Wie:** Bram op de winkel en site: tot di 1 dec op dortus.com/yt boven de knop "25% off until Tuesday 1 December: $14.25 instead of $19" en de knoptekst "$14.25"; daarna terug naar $19. En de kanaallink in YouTube (hoofdchat) tijdens de sale naar dortus.com/yt. Geen open issue.

## Wat ontbreekt voor een 8 (keurcijfer reis)

Reis nu: **2 van 10** (GOK, mijn oordeel: er is een product en een werkende kortingslink, maar geen kijker komt er zonder te typen). Voor een 8: gerelateerde video aan elke Short, eindbeeld dat ernaar wijst, en een landing die dezelfde prijs noemt als de Short. Dan 4 tikken zonder typen en geen twijfel over de prijs.
