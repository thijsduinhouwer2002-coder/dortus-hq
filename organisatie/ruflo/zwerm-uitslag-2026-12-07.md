# Uitslag Ruflo-zwerm, ma 7 dec 2026 (hive-1796665225354)

Opdracht: `organisatie/ruflo/zwerm-opdracht.md`. Vijf werkers, elk een eigen hoek. Alleen gelezen: niets gecommit, niets naar buiten. Bevindingen per hoek: Ruflo-geheugen, namespace `zwerm-2026-12-07`.

**Eerlijk:** de Ruflo-werkers zijn alleen registraties en kunnen niets lezen. Het leeswerk deden vijf Claude-subagents, één per hoek. De koningin bracht de stemmen uit namens elke werker, op basis van diens rapport; zonder standpunt telde dat als onthouden.

**Kern in één zin:** het probleem is niet te weinig werk of bereik, maar geen bewijs dat het product werkt (geen echte print, 0 beoordelingen), een koers die sneller draait dan je kunt meten, en een ploeg die vooral zichzelf bezighoudt.

## Per hoek de 3 belangrijkste bevindingen

### 1. Werkwijze
1. **Veel bedrijvigheid, bijna geen geld.** 4.120 commits sinds 20 nov, 151 op 7 dec (GEZIEN, `git rev-list --count`). Daar staan 3 betaalde verkopen voor ongeveer $38 tegenover, de laatste op do 3 dec (GEZIEN, `organisatie/meten/stand.md`). De ruismeter (63% product) telt mailbundels en keurregels mee: hij meet bezigheid, geen verkoop.
2. **Keuren is de grootste bezigheid.** Van de issues #796 tot #1095 zijn er 186 van de 300 een Keur-issue (62%) (GEZIEN, GitHub-API). Mails worden per stuk en per zin gekeurd, met nakeuringen (GEZIEN, `berichten/hoofdchat.md`, B1 tot B21).
3. **Klaar is nog niet live.** Alles moet via de hoofdchat naar buiten: `berichten/hoofdchat.md` heeft ongeveer 90 regels "klaar om te" (GEZIEN). De gids dortus.com/avatar/gids/vrchat-avatar-figure/ staat sinds 12:59 klaar en geeft om 18:00 nog 404 (GEZIEN, curl). Ruflo staat aan voor iedereen, terwijl onze eigen proef zegt dat het niet hielp en ongeveer 9.500 tokens per start kost (GEZIEN, `organisatie/proeven/ruflo-2026-12-07.md`).

### 2. Strategie en ideeën
1. **Het geld staat niet in verhouding tot het werk.** In 16 dagen $38,22 bruto (GEZIEN, `organisatie/meten/verkopen.csv`, `verkopen-superhive.csv`). Doorgetrokken is dat ongeveer $72 per maand (GOK).
2. **De trechter lekt op elke stap.** Van Short naar site gaat 0,26% (GEZIEN, `organisatie/meten/wat-werkt.md`). De Japanse VRoid-Short haalt 4,1%, de Engelse avatar-Short 0,45% (GEZIEN, idem). Van site naar klik: 285 bezoeken gaven 5 kliks op kopen en 0 verkopen via de site (GEZIEN). Van gratis naar Pro: 734 gratis downloads en 3 betaald, 0,4% (GEZIEN, uitgerekend). Hoeveel bezoek van eigen agents komt, is onbekend (Gumroad: 232 van 335 weergaven "Direct", GEZIEN, besluit 4 dec 12:55), dus ook de echte conversie.
3. **€1.000 per maand haal je niet met meer van hetzelfde.** Dat is ongeveer 62 verkopen van $19, of 92 tegen de $12,70 die gemiddeld echt binnenkwam: 11 tot 16 keer het huidige aantal (GOK, koers en gemiddelde uitgerekend). Bij 0,4% van gratis naar Pro zijn 15.000 tot 23.000 gratis downloads per maand nodig; nu zijn het er ongeveer 1.000 (GOK).

