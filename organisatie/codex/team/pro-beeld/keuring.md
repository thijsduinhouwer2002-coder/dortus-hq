# Keuring PRO-KOGEL-KEUR (Pro-omslag met kogel en kom), do 17 dec 2026 11:40 NL, aparte keurder (Claude)
Wat ik keurde: `pro-omslag-1280x720.png`, `pro-omslag-390.png`, `controle.md`, `render_pro.py`, `maak_omslag.py` in deze map; tussenrenders in `C:/Users/thijs/dortus-lokaal/pro-beeld-f/render/`; STL's in `C:/Users/thijs/dortus-lokaal/pro-beeld-f/uit/parts/`; live og:image van https://duinhouwer8.gumroad.com/l/click-joints-pro (1005x565, opgehaald met curl 11:35 NL); afwijzing Pro A en B in `organisatie/codex/van-claude.md`, blok 17 dec 09:27.
Akkoord: nee

**Oordeel: AFGEWEZEN** (als vervanger van de live omslag, in deze vorm). De omslag is eerlijker en legt beter uit dan live, en de drie moet-punten van 09:27 zijn op papier gehaald. Maar de hypothese "de uitsnede van kogel en kom geeft meer vertrouwen" houdt niet: op 390 px ziet de uitsnede eruit als een buis met een gat en een knopje, los van elke figuur, en de opening oogt twee keer zo groot als de kogel. Dat wekt eerder twijfel ("zit dat wel vast?") dan vertrouwen. Volgens de skill is akkoord voor een omslag ook altijd nee zonder blinde test; die is hier niet gedaan (niet gevraagd).

## Antwoorden op de vier vragen
1. **390 px, kogel in kom?** Deels. GEZIEN (eigen blik op 390 en 3x vergroot): een beige bol op een steeltje en een turquoise buis met een ronde opening, label "Ball joint, close-up" net leesbaar (30 px op 1280 = ongeveer 9 px op 390). Dat ze bij elkaar horen is te raden, omdat ze naar elkaar wijzen. Dat het een **schouder** van de figuur rechts is, zie je niet: geen lijntje of cirkel op de figuur, de arm is 55 graden weggedraaid en de romp is een vormloze beige vlakte. Als gewricht herkenbaar voor iemand die kogelgewrichten kent; voor een VRoid-koper eerder "een buisje".
2. **Ziet een koper dat het software is?** Zwak. Alleen de dunne regel "Click Joints Pro · Blender add-on" (34 px licht lettertype, ongeveer 10 px op 390, lichtblauw op donkerblauw) zegt het. Geen Blender-scherm, geen knop, geen "jouw model erin, delen eruit". "Your avatar, as jointed STL parts" helpt wel (het zijn bestanden), maar de figuur en "9 STL parts" kunnen net zo goed lezen als "deze figuur te koop als STL". Wel beter dan live, waar een fysieke figuur op een bureau staat met "In your hand."
3. **Klopt het met de STL, geen claims?** Ja, op de vorm. GEZIEN met trimesh op `Body_torso.stl`: kogel exact een bol, middelpunt (26,31; 0,57; 236,75), straal 4,50 mm, precies het gewrichtscentrum in render_pro.py. `Body_right_upper_arm.stl`: binnenwand van de kom op 4 tot 5 mm van dat centrum (1813 hoekpunten), plus een wijdere opening op 8 tot 12 mm. Dus de grote ring in de uitsnede is echte geometrie, geen verzonnen vorm. De pose (ellebogen 86 en 85, schouders -7 en 17, heup 29, knie 93) valt binnen de README van de kit (schouder plus of min 20, heup 0 tot 38, elleboog vrij tot 129,8 volgens D-SCHARNIER-meting op D; voor F niet nagemeten, GOK dat 86 ruim vrij is). Geen tekst over geprint, klikt of poseerbaar. "Same figure, posed" is digitaal en wordt door "Blender render" gedekt. Rendervermelding 38 px vet, GEZIEN leesbaar op 390. Geen AI-beeld: alle figuren uit render_pro.py.
4. **Beter dan live?** Op eerlijkheid en uitleg ja; op droom en aantrekkingskracht nee. Live (GEZIEN) is op 390 rustig, één boodschap, warme foto-achtige scène, maar suggereert een geprinte figuur in je hand. Nieuw is op 390 druk (drie blokken, vijf tekstregels), koel en klinisch, figuur zonder kleur in het gezicht. Voor conversie durf ik niet te zeggen dat het beter is (GOK: eerder gelijk of slechter); dat moet de blinde test of de 7-dagen-proef uitwijzen.

