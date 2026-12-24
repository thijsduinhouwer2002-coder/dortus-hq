# Keuring Pro-teksten winkels (velden 1.1, 2.1, 2.2, 3.1, 5.1, 6.1, 9.1 en de zin van D65) · D67 · do 24 dec 2026, 03:50 NL
**Akkoord zoals ze er staan: nee.** Plaklijst 6,5 (feiten 8, koper 6, regels 6). Zin van D65 7. **Met de teksten uit deel 4 kan het na een ja van Thijs in een ronde geplakt worden.** Die teksten zijn van mij, dus een ander leest ze nog een keer. Op Gumroad en itch staan alle vijf oude zinnen nog live (GEZIEN, curl). Superhive niet gekeken; de oude tekst van 2.1 staat wel in onze plakkopie van 22 dec.

## 1. Kloppen de getallen?
| Getal | Bron | Oordeel |
|---|---|---|
| 9 van 9, een voorbeeldavatar | D met de verkochte 1.2.30, 30 cm, Blender 5.3.0: `dortus-lokaal/week-1218/werk/d/bouw.json` | GEZIEN |
| 8, 6, 3, 3, 2 en 0 | **Ruwe meting niet gevonden.** `git log -S` op alle takken en alle `pt/*` geeft alleen teksten die ernaar verwijzen; ook niet in dortus-site, -uitgaven of -lokaal. `nachtwerk/pro-metingen/vroid.json` staat in geen enkele tak | DERDEN. Wel per figuur uitgeschreven op dortus.com/click-joints/docs/, en dat telt goed op |
| 7 van 9, eigen figuur met Mixamo-rig | architectuur.md r201 (1.2.24), docs (1.2.21) | GEZIEN, niet met 1.2.30 |
| 4 van 9, model van een koper | architectuur.md r201, 1.2.24 | GEZIEN, niet met 1.2.30. "Only the two elbows" is een oudere meting |

- **"All with clothes" moet weg.** Het klinkt alsof de avatar met 9 geen kleren had, maar D draagt een rok (architectuur.md, `dun.py`). Kleding is dus niet bewezen als oorzaak.
- **"Two sample avatars got all 9" nog niet.** E kreeg 9 met de verkochte zip (17 dec) en 9 in twee proefruns (18 dec), maar 8 in een run van 17 dec met een bijna gelijke zip.
- **De avatar in de galerij (G)** kreeg 8 met 1.2.30 (GEZIEN, `winkelset-2212/figuren/vroid-g.log`). Dat staat al bij het beeld op itch en Superhive en op Gumroad in 1.6, dus het hoeft niet nog eens in 1.1, 2.1 en 3.1.
- **Eerst de meting, dan sterker:** de HP-chat vroeg het project om 03:17 om de ruwe meting. E19 kan de zes plus D en E zelf nameten (`e19-meet-vroid.py --fase 1`); om 03:44 lag er nog geen uitslag. Wijkt die af, dan eerst dortus.com aanpassen, dan de winkels.

## 2. Als koper met een eigen VRoid-figuur
- **Snap ik het?** De plaklijst: half. Vijf metingen achter elkaar, en nergens welke negen gewrichten. D65 noemt ze wel en is duidelijker.
- **Eerlijk behandeld?** Ja, bij allebei. **Wil ik het nog?** Bij de plaklijst twijfel ik: "How many it places depends" komt voor ik weet wat ik krijg, en "skipped both hips" plus "Pro 1.2.24" klinken als een foutenlijst. Daar wordt het een excuusbrief.
- **Wat ontbreekt:** wat ik zelf kan doen als een gewricht wordt overgeslagen. Dat bestaat al: de lichaamsdeelknoppen (dortus.com zegt "to try it by hand").

