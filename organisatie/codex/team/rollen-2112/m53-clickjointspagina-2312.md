# M53 · /click-joints/: waarom bezoekers weggaan · wo 23 dec 2026 · CONCEPT, niet gekeurd, niets geplaatst
**Uitslag:** het eerste scherm toont een Blender-venster in plaats van het figuur, en het tweede scherm is een installatiehandleiding voor wie al kocht. Alle antwoorden op "werkt het bij mij, en wat als het mislukt" bestaan al, maar staan op de telefoon pas rond scherm 5 tot 9. De patch haalt ze naar boven.
**Voorbehoud:** 199 weergaven zonder verkoop bewijst niet dat de pagina de oorzaak is. M42 schat dat een groot deel automaten is. Er waren wel 8 koopkliks zonder gemeten verkoop, dus ook de stap op Gumroad telt mee (niet onderzocht).

## Naast drie concurrenten (GEZIEN met curl, 23 dec; alleen tekst en cijfers; films niet gekeken, Superhive gaf 403)
| | Opent met | Bewijs | Grens en geld terug |
|---|---|---|---|
| CatPin | "Cut. Connect. Print.", daarna wat je ermee doet | 4,7 uit 94 | eigen kop "Is CatPin Right for You?" en een lijst grenzen; geen termijn voor geld terug gezien |
| Adaptive Auto Skinning, $35 | wat jij doet en krijgt: "press Run Skinning, and about a second later" | 4,8 uit 8, plus test op 202 figuren | "30-day refund if it does not work on your characters" |
| SlicerJoint Pro, $20 | aankondiging van een nieuwe naam | 0 beoordelingen: **verkoop is hier niet aangetoond** | niets gezien |
| Wij, $13.30 | Blender-venster met een avatar in T-houding | 0 beoordelingen; artikel pas onder de testresultaten | 14 dagen, wel meteen zichtbaar |

## De drie redenen, op volgorde
**1. Je ziet niet wat je krijgt.** De film begint met menu's; op 390 breed is het figuur rond 150 van de 844 pixels hoog. Het geposeerde figuur staat pas klein bij stap 7.
- Beeld: `media/results/vroid-pose.jpg`, het nieuwe figuur op de plank, staat al op deze pagina. Niet `droom-hero` of `droom-poster`: die hebben het bureau dat weg moest.
- Kop: "Your avatar. **Made to pose.**"
- Tekst: "Your VRoid, VRChat or Mixamo character as a figure you can 3D print and pose. Pro reads its rig and adds the joints in one click."
- Bijschrift: "3D render, not a print · VRoid sample avatar, cut with Pro"

**2. "Werkt het met mijn figuur?" blijft open.** We zeggen "Results vary", zonder te zeggen wat wel past. Het sterkste aanbod, gratis eerst kijken, stond ver onder de vouw.
- Kop scherm 2: "Will it work on your character?"
- "**See yours before you pay.** Email your rigged model. We run Pro on it and send you pictures of what it placed and what it skipped. Free, and your model stays yours." Knop: "Email my character"
- "**Which characters fit?** Two arms, two legs and a rig, at about 30 cm. Pro placed 9 of 9 joints on one VRoid sample and 7 of 9 on a Mixamo test figure, but only the two elbows on one buyer's own model. See the results."
- Beeld: de bestaande opname `demo-pro.mp4`, nu hieronder als bewijs.

**3. Onbekende maker, en onduidelijk wat je koopt.** Geen beoordeling, geen naam die iemand kent, en nergens bovenaan wat er in de download zit.
- "Read about it in Digital Production. The free edition has 1,300+ downloads on Blender Extensions." (1.309, GEZIEN 23 dec)
- "**What do I get?** The Pro add-on for Blender 4.2 or newer, with all 1.x updates. It saves every part of your figure as its own STL file. Blender is free. Printing is up to you, or a print service."
- "**What if it doesn't work for me?** Bought on Gumroad? Within 14 days you can get your money back." (staat zo op Gumroad, GEZIEN)

## Patch: `m53-clickjointspagina-2312.patch`
- Alleen `click-joints/index.html` en `pro-opening.css`. Past op aedc6ec (HEAD om 09:06) en weer terug. Op de Windows-map: `git apply --ignore-whitespace`.
- Zelf bekeken op 360, 390 en 1366 breed: niets valt over elkaar, geen zijwaarts schuiven, koopknop in het eerste scherm (op 360x640 vallen de onderste 3 pixels eraf). De prijs springt naar $13.30 en gaat na de actie vanzelf terug naar $19. HTML sluit, geen dubbele id's. De film zelf niet afgespeeld.
- Verplaatst, niet weg: de film, en de regel voor gratis gebruikers. De waarschuwing "Results vary" staat nu onder de knop.
- Nieuwe meetplek: knop `koop-gumroad-pro` met plek `yours`, verkoop op `utm_source=dortus-cj-yours`, mails op `pro-demo-mail` met plek `yours`.

## Voor de hoofdchat
1. **Nieuw hoofdbeeld:** dus eerst de blinde test en Daan of Lotte, volgens CLAUDE.md. Tot die uitslag kan het tweede scherm los live, maar dan moet de patch gesplitst worden.
2. **"See yours before you pay" kost ons werk per mail.** Het aanbod staat al live, maar wordt nu veel zichtbaarder. Meer dan een paar per dag? Dan de knop lager zetten.
3. Vertaalde pagina's zijn niet aangepast. Testcijfers komen van onze eigen pagina, niet opnieuw gemeten. Verwachting: 0 tot 2 extra koopkliks in 14 dagen (GOK).
