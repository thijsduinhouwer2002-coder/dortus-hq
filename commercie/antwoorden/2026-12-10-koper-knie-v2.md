# Antwoord aan de koper van Click Joints Pro over de knie, versie 2 met 1.2.21 (concept, 10 dec 2026)

Status: VERZONDEN 10 dec. GEKEURD (keuring 1 nee, nakeuring 10 dec akkoord ja, aparte keurder; kapitein Click Joints). De hoofdchat verstuurt, alleen als 1.2.21 live staat in de winkel van de koper. Niet verstuurd. Vervangt `2026-12-09-koper-knie.md` (die is nooit verstuurd).
Versturen: alleen de hoofdchat, persoonlijk vanaf thijs@dortus.com, als antwoord in de bestaande draad (naam en adres staan bij Thijs). Telt mee in de 20 per dag.
**Alleen versturen als Pro 1.2.21 live staat in de winkel waar de koper kocht** (gaat mee met de Studio-ronde, plakkaart `producten/blender-gewrichten/winkel/plak-1.2.21.md`). Geen uitwijkroute: punt 1 en 2 gaan allebei over 1.2.20 en 1.2.21.
Bronnen (GEZIEN): metingen in `organisatie/kapiteins/clickjoints.md` en `producten/blender-gewrichten/architectuur.md` (knie-as, Blender 4.2.23); docs https://dortus.com/click-joints/docs/ (ankers #hinge-fix en #hinge-bent, curl 200).
Webpagina's lees je met `curl` in Bash, nooit met WebFetch.

---

Onderwerp: Re: (bestaande draad)

Hi,

Thanks again for the careful notes on the hinges. We worked through them, and the result is in a free update.

1. Version 1.2.21 is out; you can download it again from the store where you bought it. With Figure from rig and the Knee button, the axis of the knee hinge now sits in the middle of the leg (before, it sat a bit towards the kneecap on purpose, away from the bending side). The plain Place hinge button keeps the old axis. On our three test figures (a VRoid sample avatar, a MakeHuman figure and a Rigify rig) it cuts away 37 to 53 percent less at the knee, with about the same bend range and a thicker wall around the joint.
2. With View direction, Place hinge no longer refuses a normal knee, and an elbow that is already bent in the model is now placed too (tested on a MakeHuman figure at 300 mm). If it still refuses, it tells you what to try.
3. The settings guide explains every option, with a section on hinges that cut away too much (a lower end stop cuts less) and on joints that are already bent: https://dortus.com/click-joints/docs/?utm_source=mail-koper-docs#hinge-fix

If the hinge still looks too far back or too big on your model, could you send a side view of the knee with the 3D cursor where you placed it? Then we look at your exact case.

And if your friend prints the figure later, one photo of the joints would help us a lot, also if something goes wrong. We would only show it publicly if you say yes.

Thanks again,
Thijs
