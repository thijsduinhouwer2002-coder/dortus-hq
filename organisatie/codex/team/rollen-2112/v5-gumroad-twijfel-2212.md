# Gumroad: twijfel vlak voor de koopknop · V5, di 22 dec 2026, 19:50 NL
**Uitslag: op een telefoon staat de koopknop boven onze tekst. Alle antwoorden op twijfel (proef met eigen model, wat zit erin, waarom niet gratis) staan eronder. Zet de belangrijkste in de vakjes bij de knop.**
Bron: gewone curl op de pagina's en hun `.json`, 19:45 (GEZIEN). De volgorde komt uit de openbare code van Gumroad (DERDEN, [Product/index.tsx](https://github.com/antiwork/gumroad/blob/main/app/javascript/components/Product/index.tsx)): beelden, titel, prijs, versiekeuze, **knop**, Summary, garantie, en dan pas de beschrijving. Niet op een echte telefoon bekeken, geen kassa geopend.

## Wat de koper ziet
| | Click Joints Pro | Click Cuts | Cleave |
|---|---|---|---|
| Eerste beeld | drie figuren in delen, "Your character, made to pose." | dun zwaard, links bijna de helft leeg, "Make it life-size." | gevleugeld figuur in kleurdelen, drie korte voordelen |
| Eerste zin tekst | "30% off Personal and Studio through December 26." | "Too big for your printer? Print it in parts." | "Too big to print? Split it." |
| Prijs | $13.30 staat in de pagina, XMAS30 vanzelf aan: duidelijk | $19, geen korting | €20; 9 beoordelingen (4,6) |
| Snap ik het in 5 seconden (GOK) | ja, door beeld plus titel | ja door de titel, minder door het beeld | ja |
| Open twijfel bij de knop | werkt het met míjn figuur, en wat krijg ik? | waarom niet gratis in mijn slicer? | geen geld terug |

## 1. Pro: de twee vakjes bij de knop (Gumroad: versie Personal en Summary)
- **Nu, Personal, vlak boven de knop:** `For one person and your own figures. Please do not sell the STLs, prints or figures you make with it. Want to sell later? Upgrade to Studio for $30.`
- **Wordt:** `Joints from your rig, hinges with stops and printer fit tests. One payment, every 1.x update included, 14 days to get your money back. For one person and your own figures: please do not sell the STLs, prints or figures you make with it. Want to sell later? Upgrade to Studio for $30.`
- **Nu, Summary, vlak onder de knop:** `Your VRoid, VRChat or Mixamo character as a poseable figure you can 3D print. This Blender add-on reads the rig and places the joints in one click. Results vary by model. No Blender experience needed.`
- **Wordt:** `Your VRoid, VRChat or Mixamo character as a poseable figure you can 3D print. This Blender add-on reads the rig and places the joints in one click. Results vary by model. Not sure about yours? Email the rigged model to thijs@dortus.com first and see the joints Pro places, free. No Blender experience needed.`
- **Waarom:** het laatste wat de koper nu voor de knop leest, is wat niet mag. De beperking blijft staan, maar na wat hij krijgt. "Results vary by model" zaait twijfel; de gratis proef neemt die weg, maar staat nu pas onder de knop in de beschrijving. Alle zinsdelen staan al goedgekeurd op de pagina.
- **Bewijs:** [Split 3D Print](https://auerblender.gumroad.com/l/kxxyq) (26 beoordelingen, 4,9) zegt in de versie "The complete add-on. One seat [...] Lifetime updates." [CatPin](https://alexsokol.gumroad.com/l/catpin) (2.319 verkopen) zegt "For one person. For Hobby and Work". Beide, en Cleave, geven geen geld terug ("No refunds allowed"): onze 14 dagen is een echt voordeel. GEZIEN.

## 2. Pro: droom als eerste zin, korting en belasting eronder
- **Nu, de eerste vier alinea's:** `30% off Personal and Studio through December 26. Already applied at checkout.` / `Prices exclude tax. Sales tax or VAT is added at checkout where it applies.` / `Character stuck on a screen? Pose it on your desk.` / `Click Joints Pro is a Blender add-on that turns your 3D character into a poseable figure you can 3D print.`
- **Wordt, zelfde zinnen in deze volgorde:** `Character stuck on a screen? Pose it on your desk.` / `Click Joints Pro is a Blender add-on that turns your 3D character into a poseable figure you can 3D print.` / `30% off Personal and Studio through December 26. Already applied at checkout.` / `Prices exclude tax. Sales tax or VAT is added at checkout where it applies.`
- **Waarom:** Gumroad maakt van de eerste zinnen ook de tekst voor zoekmachines en linkvoorbeelden. `og:description` is nu letterlijk "30% off [...] Prices exclude tax. Sales tax or VAT is added at checkout where it applies...", zonder één woord over het product (GEZIEN). Dat gaat mee met elke link die wij sturen. Na 26 dec begint hij zelfs met belasting.
- **Nieuw tegenover V1:** V1 keurde belasting onder de korting goed; die twee blijven samen. Het linkvoorbeeld was toen niet bekeken. Bij Click Cuts en de bundel zette V1 de droom al bovenaan.
- **Bewijs:** het linkvoorbeeld van Cleave: "Too big to print? Split it. A Blender add-on that splits big STL models along their natural joints..." (GEZIEN).

## 3. Click Cuts: "waarom niet gratis in mijn slicer?" bij de knop (Summary)
- **Nu:** `Your helmet, statue or prop in parts that fit your printer bed. This Blender add-on plans the cuts and adds pins, pin holes and part numbers. Print the small fit test first to see which clearance fits your printer.`
- **Wordt:** `Your helmet, statue or prop in parts that fit your printer bed. A slicer cuts one plane at a time. This Blender add-on plans all the cuts, adds pins, pin holes and part numbers, and checks every part. Print the small fit test first to see which clearance fits your printer.`
- **Waarom:** het gratis alternatief is de grootste twijfel (GOK), en ons antwoord staat pas onder "Before you buy". De zinsdelen komen uit dat antwoord.
- **Bewijs:** Cleave beantwoordt dit vroeg op de pagina, vóór de werkwijze: "Why not just bisect it by hand? You can. Bisect gives you a flat cut and two loose halves." (GEZIEN).

**Volgorde:** 2, 1, 3. Alleen tekst, geen prijs of beeld. Eerst apart laten keuren. Dat dit een verkoop oplevert is een GOK: met zo weinig verkopen is het deze week niet te bewijzen.
