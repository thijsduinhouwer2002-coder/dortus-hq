# Keuring Short "Neck", ma 21 dec 2026 12:50 NL, Daan

Wat ik keurde: `organisatie/codex/team/rollen-2112/short-neck.md` (titel, beschrijving, link, 30%-regel) en `commercie/filmpjes/codex-vroid-af/vroid-neck-nieuw-kit-stem.mp4`.
Hoe: ffprobe (1080 x 1920, 30 fps, 15,17 s, video en audio), contactblad 2 beelden per seconde (30 beelden, scratchpad, buiten de repo) zelf bekeken; niet geluisterd, stem gelezen uit de tabel in short-neck.md. Link met curl (11:50 UTC = 12:50 NL).
**Akkoord: nee** (eerlijkheid wel in orde; één moet voor verkoopkracht, zie onder).

## Punt 1: toont de Short iets wat een koper van 1.2.30 niet krijgt? NEE (goed)
| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| 1a | In beeld en tekst alleen: kogel op de nek (BALL), kom onder het hoofd (SOCKET), tien delen (PARTS, stem "Ten parts, all STL files"). Geen hoek, geen aantal gewrichten, geen tijd, geen "one click", geen knop of paneel van de add-on. GEZIEN contactblad. | feit | hoog |
| 1b | 1.2.30 op dezelfde AvatarSample_D geeft 9 gewrichten met Neck / Ball / ±20° (A1/bron.md r7), dus ook kogel en kom en 10 delen. Hoek in beeld (±15, tussenversie) wordt nergens genoemd. | feit (bron A1) | hoog |
| 1c | De kit in beeld komt uit het pad "alleen Body"; 1.2.30 gebruikt op VRoid "Body + 2 parts" (gezicht, haar). Of het hoofddeel bij 1.2.30 er precies zo uitziet (haar en gezicht in één stuk met de kom) heb ik niet gezien. De Short claimt niets over haar of gezicht, dus geen blokkade. | vermoeden | midden |
| 1d | Superhive zelf zegt wel "in one click" en "9 of 9 joints" (curl). Dat is de winkeltekst, niet de Short; klopt voor 1.2.30 volgens superhive-actie.md punt 5. De voorwaarde "geen zip uit main uploaden" blijft nodig. | feit | hoog |

## Punt 2: hook, tempo, leesbaarheid, regels: JA, met twee zwakke plekken
| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| 2a | Beeld 0,0 s: hoofd zweeft los boven de romp, kogel op de nek zichtbaar, groot woord HEAD?, stem "What holds her head on?". Echte nieuwsgierigheidshaak binnen 1 s, geen merknaam. | feit | hoog |
| 2b | Tempo: 7 stappen in 15 s, elke stap 2 tot 3 s, elke stap een nieuw beeld. Goed. | feit | hoog |
| 2c | Hoofdwoorden (HEAD?, SELECT, LIFT, BALL, SOCKET, RESET, PARTS): groot, wit met zwarte rand, midden in beeld, goed leesbaar op een telefoon. | feit | hoog |
| 2d | Toetsjes (G Z 36 Enter, Alt G) staan klein bovenin tegen de Blender-menubalk; op een telefoon net leesbaar, de Blender-interface eromheen is druk en piepklein. | feit | midden |
| 2e | Slot 12,1 tot 15,2 s: hele figuur in T-pose maar klein (ongeveer een derde van de hoogte), grijs, geen product, geen vervolgstap. Het zwakste beeld zit aan het eind. | feit | hoog |
| 2f | SOCKET-close-up (7,8 tot 10,2 s): hoofd van onderen, de kom is als holte nauwelijks te herkennen; je ziet vooral een rond vlak. | feit | midden |
| 2g | Geen AI-beeld (echte Blender-viewport), geen "we printed", geen "it clicks", geen "not print tested". Stem is ElevenLabs: vinkje Altered content verplicht (staat in short-neck.md). | feit | hoog |

## Punt 3: titel en beschrijving: JA
| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| 3a | Titel "What holds her head on? A ball joint in Blender" (47 tekens): zelfde vraag als de hook, onderwerp vooraan. Geen `<` of `>`. | feit | hoog |
| 3b | Droom staat er ("Your character, on your desk, in your hand."), maar pas in alinea 2; alinea 1 is techniek. Mag beter, geen blokkade. | feit | hoog |
| 3c | Eerlijk: "Results differ per model; a joint that does not fit is skipped, and the list tells you why", "Print the fit test strip first". Geen printclaim, geen hoek. Klopt met Superhive en met 1.2.30. | feit | hoog |
| 3d | Geen Gumroad-adres, geen persoonsgegevens, 5 hashtags. | feit | hoog |