## Deel A: doet het wat beloofd is? (eisen van 09:27 en de hypothese)
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Uitsnede linksonder: kogel en opening zijn **los van elkaar** afgebeeld; er is geen beeld van de kogel ín de kom. De boodschap "past in elkaar" moet de kijker zelf bedenken. | feit | hoog | Blinde test met de vraag "wat doet het onderdeel linksonder?" |
| A2 | Uitsnede: de zichtbare opening van de kom (ring links van de kogel) is ongeveer 2x de kogeldiameter in beeld. Komt door de echte wijde opening (8 tot 12 mm tegen kogel 4,5 mm) plus perspectief (arm 12 mm dichter bij de camera op 100 mm afstand). Een koper leest: kogel te klein, valt eruit. | feit (maat), vermoeden (lezing) | hoog / midden | Nieuwe render met de kogel half in de kom, of een doorsnede |
| A3 | Uitsnede is niet aan de figuur gekoppeld: geen markering op de schouder van de geposeerde figuur. Herkenning als schouder: nee. | feit | hoog | Vijf mensen vragen waar dit zit |
| A4 | Uitsnede, uiterste linkerrand: oranje blokje met twee witte streepjes (het scharnier van de onderarm dat door het open einde van de bovenarm zichtbaar is). Op 1280 oogt het als een renderfout. | feit | hoog | Bijsnijden of camera iets draaien |
| A5 | "Same figure, posed": rechterarm van de kijker (onderarm hangt omlaag) eindigt in een rafelige oranje mouw-plus-hand die op 1280 als kapot leest; opgeheven hand is een blokkerige oranje klomp. | vermoeden | midden | Met Read op 1280 naast een Cleave- of figuurwinkelbeeld leggen |
| A6 | Moet 2 (geen "Poseable." naast T-pose) en moet 3c (vermelding groter) zijn gehaald. Moet 3b (gezicht in kleur) bewust niet, terecht onderbouwd in controle.md. | feit | hoog | |
| A7 | "9 STL parts" rechts: op 390 122 px breed, delen zijn streepjes; armen ontleed tot pijltjes. Draagt op mobiel weinig bij. | feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen claim over printen, klikken of stevigheid in beeld; "Blender render · colors and character for illustration" leesbaar op 390. | feit | hoog | regel 5 |
| B2 | Vormen uit de echte 9 Body_*.stl zonder bewerking; kogel nagemeten. Geen AI-beeld of AI-persoon. Bron CC0 AvatarSample_F. | feit | hoog | regel 5 |
| B3 | controle.md: cijfers met GEZIEN, geen persoonsgegevens; scripts onder 400 regels. | feit | hoog | regel 2, 5 |
| B4 | "Your avatar" boven een figuur die niet de avatar van de koper is: standaard winkeltaal, gedekt door "character for illustration". Geen bezwaar. | vermoeden | midden | regel 5 |
| B5 | Niet blind getest. Volgens de skill keuren: geen akkoord voor een omslag zonder uitslag GESLAAGD. | feit | hoog | skill keuren, deel C |

## Deel C: zou een koper het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Drie dingen tegelijk (uitsnede, pose, delen) plus vijf regels tekst: op 390 weet het oog niet waar te beginnen. | Kies twee: geposeerde figuur groot plus óf de delen óf de uitsnede, niet allebei. | midden |
| C2 | Koel blauw, bleke romp, gezicht zonder kleur: oogt als technische tekening, niet als "mijn avatar". Live wint hier ruim. | Warmere achtergrond of licht; romp een eigen kleur zodat hij niet wegvalt. | klein |
| C3 | Niets laat zien dat je zelf iets doet in Blender. | Klein Blender-paneel met de knop of "VRM in, STL parts out" als pijl. | midden |

| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 6 | Naast live (GEZIEN, warme scène) en het Cleave-voorbeeld uit de keuring van 09:27: netjes, maar klinisch en druk; uitsnede oogt als een los technisch plaatje. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 6 | Ik snap beter wat ik krijg dan bij live, maar de uitsnede maakt me niet zekerder, eerder twijfelend over de pasvorm. |
| Zou Thijs er trots op zijn? | 6 | Eerlijk en echt, maar de droom ("mijn avatar staat op mijn bureau") is weg. |

## Moet (blokkeert akkoord)
1. **Uitsnede (linksonder):** kogel zichtbaar ín of half ín de kom, of twee kleine frames "los / erin". Zo dat de opening niet groter oogt dan de kogel (camera recht op de as, geen perspectiefvoordeel voor de kom).
2. **Uitsnede koppelen aan de figuur:** cirkel of lijn naar de schouder van de geposeerde figuur, of de uitsnede direct naast die schouder.
3. **Software zichtbaar maken op 390:** "Blender add-on" groter en vet, of een klein beeld van de knop of van "avatar in, delen uit".
4. Renderfout-indruk linkerrand van de uitsnede (oranje blokje met witte streepjes) wegsnijden.
5. Blinde test tegen live voor het in de winkel gaat.

## Kan (mag later)
- Eén element minder (C1); warmere kleuren (C2); hand en mouw van de neerhangende arm op 1280 nakijken (A5); scharnier van knie of elleboog als tweede uitsnede alleen als de eerste werkt.

## Kritisch tegengas en kans
Tegengas: dat de uitsnede vertrouwen geeft is niet aangetoond en GEZIEN eerder het omgekeerde voor de pasvorm. Vertrouwen bij deze kopers komt (GOK) eerder van een echte printfoto van een koper dan van een mechaniekdetail; zodra er één binnenkomt, wint die van elke render.
Kans: de geposeerde F zonder uitsnede, groot, met één regel "VRoid avatar in, jointed STL parts out" werkt mogelijk ook als eerste frame van de Shorts; dat is goedkoop te testen via de bestaande sample_joint-utm.