## 3. Beloften die werk per klant geven
1.1, 2.1, 3.1 en D65 beloven "send us your character, we'll show you, free". Bij mij is dat weg. **Een proefdemo die een koper zelf kan draaien bestaat niet.** Wat er wel is: de gratis versie en 14 dagen geld terug (bundel 30). De gratis versie voorspelt niet hoeveel gewrichten Pro zet, dus dat beloof ik nergens.
**Let op:** dezelfde belofte staat al live in aparte alinea's: Gumroad Pro (2x), itch Pro (2x), Superhive, beide gratis pagina's, een itch-devlog en dortus.com (/click-joints/ en docs). Weghalen is een aparte vraag aan Thijs. Bij ja:
- Zin bovenaan bij Pro: `Not sure it works on your character? Try the free version on it first. And you have 14 days to get your money back.`
- Alinea "See your own character first" bij Pro: `Try your own character first. Get the free version, scale your character to about 30 cm, click Make watertight and place one joint. You see the cut and how far it bends before you pay. It can't tell you how many joints Pro will place, but you have 14 days to get your money back.`
- Op de twee gratis pagina's: de alinea of zin over "Pro demo" weghalen, niets ervoor terug.
- BOOTH: de tekst van D43 en D62 raadt zelf ook de gratis demo aan (無料デモ); dan daar mee veranderen.

## 4. Definitieve tekst per veld (oude tekst: zie de plaklijst)
**1.1 Gumroad Pro en 3.1 itch Pro, zelfde tekst:**
> Click once. Pro reads the rig and cuts your character into parts that move, with up to nine joints: neck, shoulders, elbows, hips and knees. How many fit depends a lot on your model. One VRoid sample avatar got all 9. Six other VRoid characters got 8, 6, 3, 3, 2 and 0. Our test figure with a Mixamo rig got 7 and one buyer's own Mixamo model got 4, both with earlier Pro versions. Did Pro skip a joint? You can try to place it by hand. Want to try first? The free version puts joints in your own character one at a time. And you have 14 days to get your money back on Pro.

**2.1 Superhive, alinea:** zelfde tekst, maar de laatste zin wordt:
> If Pro doesn't work for you, message us within 14 days of buying and you get your money back.

**2.2 Superhive, FAQ:**
> Results differ a lot per model. Pro tries nine joints and skips the ones that don't fit. One VRoid sample avatar got all 9. Six other VRoid characters got 8, 6, 3, 3, 2 and 0: both elbows fit on five of them, both knees and both hips on two. With earlier Pro versions, our test figure with a Mixamo rig got 7, without the hips, and one buyer's own Mixamo model got 4: both elbows and both knees. You can try to place a skipped joint by hand.

**5.1 Gumroad gratis** (de zin erna, "Some joints may be skipped", blijft):
> Pro tries nine joints in one click: neck, shoulders, elbows, hips and knees. How many fit depends a lot on your model. One VRoid sample avatar got all 9. Six other VRoid characters got 8, 6, 3, 3, 2 and 0. One buyer's own Mixamo model got 4 with an earlier Pro version. Start here: place one joint in your own character with this free version.

**6.1 itch gratis** (komt na "Pro: one button."):
> It tries nine joints, and how many fit depends a lot on your model: one VRoid sample avatar got all 9, six others got 8, 6, 3, 3, 2 and 0. Try one joint in your own character with this free version first.

**9.1 Bundel** (komt na "Click Joints Pro:", dus kleine letter; geen 14 dagen, want hier geldt 30):
> it tries nine joints in one click, and how many fit depends a lot on your model. One VRoid sample avatar got all 9. Six other VRoid characters got 8, 6, 3, 3, 2 and 0. One buyer's own Mixamo model got 4 with an earlier Pro version: both elbows and both knees. Want to try first? The free version of Click Joints puts joints in your own character one at a time.

## 5. Spreken de winkels en dortus.com elkaar tegen?
- **Getallen: nee.** 9, dan 8, 6, 3, 3, 2, 0, dan 7 en 4 staan zo op /click-joints/ en in de docs. Tot het plakken wel: de winkels noemen nog 9, 8 en "only the two elbows". "All with clothes" staat op dortus.com nog wel; daar ook weghalen.
- **Koper:** onze docs beloven een uitslag van een klant alleen te tonen na een ja. Dat ja vond ik niet. Is het er niet, dan de zin over de koper overal weg, ook op dortus.com.
- **Plakken:** alleen deze zeven velden. Zet "free version" op dezelfde link als "Try it free" op die pagina. Controle: "only the two elbows" nul keer, "8, 6, 3, 3, 2 and 0" een keer (Superhive twee keer).
