# Winkelset Click Joints Pro: tekst en opbouw (V2, 22 dec 2026, 12:22 NL)

**Status: CONCEPT, versie 2. De vijf moet-punten van V1 (`winkelset-tekst-keuring.md`) zijn verwerkt; V1 is akkoord met de laatste zin bij Personal, die er nu in staat. Niets geplaatst.** Beelden en stijl: V4. Bron: `cleave-2212/embed.html` en `o.html` van vandaag, `KAART.md`, `claimlijst.md`. Cijfers GEZIEN 22 dec: Cleave 1.180 verkopen, 4,7 uit 15 beoordelingen, €20. Wij 0 beoordelingen, $19.

## 1. Wat Cleave doet, en waarom het werkt (waarom = GOK)
1. **Kop:** "Too big to print? Cleave it." Vraag plus antwoord, zes woorden. De koper herkent zijn probleem vóór hij iets over de techniek leest.
2. **Eerste beeld:** bewegende lus, grijs model wordt gekleurde losse delen. Je snapt het product zonder tekst.
3. **Koopkaart:** prijs, sterren, verkopen, versie en "free updates forever" bij elkaar. Neemt de twijfel weg op de plek waar je koopt.
4. **"14 free updates since launch":** tijdlijn. Zegt dat de maker er morgen nog is.
5. **"Why not just bisect it by hand?":** zet zich af tegen het gratis alternatief, drie regels links en rechts.
6. **"One model in, a printable kit out":** schuif over vier figuren. De koper zoekt de figuur die op de zijne lijkt.
7. **"One sidebar tab, six steps":** één werkwoord per stap, elk met een korte schermopname. Moeilijk werk lijkt overzichtelijk.
8. **Grenzen tussendoor:** "cannot always be fixed", "print one test seam". Eén eerlijke zin op de plek waar de twijfel ontstaat.
9. **Beoordelingen en tien korte vragen:** pas na het bewijs. Daarna opnieuw de koopknop, dan installeren en versies.
10. **Eén stijl:** donkere studio, houten tafel met groene snijmat, felle kleuren per deel, één lettertype. Alles lijkt van één merk.
11. **Wat wij niet kunnen nadoen:** sterren en verkopen. Onze vervanger: **"See it on your own character first"**, dat heeft Cleave niet.
12. **Waar wij sterker zijn:** Cleave verkoopt losse delen, wij verkopen iets dat beweegt en van jou is. Dat moet het eerste beeld zijn.

## 2. Onze pagina, van boven naar beneden
Alles tussen de lijnen is de Engelse paginatekst. **Uitleg bij de pagina:** `ontwerp/winkelset/landing.html` is het moederbestand. Zet de Gumroad-links in `ontwerp/winkelset/beelden.json` en draai `python ontwerp/winkelset/vul_in.py`; dat maakt `landing-klaar.html`. Een beeld zonder link verdwijnt, dus er staat nooit een leeg vak. Na 26 december opnieuw draaien met `--zonder-actie`. Kortere versies voor de andere winkels staan in `ontwerp/winkelset/teksten/`. Beeldnummers komen uit `winkelset-stijlgids.md` versie 2: donkere werkplaats, de robot als hoofdfiguur, nergens een bureau of toetsenbord in beeld.

### Los blok bovenaan, tot en met 26 december
<!--T-->
30% off Personal and Studio through December 26. Already applied at checkout.
<!--/T-->

### Blok 1, droom: eerste scherm
**Beeld:** 2, de lus, zonder kop erin.
<!--T-->
# Character stuck on a screen? Pose it on your desk.
Click Joints Pro is a Blender add-on that turns your 3D character into a poseable figure you can 3D print.
**Get Click Joints Pro** (prijs vult Gumroad in)
One payment. 14-day money back guarantee.
Try it free · Watch it work on YouTube
Blender renders. Colors are for show: STL files carry no color. Results vary by model.
<!--/T-->

### Blok 2, droom: voor wie
**Beeld:** 3, nu de robot in een houding. Onderschrift: "3D render. Colors are for show: STL files carry no color."
<!--T-->
## You know them. Now hold them.
**The avatar you wear.** Your VRoid or VRChat self, next to your keyboard.
**The hero you made.** From your game, your comic, your head.
<!--/T-->

