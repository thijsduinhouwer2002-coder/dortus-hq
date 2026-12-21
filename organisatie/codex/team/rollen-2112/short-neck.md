# Short "Neck" klaar voor Roep (rol 3 Bereik, ma 21 dec 12:50 NL, herzien na correctie rol 2)

Niets geplaatst, niets gecommit. Na keuring Daan (short-neck-keuring.md, moet 1) twee nieuwe renders met slottekst, zie hieronder.

## Welke bestanden (na keuring Daan)
Plaatsen: één van deze twee, beide buiten git in `commercie/filmpjes/codex-vroid-af/`, gemaakt 21 dec met ffmpeg drawtext uit het origineel (origineel niet overschreven):
- `vroid-neck-pro.mp4`: zonder korting. 1080 x 1920, 15,17 s, video plus de originele audio (gekopieerd), 2.385.007 bytes.
- `vroid-neck-pro-xmas.mp4`: zelfde plus de regel "30% off on Superhive". 15,17 s, 2.382.552 bytes.
Bron van beide: `vroid-neck-nieuw-kit-stem.mp4` (17 dec 13:53, 1080 x 1920, 15,17 s, met audio). Beeld = release `printkit-d-30cm` (10 STL-delen, assets 16 dec 21:21 NL). Stem = ElevenLabs uit `tijdlijn-neck.json`. Niet gebruiken: `vroid-neck-1080.mp4` (oude kit) en `organisatie/codex/shorts/VRoid-Neck.mp4` (eerste versie, muziek, geen stem).
Slottekst: Arial Black (zelfde letter als de grote woorden), wit met zwarte rand, midden in beeld boven het figuur (y 745 tot ±1140, binnen de veilige zone, boven PARTS op y 1290). Regel 1 en 2 op 90 px, de regels eronder op 66 px. Zelf bekeken: contactblad 11 tot 15 s van beide (2 beelden per seconde) en één beeld op 13 s op halve grootte. Alles past binnen de breedte en is leesbaar; PARTS blijft los eronder staan. Een eerste poging met één regel op 92 px viel buiten beeld en is overschreven.

## Wat er letterlijk gebeurt (GEZIEN contactblad; stem uit tijdlijn-neck.json)
| Tijd | Beeld | Woord in beeld | Stem |
|---|---|---|---|
| 0 tot 1,5 s | hoofd zweeft boven romp, kogel op de nek al zichtbaar | HEAD? | "What holds her head on?" |
| 1,5 tot 3,5 s | hoofd geselecteerd (oranje rand) | SELECT | "Click the head. It's a separate part." |
| 3,5 tot 5,8 s | hoofd omhoog, toetsen G Z 36 Enter | LIFT | "G, Z, 36, Enter." |
| 5,8 tot 7,8 s | close-up kogel op de nek | BALL | "There's a ball on the neck." |
| 7,8 tot 10,2 s | close-up kom onder het hoofd | SOCKET | "And a socket under the head." |
| 10,2 tot 12,1 s | toetsen Alt G, hoofd terug | RESET | "Alt G puts it back." |
| 12,1 tot 15,2 s | hele figuur in T-pose | PARTS, plus nieuwe slottekst (alleen in de twee nieuwe bestanden): "YOUR CHARACTER" / "NEXT?" / "Click Joints Pro, Blender" en in de xmas-versie daaronder "30% off on Superhive" | "Ten parts, all STL files. Enjoy." |

Tot 12,1 s geen merknaam en geen prijs; de productnaam staat alleen in het slot (REGELS: slot van elke Short). Geen printclaim in beeld of stem. Geen AI-beeld.

## Oordeel (herzien 21 dec na correctie rol 2): JA met link naar Pro op Superhive, met één harde voorwaarde

**Welke versie de Short toont (GEZIEN in git).** Niet 1.2.30. De kit `printkit-d-30cm` in beeld is op 16 dec gemaakt door workflow `printkit-d.yml` op main ná d6b13b70a (commit eb48e31528, 21:14 NL: "Printkit D opnieuw na watertight-fix"; kopregel r10 van de workflow: "opnieuw na watertight-schil d6b13b70a0"; assets 21:21 NL). Dat pad gebruikt alleen Body (geen gezicht en haar erbij) en geeft nek ±15. Het is dus een tussenversie van main, nooit als zip verkocht.

