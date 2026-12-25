# D32 · Pin Cut sterk genoeg voor Blender Extensions? · wo 23 dec 2026
Register: gevonden (Click Cuts, splitsen met pennen, live). Dit is een nieuwe versie van iets bestaands, geen nieuw idee.
**Uitslag: doen, maar als goedkope gok voor bereik: 5,8. Reken op 0 tot 1 extra Click Cuts-verkoop per maand.** Concept 1.2.0 staat klaar. Blender is er nog niet op gedraaid. Insturen wacht op een ja van Thijs (agentregel 9).

## 1. Is "te weinig functies" opgelost in 1.1.0? Half.
| | Pin Cut 1.1.0 | Easy-Print | EasySlice Print | SnapSplit |
|---|---|---|---|---|
| Schuin snijden | **nee**, alleen X, Y, Z | ja, lijn trekken | ja, ook gebogen en rondom | ja, getekende snede |
| Soorten verbinding | **1** | 3 | 4 plus eigen vorm | onbekend, wel eigen verbinders |
| Meer sneden tegelijk | nee | niet genoemd | ja, plan met lijst | ja (0.2.1) |
| Pennen per vlak | 1 tot 4, vanzelf | instelbaar | 1 | niet gekeken |
| Dichtmaken van een open model | ja, een knop | niet genoemd | nee, weigert | niet gekeken |
| Passingsproef, plat op het snijvlak exporteren | ja | niet genoemd | niet genoemd | niet gekeken |

Bronnen: README van [EasySlice](https://github.com/rafaelomodei/easySlicePrint) (GEZIEN vandaag, 0.3.8) en [Easy-Print](https://github.com/fzhe5124-cmyk/easy-print) (GEZIEN vandaag), M39, en onze broncodenotities van 26 en 28 nov (git-tag `voor-opruimen-2026-12-08`). SnapSplit was vandaag niet te lezen (404). Niets gedraaid.
Reclame en pop-up zijn echt weg. Maar wie alleen recht langs een as kan snijden, kan bij een figuur in pose geen arm netjes afsnijden. Een tweede afwijzing van 1.1.0 was goed mogelijk.

## 2. De twee functies
1. **Schuin snijden** (twee kantelvelden, tot 75 graden). Klein: het model draait eerst mee met het vlak, daarna loopt dezelfde geteste snijcode. Alle drie de buren hebben schuin al gratis, dus dit geven we niet als eerste weg.
2. **Staaf of deuvel** als tweede verbinding. De code zit al in Click Cuts 1.1.20 (`toetsen_staaf.py`) en stond ongebruikt in de gedeelde bestanden van Pin Cut. Bij EasySlice en Easy-Print niet genoemd.

**Blijft reden om Click Cuts ($19) te kopen:** printer kiezen en in een klik alles op bedmaat, tot tientallen delen; een snede die alleen het aangewezen stuk raakt; magneten; pennen in dunne helmwanden; nummers en lijmvolgorde; controle per deel; 3MF op bedden. Pin Cut blijft: een vlak dwars door alles, een snede per keer.
Bewust niet: meer sneden tegelijk en bedmaat (dat is Click Cuts), exploded view (vult de lijst, helpt niemand printen).

## 3. Gebouwd en getoetst
- Map `producten/blender-splitser/lite/concept-120/`: bron, `CHANGELOG.md`, `INDIENEN.md` (release notes, omschrijving, tags, tekst voor de keurder, stappen voor Thijs), `toets/`. De live map en `e2e/test_lite.py` zijn niet aangeraakt.
- Zip `uitgave/click_cuts_lite-1.2.0.zip`, sha256 `671a353a01af82a702e59669cf309637aa7be7da7901e972eb26c43fa5ea1e9e`.
- **Zonder Blender (GEZIEN):** 39 toetsen, 0 fout: 300 schuine vlakken nagerekend, de echte pennenplanner op een schuine arm, geen reclamewoorden, zip gelijk aan bron, gedeelde code gelijk aan Click Cuts. Twee woordtoetsen sloegen eerst vals alarm ("preview" en "a buyer" in uitleg bij de code); die zoeken nu op losse woorden. De manifestkeuring van Blender 4.2 en 5.3 (`blender_ext.py validate`, los gedraaid) geeft allebei exit 0.
- **Nog niet bewezen:** of de schuine snede in echte Blender dicht blijft. Commando: `bash producten/blender-splitser/lite/concept-120/toets/toets.sh` (valideren, oude toets ongewijzigd en nieuwe toets, op 4.2.23 en 5.3.0).
- **Gevonden fout in 1.1.0:** het manifest vroeg geen toestemming voor bestanden, terwijl Export STL bestanden schrijft. In 1.2.0 toegevoegd.

## 4. De som
- **Downloads:** 20 tot 45 per dag (GOK van M50, tussen Print Prep 18 en SnapSplit 49). Per maand 600 tot 1.350.
- **Verkoop:** Click Joints gaf hooguit 1 aantoonbare verkoop op 1.317 downloads, dus hooguit 0,076%. Dat wordt 0 tot 1 Click Cuts per maand, bruto $0 tot $19. Een aantal van 1 zegt weinig: statistisch kan het tot 0,36% zijn, dan is de uiterste bovengrens 5 per maand, rond $92. De 10 Pro-verkopen mogen niet als basis: 9 komen niet aantoonbaar uit de gratis versie.
- **Ter vergelijking:** Click Cuts verkocht 2 keer in totaal (GEZIEN, `meters/stand.md`).
- **Stopgrens (voorstel):** nog een keer "te weinig functies", of na 30 dagen onder 300 downloads: geen werk meer aan Pin Cut.

## 5. Open
1. De hoofdchat: `toets.sh`, drie nieuwe schermbeelden (de oude tonen Tilt en Joint niet), aparte keuring van de teksten.
2. **Website-veld:** wijst naar de verkooppagina van Click Cuts, en de keurder viel over reclame. Beter is eerst een hulppagina dortus.com/pin-cut/ (nu 404); het pad is dan ook de meting. Daarna het manifest aanpassen en `python maak_zip.py`, dat geeft een nieuwe sha256. De tekst voor de keurder noemt de huidige link eerlijk; pas die zin dan mee aan.
3. **Status onduidelijk:** op 9 dec stond de inzending volgens een notitie op "Awaiting Review", maar `geplaatst.md` kent geen herinzending van 1.1.0. Thijs ziet dat als eerste.

## 6. Vervolg vr 25 dec 2026: niet insturen, niet verder bouwen
- **Punt 5.3 opgelost (GEZIEN):** de inzending staat op "Declined" met versie 1.0.1. Versie 1.1.0 is nooit ingestuurd.
- **Waarom stoppen:** de enige toegestane weg naar Click Cuts is het veld Website. Diezelfde weg gaf bij de gratis Click Joints hooguit 1 aantoonbare verkoop op 1.317 downloads. Hier wordt dat 0 tot 1 verkoop per maand (GOK, som in deel 4).
- **Pas weer bekijken als** Click Together is goedgekeurd en de gratis Click Joints aantoonbaar verkopen geeft. Versie 1.2.0 ligt dan klaar.
- **Niet gemeten:** hoeveel kliks Pin Cut op itch naar Click Cuts gaf. Het itch-dashboard was niet te openen.
- extensions.blender.org weert in robots.txt Claude en de wachtrijpagina's: daar niet met curl opvragen, maar Thijs laten kijken.