### Blok 3, bewijs: de delen
**Beeld:** 7, de tien delen van de robot. Onderschrift: "3D render of our sample robot: 10 parts."
<!--T-->
## Your character, in parts that move.
Pro reads the rig and places the joints in one click.
On the VRoid sample avatar (30 cm, Blender 5.3) it placed 9 of 9 joints and made ten parts. On one buyer's Mixamo model it placed only the two elbows. Not sure about yours? Ask for the free demo below.
<!--/T-->

### Blok 4, bewijs: de gewrichten
**Beeld:** 4 (drie houdingen) en 5 (knie en schouder van dichtbij).
<!--T-->
## Knees that know when to stop.
**Hinges.** Elbows and knees bend one way, then stop.
**Ball joints.** The neck and shoulders tilt and turn.
**See the bend.** In degrees, before you print.
"The Pro edition reads the rig, adds hinge stops and settles the clearance question with five small test joints." Digital Production
<!--/T-->

### Blok 5, bewijs: jouw figuur (onze vervanger van sterren)
**Beeld:** geen. Beeld T vervalt op de pagina; naast de tekst staat de knop "Ask for a free demo".
<!--T-->
## See your own character first.
Email your rigged model (FBX, GLB, .blend or VRM) to thijs@dortus.com, subject "Pro demo". You get pictures with the joints Pro placed, and an honest note on what it skipped. Free, and your model stays yours.
<!--/T-->

### Blok 6, stappen
**Beeld:** 6, echte opname in Blender met de robot. Onderschrift: "Recorded in Blender with our sample robot. Sped up."
<!--T-->
## Four steps to your figure.
**1. Import** your character and scale it to about 30 cm. VRoid? Rename .vrm to .glb first.
**2. Click** Figure from rig. A full figure takes a few minutes, a detailed one 10 minutes or more. Blender can look frozen while it works.
**3. Bend** every joint. Red means too far.
**4. Export** one STL per part. Print, assemble, pose.
No Blender experience needed: the guide shows every click.
<!--/T-->

### Blok 7, grenzen
**Beeld:** geen.
<!--T-->
## Is it right for your character?
**Yes.** Two arms, two legs and a rig. VRoid, Mixamo, Rigify, Daz and more. About 25 cm or taller. VRChat: tested on our own figure, not yet on an avatar bought on BOOTH.
**Not yet.** Fingers, tails and wings.
**Check first.** Results vary by model: some joints may be skipped, so check every joint before you print, even if you see no warning. Test one joint on your printer.
**Blender version.** We recommend Blender 4.5 or newer. Pro also runs in 4.2, but there it can skip many joints. A newer Blender is free and installs next to your old one.
<!--/T-->

### Blok 8, kiezen
**Beeld:** 8, Free naast Pro. Onderschrift: "3D render. Free places one joint at a time. Pro placed nine on this sample robot. Results vary by model."
<!--T-->
## Pick yours.
**Free.** Ball and pin joints, one at a time.
**Personal** (prijs). Joints from your rig, hinges with stops and printer fit tests. For your own figures. Please do not sell the STLs, prints or figures you make with it. Want to sell? Choose Studio.
**Studio** (prijs). The same download, plus a commercial licence: sell the figures, prints and STLs you make. Up to 5 people.
One payment. Every 1.x update is included: 18 since November 19.
<!--/T-->

### Blok 9, vragen (dichtgeklapt)
**Beeld:** geen.
<!--T-->
## Before you buy
**Can it take any pose?** No. Our VRoid sample bends its knees up to 135° and its elbows to about 130°. The head tilts 15 to 20°, the shoulders about 20°. Its arms don't hang straight down. Each leg swings forward up to about 55°, not back or sideways. Every model is different.
**Will the face look as sharp as on screen?** No. VRoid models are open meshes, so Click Joints rebuilds them in steps of about 0.5 mm. Faces, eyes and hair tips come out coarser, and small details can disappear.
**Can a joint break?** Yes, if it's small or the fit is too tight. Make your figure about 30 cm tall and print one joint from your own model first. If the ball doesn't go in, change Opening or Clearance and print that joint again. How well it fits depends on your printer and material.
**No rig?** Place joints yourself with the body-part buttons.
**No 3D printer?** A print service can print the STL files.
**May I print an avatar I bought?** Its own licence decides. Studio covers our add-on, not the avatar.
**What if it doesn't work for me?** You have 14 days to get your money back.
<!--/T-->

### Blok 10, slot
**Beeld:** 1, de robot vooraan met D en de hond. Houdt zijn kop "Your character, made to pose."
<!--T-->
## Clear a spot on your desk.
**Get Click Joints Pro**
<!--/T-->
Daaronder klein: Beginner guide, docs, versies, support.