## Punt 4: link en 30%-regel: JA, met voorwaarde
| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| 4a | `https://superhivemarket.com/products/click-joints-pro?utm_source=youtube&utm_medium=shorts&utm_campaign=superhive-xmas-30&utm_content=short-neck`: curl 200, geen omleiding, utm blijft staan. | feit | hoog |
| 4b | Nu (21 dec 12:50 NL) op de pagina `"on_sale":false`, `"price":1900`. Klopt: de actie begint pas 22 dec 00:00 NL. | feit | hoog |
| 4c | Regel "30% off on Superhive until Dec 26" alleen plaatsen tussen di 22 dec 00:00 NL en zo 27 dec 06:59 NL, en pas nadat curl op het moment van plaatsen `"on_sale":true` toont (recente commit: "wacht op zichtbare korting"). Daarbuiten de regel weglaten, zoals short-neck.md zegt. "until Dec 26" is gedateerd, dus na afloop niet misleidend. | feit | hoog |
| 4d | De link is in een Short-beschrijving niet klikbaar; alleen als vastgezette reactie of gerelateerde link telt hij. Staat goed in short-neck.md. | feit | hoog |

## Punt 5: zou ik als VRoid-maker doorklikken? Eerder niet
Het losse hoofd met de kogel trekt mij erin. Maar de Short eindigt op "Ten parts, all STL files. Enjoy." met een klein grijs figuurtje: als kijker denk ik dat het om gratis STL's van dit ene meisje gaat, niet dat er een add-on is die dit met MIJN personage doet. Ik zie nergens dat het gereedschap het doet, en het slot zegt niet wat ik nu moet doen. Wie toch op de vastgezette link tikt, landt op een add-on van $19 terwijl hij STL's verwachtte. De REGELS (Short, vorm) vragen een slot met de productnaam ("Click Joints Pro ..."); dat ontbreekt.

## Cijfers
| Vraag | Cijfer | Waarom |
|---|---|---|
| Hook | 8 | los hoofd plus vraag binnen 1 s, groot woord, geen merk |
| Eerlijkheid | 9 | niets wat 1.2.30 op deze avatar niet geeft; geen hoek, geen one click, geen printclaim |
| Verkoopkracht | 5 | geen slot, geen "jouw personage", "Enjoy" klinkt als gratis bestanden; zwakste beeld aan het eind |

Verkoopkracht onder 8 = akkoord nee (skill keuren).

## Moet (blokkeert)
1. Slot in beeld van 12,1 s tot het eind, zonder nieuwe stem: één groot tekstblok in dezelfde letter als de woorden, bijvoorbeeld "YOUR CHARACTER NEXT?" met eronder "Click Joints Pro, Blender" (tijdens de actie mag "30% off on Superhive" eronder). Productnaam in het slot mag (REGELS: slot van elke Short); in de hook niet. Liefst ook het figuur in het slot groter in beeld (inzoomen of bijsnijden), maar de tekst is de moet.
2. Bij plaatsen met de 30%-regel: eerst curl en `"on_sale":true` zien, met tijd uit `date`; anders de regel weglaten.

## Mag (later)
- Droomzin "Your character, on your desk, in your hand." naar regel 1 van de beschrijving.
- Toetsjes bovenin iets groter of lager, weg van de Blender-menubalk.
- SOCKET-beeld: een hoek waar de holte echt als kom te zien is.
- Bestandsnaam eindigt niet op `-geluid.mp4` (REGELS vraag 5); `geluid_check.py` erop draaien voor plaatsen.
- Recept vraagt 40 tot 60 s als les; deze is 15 s. Prima als korte haak, maar dan moet het slot het werk doen (zie moet 1).

Nakeuring: alleen moet 1 (contactblad van het nieuwe slot) en moet 2 bij plaatsen.

## Nakeuring, ma 21 dec 2026, Daan (alleen het nieuwe slot)
Wat ik keurde: `commercie/filmpjes/codex-vroid-af/vroid-neck-pro.mp4` en `vroid-neck-pro-xmas.mp4` (beide 1080 x 1920, 15,17 s, video en audio, ffprobe). Contactblad 11 tot 15,2 s, 2 beelden per seconde, plus los beeld op 14,5 s, zelf bekeken (scratchpad, buiten de repo).

| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| N1 | Slot staat in beeld van ±12 s tot het eind (±3 s), in beide versies: "YOUR CHARACTER / NEXT?" groot, wit met zwarte rand, daaronder "Click Joints Pro, Blender"; xmas-versie heeft er "30% off on Superhive" onder. | feit | hoog |
| N2 | Past in beeld: de brede regel "YOUR CHARACTER" loopt van ±4% tot ±96% van de breedte, niets afgesneden. Leesbaar op telefoonmaat (beeld op 540 breed bekeken). | feit | hoog |
| N3 | Zegt nu wat het product is en richt het op de kijker ("your character"); naam staat alleen in het slot, de hook blijft zonder merk. | feit | hoog |
| N4 | Tekst ligt over de romp van het figuur; het figuur blijft herkenbaar. Het woord PARTS staat er nog onder, iets druk maar niet storend. | feit | midden |
| N5 | De onderste slotregel ("30% off on Superhive", ±57% hoogte) eindigt rechts op ±86% van de breedte; de YouTube-knoppen rechts beginnen lager. Overlap niet verwacht. | vermoeden | midden |
| N6 | Droomzin "Your character, on your desk, in your hand." staat nu als regel 1 van de beschrijving in short-neck.md (r44). | feit | hoog |

Cijfers (beide versies): hook 8, eerlijkheid 9, verkoopkracht 8 (was 5: het slot vertelt nu wat je koopt en voor wie).

**vroid-neck-pro.mp4 (zonder korting): AKKOORD.** Te plaatsen zonder de 30%-regel in de beschrijving.
**vroid-neck-pro-xmas.mp4 (met 30%): AKKOORD, met voorwaarde.** Alleen plaatsen tussen di 22 dec 00:00 en zo 27 dec 06:59 NL, en pas nadat curl op de Superhive-pagina op dat moment `"on_sale":true` toont (tijd uit `date`). Geen on_sale:true: de versie zonder korting plaatsen. Niet als ingeplande Short ná de actie laten verschijnen.

Mag (later): figuur in het slot groter in beeld; PARTS in het slot weglaten. Vinkje Altered content blijft verplicht.

## Keuring klikroute, ma 21 dec 2026, Daan
Wat ik keurde: de gecorrigeerde beschrijving in `organisatie/codex/team/rollen-2112/short-neck.md` (blok "Klikroute") en `commercie/plaatsrij/2026-12-21-short-neck-pro.md`. Met curl, browser-UA.

| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| K1 | Kanaalkop @Dortusapps: curl 200; de HTML bevat 2 keer `redirect?event=channel_header ... q=https%3A%2F%2Fdortus.com%2Fyt%2F`. De klikbare kanaallink naar dortus.com/yt bestaat. | feit | hoog |
| K2 | dortus.com/yt: curl 200, eindigt op `https://dortus.com/yt/`, titel "Click Joints Pro for Blender: rig to printable figure", "$19 once, all Pro 1.x updates included", twee koopknoppen naar Gumroad Pro met `utm_source=youtube&utm_medium=short` (utm_content pagina en kassa). Gumroad-productpagina curl 200. | feit | hoog |
| K3 | Beschrijving heeft geen klikclaim: geen "link below", "tap", "click the link", "in bio" (grep op de tekst). Alleen over te typen adressen: "dortus.com/yt" en "search \"Click Joints Pro\" on superhivemarket.com". Geen `<` of `>`, geen Gumroad-adres in de tekst. | feit | hoog |
| K4 | De 30%-regel staat alleen in de xmas-variant en is gebonden aan `"on_sale":true` bij plaatsen (plaatsrij en short-neck.md zeggen het allebei, met controlecommando). Zonder actie valt de regel weg en blijft "More about Click Joints Pro: dortus.com/yt". | feit | hoog |
| K5 | Wie tijdens de actie via dortus.com/yt koopt, betaalt $19 op Gumroad; de 30% geldt alleen op Superhive. De tekst zegt dat ook zo ("30% off on Superhive"), dus niet misleidend; wel een gemiste korting voor wie de kanaallink neemt. | feit | hoog |
| K6 | Zoekroute op Superhive niet bevestigd: twee gegokte zoekadressen gaven 500. De productpagina zelf (`superhivemarket.com/products/click-joints-pro`) gaf eerder 200. | vermoeden | laag |

**Akkoord: AKKOORD** voor de klikroute, beide versies. De xmas-versie blijft gebonden aan `"on_sale":true` bij plaatsen.

