# TikTok-ronde ma 7 dec 15:53 tot ±15:58 (±5 minuten, werkwijze en bedrijf), hoofdchat

Gelezen: beschrijving en likes per video (GEZIEN). Reacties lukten niet: TikTok vroeg een schuif-puzzel (captcha, doen wij niet).

## Werkwijze: vergeten in lange sessies
1. @nathanhodgson.ai 7664658464693587222 (926 likes): "hoe langer een Claude Code-sessie loopt, hoe dommer hij wordt"; een handoff-bestand geeft een verse sessie een schone start.
2. @maven_hq 7638704704133827871 (27,4K): sessie overdragen zodat Claude verder kan met "de best presterende tokens".
3. @viralex.aii 7715914529418399015: HANDOFF.md met ook wat al geprobeerd en mislukt is, zodat de nieuwe sessie fouten niet herhaalt.
4. @dannyjliu 7711412940620025101 en 7710717036124523789: handoff via een hook en een skill, schrijft zichzelf notities en start zelf een nieuwe sessie.
5. @alextsoi.ai 7701626783447125270: claude-mem (gratis plugin, volgens hem bijna 100K sterren, NIET nagekeken): legt vanzelf vast wat Claude doet en geeft elke nieuwe chat de notities die ertoe doen.
6. @emmanuelsamms 7692670136695754015: "Agent Memory": logt alles automatisch op de achtergrond, doorzoekbaar.
7. @nicksadler.io 7630196224594824470 (2,2K): handoff-skill tegen "geheugen van een goudvis".
8. @codenameposhan 7655494268454276382 (48,3K): Obsidian als geheugenlaag met besluiten en context.
Kern: niet vertrouwen op "ik onthoud het", maar **automatisch** vastleggen en **automatisch** inlezen, en lange sessies vervangen door verse met een overdracht.

## Bedrijf
9. @nikko_industries 7688070213497064734 (12,9K): "how to cut your models for 3D printing". Knippen is een populair onderwerp op TikTok. Nikko kreeg op 7 dec onze foto-vraagmail (nr. 12).
10. @layerlab 7699715402410085633: concurrent "Snappy" (Blender-add-on, knipt tot het past, connectors, early access half geld), zelfde boodschap als Click Cuts.
11. @printpal.io 7715504011247455518 (2,8K): serie "3D printing in 7 days", dag 7 is knippen in de slicer. Lesreeks-format werkt.
12. @printedbydaniel 7708339480670850336 (1,8K): "$100K in twee jaar" met top 10 Etsy-prints; laat zien dat concrete lijstjes met getallen trekken.
13. @adamstewartmarketing 7695179325133360391: open-source skill die van een website een lanceervideo maakt.
14. @restructureai.eu 7715410013669362983 (3,9K): "€1 miljoen bedrijf zonder mensen", veel kijkers op AI-agentbedrijven.

## Wat wij ermee doen
- **Overdracht automatisch (gedaan 16:00):** `organisatie/hoofdchat/HANDOFF.md` plus een hook die na elk inkorten van een gesprek de overdracht, de laatste besluiten en lessen vanzelf laat lezen (`organisatie/hoofdchat/na-inkorten.sh`, `.claude/settings.json`). Nog niet bewezen in deze sessie: de hook laadt mogelijk pas bij een nieuwe sessie.
- **Verse sessies in plaats van één eindeloze chat** (voorstel aan Thijs): de werkrondes als geplande taken die elk vers starten met HANDOFF.md; dit gesprek blijft voor praten met Thijs.
- **Controleur** (voorstel): een losse agent zet berichten en het dagrapport van de hoofdchat naast de repo.
- **TikTok/Short voor de webtool** (issue Regisseur): "Model too big for your printer? Split it free in your browser", echte schermopname van dortus.com/tools/split/, zoals 9 en 10 maar gratis en zonder Blender.

## Deel 2: 16:03 tot 16:14 (klok gecheckt) (echt gekeken: beelden uit de video's zelf, reacties nog steeds achter de puzzel)
15. @maven_hq 7638704704133827871 (27,4K), beelden gezien: grafiek "kwaliteit tegen hoe vol de context is": kwaliteit zakt naarmate een sessie voller wordt, met een omslag rond 65% en automatisch inkorten rond 83% (cijfers uit de video, NIET nagekeken). Inkorten bewaart ook slechte context ("verkeerde aannames, mislukte pogingen"). Zijn handoff-velden: doel, huidige stand, bestanden in bewerking, wat veranderde, **mislukte pogingen**, volgende stap.
16. @nikko_industries (61,9K volgers, 1,1M likes; link in bio stlbuddy.com/tiktok, GEZIEN): bijna alle TikToks over STLBuddy zijn van hem. Hij post meerdere keren per dag (16 video's in ±3 dagen, meeste 1K tot 7K weergaven, één van 1,2M, GEZIEN op zijn profiel). Vorm: telefoon gericht op zijn scherm, "how to make a hinged box" (28K likes), "how to cut your models" (12,9K): elke video is één tool in actie.
17. STLBuddy (curl stlbuddy.com/pricing, GEZIEN): een gereedschapskist van 100+ printtools in de browser, 25 gratis (lithofaan, scharnierdoos, magneten, kostencalculator), abonnementen $10, $20 en $32 per maand, of credits ($10 voor 40). De Model Splitter (gebogen sneden, pennen) zit in het duurste abonnement of kost 10 credits per download. Dit is route C op grote schaal, met TikTok als motor.
18. Wat viraal gaat in 3D-print-TikTok: echte prints in de hand (@layerworks "5 coolest prints" 3,7M likes, @wildwolf_3d 84,8K, Nikko's Pokémon 1,2M weergaven). Zonder printer kunnen wij dat niet maken.
19. @emily_reels_growth (71,7K): 3 tot 5 keer per dag posten groeit, één keer per dag stokt (reclame voor een tool, maar het klopt met wat Nikko doet).
20. @murphmaxxing (16,3K): duur model plant, goedkoop model doet het werk ("1/40 van de prijs"). Meer handen voor hetzelfde tegoed.
21. Avatar-lijn: @nemodingo "3D printed my VRChat model" (heeft zijn avatar al geprint), @azrachtoys "base body sponsored by PCBway": printdiensten sponsoren makers met prints.

## Wat wij ermee doen (deel 2)
- HANDOFF.md krijgt de velden van 15, vooral "mislukte pogingen" (gedaan, zie organisatie/hoofdchat/HANDOFF.md).
- **Gereedschapskist (voorstel aan Thijs):** naast de knipper elke week een nieuwe kleine gratis browsertool op onze motor (pennen en connectoren, fit-test, gewricht, scharnier), elk met een eigen pagina en een eigen TikTok "how to make X". Meer agents = meer tools.
- **TikTok-volume (voorstel):** 3 per dag, telefoon-op-scherm of schermopname van een tool. Metricool gratis = 20 posts per maand voor het hele merk; de hoofdchat kan via TikTok in Chrome uploaden.
- **Printdienst als sponsor:** JLC3DP en PCBway sponsoren makers met prints. Vraag om een gesponsorde print van onze kit: echte foto's zonder geld (bij issue #1059).
- **Avatarmakers die al printten** (zoals @nemodingo) als testers voor de avatar-kit: issue Verspreider.