### Verwerking van de keuring
- **Lengte:** ongeveer 650 woorden, 45% van de huidige pagina. Dat is meer dan een derde, door de zinnen uit de keuring.
- **Moet 1 tot en met 5:** gedaan. De actie staat in één los blok bovenaan in plaats van drie keer (keuze hoofdchat).
- **Cadeau:** de licentietekst van Personal noemt het nergens ("For one person and your own figures (not for sale)"). De cadeauzin is weg uit blok 2 en "gifts" staat niet bij Personal. Let op: op de huidige Gumroad-pagina staat nog wel "for yourself or as a gift".
- **Verkopen bij Personal:** letterlijk de zin van V1, als verzoek en niet als verbod.
- **Indeling:** op telefoon staat de kop boven het beeld. De kortingsregel staat één keer, bovenaan. Galerijbeeld 1 houdt zijn eigen kop "Your character, made to pose."
- **Kan 1 tot en met 6:** ook gedaan. Kan 7 ligt bij V4.

## Staat wat we weglaten in de docs?
Gelezen met curl op 22 dec, 12:46 tot 12:56 NL, https://dortus.com/click-joints/docs/ .
**Staat er al:** installeren, VRoid-import met Bone Dir, maten van kogel en wand (60%, 1,5 en 0,8 mm), proefgewrichten en Opening, hoeken van knie, elleboog, heup en schouder op het voorbeeld, Studio-upgrade, GPL, testuitslagen, Blender 4.5-advies.
**Ontbreekt in de docs:**
1. Eigen licentie van een gekochte avatar, met de VN3-uitleg. Staat alleen op /click-joints/.
2. 14 dagen geld terug. Staat op /click-joints/ en support.html.
3. "Its arms don't hang straight down" (T-houding). Nergens op de vijf gelezen pagina's gevonden.
4. Kan een gewricht breken: geen eigen antwoord, alleen losse uitleg over wanddikte en Opening.
5. Vingers, staarten en vleugels krijgen geen gewricht.
6. Vanaf ongeveer 25 cm. De docs zeggen alleen "about 30 cm".
7. VRChat: niet getest op een avatar van BOOTH. De docs noemen VRChat zonder die grens.
8. Geen printer: een printservice kan de STL's printen.
9. Link naar de gratis VRoid-figuur om eerst te printen.
Advies: 1 tot en met 5 in één blokje "Before you buy" in de docs, vóór de landingspagina live gaat.

## 3. Vijf koppen voor het eerste scherm
**Gekozen door de hoofdchat, voorstel van V1: Character stuck on a screen? Pose it on your desk.** Mijn eigen eerste versie miste het onderwerp: "stuck on your screen" kon ook over je scherm gaan.
1. Stuck on your screen? Pose it on your desk. (vervallen)
2. Your character. In your hand.
3. You made them. Now pose them.
4. Your avatar, as an action figure. (tegenstander in de blinde test)
5. From your screen to your shelf.

## 4. Wat eerlijk moet blijven, en waar
| Wat | Waar | Niet doen |
|---|---|---|
| Het zijn renders | blok 1, onder het eerste beeld, en in de hoek van elk droombeeld | verstoppen onderaan |
| Resultaat verschilt per model | blok 1 kort, blok 3 met de twee ellebogen, blok 7 voluit | "whole figure in one click", "Pro tells you why" |
| 9 van 9 | alleen blok 3, met VRoid-voorbeeld, 30 cm en Blender 5.3 | als algemene belofte |
| Blender 4.5 of nieuwer aanbevolen, 4.2 slaat veel over | blok 7 en de koopkaart | alleen "4.2 or newer" |
| Hoeveel hij beweegt | blok 9, eerste vraag | een houding tonen die Pro niet haalt: bovenarmen langs het lijf kan niet |
| Nooit door ons geprint | nergens beweren; "Test one joint on your printer" in blok 7 | "clicks", "holds a pose", "we printed" |
| macOS | weglaten, nooit getest | overnemen van Cleave |

**Kerstprijs:** er staan geen vaste bedragen in de tekst; Gumroad vult ze in. **Voor plaatsing nakijken:** "18 so far" en het citaat, letterlijk overgenomen van onze huidige pagina.

