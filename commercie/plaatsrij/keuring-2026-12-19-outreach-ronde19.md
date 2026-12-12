# Keuring outreach ronde 19 (1 mail, Benni / A Guy With Laptop And 3D Printer), za 12 dec 2026, keurder (aparte Claude)
Wat ik keurde: `commercie/plaatsrij/2026-12-19-outreach-ronde19.md` (niet gecommit), met het adresbestand in dortus-uitgaven (adres hier niet overgenomen).
Akkoord: nee (twee kleine moet-punten; na die twee zinnen is hij goed, nakeuring alleen op die punten)

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Feed (curl 12 dec): "A.S.T.R.A (EVA03) Fully Poseable 3DPrinted Action Figure with TPU material joint. Assembly Video" 11 okt 2026 (1.160 weergaven), "A.S.T.R.A (EVA03) Articulation Showcase" 11 okt, "Adam 02 TPU Joint" 24 nov 2026, 2.691 weergaven. Titels en datums in het dossier kloppen. | feit (GEZIEN) | hoog | |
| A2 | **Fout over zijn werk.** De mail zegt "Printing the joints in TPU so the figure holds its pose without extra parts". In de beschrijving van ASTRA staat het tegendeel: "instead of printing the entire joint part in TPU, I printed it in PETG with a dedicated slot to insert TPU material. I'm not sure if anyone has attempted a hybrid joint method like this before ... I'd love to hear your thoughts!" Het TPU is dus juist een los inzetstuk; "without extra parts" is verzonnen. Een maker ziet meteen dat we niet goed gekeken hebben. | feit (GEZIEN, videobeschrijving in de feed) | hoog | |
| A3 | Adres staat openbaar in de kanaalbeschrijving op de about-pagina (curl 12 dec, beschrijving "Hi, I design a 3d models for 3d printing." plus het gmail-adres, gelijk aan het adresbestand). Land "Indonesia" in de kanaalgegevens. Geen Impressum, geen Duitsland of Oostenrijk. | feit (GEZIEN) | hoog | |
| A4 | Nooit benaderd: grep -rilF in dortus-hq/commercie en dortus-uitgaven/outreach (zonder het nieuwe adresbestand): bennivydia, "Guy With Laptop", guywithlaptop, kanaal-id, adres (deel voor @ en volledig): 0 treffers buiten dit plaatsrijbestand. "ASTRA" geeft 1 treffer in `commercie/outreach/bundel-avatar-2026-12-04.md`, maar dat is "Legacy/Astrawolf" (een avatarmaker), niet hij. "sanjaya" alleen in keuring-48 (GitHub SANJAYA3D/Mat-Baker, een add-on-lijst, geen contact). | feit | hoog | |
| A5 | Productzinnen kloppen: "places the ball joints and hinges for you" (niet all/every), "each hinge with an end stop" (scharnier met eindstop, architectuur.md en paneeltekst "Knees and elbows that stop"), "you choose the clearance yourself" (Pro: eigen speling, "Click Joints Pro lets you set your own clearance"), "If a model has no rig, you click where each joint goes" (presets: 3D-cursor plaatsen en Shoulder/Hip/Neck/Elbow/Knee/Ankle klikken, README regel 29; zelfde lat als ronde 18 A7). Twee armen en twee benen, vanaf ongeveer 20 cm: erin. | feit | hoog | |
| A6 | **Verkeerde licentie.** Hij verkoopt en deelt modelbestanden (Cults3D, MakerWorld; GM Type C op Cults). Pro Personal is "for one person and your own projects"; Studio is "sell the figures, prints and articulated STLs you make". Bij een figuur die hij met Pro maakt en op Cults zet, zit hij met een gratis Personal-licentie direct buiten de voorwaarden. Ronde 14 tot 18 gaven makers die verkopen juist Studio. | feit (winkeltekst in producten/blender-gewrichten/winkel/) | hoog | |
| A7 | Geen link, geen prijs, niets uit v1.3, geen concurrent, nergens "wij printten" of "het klikt". De vraag ("how long does it take you to design and fit all the joints before the first test print?") is echt en past bij hem. | feit | hoog | |
| A8 | 1.2.25 (rok) niet noemen is terecht: ADAM, ASTRA en de GM's zijn mecha en robots zonder rok of jurk; de zin zou ruis zijn. | feit (feedtitels) | hoog | |
| A9 | 40%-zin ("And if you ever want to share it with your followers, we pay 40% of every sale through your own link.") is eerlijk: geen bedrag, geen link, achteraan, "if you ever". Past bij de opdracht van de hoofdchat (12 dec: affiliate erin). Niet opdringerig. | feit | hoog | |
| A10 | "Waarom maar 1" is eerlijk: telt met ± (geen schijnprecisie), noemt de reden per groep en stelt een andere zoekweg voor. Het dossier noemt "verkoopt op Cults3D en CGTrader"; ASTRA en ADAM staan op MakerWorld ("released exclusively on MakerWorld"). Klein verschil, niet in de mail. | feit | midden | |
| A11 | Voornaam "Benni": X-handle bennivydia, adres en ondertekening "B.S" wijzen erop. Niet letterlijk als naam op het kanaal gezien. | vermoeden | midden | naam in een video of op X |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen adres in het openbare bestand; `check.py`: "Controle openbare repo: OK". | feit | hoog | regel 2 |
| B2 | Geen gedachtestreepjes (grep op lange en korte streep en " - ": 0). | feit | hoog | regel 8 |
| B3 | Cijfers met GEZIEN/GOK gemerkt; telling za 19 dec als GOK met opdracht aan de hoofdchat om na te tellen. | feit | hoog | regel 5 |
| B4 | Verzendtijd 04:00 NL = 10:00 WIB klopt (UTC+7). Herinnering na 5 dagen: do 24 dec klopt. | feit | hoog | regel 4 |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom |
|---|---|---|
| Persoonlijk, geen bulk? | 7 | Noemt twee echte video's, maar de ene zin over zijn techniek is fout (A2). Hij vraagt zelf om mening over zijn hybride gewricht; dat is het beste haakje en de mail laat het liggen. |
| Natuurlijk Engels voor een lezer uit Indonesië? | 8 | Korte, gewone zinnen. "make my day" is bekend genoeg. Klein: "Pro licence" (Brits) naast "license" in eerdere rondes; maakt niet uit. |
| Zou hij antwoorden? | 7 | Na A2 en A6 waarschijnlijk 8: een maker die verkoopt wil de commerciële licentie. |

