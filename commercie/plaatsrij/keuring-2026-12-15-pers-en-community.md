# Keuring pers en community Click Joints Pro, ma 14 dec 2026, aparte keurder (agent)
Wat ik keurde: `commercie/plaatsrij/2026-12-15-pers-en-community.md` (P1 tot P5, R1 tot R5), beeld `2026-12-15-pers-en-community/blendernation-beeld.jpg` (bekeken met Read), video `2026-12-14-demo-pro/demo-pro-16x9.mp4` (contactblad van 15 frames met ffmpeg, bekeken met Read).
Akkoord: **ja** (na nakeuring 14 dec, zie onderaan; eerste keuring was nee)

Alle bronnen hieronder zijn met curl of de Arctic Shift-API gelezen op 14 dec, tenzij anders vermeld.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | **P2 80.lv: de reden klopt niet.** De kaart zegt dat de mail van 24 nov over de gratis versie met losse gewrichten ging en dat "een heel figuur uit een rig" toen nog niet bestond. De gekeurde 80.lv-tekst van 24 nov (git, `commercie/verspreiden/2026-11-23-80lv.md` voor het opruimen) ging juist over Click Joints Pro 1.1: "turns a rigged character into printable parts that move. Pick the rigged figure and press one button", met de video "One click, rig to 10 printable parts" en als bijlage een schermbeeld van het figuur uit de rig. Die mail ging 3 keer naar de Head of Content (geplaatst.md regel 54), en regel 40 legt vast: "Geen tweede mail als ze niet reageren". De vervolgmail brengt dus hetzelfde nieuws voor de vierde keer; alleen het artikel van Digital Production is nieuw. Dat is precies de reden waarom de kaart CG Channel overslaat. | Feit | hoog | git show c603ea7ff^:commercie/verspreiden/2026-11-23-80lv.md, geplaatst.md regels 40 en 54 |
| A2 | **P3 BlenderNation: de geschiedenis is onvolledig en klopt niet.** (a) Op hun site staat één bericht over Click Joints, dat van 9 dec (0.1.4); een bericht van 18 nov vind ik niet (blendernation.com/?s=click+joints en de lijst Add-ons). (b) De kaart noemt geplaatst.md regel 112 als bron, maar zegt niet wat daar staat: op **27 nov** is al een **betaald bericht over Click Joints Pro** ingestuurd (ja Thijs). Bart van BlenderNation antwoordde 28 nov: EUR 25 of Patreon, **of maak het affiliate, dan staan we gratis op friends.blendernation.com** (`commercie/outreach/antwoorden.md` regel 2). Dat bericht is nooit verschenen. Een nieuw formulier over hetzelfde product is dan een dubbele inzending; de juiste weg is antwoorden in de draad met Bart. Ook de gratis affiliate-route ontbreekt, terwijl affiliate deel van het masterplan is. (c) De gekeurde kaart van 11 dec (`2026-12-11-pers.md` regel 17) zei over BlenderNation: "een derde nu is te snel. Pas weer bij v1.3." Deze kaart gaat daar zonder uitleg tegenin. | Feit | hoog | curl blendernation.com/?s=click+joints; geplaatst.md regel 112; antwoorden.md regel 2 |
| A3 | **R1 r/blender: "now" is misleidend.** De tekst zegt: "In November I showed the free version here ... The paid version now does a whole character at once." Thijs plaatste op 27 nov al op r/blender "Rigged your character already? Click Joints Pro turns the rig into printable parts ..." (https://redd.it/1y6ru5o , flair Paid Product/Service Promotion, 0 punten, 2 reacties), met Figure from rig, Rigify/Mixamo/VRoid-namen, fit test en de rest. Lezers die die post zagen, of die de geschiedenis van het account openen (dat doen Redditors bij promo), zien dat dit geen nieuwe functie is. Wat echt nieuw is sinds 27 nov: de demo op een VRoid-avatar (9 van 9 gewrichten), dunne kleding zoals rokken blijft in de delen (1.2.25), een FBX-figuur krijgt de juiste maat (1.2.27). | Feit | hoog | Arctic Shift posts/ids 1y6ru5o en 1xxy52p |
| A4 | **R2 r/vtubers belooft meer dan getest is.** "It works with VRoid avatars, and VRChat avatars when they use standard humanoid bone names." Gumroad zegt zelf: CATS- en Unity-namen "tested on our own test figure, not yet on an avatar bought from BOOTH", en "Results differ per model" (op het eigen Mixamo-model van een koper alleen de twee ellebogen). De perskit zegt het voorzichtiger: "reads ... bone names". Regel 5: beloof niet meer dan getest is. | Feit | hoog | Gumroad .json, perskit |
| A5 | **P1 PANORA: Studio-prijs klopt niet.** "商用ライセンス付きのStudio版は¥7,800です" staat direct na "Pro版はBOOTHで¥3,000" en leest dus als: Studio te koop op BOOTH voor ¥7.800. Op BOOTH heeft item 9296907 één variant van ¥3,000; de BOOTH-tekst zelf zegt "Studio（$49・商用利用、Gumroadで購入）". Er is nergens een Studio voor ¥7.800 te koop. (De ¥7.800 komt uit de perskit, die hier verouderd of fout is.) | Feit | hoog | curl dortus.booth.pm/items/9296907.json (variaties en beschrijving), dortus.booth.pm/items |
| A6 | PANORA-route klopt: panora.tokyo/newsad noemt als enige mailadres info@panora.tokyo (Cloudflare-adres ontsleuteld, zelf nagerekend), vraagt om nieuws als "新商品をリリースする" en "ソフトを大幅アップデートする", plaatsen is gratis, en "公式ページやTwitterの告知などのリンクを送っていただくだけでも、こちらで記事化いたします". Ze schrijven zelf "読者からの「タレコミ」もお待ちしております", dus het woord タレコミ is hun eigen woord. | Feit | hoog | curl panora.tokyo/newsad |
| A7 | CG Channel en MoguLive overslaan is terecht: CG Channel kreeg mails op 20 nov, 26 nov en 12 dec (regels 24, 68, 633), MoguLive een formulier op 12 dec 02:39 met dezelfde haak (regel 602). Een vierde mail met hetzelfde nieuws is spam. | Feit | hoog | grep geplaatst.md |
| A8 | Productbeweringen in P1, P3, R1 en R2 kloppen verder met de bronnen: hinges met eindstop bij ellebogen en knieën, ball joints bij schouders en nek, een gewricht per heup (Gumroad: ball joint of hinge), bereik in graden, STL of 3MF per deel, rok krijgt dikte (1.2.25, ±0,75 mm), gewricht dat niet past wordt overgeslagen, fit test, Pro $19, Studio $49 (Gumroad .json 1900 en 4900), 1.2.27, Blender 4.2 of nieuwer, gratis 0.1.12 met **1014 downloads** (extensions.blender.org), "No Blender experience needed" (perskit). Knie 0 tot 135° staat in de video (frames) en in het beeld. dortus.com/avatar/ en /ja/avatar/ geven 200, Digital Production-artikel 200, YouTube oembed 200. | Feit | hoog | curl, frames |
| A9 | De Reddit-regels zijn juist geciteerd: r/blender "No Deception ... Non-free Product/Service flair ... If there is anything in your post that you did not make, you need to make it clear", geen AI-regel; r/vtubers "No VTuber AI Images, Videos or Models", 1 video per 8 uur, titel Engels, "Low Effort Posts"; r/VRoid "Only one VRoid ad per week", "MUST be related to VRoid directly", "Absolutely NO AI. None."; r/3Dprinting "Less than 10% self-promotion". BlendCap (423 punten, 39 reacties) en Palette Grid (188, 6) met flair "Paid Product/Service Promotion" kloppen. | Feit | hoog | Arctic Shift subreddits/rules en posts/ids |
| A10 | BlenderNation-formulier juist geciteerd: EUR 25 per eenmalige commerciële post, "clean images without any text or logo overlays", video als losse URL-regel. | Feit | hoog | curl blendernation.com/submit-news/ |
| A11 | **Het BlenderNation-beeld heeft de verkeerde maat.** Hun formulier toont een "safe area"-plaatje (BN-Safe-Area.png, zelf bekeken): beeld 1456x672, op de voorpagina de middelste 1275 px. Ons beeld is 1120x940 (staand-achtig). Bij uitsnijden naar 1456:672 vallen hoofd en voeten van het figuur weg. Op 27 nov deden we het wel goed (1456x672, regel 112). | Feit | hoog | BN-Safe-Area.png met Read, maat beeld |
| A12 | De opdracht vroeg ook om Japans voor MoguLive en om inhaken op Digital Production: MoguLive is terecht overgeslagen (A7), Digital Production zit in elke tekst. Opdracht verder gedekt. | Feit | hoog | kaart |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen bewering dat wij printten of dat het klikt, geen "not print tested", geen v1.3-functies, geen AI in titels. R4 vraagt expliciet om een klantfoto met schriftelijk ja. Goed. | Feit | hoog | regel 5 |
| B2 | A4 (VRChat-avatars "works") en A5 (¥7.800) zijn beweringen die niet kloppen of niet getest zijn. | Feit | hoog | regel 5 |
| B3 | A3: "now" in R1 wekt een vals beeld van nieuwheid. | Feit | hoog | regel 5 |
| B4 | Persoonsgegevens: alleen thijs@dortus.com (zakelijk) en info@panora.tokyo (redactie-adres van een bedrijf). Het adres van de Head of Content van 80.lv staat er terecht niet in. `check.py` op het bestand: "Controle openbare repo: OK". | Feit | hoog | regel 2 |
| B5 | Regel 1 staat goed bij P3 (EUR 25 alleen na ja van Thijs). Maar Thijs zei op 27 nov al ja op EUR 25 voor een Pro-post die nooit verscheen (A2); het is mogelijk dat er nog een rekening of betaalvraag open staat. Dat moet vóór een nieuwe vraag aan Thijs uitgezocht zijn, anders betaalt hij misschien twee keer. | Vermoeden | midden | regel 1 |
| B6 | Cijfers hebben GEZIEN, DERDEN of GOK. De verwachtingen (R1 10 tot 100 punten) staan als GOK. Goed. | Feit | hoog | regel 5 |
| B7 | Eigen utm_source per plek: pers-panora, pers-80lv, pers-blendernation, reddit-blender-demo, reddit-vtubers, later reddit-vroid en reddit-3dprinting. PANORA-links naar dortus.com hebben utm; de link naar Digital Production en YouTube niet (hoeft niet). Goed. | Feit | hoog | meten |
| B8 | Het AI-antwoord voor Reddit is eerlijk en klopt (CI groen in 4.2.23, 5.2.3, 5.3.0, geplaatst.md regel 658). R3 (modmail) en R5 (geen draad op Blender Artists) volgen de regel van 16 nov. Goed. | Feit | hoog | regel 5 |
| B9 | Geen gedachtestreepjes, Nederlands in de kaart, Engels en Japans waar het moet. | Feit | hoog | regel 8 |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | R1 "What it doesn't do:" wordt gevolgd door dingen die het wél doet (overslaan, dikte geven, fit test). Leest verwarrend. | "Limits:" of "Honest limits:" en dan echte grenzen: werkt best vanaf ±25 cm, slanke anime-armen hebben die maat nodig voor een hinge, heupen worden overgeslagen als de benen elkaar raken. | klein |
| C2 | R1 mist wat BlendCap sterk maakt: wat is er nieuw sinds de vorige post, en "free update for anyone who already has it". | Begin met de echte nieuwigheid (VRoid-avatar 9 van 9, rok blijft, FBX-maat goed) en zeg dat bestaande kopers het gratis krijgen. | klein |
| C3 | De video (gekeurd 14 dec) besteedt de laatste ±10 s aan een bestandsvenster. Voor Reddit, waar mensen na 3 seconden doorscrollen, is het sterkste beeld (knie buigt en stopt) al rond 10 tot 18 s. | Kan: een Reddit-snit die eindigt na de knie, of het STL-deel korter. Geen blokkade. | midden |
| C4 | BlenderNation-beeld: grijs model, delen nog niet uit elkaar, en bijna de helft van het beeld is het paneel met knoppen van de gratis stappen ("Place joint", "Load sample character"). Voor een Pro-bericht vertelt het niet wat Pro doet. | Een frame uit "One click: Figure from rig" of het moment van de knie op 135° (dat is het spannendste beeld), op 1456x672 met figuur en het label "Left knee 0-135°" in de middelste 1275 px. | klein |
| C5 | PANORA: "「Figure from rig」をワンクリックすると" is begrijpelijk maar iets houterig. | "「Figure from rig」ボタンを押すだけで". | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste? | 6 | PANORA-mail is netjes (8 na de prijsfix). BlenderNation-tekst volgt hun vorm goed (zoals https://www.blendernation.com/2026/12/07/smartundo-undo-only-whats-selected/ : "X is a Blender add-on that ...", getallen, grens, prijzen, Links), maar het beeld heeft de verkeerde maat en toont het gratis paneel. R1 haalt het niet bij BlendCap (https://redd.it/1y7mx07): die zegt precies wat nieuw is en dat het een gratis update is; R1 verkoopt oud nieuws als nieuw. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 7 | R2 (VTuber-hoek, "Your VTuber model as a poseable figure on your desk", echte vraag aan de lezer) zou ik openen. R1 op r/blender, waar de vorige Pro-post 0 punten en "vibecoded slop" kreeg, roept met "now" juist de vraag op wat er sinds 27 nov veranderd is. |
| Zou Thijs er trots op zijn? | 6 | Niet op een vierde mail aan 80.lv met hetzelfde nieuws, en niet op een tweede BlenderNation-inzending terwijl Bart al antwoordde en een gratis route aanbood. |

Cijfers onder 8, dus **Akkoord: nee**.

## Moet (blokkeert akkoord)
1. **P2 80.lv schrappen** tot v1.3 (A1). Dezelfde reden als bij CG Channel: zij kregen het Pro-figuur-uit-rig al op 24 nov, drie keer, en geplaatst.md zegt "Geen tweede mail als ze niet reageren". Wil de kaart toch iets, dan alleen na een expliciet ja van Thijs met die feiten erbij, niet als "nieuw".
2. **P3 BlenderNation herzien** (A2, B5): de tabel "Wat al gedaan is" verbeteren (één bericht op hun site, 9 dec; 27 nov betaalde Pro-inzending, antwoord Bart 28 nov met EUR 25 of gratis affiliate op friends.blendernation.com). Geen nieuw formulier; in plaats daarvan een kort antwoord in de draad met Bart klaarzetten, en Thijs de keuze geven tussen (a) EUR 25 voor die inzending met de nieuwe tekst en (b) de gratis affiliate-route. Uitleggen waarom dit afwijkt van "pas weer bij v1.3" (kaart 11 dec), of het besluit volgen.
3. **P3 beeld op 1456x672** met figuur in de middelste 1275 px, en liefst een frame dat Pro laat zien (Figure from rig of de knie op 135°) in plaats van het gratis paneel (A11, C4).
4. **R1 eerlijk maken** (A3): niet "now does" alsof het nieuw is. Noem de post van 27 nov of laat het verwijzen weg, en zet de echte nieuwigheid voorop (VRoid-avatar 9 van 9, kleding blijft, FBX-maat goed, gratis update voor bestaande kopers). "What it doesn't do" vervangen door echte grenzen (C1).
5. **R2 niet meer beloven dan getest** (A4): bijvoorbeeld "It reads VRoid bone names (all 9 joints on VRoid's sample avatar) and the CATS or Unity humanoid names many VRChat avatars use. Results differ per model, and a joint that doesn't fit is skipped with a reason." Zelfde check op de R3-tekst die van R2 afgeleid wordt.
6. **P1 PANORA Studio-prijs** (A5): "商用ライセンス付きのStudio版は49ドル（Gumroad）です" in plaats van ¥7,800. Nederlandse vertaling eronder ook aanpassen.

## Kan (mag later)
1. Perskit bijwerken: Studio is op BOOTH niet te koop voor ¥7.800 (zegt de perskit wel), plus 1.2.27, 0.1.12, 1014 downloads en de demo (de kaart noemt dit al als kan-punt voor de site-agent).
2. PANORA: "ボタンを押すだけで" (C5). Japans is verder natuurlijk en beleefd (御中, と申します, どうぞよろしくお願いいたします), toon past bij een tip.
3. R1 eerste reactie: "Blender 4.2 or newer, best in 4.5 or newer" zoals op Gumroad.
4. Reddit-snit van de demo zonder lang bestandsvenster aan het eind (C3).
5. R2: overweeg `demo-pro-9x16.mp4` niet; r/vtubers toont liggend prima, en de 16x9 heeft de knie groter in beeld. Alleen als het formulier staand afdwingt.

Nakeuring: alleen moet-punten 1 tot 6.

## Nakeuring (ma 14 dec 2026, zelfde keurder, alleen moet-punten 1 tot 6)
Gekeurd: de kaart zoals die nu op schijf staat (kopje "Keuring verwerkt") en `2026-12-15-pers-en-community/blendernation-1456x672.jpg` (bekeken met Read).

| # | Moet-punt | Opgelost | Waarom |
|---|---|---|---|
| 1 | P2 80.lv schrappen | ja | P2 is "niet mailen, pas bij v1.3", met de juiste geschiedenis (Pro-pitch 24 nov, 3 keer, "geen tweede mail"). Niet meer in de meting. |
| 2 | P3 BlenderNation herzien | ja | Tabel klopt nu (27 nov ingestuurd, antwoord 28 nov met EUR 25 of affiliate, nooit verschenen; 0.1.4 op 9 dec). Geen nieuw formulier maar antwoord in de draad; eerst Gmail nakijken op een open rekening; vraag aan Thijs A/B/C met regel 1; bij affiliate eerst voorwaarden lezen en keuren; uitleg tegenover de kaart van 11 dec is redelijk (afmaken van een inzending waar de redactie zelf om een keuze vroeg). De naam Bart is openbaar als oprichter, geen adres in de repo. |
| 3 | Beeld 1456x672 met Pro-moment | ja | 1456x672 (nagemeten). Knie gebogen met het eigen label van de add-on "Left knee 0–135°" en de buigboog, binnen de middelste 1275 px; geen tekst of logo erover gelegd. |
| 4 | R1 eerlijk | ja | Verwijst nu naar de paid-post van "a few weeks ago" en noemt alleen wat sindsdien nieuw is: VRoid 9 van 9 (eerst gezien 11 dec, geplaatst.md regel 533, dus na 27 nov), rok krijgt dikte (1.2.25), FBX-maat (1.2.27), gratis updates. Echte grenzen: "results differ per model", Mixamo-testfiguur 7 van 9 (Gumroad), fit test. |
| 5 | R2 niet meer beloven dan getest | ja | "VRChat avatars with standard humanoid bone names should work too, but so far we've only tested that on our own test figure, so results differ per model." Klopt met Gumroad. R3 volgt R2. |
| 6 | P1 Studio-prijs | ja | "商用ライセンス付きのStudio版は49ドル（Gumroad）です". Klopt met BOOTH-tekst en Gumroad. |

check.py op de kaart: "Controle openbare repo: OK".

Deel C na verwerking: 8 / 8 / 8. PANORA en de r/vtubers-post zijn sterk en eerlijk; R1 volgt nu de vorm van BlendCap (update, wat nieuw is, gratis voor kopers); het BlenderNation-beeld toont nu wat Pro doet.

Kan (nieuw, blokkeert niet):
- Het beeld snijdt het hoofd boven de ogen af; een paar pixels hoger uitsnijden zou het gezicht heel laten.
- Het BlenderNation-antwoord aan Bart moet nog de nieuwe tekst en het beeld als bijlage meekrijgen; controleer bij versturen dat beide erbij zitten.
- De oude kan-punten blijven staan (perskit bijwerken, Reddit-snit).

**Akkoord: ja.**