**Wat de koper krijgt.** De verkochte Pro 1.2.30 (Superhive en Gumroad sinds 15 dec 22:14, rol 2 `superhive-actie.md` punt 5) plaatst op dezelfde AvatarSample_D, 300 mm, Make watertight, Figure from rig: 9 gewrichten met "Neck / Ball / ±20°" (`commercie/filmpjes/week-1218/A1/bron.md`, GEZIEN 17 dec door de maker van A1). De reis-d-fout (nek overgeslagen) zit in main ná d6b13b70a, niet in 1.2.30.

**Klopt de Short dan?** Ja. De Short zegt alleen: kogel op de nek, kom onder het hoofd, tien STL-delen. Geen hoek, geen tijd, geen "one click". Een koper van 1.2.30 krijgt op deze avatar ook een kogel op de nek en een kom in het hoofd (A1). De vorm verschilt in detail (±20 tegen ±15 in beeld); de Short noemt geen hoek, dus dat is geen claim.

**Harde voorwaarde:** geen nieuwe Pro-zip uit main uploaden zolang de reisproef de nek overslaat (zelfde voorwaarde als rol 2). Gebeurt dat toch, dan valt deze Short terug op de gratis-kit-variant onderaan.

**Link en actie.** De link gaat rechtstreeks naar de Pro-pagina op Superhive, waar de actie draait. Daarom mag de 30%-regel erin, maar alleen als de Short binnen de actie online gaat: di 22 dec 00:00 NL tot zo 27 dec 06:59 NL (21 dec 17:00 tot 26 dec 23:59 CDT, geplaatst.md r878). Vóór 22 dec 00:00 NL: zonder de 30%-regel plaatsen. Met de korting is de Short oranje (REGELS r94): keuring door Daan of Lotte.

## Tekst voor YouTube (Engels), Pro-variant

Titel (47 tekens):
**What holds her head on? A ball joint in Blender**

Beschrijving:
```
Your character, on your desk, in your hand.

A ball on the neck, a socket under the head. Lift the head in Blender and you see how this figure goes together: ten separate parts, ready to export as STL.

The add-on reads the rig of your model and places the joints for you: ball joints at the neck and shoulders, hinges at the elbows and knees. Results vary by model: some joints may be skipped, so check every joint before you print. Print the fit test strip first: every printer is different.

Click Joints Pro is 30% off on Superhive until Dec 26: superhivemarket.com/products/click-joints-pro
More about Click Joints Pro: dortus.com/yt

Model: early VRoid Studio alpha sample via OpenGameArt (CC0). Joints made with Click Joints Pro.

#Blender #3DPrinting #VRoid #ActionFigure #STL
```
Zonder actie (vóór 22 dec 00:00 NL of na 27 dec 06:59 NL): `vroid-neck-pro.mp4` plaatsen en de regel "Click Joints Pro is 30% off on Superhive until Dec 26: ..." weglaten; de regel "More about Click Joints Pro: dortus.com/yt" blijft.

**Studio-voorwaarde voor de 30%-regel (zie `rollen-2112/kerst-beide.md`):** is de Studio-licentie ($49) op het moment van plaatsen niet zichtbaar afgeprijsd, dan wordt de regel `Pro Personal is 30% off on Superhive until Dec 26: superhivemarket.com/products/click-joints-pro` (in plaats van "Click Joints Pro is 30% off"). Alleen als ook Studio zichtbaar 30% lager staat, mag "Click Joints Pro is 30% off" blijven. Let op: de slottekst in `vroid-neck-pro-xmas.mp4` zegt "30% off on Superhive" onder "Click Joints Pro, Blender", zonder Personal; dat valt buiten deze correctie en is aan de keurder.

**xmas-versie alleen plaatsen als de korting zichtbaar is** op de Superhive-productpagina https://superhivemarket.com/products/click-joints-pro, bekeken in een gewone browser (Claude in Chrome, of de Superhive-pagina die Roep ziet), op het moment van plaatsen (tijd met `date` noteren). Dan `vroid-neck-pro-xmas.mp4` plus de 30%-regel in de beschrijving. Anders `vroid-neck-pro.mp4` zonder 30%-regel. Verwacht: actie start 22 dec 00:00 NL.

**Klikroute (gecorrigeerd 21 dec na Codex, commit e2cdd60451).** YouTube maakt winkeladressen in de beschrijving en reacties van een Short niet klikbaar (support.google.com/youtube/answer/13748639), en een gerelateerde video is alleen eigen YouTube-inhoud (answer/14075157). Een utm-link naar Superhive heeft in deze Short dus geen klikbare plek. Vervallen: de oude aanwijzing "vastgezette reactie of gerelateerde link".