### 3. Click Joints Pro en de avatar-lijn
1. **Mensen kopen niet omdat ze het niet vertrouwen; bezoek is er wel.** Het bezoek groeide 3,6 keer en dat gaf 0 verkopen via de site (GEZIEN, `wat-werkt.md`). Gumroad Pro heeft 0 beoordelingen (GEZIEN, curl). Nergens staat een foto van een echt geprinte figuur. /avatar/ zegt zelf eerlijk dat een rok kan verdwijnen en dat gewrichten soms worden overgeslagen (GEZIEN, curl).
2. **De avatar-lijn mikt op de verkeerde koper.** /avatar/ vraagt een VRoid-gebruiker om Blender te installeren, .vrm te hernoemen naar .glb, Bone Dir in te stellen en het model te schalen (GEZIEN, curl). Zulke mensen willen een figuur, geen add-on. pixivFACTORY verkocht kant-en-klare VRoid-figuren, 9.900 yen voor 10 cm (DERDEN, https://soranews24.com/2021/03/15/want-to-design-your-own-anime-figure-and-have-it-shipped-to-you-cool-program-lets-you-do-just-that/). De grootte van de markt is onzeker: VRoid had 1,5 miljoen downloads in 2021 (DERDEN, https://www.itmedia.co.jp/news/article/2105/31/1210531032/), maar op Steam spelen nu enkele honderden mensen tegelijk (DERDEN, https://steambase.io/games/vroid-studio).
3. **Er komen concurrenten bij, en wij zijn versnipperd.** Pose to Print ($24) noemt VRoid en VRM bij naam en zegt getest te zijn op 10 figuren (GEZIEN, curl https://superhivemarket.com/products/pose-to-print). Verder zijn er Cleave ($23), JointLab ($65), NB Figure Joints ($25) en SlicerJoint Pro ($20) (rapport werker, niet nagekeken). Alleen wij hebben de eindstop uit de rig, de buighoek vóór het printen en de proefstrip; toch gaat de tijd naar teksten voor meer dan 10 winkels en bijna dagelijks een nieuwe versie.

### 4. Click Cuts en de gratis webtools
1. **Een gratis browsertool kan meer dan onze webtool, en bijna alles wat Click Cuts voor $19 doet.** ModelSplitter.com is gratis, draait in de browser, maakt zelfgetekende naden, rekent sneden uit op je bedmaat en plaatst pennen en gaten (DERDEN, https://modelsplitter.com en https://all3dp.com/1/new-model-splitter-tested-easier-faster-than-your-slicer-plus-its-free/). Bambu Studio, OrcaSlicer en PrusaSlicer snijden ook met verbinders (DERDEN, links in `producten/blender-splitser/concurrentie.md`). Onze webtool snijdt "straight across the longest side" (GEZIEN, curl dortus.com/tools/split/).
2. **Het verdienmodel bestaat, maar wij gebruiken het niet.** ModelSplitter heeft een gratis Lite en een Pro voor £49; LuBan kost $25 per maand of $625 levenslang; Split3r €30 eenmalig (DERDEN, https://www.fabbaloo.com/news/split3r-launches-as-low-cost-alternative-to-luban-for-large-scale-3d-printing). Onze webtool heeft één link naar Gumroad, geen veld voor een mailadres en geen betaalde stap (GEZIEN, curl).
3. **Snijders in Blender verkopen wel, alleen die van ons niet.** Click Cuts heeft 0 verkopen en de pagina krijgt 0 tot 9 bezoeken per dag (GEZIEN, `stand.md`). CatPin haalde 2.042 verkopen op Gumroad in 4 maanden, met veel Shorts per dag (GEZIEN 23 nov, `concurrentie.md`).

### 5. Advocaat van de duivel
1. **Oordeel: nu een dure hobby in de vorm van een bedrijf.** Ongeveer 15 agents draaien elk uur, plus de hoofdchat (GEZIEN, `bord.md`, besluiten), op een Max-abonnement (GEZIEN, besluit 7 nov in het archief) van ongeveer $200 per maand (GOK, prijs niet nagekeken). Daartegenover staat $38 omzet.
2. **De grootste denkfout: het probleem zien als te weinig werkkracht, terwijl het om vraag en bewijs gaat.** Het antwoord op 0 verkopen is steeds een nieuwe laag (managers, Controleur, Ruflo, motor, deze zwerm). Maar het eigen plan zegt dat alles vastloopt op "geen echte print" (GEZIEN, `organisatie/plannen/strategie-2026-12.md`). Een printer kost €267 (DERDEN volgens `HANDOFF.md`), ongeveer één maand agents.
3. **De koers draait sneller dan je kunt meten.** Op 7 dec vallen 7 tot 9 besluiten over de werkwijze (GEZIEN, `organisatie/besluiten.md` regels 88 tot 98). De weekzet avatar (deadline 8 dec, betaald 0) werd om 14:26 ingehaald door de webtool als nieuwe zet.

## De 5 veranderingen waar de zwerm het over eens is

Stemming via Ruflo-consensus (byzantine, 4 van 5 nodig).

### 1. Echte print als bewijs (aangenomen, 4 voor, 0 tegen; 1 onthouden)
- **Wat:** Thijs koopt de printer (advies staat al in `HANDOFF.md`) en print de proefstrip en één figuur. Daarnaast vragen we 5 tot 10 printers met een gratis code hun print onder hun eigen naam te delen. Die foto's worden het hoofdbeeld, met naam erbij. Wij beweren nergens dat wij printten, tot het echt zo is.
- **Waarom:** het eigen plan noemt "geen echte print" als blokkade, en vier hoeken zien vertrouwen als het lek.
- **Verwachte winst:** GOK; alles wordt geloofwaardig en we weten of het klikt.
- **Moeite:** ongeveer €267 (DERDEN) en een paar avonden van Thijs. Geld uitgeven vraagt zijn ja.
- **Risico:** de klik werkt niet; beter nu weten dan over een maand.
- **Maat:** binnen 7 dagen een foto of film van een gewricht dat klikt.

### 2. Kleinere ploeg en 14 dagen een vaste koers (aangenomen, 4 voor, 0 tegen)
- **Wat:** terug naar 4 of 5 agents (bijvoorbeeld Bram, één maker voor Shorts en beelden, Productbouwer of Webtool, één keurder, en de Meter of de hoofdchat). Tot 21 dec geen nieuwe agents, sporen, managers of lagen. Ruflo uit, tenzij een proef laat zien dat het geld oplevert.
- **Waarom:** plaatsen is de flessenhals en meer makers maken alleen de stapel groter. Een koers die elke paar uur draait, kun je niet meten.
- **Verwachte winst:** ongeveer 60 tot 70% minder verbruik (GOK) en uitslagen die je kunt lezen.
- **Moeite:** laag.
- **Risico:** minder Shorts; houd daarom de maker van Shorts, de enige echte trekker.
- **Maat:** het aantal agents dat elk uur draait is 5 of minder, en tot 21 dec geen nieuw besluit over de werkwijze.

### 3. Meten wat telt (aangenomen, 4 voor, 0 tegen)
- **Wat:** eigen bezoek uit de cijfers halen. Agents bezoeken de sites niet meer met een browser, of filteren zichzelf eruit in Amami. Elke week alleen kijken naar geld, en naar kliks en verkopen per utm. Commits en de ruismeter tellen niet meer als maat.
- **Waarom:** met agents in de bezoekcijfers is elke proef onleesbaar. Gumroad had 232 van de 335 weergaven als "Direct" (GEZIEN).
- **Verwachte winst:** een echte conversie per stap, zodat we weten welk lek we eerst moeten dichten.
- **Moeite:** laag.
- **Risico:** geen.

### 4. Geen gratis webtool zonder betaalstap (aangenomen, 4 voor, 0 tegen)
- **Wat:** de webtool split blijft gratis voor de rechte snede. Een zelfgekozen snede, magneetgaten en gravure worden een betaalde export of een eenmalige Pro. Na de download vragen we om een mailadres, met een meetbare stap naar Click Cuts. Lukt die betaalstap niet binnen 14 dagen, dan bouwen we niet verder aan de webtool.
- **Waarom:** een gratis rechte snede wint niet van ModelSplitter en de slicers. Spoor C voegt nu een derde gratis trechter toe, terwijl van gratis naar Pro al 99,6% weglekt. De stopregel in het plan meet gebruikers, geen geld.
- **Verwachte winst:** GOK en laag, maar het is de eerste meting of iemand voor de webtool betaalt.
- **Moeite:** middel. Prijs en betaalmanier beslist Thijs.
- **Risico:** ModelSplitter is verder. Niet racen op functies, maar winnen op de passingproef en de nauwkeurige pennen.

### 5. Lichter keuren (meerderheid 3 voor, geen byzantijnse meerderheid; de beste van de rest)
- **Wat:** volledig keuren alleen voor beeld en tekst die een klant als eerste ziet. Mails volgen een vaste, gekeurde vorm met een steekproef, niet per mail en per zin.
- **Waarom:** 62% van de issues is een Keur-issue (GEZIEN).
- **Verwachte winst:** ongeveer de helft minder issues en runs (GOK), en sneller van klaar naar live.
- **Moeite:** laag.
- **Risico:** af en toe een zwakkere mail. De harde regels (eerlijkheid, geen persoonsgegevens) blijven gelden.

## Waar de werkers het oneens waren

- **De avatar-lijn (V5, niet aangenomen: 2 voor, 1 tegen, 2 onthouden).** Strategie en Click Joints willen /avatar/ omdraaien naar een dienst: "stuur je VRM, krijg een printkit" tegen vaste prijs, Japans voorop, omdat de Japanse ingang ongeveer 9 keer beter doorklikt. De Advocaat zegt: stop de avatar-lijn tot er een klikkende print is, en noem de zet van 8 dec eerlijk mislukt als er dan geen betaalde verkoop via `utm_medium=avatar` is. Ruflo keurde de tegenstem van de Advocaat af als "byzantijns gedrag" (tegenstrijdig met zijn ja-stemmen op voorstellen van hetzelfde type). Dat is een eigenaardigheid van het gereedschap; de onenigheid is echt.
- **De webtool: bevriezen of het product zelf.** Strategie wil spoor C bevriezen tot er een betaalknop in zit. Click Cuts wil juist dat de webtool het product wordt en dat Click Cuts als add-on op een laag pitje gaat. De Advocaat wil hem alleen als trechter naar Click Cuts. Gezamenlijk punt (V4): niets gratis bijbouwen zonder betaalstap.
- **Click Cuts houden of niet.** Click Cuts noemt "te groot voor je bed" als belofte verloren aan de gratis tools, en wil verkopen aan Blender-gebruikers en STL-verkopers (snijden langs kraag en mouw, gravure, passingproef). De focusregel in `CLAUDE.md` en het voorbeeld van CatPin zeggen: houden en meer Shorts maken.
- **Eigen printer of prints van anderen.** De Advocaat en Strategie zeggen: zelf printen, want van de code-houders gebruikte er maar 1 van de ongeveer 70 zijn code (GEZIEN volgens werker Strategie). Click Joints zegt: prints van anderen, met hun naam, zijn sterker als bewijs voor kopers. De zwerm vindt: allebei doen, de printer eerst.
- **Meer kanalen of minder.** Click Joints wil een gratis STL-kit op MakerWorld en Printables; Werkwijze en de Advocaat willen niets nieuws tot 21 dec.

## Wat Thijs zelf anders kan doen (Advocaat, door de zwerm onderschreven)
- Minder vaak ja zeggen op nieuwe lagen in de werkwijze: elke ja kost een week meten.
- Zelf printen, zelf met één echte koper praten en zelf in Gumroad Analytics kijken waar bezoekers afhaken. Dat kunnen agents niet.
- Een harde datum zetten, bijvoorbeeld: geen $100 omzet in de maand januari, dan ombouwen naar een avondproject met 1 run per dag (GOK als drempel, Thijs kiest het getal).