Mag (later): in de 30%-regel het korte adres `superhivemarket.com/products/click-joints-pro` noemen in plaats van "search ..." (zeker vindbaar, K6). Op dortus.com/yt tijdens de actie een regel "30% off on Superhive until Dec 26" bij de knoppen, zodat kijkers via de kanaalkop de korting niet missen (K5).

Aanvulling hoofdchat 21 dec 13:16 NL: de curl-controle met browser-user-agent uit moet 2 en punt 4c wordt niet gebruikt (Cloudflare-blokkade omzeilen doen we niet). Geldige controle: korting zichtbaar in een gewone browser (Claude in Chrome of Roep), zie short-neck.md.

## Keuring A2-correctie, ma 21 dec 2026, Daan
Wat ik keurde: `organisatie/codex/team/rollen-2112/short-neck.md` r48 (nieuwe slotzin), het blok "Studio-voorwaarde" onder de xmas-regel, de slottekst van `vroid-neck-pro-xmas.mp4` (eerder zelf bekeken, contactblad 11 tot 15,2 s) en r106. Naast `claimlijst.md` A2, A5 en `kerst-beide.md`. Niets gedownload.

| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| A1 | r48 "Results vary by model: some joints may be skipped, so check every joint before you print." Belooft geen melding meer; dat is de A2-correctie. Claimlijst A2 en A5 geven als zin "... before you print, even if you see no warning." Zonder die laatste woorden staat er niets onwaars (zelfde als de live from-blender-sectie, claimlijst A5). | feit | hoog |
| A2 | De hoofdregel staat nu met het productadres (`superhivemarket.com/products/click-joints-pro`, eerder curl 200). De nieuwe Studio-regel zegt weer `search "Click Joints Pro" on superhivemarket.com`, terwijl die zoekroute niet bevestigd is (twee gegokte zoekadressen gaven 500, keuring klikroute K6). Twee routes voor hetzelfde is slordig, en de ene is niet nagekeken. | feit | hoog |
| A3 | Slot "Click Joints Pro, Blender / 30% off on Superhive". Op Superhive is Click Joints Pro één product: de getoonde prijs is Personal ($19, tijdens de actie $13.30, `"price":1330`), Studio is een licentiekeuze op dezelfde pagina. Staat het product daar als on_sale met de lagere prijs, dan klopt "Click Joints Pro, 30% off on Superhive" voor wat de kijker als eerste ziet en koopt. Het slot noemt Studio niet en belooft geen "alles 30%". De beschrijving maakt het precies ("Pro Personal is 30% off") als Studio $49 blijft. Niet te veel beloofd. | feit (pagina-opbouw), oordeel | midden |
| A4 | r106 (Bijvangst) noemt de Superhive-zin "A skipped joint tells you why" als juist ("klopt voor de verkochte 1.2.30"). Dat is precies de verboden A2-claim (claimlijst A2: niet-herkende botten komen nooit in Skipped:, Cat Pilot 1.2.30 zonder melding). Het bestand is de bron voor Roep en de hoofdchat; zo'n zin wordt makkelijk overgenomen. | feit | hoog |

## Besluit over de xmas-video
`vroid-neck-pro-xmas.mp4` mag **altijd tijdens de actie** (22 dec 00:00 tot 27 dec 06:59 NL), ook als Studio op $49 blijft. Voorwaarde blijft: korting zichtbaar op de Superhive-productpagina bij plaatsen (`"on_sale":true`, prijs $13.30), tijd met `date`. Staat Studio niet lager, dan in de beschrijving de Personal-regel.

## Moet (klein, letterlijk)
1. Studio-regel gelijk aan de hoofdregel: `Pro Personal is 30% off on Superhive until Dec 26: superhivemarket.com/products/click-joints-pro`. Ook in de uitleg onder "Wat dat betekent voor de tekst" de "zoekroute" vervangen door het productadres.
2. r106: de zin "A skipped joint tells you why" niet meer als juist noemen. Bijvoorbeeld: "Let op: 'A skipped joint tells you why' op Superhive is de verboden A2-claim (claimlijst.md); niet overnemen." Verder hoeft de Bijvangst niet te veranderen.

## Mag
- r48 aanvullen met ", even if you see no warning" (letterlijk claimlijst A2 en A5).

**Akkoord: NIET AKKOORD** in de huidige vorm. Met moet 1 en 2 letterlijk zoals hierboven: AKKOORD, zonder nakeuring (een grep op "search \"Click Joints Pro\"" en op "tells you why" in short-neck.md volstaat; allebei leeg, of het tweede alleen in de nieuwe waarschuwing).
