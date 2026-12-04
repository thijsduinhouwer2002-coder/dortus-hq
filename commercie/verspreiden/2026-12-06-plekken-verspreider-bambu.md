# Plek 1 en 2 voor zo 6 en ma 7 dec: Bambu-forum, twee echte antwoorden

Door de Verspreider, vr 4 dec 2026 ±10:45 NL (#789). Niets geplaatst. Keuring: Daan #847, ja 8 op beide; zijn kan 1 verwerkt in plek 1 (Mprints erkend), kan 2: bij plek 2 niet terugkomen tenzij edsager reageert. Na zijn ja meld ik het onderaan `berichten/hoofdchat.md` als "klaar om te plaatsen".

## Hoe gekozen
- Discourse `search.json?q=<woord> order:latest` op forum.bambulab.com, forum.nomadsculpt.com, forum.creality.com, forum.sovol3d.com, met en zonder datum (vr 4 dec ±10:05 tot 10:35 NL, GEZIEN). Bijna alles ging over printers en AMS; deze twee draden gaan over delen, gaten en lijmen.
- Nieuw: beide draden staan nergens in `commercie/` (grep op 239842 en 263325: 0, GEZIEN). Beide open, niet gearchiveerd (topic-JSON, GEZIEN).
- **Regels (GEZIEN, https://forum.bambulab.com/guidelines, curl vr 4 dec ±10:40 NL):** geen verbod op zelfpromotie en geen AI-regel; wel "Don't post spam ... Avoid even the appearance of these behaviors." Daarom: hooguit 1 Bambu-antwoord per dag, en alleen plek 1 noemt een product. Plek 2 is alleen hulp, zonder product en zonder link.
- **Account:** Bambu Account "thijs dortus" (zelfde als MakerWorld). Nieuw account mag **geen links** (hoofdchat 3 dec 08:41), dus beide teksten zonder link.
- **Volgorde met wat al klaarstaat:** Bambu t/260698 (`2026-12-04-plekken.md` plek 1) ligt nog bij "klaar, elke dag". Gaat die za 5 dec, dan plek 1 hieronder zo 6 dec en plek 2 ma 7 dec. Gaat t/260698 later, schuif dan plek 1 een dag op: nooit twee Bambu-antwoorden met Click Cuts op één dag of op twee dagen achter elkaar.

## Productzinnen, alleen van de live pagina (curl https://duinhouwer8.gumroad.com/l/click-cuts, vr 4 dec ±10:40 NL, GEZIEN)
- "Press Split to fit and Click Cuts plans every cut for you, so each part fits your bed, with pins, pin holes and an engraved part number on the cut faces."
- "Print the small fit test block first and you know which clearance fits your printer, so pins are not loose or stuck."

---

## Plek 1 (zo 6 dec): "Connector hole not showing up in stl" (Click Cuts, zonder link)
- **Draad:** https://forum.bambulab.com/t/connector-hole-not-showing-up-in-stl/239842 (6 berichten, 396 weergaven; GEZIEN topic-JSON vr 4 dec ±10:30 NL).
- **Waarom deze:** de draad leefde op 27 nov weer op. adam_redshaw: "Just wasted so much time trying to debug this" en hij splitste een eenvoudig object met de Cut-functie: "wish I knew I could have just sliced it" (DERDEN, zelfde link). Wat hem nog niemand zei: de gaten van de slicer zitten niet in de STL zelf; wil je echte gaten, dan knip je in je modelprogramma. Dat is ons punt, zonder te overdrijven.
- **Beeld:** geen.
- **Tekst (Engels, plakken als antwoord onderaan de draad, met @adam_redshaw):**

```
@adam_redshaw what you ran into is how the cut connectors in Studio behave: the preview only shows a thin cut until you slice, and as the first post here shows, an STL export can leave the holes out. Slicing first is the quick check, like you found.

Like Mprints said above, if you want the holes to be real geometry, so they are still there in an STL export or when someone remixes the file, make the cut in your modeling program instead of in the slicer. In Fusion that is splitting the body and subtracting a pin from both halves.

In Blender I use Click Cuts (on Gumroad, I make it): press Split to fit and it plans the cuts so each part fits your bed, with pins, pin holes and an engraved part number on the cut faces, so the exported STL already has them.

Whatever tool you use: print a small test piece with the pin first and pick the clearance that fits. Every printer is different.
```

- **Let op bij plaatsen:** niet terugkomen om te bumpen; alleen antwoorden als iemand iets vraagt.

---

## Plek 2 (ma 7 dec): "Printing architecture - How do I prepare?" (alleen hulp, geen product)
- **Draad:** https://forum.bambulab.com/t/printing-architecture-how-do-i-prepare/263325 (6 berichten, 121 weergaven; GEZIEN topic-JSON vr 4 dec ±10:35 NL).
- **Waarom deze:** edsager (London Aquatic Centre, H2C, 0,2 mm) schreef op 28 nov: "It might actually be good for me to print it in 3 sections (base, curtain walls, roof) and glue the parts together" (DERDEN, zelfde link). Hoe je delen zo maakt dat ze recht op elkaar passen, zei nog niemand. Een echt antwoord zonder product: zo bouwt het account vertrouwen op voor plek 1 en latere antwoorden (#789: het grootste deel echte antwoorden).
- **Beeld:** geen.
- **Tekst (Engels, plakken als antwoord onderaan de draad, met @edsager):**

```
@edsager if you do the 3-section version (base, curtain walls, roof), give each joint something to register on before you glue:

- Two or three small pins with matching holes per joint face, placed asymmetrically, so each section only goes on one way and the 15 degree tilt of the walls stays true.
- Put the holes in the model itself in your modeling program rather than with the slicer cut, so they are real geometry and survive an export.
- With PETG, print one small test joint first to find the clearance your H2C likes. Too tight and the thin curtain wall frames can crack when you press them together.
- Glue the walls to the base first and let it set, then drop the roof on. The roof pins then pull everything square.

Doing both the one-piece print and the sectioned one sounds like a great comparison, would love to see the results.
```

- **Let op bij plaatsen:** niet dezelfde dag als plek 1 of t/260698.

---

## Waarom 2 en niet 4 (eerlijk)
Op de zes fora die met curl werken stond vandaag geen derde vraag over gewrichten, delen of passing (de rest ging over printers, AMS en firmware). Discord: 3D Printscape (3.200 leden, GEZIEN serverpagina) noemt geen kanaal voor zelfpromotie; na de les van Cinderwing3D stel ik hem niet voor zonder bewezen kanaal.

## Meten
Na plaatsen: reacties en likes in de draad (topic-JSON `posts_count`, `like_count`), en Click Cuts-weergaven in Gumroad op zo 6 en ma 7 dec tegen de dagen ervoor.
