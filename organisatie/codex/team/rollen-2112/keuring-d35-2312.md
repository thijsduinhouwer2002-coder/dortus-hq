# Keuring D35, blok "Will it work on your character?" op /click-joints/, wo 23 dec 2026, aparte Claude-keurder
Wat ik keurde: `d35-clickjoints-2312.patch` op een kopie van 4caed78; live is gelijk aan de basis (GEZIEN, curl).
**Akkoord: nee. Cijfer 7.** Neem V1 tot V7 letterlijk over, dan is het een 8 en akkoord zonder nakeuring. Wel eerst in een browser op 360 en 1280 breed bekijken.
## Moet (oude tekst zoeken, hele alinea vervangen)
- **V1, kop (zin zonder werkwoord, reclametoon).** `Turn your VRoid, VRChat or Mixamo character into a figure you can 3D print and pose. Pro reads the rig and adds the joints in one click.`
- **V2, inleiding ("9 of 9" waarvan? en een avatar is op het scherm geen 25 cm).** `Pro needs a rig, two arms and two legs, and works best from about 25 cm tall. It tries nine joints: neck, shoulders, elbows, hips and knees. In our tests it placed:`
- **V3, VRoid (telegramstijl).** `All 9 on one sample avatar. On another it skipped the neck, so that head doesn&rsquo;t turn.`
- **V4, Mixamo (verouderd, maakt ons slechter dan we zijn).** "Only the two elbows" is gemeten met 1.2.21. Hetzelfde model gaf met 1.2.24 vier gewrichten: ellebogen en knieën (GEZIEN, uitslag.json, staat bij Thijs). `7 of 9 on our test figure, without the hips. On one buyer&rsquo;s own model an earlier version placed only the two elbows.` Zet onder `#results` op dezelfde pagina ook `an earlier version placed` in plaats van `Pro placed`.
- **V5, VRChat (geen uitslag, dus geen antwoord).** Wij maten 9 van 9 op ons eigen kale figuur met CATS- en Unity-namen (GEZIEN in `architectuur.md`, #1153, rond 1.2.18). `All 9 on our own bare test body with VRChat bone names. We haven&rsquo;t tried a BOOTH avatar yet. A long skirt or coat can get in the way of the hip joints.`
- **V6, "No rig? Place joints yourself ..." (opgeknipt, en gratis ontbreekt).** `Not sure about yours? <a href="#install" data-umami-event="naar-gratis" data-umami-event-pagina="click-joints" data-umami-event-plek="yours">Try one joint with the free version first</a>.`
- **V7, "What you get" (zeven losse zinnetjes, vraag en antwoord als in een reclame; veel staat al boven).** `Use Blender 4.5 or newer if you can. Pro runs in 4.2 too, but it can skip many joints there. If it doesn&rsquo;t work for you, you have 14 days to get your money back on Gumroad.`
## Binnen tien seconden duidelijk?
VRoid: ja. Mixamo: ja, "misschien", en dat is eerlijk. VRChat: in D35 nee, met V5 wel. De drie kaarten met de naam van het figuur als kop werken goed.
## Klopt
- Gumroad (GEZIEN, curl): $19, $49, 30% tot 27 dec 06:59 NL, 14 dagen, 1.x-updates, 4.5 als advies, 25 cm, en dezelfde aantallen als D35. VRoid: 9 en 8 staan in de logs van 1.2.30 (D en G). Een derde voorbeeld (E) gaf 8 en later 9: "one sample" is dus voorzichtig, laten staan.
- Mixamo 7 van 9: ook met 1.2.24 en 1.2.25 gemeten, niet alleen 1.2.21. In 4.2.0 gaf 1.2.30 op het VRoid-voorbeeld 2 van 9, dus de waarschuwing is terecht.
## Quick Start op de telefoon
Nagerekend met onze letters: het blok is 1.102 px op 360 breed, met V1 tot V7 ongeveer 1.040. Dat schaadt gratis gebruikers nauwelijks: Quick Start is voor Pro, en "Free edition" en de link naar de negen stappen staan er al boven. V6 geeft ze in het blok zelf ook een weg. Nog korter kan alleen door de koopknop of een kaart te schrappen; niet doen.
## Kerstscript m61
Werkt (zelf gedraaid op een kopie, met D35 en met V1 tot V7): UITSLAG SCHOON, op deze pagina gaan alleen de kerstregel en het script weg, de nieuwe knop houdt $19. Tot die tijd wordt hij $13.30 (regel uit `sale-2212.js` nagespeeld). HTML sluit, geen dubbele id's of dode ankers. De patch past op de site van nu.
## Kan
- Het Mixamo-model van de koper en het VRChat-figuur opnieuw draaien met 1.2.30. Blijft het 4 en 9, vervang "two elbows" dan overal tegelijk: deze pagina, docs, gidsen, Gumroad, itch.
- In `bronnen.py`: `dortus-cj-yours`, `naar-resultaten` en plek `yours` toevoegen, zoals D35 zegt. "Will it work" staat nu drie keer op de pagina; de vraag onderaan kan later weg.
## Niet gecontroleerd
De pagina in een browser, Superhive, een nieuwe meting met 1.2.30, en een vergelijking in beeld met Cleave.