## Moet (blokkeert akkoord)
1. **A2:** de zin over TPU vervangen door wat hij echt doet. Voorstel: "Printing the joint in PETG with a slot for a TPU insert is a clever hybrid, and the articulation showcase shows how far ASTRA can move." Niets beweren over of het beter werkt.
2. **A6:** gratis **Studio** in plaats van Pro, zoals ronde 14 tot 18 bij makers die verkopen: "reply and I will send you a free Studio licence (commercial use included, since you sell your models)". De zin "Click Joints Pro reads a character's rig ..." mag blijven (Studio is dezelfde download). Ook punt 4 "Na een ja" in het bestand: Studio-code.

## Kan (mag later)
1. Hij vraagt in de ASTRA-beschrijving letterlijk om gedachten over zijn hybride gewricht. Eén zin als "You asked for thoughts on the hybrid joint: ..." kan, maar alleen als Thijs er echt iets over te zeggen heeft; anders weglaten (niet doen alsof).
2. Dossier: "verkoopt op Cults3D en CGTrader" aanvullen met "ASTRA en ADAM op MakerWorld (exclusief)".
3. Grepregel in "Voor het versturen" punt 2: de ASTRA-treffer (Astrawolf in bundel-avatar) noemen als vals alarm, zodat de hoofdchat niet opnieuw zoekt.
4. "I make Click Joints" en "we pay 40%": ik/wij gelijk trekken ("I pay" klinkt vreemd; "Dortus pays" of laten zo, keuze hoofdchat).

## Nakeuring (za 12 dec, alleen Moet 1 en 2, plus Kan 2 en 3)
Akkoord: ja
- Moet 1: opgelost. De mail zegt nu "Printing the joint in PETG with a slot for a TPU insert is a clever hybrid, and the articulation showcase shows how far ASTRA can move." Dat klopt met de ASTRA-beschrijving; er staat geen bewering meer over "without extra parts" of over een betere werking.
- Moet 2: opgelost. Er staat nu "a free Studio licence (commercial use included, since you sell your models)" in de mail, en ook in "Vorm en aanbod" en in "Na een ja" (Studio-code).
- Kan 2 (MakerWorld in het dossier) en Kan 3 (Astrawolf als vals alarm) zijn verwerkt.
- Niets nieuws mis: geen link, geen prijs, niets uit v1.3, geen gedachtestreepjes; `check.py` geeft OK.