Wat wel bestaat (GEZIEN, curl https://www.youtube.com/@Dortusapps, 21 dec ±13:30 NL): de kanaalkop van @Dortusapps heeft een klikbare link "dortus.com/yt" (YouTube-redirect `event=channel_header` naar `https://dortus.com/yt/`). dortus.com/yt (curl 200, titel "Click Joints Pro for Blender: rig to printable figure") heeft twee koopknoppen, allebei naar **Gumroad** Pro (`utm_source=youtube&utm_medium=short`, utm_content pagina en kassa), **niet naar Superhive** en zonder korting.

Wat dat betekent voor de tekst:
- Geen klikclaim in titel, beschrijving of beeld ("link below", "tap the link" en dergelijke: niet gebruiken). Dat staat er ook niet in.
- De 30%-regel is alleen een feit over Superhive (alleen als de korting in een gewone browser zichtbaar is), met het productadres superhivemarket.com/products/click-joints-pro (zoekroute niet bevestigd). Wie via de kanaalkop klikt, komt op Gumroad tegen de volle prijs; dat is geen tegenstrijdigheid in de tekst, maar het meten via Superhive kan alleen als onbekende herkomst.
- "dortus.com/yt" is het adres dat ook in de kanaalkop staat, zodat de kijker het kan overtypen of via het kanaalprofiel kan klikken.
- Meten: bezoek via de kanaalkop komt op dortus.com/yt binnen (de Gumroad-knoppen daar dragen al utm_source=youtube, utm_medium=short). Die telling deelt de Short met de andere Shorts en de kanaallink (REGELS r89: "/yt telt ook bezoek uit de kanaallink"); per Short is de herkomst dus niet te scheiden. Superhive-verkopen uit deze Short zijn niet herleidbaar: onbekend, geen nul.
- De utm-link `https://superhivemarket.com/products/click-joints-pro?utm_source=youtube&utm_medium=shorts&utm_campaign=superhive-xmas-30&utm_content=short-neck` (curl 200) blijft alleen bruikbaar op een plek waar links wel klikbaar zijn (TikTok-bio, lange video); niet in deze Short.

## Reserve: gratis-kit-variant (als de voorwaarde hierboven vervalt)

De tien delen in beeld zijn precies de gratis download (dortus.com/avatar/free-kit/, curl 200, "Neck: ball joint, 15° each way"). Die pagina heeft zelf Pro-knoppen (Gumroad). Geen actieregel, want de link gaat niet naar Superhive.


Titel (48 tekens):
**What holds her head on? Free poseable figure STL**

Beschrijving:
```
A ball on the neck, a socket under the head. Lift the head in Blender and you see how this figure goes together.

These are the exact 10 parts you see in the video: a free poseable figure, 30 cm tall, STL files, CC0. Hinges at the elbows and knees, ball joints at the neck and shoulders. Print the fit test strip first: every printer is different.

Free download: dortus.com/avatar/free-kit

The joints in this kit were made with the Blender add-on Click Joints Pro. Model: early VRoid Studio alpha sample via OpenGameArt (CC0).

#Blender #3DPrinting #VRoid #poseable #STL
```

Link reserve (alleen voor plekken waar links klikbaar zijn, niet voor deze Short):
`https://dortus.com/avatar/free-kit/?utm_source=youtube&utm_medium=shorts&utm_campaign=superhive-xmas-30&utm_content=short-neck`
(curl 200. Campagnenaam zoals de opdracht vraagt, zodat de Shorts uit de actieweek samen te tellen zijn; utm_content scheidt deze Short.)

Let op voor Roep en de hoofdchat:
- Een link in de beschrijving of reacties van een Short is niet klikbaar (answer/13748639). Daarom staat het korte adres zonder utm in de tekst; bezoek via het overgetypte adres komt binnen als direct verkeer, niet als youtube.
- Geen `<` of `>` in de tekst (REGELS r76): klopt.
- Hashtags: 5, binnen de regel.
- Vinkje Altered content aan (ElevenLabs-stem, REGELS r63).

## Bijvangst voor rol 2 en stap 2 van het bord
Ingetrokken na de correctie van rol 2: de Superhive-pagina ("Ball joints at the shoulders and neck", "on the VRoid sample avatar Pro placed 9 of 9 joints; results differ per model", curl 21 dec 12:45 NL) klopt voor de verkochte 1.2.30, behalve "A skipped joint tells you why": dat is de verboden claim A2 uit claimlijst.md (een niet herkend bot komt nooit in de melding), niet overnemen; de vervanging staat in rollen-2112/winkel-a2.md. Ze klopt niet meer zodra een zip uit main met de nekfout wordt geüpload.
