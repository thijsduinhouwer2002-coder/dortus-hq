# Keuring "Real results" (dortus.com/click-joints #results, twee winkelbeelden, Mixamo-zin twijfelblok), 11 dec 2026, aparte keurder
Wat ik keurde: commercie/plaatsrij/2026-12-11-real-results.md; site-clone branch real-results (click-joints/index.html, sectie #results en #will-it-work); de zes beelden in click-joints/media/results/; de twee winkelbeelden in dortus-uitgaven/winkelbeelden/real-results/; results.png. Bronnen: demotest/vroid/joints.txt, demotest/mixamo/joints.txt, mixamo-proef/maak_fbx.py, OpenGameArt (curl).
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | VRoid op de site en in het winkelbeeld: 9 geplaatst (ellebogen en knieën scharnier 0 tot 135°, heupen scharnier 0 tot 60°, nek en schouders kogel ±20°), overgeslagen: none. Komt precies overeen met vroid/joints.txt. | Feit | hoog | - |
| A2 | Testfiguur: 7 geplaatst (ellebogen, knieën 0 tot 135°, nek en schouders ±20°), overgeslagen beide heupen met de letterlijke reden van Pro "too close to another joint, keep 50 mm apart". Komt precies overeen met mixamo/joints.txt. | Feit | hoog | - |
| A3 | Elk van de zes bijschriften eindigt op "Render."; de inleiding zegt "These are renders in Blender, not prints"; beide winkelbeelden hebben "Renders in Blender, not prints" in de subregel. | Feit | hoog | - |
| A4 | De testfiguur heet overal "Test figure with a Mixamo rig" / "test figure with a Mixamo rig", met de uitleg "MakeHuman body (CC0) ... Made by us for testing; not an Adobe Mixamo character". Nergens "Mixamo character". maak_fbx.py regel 1 bevestigt: "MakeHuman-mens 1,70 m met Mixamo-rig". | Feit | hoog | - |
| A5 | Twijfelblok (#will-it-work) zegt nu "on our test figure with a Mixamo rig 7 (the hips sat too close to other joints at 30 cm)". Klopt met joints.txt. De zin in de skipped-lijst is vervangen door "sit too close to the other joints" (results.png toont nog de oude zin, zoals gemeld). | Feit | hoog | - |
| A6 | AvatarSample_D mag getoond worden: OpenGameArt (curl 200) noemt License CC0, "explicitly released by VRoid under CC0", AvatarSample D tot G uit de alpha. De gebruikte zip (vroid_dl/avatar_d.zip, 13,0 MiB) past bij avatarsample_d.zip op OGA (13,6 MB); de kit-README noemt dezelfde bron. Credit is niet verplicht maar staat er toch. | Feit (licentie), vermoeden (dat het precies dit bestand is) | hoog | sha van OGA-download naast avatar_d.zip leggen |
| A7 | Plek voor klanten belooft alleen een gratis Pro-demo en "only show a customer's result if they say yes". Geen belofte dat het werkt. Anker #pro-demo bestaat. | Feit | hoog | - |
| A8 | Alt-teksten van de "exploded" beelden zeggen dat ze scharnieren tonen ("hinges at hips and knees" bij VRoid, "hinges at elbows and knees" bij de testfiguur). In de beelden zijn bij VRoid knieën en ellebogen niet uit elkaar getrokken, bij de testfiguur de ellebogen niet. Klein, alleen voor schermlezers. | Feit | midden | beelden naast alt-tekst leggen |
| A9 | "At 30 cm the hips of this slim figure sit too close..." : "slim" is onze uitleg, niet wat Pro zegt. Niet onwaar te noemen, wel een GOK. | Vermoeden | laag | maat heup tot knie meten |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Nergens dat wij printten of dat het klikt; "not prints" staat er juist bij. Geen "not print tested". | Feit | hoog | regel 5 |
| B2 | Geen v1.3-functies genoemd. | Feit | hoog | masterplan |
| B3 | Geen AI-beelden: Blender-renders van een CC0 VRoid-avatar en een MakeHuman-lichaam. | Feit | hoog | regel 5 |
| B4 | Winkelbeelden worden achteraan toegevoegd, hoofdbeeld blijft. Juist zo in de plaatsrij gezet. | Feit | hoog | hoofdbeeld alleen Daan of Lotte |
| B5 | Geen persoonsgegevens; check.py: "Controle openbare repo: OK". De winkelbeelden staan in dortus-uitgaven, niet in de openbare repo. | Feit | hoog | regel 2 |
| B6 | Cijfers in de plaatsrij met GEZIEN, DERDEN, GOK. | Feit | hoog | regel 5 |
| B7 | Pro-galerij niet op extensions.blender.org. | Feit | hoog | regel 6.1 en 6.3 |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Sterk: eerlijk, met wat lukte en wat niet. Een twijfelaar ziet precies wat hij kan verwachten. Dat is zeldzaam en wekt vertrouwen. | - | - |
| C2 | Bij VRoid zit de elleboogsnede aan het eind van de korte mouw, duidelijk dichter bij de schouder dan bij de echte elleboog (bovenarm kort, onderarm lang). Een VRoid-maker kan denken "die elleboog zit verkeerd". | Nakijken of het scharnier op de elleboogbot zit; zo ja, eventueel een close-up van de elleboog. Zo nee, is het een bevinding voor de bouwer, niet voor de tekst. | midden |
| C3 | De zijaanzichten zweven met gebogen knieën in de lucht, alsof de figuur springt. Kniebuiging gaat wel de goede kant op. | Een vloer of schaduw, of de figuur laten knielen. | klein |
| C4 | Onder de rok en aan de dijstompen zie je een "kam" van scharniervorken. Wie het niet kent, ziet iets raars. | Een korte zin of close-up: "the comb shapes are the hinge forks for the hips/knees". | klein |
| C5 | Het "pulled apart" beeld trekt alleen kogels en heupen los, niet ellebogen en knieën; je ziet dus geen scharnier. | Bij een volgende render ook de scharnieren iets uit elkaar. | midden |
| C6 | "9 of 9" kan klinken als "volledig beweegbaar"; het zijn de 9 gewrichten die Figure from rig probeert (geen polsen, enkels, taille). | "9 of the 9 joints Figure from rig places". | klein |

## Deel C: is het goed genoeg?
Geen hoofdbeeld, dus geen blinde test nodig.
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Schone clay-renders met kleur per deel, rustige kaarten met bijschrift, goede tekstgrootte in de winkelbeelden. Geen glanzend productbeeld, maar dat is ook niet het doel: dit is bewijs. Vergeleken met de eigen Pro-demo-sectie en de gangbare uitlegbeelden van rig- en splits-add-ons op Superhive: zelfde niveau of duidelijker, omdat de uitslag per gewricht erbij staat. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Ja, de eerlijke lijst met "skipped" maakt het geloofwaardiger dan een gepolijste demo. |
| Zou Thijs er trots op zijn? | 8 | Eerlijk, concreet, met de droom (je eigen personage) in het kader eronder. De elleboog bij VRoid (C2) is het enige wat een kenner kan storen. |

## Moet (blokkeert akkoord)
Geen.

## Kan (mag later)
1. C2: elleboogpositie bij VRoid nakijken (bot of mouwrand); zo nodig een melding aan de bouwer van Pro.
2. A8: alt-teksten van de twee "exploded" beelden aanpassen aan wat er echt los zit.
3. A9: "slim" weglaten of als uitleg markeren; houd het bij de reden die Pro geeft.
4. C6: "9 of 9" verduidelijken als de 9 gewrichten die Figure from rig plaatst.
5. C3, C4, C5: bij de volgende renders vloer of schaduw, scharnieren ook iets uit elkaar, en een korte uitleg van de "kam".
6. Nieuwe schermafdruk maken met de nieuwe zin voor het archief (results.png is verouderd).