## 5. Kan onze Gumroad-pagina ook zo'n landingspagina krijgen?
**Ja, en ik vond geen kosten.** Gumroad noemt het "Custom product landing pages" ([help](https://gumroad.com/help/article/353-custom-product-landing-pages)). Een extra prijs staat er niet; de [prijspagina](https://gumroad.com/pricing) zegt "no monthly charges", alleen 10% plus $0,50 per verkoop (30% via Discover).
- **Bij ons staat het aan:** de hoofdchat zag "Landing page" op 22 dec in tab Share van Pro.
- **Aanzetten:** zie "Publiceren, letterlijk" onderaan.
- **Grenzen:** één HTML-bestand, hooguit 500.000 tekens en **25 beelden**. Beeld en video alleen vanaf Gumroad zelf. YouTube speelt niet af, alleen als link. Downloadlinks werken niet, dus "Try it free" gaat naar een productpagina.
- **Gevaar:** de pagina vervangt alles, ook prijs en koopknop. Elke knop krijgt `data-gumroad-action="buy"`; prijzen `data-gumroad-field="price"` met `data-gumroad-option="Personal"`. Na plaatsen altijd zelf doorklikken tot de kassa.
- **Terug kan:** "Remove landing page" zet de gewone pagina terug. Gumroad bewaart geen oude versies, dus ons HTML-bestand zelf bewaren.
- **Advies:** eerst deze tekst en de beelden goedkeuren, de gewone pagina bijwerken als vangnet, dan pas de eigen pagina.

### Publiceren, letterlijk (code en help gelezen 22 dec, zelf niets geprobeerd)
**Kan het zonder wachtwoord te typen? Ja, met één klik van Thijs.** Drie routes bekeken:
- **"Copy prompt" in de browser:** kopieert alleen een opdracht voor een AI-agent. Plaatst niets.
- **Ingelogde browser alleen:** nee. Het dashboard weigert de pagina op te slaan: "Use the API to publish custom_html; the dashboard only supports removing it."
- **gumroad-cli met `gumroad auth login`:** ja. Hij toont een link en een code. Thijs opent de link in de Chrome waar hij al op Gumroad is ingelogd, vergelijkt de code en klikt **Authorize**. Geen sleutel, geen wachtwoord. De code verloopt na 10 minuten.

**Eerst een ja van Thijs op de toegang.** De toestemming is breder dan de pagina: producten, verkopen, uitbetalingen bekijken en mails. De sleutel komt als gewoon bestand in `%APPDATA%\gumroad\config.json` op de HP, buiten de repo. Een smallere toegang biedt het programma niet. Daarom na afloop uitloggen (stap 8). De klik op Authorize is van Thijs zelf.

In PowerShell:
1. Programma halen, zonder installatie: `$d="$env:LOCALAPPDATA\gumroad"; Invoke-WebRequest https://github.com/antiwork/gumroad-cli/releases/latest/download/gumroad-cli_windows_amd64.zip -OutFile "$env:TEMP\gumroad-cli.zip"; Expand-Archive "$env:TEMP\gumroad-cli.zip" $d -Force; $g="$d\gumroad.exe"`. Vergelijk `Get-FileHash "$env:TEMP\gumroad-cli.zip"` met `checksums.txt` op de [releasepagina](https://github.com/antiwork/gumroad-cli/releases/latest).
2. Inloggen, één keer en nooit in een herhaling: `& $g auth login`. Thijs opent de link, controleert de code en klikt Authorize. Controle: `& $g auth status`.
3. Per beeld (JPG, PNG of GIF, geen WebP): `& $g media upload "C:\pad\beeld.jpg" --json --jq '.media.url' --no-input`. Zet de link in `beelden.json`.
4. `python ontwerp/winkelset/vul_in.py`
5. Proef zonder plaatsen: `& $g products page preview cswvkr ontwerp/winkelset/landing-klaar.html --json --no-input`. In `sanitization_report` mogen alleen twee `meta`-tags staan, en er mag geen `warning` over de koopknop zijn.
6. Plaatsen: `& $g products page publish cswvkr ontwerp/winkelset/landing-klaar.html --json --no-input`.
7. Bekijken op telefoon en computer, en Personal en Studio doorklikken tot de kassa: juiste optie, juiste prijs, korting erop. Mis? `& $g products page clear cswvkr --yes`, of in Gumroad tab Share, "Remove landing page".
8. Klaar: `& $g auth logout --yes` wist alleen het bestand op de HP. De sleutel zelf verloopt niet vanzelf. Trek hem daarom ook in op https://gumroad.com/settings/authorized_applications , bij Gumroad CLI.
