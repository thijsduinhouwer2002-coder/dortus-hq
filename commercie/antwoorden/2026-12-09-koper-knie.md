# Antwoord aan de koper van Click Joints Pro over de knie (concept, 9 dec 2026)

Status: GEKEURD (aparte keurder: keuring 1 akkoord nee, moet 1 en 2 verwerkt, nakeuring akkoord ja; kapitein Click Joints, wo 9 dec ±00:55 NL). Niet verstuurd.
Versturen: alleen de hoofdchat, na 09:00, persoonlijk vanaf thijs@dortus.com, als antwoord in de bestaande draad (naam en adres staan bij Thijs). Telt mee in de 20 per dag.
Achtergrond: `commercie/antwoorden/2026-12-08-koper-feedback-pro.md`; metingen in `organisatie/kapiteins/clickjoints.md` (GEZIEN, MakeHuman CC0 300 mm, Blender 4.2 headless).
Webpagina's lees je met `curl` in Bash, nooit met WebFetch.

Let op voor de hoofdchat: de mail noemt geen versie en geen datum; zodra Pro 1.2.19 geplakt is, één korte melding aan de koper ("the knee fix is out").

---

Onderwerp: Re: (bestaande draad)

Hi,

Thanks again for testing Click Joints Pro so carefully with your friend. Your notes on the hinges were useful, so here is what we found.

The settings guide you asked for is online now, with every option explained: https://dortus.com/click-joints/docs/?utm_source=mail-koper-docs
There is a section on exactly your problem: https://dortus.com/click-joints/docs/?utm_source=mail-koper-docs#hinge-fix

What we found on a plain test figure:
1. The big piece that disappears: a hinge with an end stop cuts a wedge out of the bending side of the knee, about as wide as the bend range, plus an extra cut-out where the parts would hit. A smaller range (90 instead of 135) cuts less away. We are testing a smaller pivot offset that removed about half as much on our test figure, but it is not in the add-on yet.
2. The position: the pivot sits a bit off the 3D cursor on purpose, about 15% of the limb thickness (around 4 mm on a 22 mm knee in our test). If you see much more than that, could you send a side view of the knee with the 3D cursor where you placed it? Then we look at your exact case.
3. On the way we found that Place hinge could refuse a normal knee. The fix for the knee is in the next free update; I'll let you know when it's out.

If your friend prints the figure later, one photo of the joints would help us a lot, also if something goes wrong. We would only show it publicly if you say yes.

Thanks again,
Thijs
