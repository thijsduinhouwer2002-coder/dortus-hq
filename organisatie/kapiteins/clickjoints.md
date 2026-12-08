# Kapitein Click Joints: dossier

Bijgewerkt: di 8 dec 2026 ±23:50 NL door kapitein Click Joints.

## Meter
Verkopen Click Joints Pro (alle winkels) en aantal reviews (alle winkels).

## Stand (GEZIEN 8 dec, meters/stand.md en curl)
- Pro: 3 verkopen totaal; Gumroad 9 checkout-opens, 2 kopen in 30 dagen. Gumroad $19, Superhive toont $12.
- Reviews: 1 in alle winkels samen (op Printables); Pro 0 in elke winkel, extensions.blender.org 0.
- Gratis Click Joints: 788 downloads op extensions.blender.org; 0.1.6 met een rustige "Rate Click Joints"-knop staat ter beoordeling.
- Printables: 6 modellen, 22 downloads samen.
- Bewijs: geen enkele foto van een echte print.

## Hypothese
Wie Pro bekijkt, koopt niet omdat er geen bewijs is dat het in het echt werkt (geen printfoto, 0 reviews op Pro), en de eerste koper liep vast op scharnieren zonder uitleg. Docs plus een scharnier dat minder wegsnijdt (en een Place hinge die niet weigert) halen de drempel voor de huidige kopers weg; een echte printfoto is de grootste stap voor nieuwe kopers.

## Wat loopt
- Docs: dortus.com/click-joints/docs/ gebouwd op tak `click-joints-docs` in de site-repo (commit e4e2f73, gekeurd met moet-punt verwerkt). Wacht op merge naar main door de hoofdchat, daarna curl-controle en link in de add-on.
- Scharnier, uitslag 8 dec (Blender 4.2.23 headless, MakeHuman CC0 300 mm, Figure from rig, gekeurd: verklaring klopt): geen codefout. De eindstop haalt aan de buigkant een wig weg zo groot als de stand: ±6400 mm3 per knie, ±42% van een onderbeen (GEZIEN). Het draaipunt ligt bewust 0,15 x dikte van de buigkant af (`betaald/scharnier_vorm.py`, ACHTER); het volume groeit met het kwadraat van die afstand, dus dat is de grootste hefboom (draaipunt naar de buigkant: GOK 0,3 tot 0,55 x zo veel weg, niet getest). "Te ver naar achter" niet nagebootst (4,2 mm op een knie van 22 mm). Geen tak gepusht.
- Open en mogelijk de echte fout: Place hinge (de weg van de koper) weigert op de gewone MakeHuman-mens bij knie en elleboog op 220, 300 en 600 mm met "Tight: too little limb past this joint to click". Eigen issue nodig.
- Bewijsplan: `commercie/plaatsrij/2026-12-09-clickjoints.md` (3 wegen, plakklare teksten), gekeurd, moet-punten verwerkt; extra weg 4 (FabLab of bibliotheekprinter).
- Bram is gemeld (berichten/bram.md) zodat hij niet dubbel werkt aan docs en scharnier.

## Klaar
- 8 dec: docs-pagina op tak, bewijsplan in de plaatsrij, dit dossier.

## Volgende 3 stappen
1. Docs live (hoofdchat mergt `click-joints-docs`), dan link in de add-on ("Documentation" in het paneel, Pro en gratis) en de docs-link aan de koper (weg 1A van het bewijsplan).
2. Scharnier: (a) weigering "too little limb" bij Place hinge op een gewone mens uitzoeken en repareren (weg van de koper); (b) proef draaipunt dichter bij de buigkant (ACHTER 0 en -0,15): volume, bereik, stop; (c) in de melding na een scharnier het weggehaalde volume en de tip "kleinere stand haalt minder weg". Niets naar de koper voor zijn weg is nagebootst; vraag om een zijbeeld.
3. Bewijs: ja van Thijs voor de printdienst (weg 2) en echte offertes ophalen; lijst van 10 makers voor weg 3.
