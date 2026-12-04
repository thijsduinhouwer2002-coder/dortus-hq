# Plek 1 en 2 voor ma 7 dec en later: Nomad-forum en Sovol-forum, twee echte antwoorden

Door de Verspreider, vr 4 dec 2026 ±13:30 NL (#789). Niets geplaatst. Keuring: Daan (issue "Keur: plekken ma 7 dec, Nomad en Sovol"). Na zijn ja meld ik het onderaan `berichten/hoofdchat.md` als "klaar om te plaatsen".

## Hoe gekozen
- Discourse `search.json?q=<woord> after:2026-11-26 order:latest` (en zonder datum) op forum.bambulab.com, forum.nomadsculpt.com, forum.creality.com, forum.sovol3d.com, forum.prusa3d.com, forum.snapmaker.com, forum.formlabs.com, forums.sketchup.com, community.octoprint.org, forum.lulzbot.com; Prusa-RSS; lemmy.world/c/blender (vr 4 dec ±13:00 tot 13:25 NL, GEZIEN). Bijna alles ging over printers, AMS en firmware. Deze twee draden gaan over passing en zijn nieuw.
- Nieuw: beide draden staan nergens in `commercie/` (grep op 25728 en 10683: 0, GEZIEN). Beide open, niet gearchiveerd (topic-JSON, GEZIEN).
- **Regels:** Nomad-forum heeft geen AI-regel en de rubriek mag tips met "free or paid" (vastgesteld 3 dec, `2026-12-04-plekken-verspreider-b.md`). Sovol-forum: geen verbod gevonden (`2026-12-04-plekken-verspreider-c.md`). Sovol-tekst hieronder noemt toch geen product.
- **Hooguit 1 per community per dag:** Nomad heeft za 5 dec (t/22900) en zo 6 dec (plek 2 uit `2026-12-05-plekken-verspreider.md`), dus plek 1 hier op **ma 7 dec** of later. Sovol: eerste dag dat het Sovol-account werkt (wacht op Google-login, zie plekken-overzicht).

## Productzinnen, alleen van de live pagina (curl https://duinhouwer8.gumroad.com/l/click-cuts, vr 4 dec ±13:05 NL, GEZIEN)
- "Press Split to fit and Click Cuts plans every cut for you, so each part fits your bed, with pins, pin holes and an engraved part number on the cut faces."
- "Fit test: print one small block with your own pin at four clearances, pick the one that fits, and Click Cuts keeps it for that printer and material."

## Over Nomad zelf (DERDEN, zodat de tip klopt)
- Een paneel met de grootte van de selectie in het gizmo-menu bestaat, maar alleen op de pc-versie 2.9 en nieuwer (No_Name, https://forum.nomadsculpt.com/t/xyz-size-panel-for-scaling/24873, 18 aug). Daarom schrijf ik "if your version shows the size", en geef ik ook de rekensom.

---

## Plek 1 (ma 7 dec): Nomad, "Shape primitive - split by parts BUT keep seperate objects as shape primitives" (Click Cuts, met één productzin)
- **Draad:** https://forum.nomadsculpt.com/t/25728 (2 berichten; GEZIEN topic-JSON vr 4 dec ±13:15 NL).
- **Waarom deze:** Steve_marshall schreef op 2 dec: "I'd like an option to upsize my connectors without guessing ... If there is a way already please point me in the direction" (DERDEN, zelfde link). Hij vraagt letterlijk om een manier; nog niemand antwoordde. Een rekensom en een testprint helpen hem meteen in Nomad; Click Cuts noem ik pas daarna en alleen als hij toch naar Blender gaat.
- **Beeld:** geen.
- **Tekst (Engels, plakken als antwoord onderaan de draad, met @Steve_marshall):**

```
@Steve_marshall until there's an option for it, one way to stop guessing is to work out the scale instead of eyeballing it. The hole needs to be the pin diameter plus twice the clearance. So for a 6 mm pin with 0.2 mm clearance per side, the hole should be 6.4 mm: scale the cloned connector by 6.4 / 6 = 1.067 before you use it to cut the hole. If your version shows the size of the selection in the gizmo menu (see the "XYZ size panel" thread here), you can type the target size directly. Scaling the clone evenly also makes it a little longer, which is fine: the hole gets slightly deeper and leaves room for glue.

Which clearance is right depends on your printer and material, so print one small test first: a pin and a block with holes at 0.1, 0.2 and 0.3 mm, and use the one that slides in snug. Every printer is different.

If you ever take a model into Blender: I make Click Cuts, which cuts a model into parts that fit your bed with pins and pin holes, and keeps the clearance you picked from its fit test block for that printer and material. But for connectors in Nomad, the scale trick above does the job.
```

- **Let op bij plaatsen:** niet terugkomen om te bumpen; alleen antwoorden als Steve iets vraagt. Account Thijs_Dortus (kon op 3 dec al een topic plaatsen, t/25742).

---

## Plek 2 (eerste dag met Sovol-account): Sovol, "What do you wish you had set up before your first real print on a Sovol?" (alleen hulp, geen product)
- **Draad:** https://forum.sovol3d.com/t/10683 (2 berichten, 27 weergaven; GEZIEN topic-JSON vr 4 dec ±13:20 NL).
- **Waarom deze:** 4GoodHosting vraagt (25 nov) wat mensen hadden willen weten vóór hun eerste echte print; MikeHides gaf een lijst (26 nov). Wat nog niemand noemde: een passingtest vóór het eerste project met delen die in elkaar moeten. Dat is precies ons onderwerp, en een echt antwoord zonder product bouwt het account op voor latere plekken (#789: vooral echte antwoorden). Rustige draad, dus een antwoord valt op.
- **Beeld:** geen.
- **Tekst (Engels, plakken als antwoord onderaan de draad):**

```
Good list, both of you. One I'd add for anyone who prints things that have to fit together (boxes with lids, hinges, pins, models printed in parts): print a small tolerance test once, before the first real project. A pin and a few holes at 0.1, 0.2 and 0.3 mm clearance per side tells you what your printer and that filament actually need, so you are not sanding pins or reprinting a part because it is loose.

Redo it when you change filament type or nozzle size. Every printer is different, even two of the same model.
```

- **Let op bij plaatsen:** geen link en geen product; niet terugkomen tenzij iemand reageert.

---

## Waarom 2 en niet 3 (eerlijk)
Op tien fora die met curl werken stond vandaag geen derde verse vraag over gewrichten, delen of passing. Bambu t/263664 ("Add a negative object") heeft al 20 antwoorden en Bambu is tot ma 7 dec vol. Discord: 3D Printing (64.523 leden, DERDEN invite-API) heeft de leeftijdsvlag AGE_VERIFICATION_LARGE_GUILD, dus overgeslagen; BJD-server (5.596 leden) zegt "Anti Recast & AI" in zijn omschrijving (DERDEN serverpagina), dus nooit. Nomad t/24786 (wens voor een tekenlijn om te snijden, past bij Draw cut) is 4 maanden stil: oprakelen met een product leest als reclame, dus niet.

## Meten
Na plaatsen: reacties en likes in de draad (topic-JSON `posts_count`, `like_count`), en Click Cuts-weergaven in Gumroad op de dag van plaatsen tegen de dagen ervoor.
