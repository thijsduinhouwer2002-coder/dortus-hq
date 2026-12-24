# Antwoord aan Jim (AMP Multi Media / Jim's Toy Box): de reparatie na zijn print is uit (draad "Your character IP as a poseable figure?", thijs@dortus.com)
STATUS: VERSTUURD 15 dec 15:07 (in draad, met link nieuwe kit D, zonder optionele zin); GEKEURD 15 dec (aparte keurder, één keuring voor de drie update-mails: akkoord nee met 2 moet-punten, die zijn letterlijk verwerkt zoals voorgesteld; kan 1 verwerkt). Pas versturen nadat gratis 0.1.13 en Pro 1.2.28 echt live staan; de hoofdchat brengt ze 15 dec uit. De alinea over de D-kit heeft twee versies (zie onder): met [LINK NIEUWE KIT D] als de nieuwe kit er is (de huidige STL's zijn nog met 0,85 gemaakt, plak-1.2.28.md), anders de zin zonder link.
Aanleiding: Jim printte als eerste klant de gratis figuur D (Bambu X1C, PLA): kogels van schouders en hoofd gingen er niet in, de nek brak (commercie/antwoorden/2026-12-14-jim-printfeedback.md). Ons antwoord van 14 dec 17:40 beloofde: "When it's ready I'll send you the updated parts". Hij heeft Pro via code CJT[code staat bij Thijs] (geplaatst.md 12 dec 06:42).
Feiten met bron:
- Opening kom 0,98 van de kogel in plaats van 0,85; nek dikker bij dezelfde kogelmaat waar de wand het toelaat (producten/blender-gewrichten/CHANGELOG.md kop 0.1.13; winkel/plak-1.2.28.md).
- Figuur D op 30 cm: nek van 4,95 naar 5,66 mm (meetrun click-joints-kogelmaat.yml, run 49365358244, in plak-1.2.28.md). Zijn printschaal weten we niet zeker; daarom staat het getal er niet in.
- Knop "Fit test: ball opening": proefgewrichten op 96, 98 en 100 procent (betaald/testkaart.py).
- Alleen in Blender getest, niet geprint.
Niet noemen: dat het klikt of niet meer breekt, dat wij printten, v1.3, geld, affiliate. Geen nieuwe vragen (zijn vragen van 14 dec staan nog open; niet herhalen).
D-kit alinea, kies één versie bij versturen:
- Met nieuwe kit: "Here are the new figure D parts, made with the wider opening and the thicker neck: [LINK NIEUWE KIT D]". Weet je uit de nieuwe kit precies welke delen veranderd zijn, dan mag erachter: "Only the parts with a ball or socket changed (<lijst>), so you don't need to reprint the rest." Anders weglaten.
- Zonder nieuwe kit: "The figure D kit itself still has the old parts. I'll send you the new parts as soon as it's rebuilt."

---
Subject: Re: Your character IP as a poseable figure?

Hi Jim,

The fix for what your print found is out: Click Joints Pro 1.2.28 (and the free version 0.1.13).

- The socket opening is wider: the rim now opens to 98% of the ball instead of 85%, so there is less rim for the ball to push past.
- The neck of a ball joint is thicker at the same ball size, wherever the wall around the socket leaves room for it.

I've only tested this in Blender, not in a print, so I can't promise yet how it feels in PLA.

Here are the new figure D parts, made with the wider opening and the thicker neck: [LINK NIEUWE KIT D]

If you make your own joints in Pro, "Fit test: ball opening" (under Clearance when the joint type is Ball) makes three small test joints at 96, 98 and 100%. Print them, pick the one that pushes in by hand and still holds, and set that as Opening.

Your print is what found this, so thank you. If you do print it again, a photo would be great, but no pressure at all.

Thanks,
Thijs

## Keuring 15 dec (aparte keurder, één keuring voor hakua, egomixer en jim)
Akkoord: nee, met M1 (plaatshouderzin sprak zichzelf tegen; nu twee versies, met en zonder link) en M2 (de knop maakt testgewrichten in Blender, Jim print; uitkomst instellen als Opening). Beide letterlijk verwerkt. Kan K1 ("should go in with less force" wordt "less rim for the ball to push past") verwerkt; K2 (welke delen nieuw) alleen invullen als de nieuwe kit het laat zien, staat in de kop.
