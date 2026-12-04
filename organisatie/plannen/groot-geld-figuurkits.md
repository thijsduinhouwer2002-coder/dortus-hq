# Plan groot geld: beweegbare figuurkits van avatars (concept v1, hoofdchat, vr 4 dec 2026 21:00)

Opdracht Thijs (20:53): "verzin iets met groot geld volgens jou en dat gaan we ook gewoon doen, laat evt meerdere agents dit keuren."
Status: CONCEPT. Wordt gekeurd door twee losse agents (markt en vraag; uitvoering en risico), daarna v2.

## In één zin
Wij maken van een avatar (VRoid / VRChat) een **beweegbare 3D-printkit** met scharnieren die stoppen waar ze moeten stoppen, en verkopen die kits via de makers van avatars en aan mensen die hun eigen VRoid-avatar maakten. Niet de add-on verkopen aan een paar Blender-gebruikers, maar het **resultaat** aan een markt die nu al veel geld uitgeeft.

## Waarom dit groot kan zijn (bewijs)
1. **De markt geeft al veel uit.** BOOTH, de winkel voor VRChat-avatars, zette in 2025 in de categorie 3D-modellen ongeveer ¥10,4 miljard om (±€60 miljoen, GOK op de koers), +79% op 2024, met ±7,74 miljoen bestellingen en 281.000 kopers (DERDEN: https://realsound.jp/tech/2026/02/post-2303955.html , BOOTH-witboek 2026). Kopers die meer dan ¥100.000 per jaar uitgeven zijn een grotere groep dan de middengroep (DERDEN: https://www.gamebusiness.jp/article/2026/02/07/26157.html).
2. **Mensen betalen al voor hun avatar als echte figuur.** pixivFACTORY print sinds 2021 een vaste (niet beweegbare) figuur van een VRoid-avatar: 10 cm ¥9.900, 12 cm ¥15.940, 15 cm ¥21.780 (DERDEN: https://cgworld.jp/news/service/2102-pixivfactoryvroid.html). De eerste maand meer dan 100 bestellingen, meer dan verwacht (DERDEN: https://www.itmedia.co.jp/news/article/2105/31/1210531032/). Ook printerbouwer Mimaki maakte een officiële figuur van een VRChat-avatar (DERDEN: https://cgworld.jp/special-feature/202603-mimaki-tenju.html).
3. **Printbare figuurdata verkoopt al op BOOTH.** Gesplitste STL-sets van figuren (vast, 1/6) voor ¥2.000 per stuk (DERDEN: https://booth.pm/en/items/5106483).
4. **Beweegbaar bestaat nog niet.** Een beweegbare printkit van een avatar heb ik niet gevonden: pixivFACTORY maakt alleen vaste figuren (GEZIEN in de bronnen hierboven; dat er nergens een is, is een GOK na een paar zoekopdrachten).
5. **Wij hebben de motor.** Click Joints Pro zet automatisch scharnieren met eindstop en kogelgewrichten op een gerigde figuur en meet hoe ver elk gewricht buigt. Op de CC0-avatar AvatarSample_D: 7 gewrichten, knie naar achteren en elleboog naar voren sinds 1.2.14 (GEZIEN, `producten/blender-gewrichten/proeven/vroid-avatarsample-d.md`).

## Wie betaalt (twee poten)
**Poot A, makers van avatars op BOOTH (B2B2C, eerst):** een maker geeft ons zijn avatar (hij heeft de rechten, dus geen licentieprobleem). Wij maken er een officiële beweegbare printkit van. Hij verkoopt die in zijn eigen BOOTH-winkel aan zijn bestaande kopers, als extraatje bij de avatar. Opbrengst delen, bijvoorbeeld 50/50 (GOK, te onderhandelen). De maker heeft geen werk en een nieuwe inkomstenbron; wij krijgen zijn kopers zonder marketing.
**Poot B, mensen met een zelfgemaakte VRoid-avatar (B2C, daarna):** "stuur je VRoid, krijg je beweegbare printkit". Zij maakten hem zelf, dus ook hier geen licentieprobleem. Prijs GOK ¥3.000 tot ¥5.000 ($20 tot $35), ver onder een vaste figuur van pixivFACTORY (¥9.900), omdat zij zelf (laten) printen.
**Later, poot C:** geprint thuisgestuurd via een printdienst als partner (wij printen zelf niet). Pas na bewijs van A of B.

## Rekensom (alles GOK, om de orde van grootte te zien)
- Prijs kit ¥2.000 (zoals de STL-sets op BOOTH), wij krijgen de helft: ¥1.000 (±€6).
- Een maker met 5.000 kopers van zijn avatar (GOK, BOOTH toont geen verkoopaantallen) en 1% die de kit koopt: 50 kits = ¥50.000 voor ons (±€300) per avatar.
- 20 avatars in een jaar: ±€6.000. Met populairdere avatars (tienduizenden kopers, GOK) of 3% kopers: €20.000 tot €50.000.
- Poot B: 30 kits per maand x $25 = $750 per maand (GOK).
- Eerlijk: dit is geen miljoen, maar wel 10 tot 100 keer wat we nu verdienen (4 betaalde Pro-verkopen in totaal, GEZIEN). Het grote geld zit in de schaal: elk nieuwe avatar is een nieuwe winkel met eigen kopers, en het werk per kit wordt kleiner naarmate Pro beter wordt.

## Wat er moet gebeuren (14 dagen, met stopregels)
1. **Demo-kit (dag 1 tot 5, Bram en Beeldmaker):** AvatarSample_D (CC0) als complete beweegbare kit: 1.2.14, heupen met de hand of een nieuwe heupoplossing, rokje terug als losse vaste schil, Fit test strip erbij. Renders in pose. Gratis op BOOTH en dortus.com (meet: スキ (likes) en downloads).
2. **Echte print (dag 3 tot 8, geld: ja Thijs nodig):** de demo-kit één keer laten printen bij een online printdienst (GOK €30 tot €60). Zonder echte print geen kit verkopen: we moeten weten dat het past en we hebben echte foto's nodig. Dit is de enige uitgave.
3. **Makers benaderen (dag 5 tot 14, Verspreider en hoofdchat):** 20 makers van kleine en middelgrote avatars (Japans), met de demo en een gratis eerste kit van hun avatar. Binnen de regel van hooguit 5 mails per dag (of berichten via hun openbare zakelijke contact).
4. **Poot B testen (dag 1 tot 14):** aanmeldformulier "wij maken het voor je" op de avatar-pagina (Kit-formulier dat al op dortus.com staat).
**Stopregels (di 22 dec):** minder dan 2 makers die ja zeggen van de 20, én minder dan 10 aanmeldingen voor poot B: stoppen of bijsturen. Past de geprinte demo niet: eerst Pro repareren, niets verkopen.

## Grootste risico's
1. **Kwaliteit zonder eigen printer.** Een figuur die niet past of breekt, kost ons de makers. Daarom de echte print in stap 2 en altijd "Print the Fit test strip first".
2. **Heupen en kleding.** Pro slaat de heupen nu over en het rokje gaat verloren. Een fan wil zijn hele avatar. Dat is handwerk of nieuwe code, en het bepaalt of dit lukt.
3. **pixiv kan het zelf gaan doen** (zij hebben VRoid, BOOTH en pixivFACTORY). Ons voordeel is snelheid en de gewrichtenmotor.
4. **Vertrouwen in Japan.** Een onbekende Nederlandse studio die Japanse makers benadert. Daarom een gratis eerste kit en Japanse teksten.
5. **Vraag naar beweegbaar** is niet bewezen; vast verkoopt wel (pixivFACTORY). Daarom de stopregels.

## Wat het niet is
Geen nieuwe add-on, geen nieuwe winkel van nul, geen massamails. Het bouwt op Pro, BOOTH (waar wij al staan) en de avatar-lijn van deze week.

---

## Keuring (vr 4 dec 21:10, twee losse agents, niet meegedacht)
- **Markt en vraag: niet doen in deze vorm, kans op meer dan €2.000 in 3 maanden 1 op 10 (GOK).** BOOTH-cijfers kloppen, maar gemiddeld ±¥1.340 per bestelling en vooral digitale kleding. pixivFACTORY VRoid-figuur lijkt gestopt (factory.pixiv.net/vroid stuurt door naar /archive/vroid, GEZIEN met curl door de keurder). Elke avatarfiguur die er is, is vast en in kleur (pixiv, Mimaki, en DMM sinds 30 sep 2026: https://forest.watch.impress.co.jp/docs/news/2146135.html). Fans willen hun uiterlijk; onze kit is één kleur, zonder rok en zonder heupen. Rekensom te optimistisch (Norme 1.460 スキ, een vaste figuur ervan 18 スキ, GEZIEN). VN3 heeft een eigen vakje voor goederen en 3D-prints; "zelfgemaakte" VRoids gebruiken vaak gekocht haar en kleding. Concurrent Pose to Print ($24, vaste figuur uit een rig). Wel kansrijk: 可動素体 (beweegbare basislijven) voor mensen met een printer, één kit van ¥5.000 heeft 1.170 スキ (GEZIEN, https://booth.pm/ja/items/299330); en opdrachten tegen vaste prijs ($150 tot $300, GOK) voor indie-VTubers en makers van eigen personages die de rechten hebben.
- **Uitvoering en risico: niet doen zoals het staat, uitvoerbaarheid 3 van 10.** Het product kan het nog niet (heupen, kleding, alleen 300 mm); 10 tot 25 uur handwerk per avatar (GOK). Volgorde fout: makers benaderen voor de print terug is. Eén print is niet genoeg (twee avatars, FDM en resin, vaak buigen, blijft staan). Thijs zei eerder nee op een testprint; een aparte ja met bedrag is nodig. Rechten, bronheffing Japan, JCT en btw eerst uitzoeken.

## Conclusie hoofdchat
Ik ben het met de kern eens: v1 gaat niet door. Alle figuurroutes met groot geld lopen vast op dezelfde twee dingen: **(1) Pro maakt nog geen complete figuur (heupen, kleding, kleur)** en **(2) we hebben geen bewijs dat het geprint past**. Voorstel v2 staat in het bericht aan Thijs van 21:15.
