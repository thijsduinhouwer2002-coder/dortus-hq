# Plakkaart Gumroad: bundel Click Joints Pro + Click Cuts (Bram, vr 4 dec 2026, issue #828)

**Voor:** hoofdchat (Chrome op de HP, Gumroad van Dortus is al ingelogd).
**Plakken:** **ma 7 dec, na 00:00 NL**, niet eerder. Tot zo 6 dec 23:59 kosten Pro en Click Cuts met INTRO12 en CUTS12 elk $12 (GEZIEN, curl 4 dec 00:20: `expires_at 2026-12-06T22:59:00Z`); samen $24 is dan goedkoper dan de bundel van $29. Vanaf ma 7 dec zijn ze weer $19 en $19.
**Status:** thumbnail en tekst GESLAAGD (beide plek 1,0); wacht op de keuring van Daan. Niet plakken tot hieronder "klaar om te plakken" staat.

**Waarom (geld):** wie één van de twee koopt, krijgt een reden om er meteen $10 bij te leggen voor de ander (GOK: de bundel verkoopt pas als er bezoekers zijn; hij haalt geen nieuwe bezoekers, hij maakt elke koop groter). Thijs 1 dec 21:37: "eerst uitbreiden naar meer winkels, daarna een bundel" (besluiten.md). Gumroad toont op de bundelpagina zelf de losse waarde doorgestreept naast de bundelprijs, en op de afrekenpagina de lijst van wat je krijgt (DERDEN, https://gumroad.com/help/article/339-product-bundles, curl 4 dec).

## Prijs
- **$29**, één versie (geen Supporter of Studio in de bundel). Los: Pro Personal $19 plus Click Cuts Standard $19 = $38 (GEZIEN, `price_cents 1900` op beide pagina's, curl 4 dec). Korting $9, ±24%.
- Gumroad laat per product maar één variant in een bundel toe (DERDEN, help-artikel hierboven). Kies bij **Configure**: Click Joints Pro **Personal**, Click Cuts **Standard**. Dan klopt de doorgestreepte $38.
- Naast de concurrent: Hard Ops / Boxcutter-bundel $37, Zen Bundle $49 (GEZIEN, Gumroad Discover, curl 4 dec). Wij zitten eronder met twee add-ons.
- Let op: Click Cuts zegt op zijn pagina "Intro price $19 through December 14" (GEZIEN). Gaat Click Cuts na 14 dec omhoog, dan gaat de doorgestreepte waarde mee; de bundel kan dan op $29 blijven of mee (besluit van Bram en de Productbouwer, nu niet nodig).

## Stappen in Gumroad
1. Products, **New product**, naam (hieronder), type **Bundle**, prijs `29`. Save and continue.
2. **Products in this bundle:** Click Joints Pro (Configure: Personal) en Click Cuts (Configure: Standard). Niet "All products" (dan komt de gratis Click Joints erbij).
3. Beschrijving, covers, thumbnail, summary en details uit de blokken hieronder.
4. Categorie: 3D > 3D Assets > Blender (gelijk aan Pro en Click Cuts). Tags: `blender`, `blender addon`, `3d printing`, `ball joint`, `articulated`, `action figure`, `split model`, `connectors`, `poseable`, `bundle`.
5. Publish. Daarna `curl -sL https://duinhouwer8.gumroad.com/l/<permalink>` moet 200 geven met `price_cents":2900` (GEZIEN noteren in `commercie/geplaatst.md`).
6. Kopers van Pro of Click Cuts niet mailen (naam Thijs, geen ja op een tekst).

## Naam
```
Click Joints Pro + Click Cuts: Poseable 3D Print Figures and Parts That Fit Your Bed (Blender Bundle)
```

## Summary (naast de koopknop)
```
Both add-ons for one price. Splitting makes it fit on the bed. Click Joints Pro makes it move.
```

## Beschrijving
Elke zin komt woordelijk van de live Gumroad-pagina van Pro (1.2.12) of Click Cuts (1.1.x), curl 4 dec 00:20, behalve de koppen, "Both add-ons for one price" en de regels onder "What you get" (die zeggen alleen wat de bundel bevat).
```
**Both add-ons for one price.**

Splitting makes it fit on the bed. Click Joints Pro makes it move.

**Click Joints Pro: Rig in. Joints out.**
Press one button and your rigged character becomes a printable, poseable figure: a hinge at every elbow and knee that stops where your rig stops, and a ball joint at the shoulders, hips and neck, with the clearance you set in millimetres. You see how far each joint bends, in degrees, before you print, and the Fit test strip tells you which gap fits your printer. No rig? Put the 3D cursor on a knee and Click Joints Pro adds the joint right there.

**Click Cuts: Pick your printer. Click once. Every part fits.**
Press Split to fit and Click Cuts plans every cut for you, so each part fits your bed, with pins, pin holes and an engraved part number on the cut faces. Each part turns green when it fits, is watertight and has enough wall around its holes, or orange or red with the reason. Print the small fit test block first and you know which clearance fits your printer, so pins are not loose or stuck.

**What you get**
- Click Joints Pro, Personal license (one person): https://duinhouwer8.gumroad.com/l/click-joints-pro
- Click Cuts, Standard: https://duinhouwer8.gumroad.com/l/click-cuts
- Both download from your Gumroad library, each with its own install steps.

**Which Blender?** 4.2 and newer.
```

## Covers (16:9, in deze volgorde, geen nieuw beeld)
Dit zijn de twee hoofdbeelden die nu al live staan, ongewijzigd. Regel 9 geldt alleen voor een nieuw beeld.
1. `ontwerp/pro-hoofdbeeld-held/beelden/held-knie-r4-gumroad-1920x1080.jpg` (hoofdbeeld Pro op Gumroad sinds 1 dec, GESLAAGD Gemini 1,0, Daan ja #363). Download: https://raw.githubusercontent.com/thijsduinhouwer2002-coder/dortus-hq/main/ontwerp/pro-hoofdbeeld-held/beelden/held-knie-r4-gumroad-1920x1080.jpg
2. `ontwerp/cuts-hoofdbeeld/beelden/paard-1920x1080.jpg` (hoofdbeeld Click Cuts op Gumroad sinds 27 nov, GESLAAGD Gemini 1,0 en ChatGPT 1,0, Daan ja #34). Download: https://raw.githubusercontent.com/thijsduinhouwer2002-coder/dortus-hq/main/ontwerp/cuts-hoofdbeeld/beelden/paard-1920x1080.jpg

## Thumbnail (vierkant, Discover en profiel)
- `producten/blender-gewrichten/winkel/bundel/bundel-vierkant-r1-1200x1200.jpg`. Download: https://raw.githubusercontent.com/thijsduinhouwer2002-coder/dortus-hq/main/producten/blender-gewrichten/winkel/bundel/bundel-vierkant-r1-1200x1200.jpg
- Wat erop staat: de twee hoofdbeelden hierboven (2:1-versies) onder elkaar, 4 px van boven en onder bijgesneden, met een donkere naad van 8 px. Geen nieuwe tekst, geen nieuwe render. Maken: `python3 producten/blender-gewrichten/winkel/bundel/maak_vierkant.py <map>`. Op 256 px zijn "Click Joints Pro" en "Click Cuts" leesbaar (`bundel-vierkant-r1-256x256.jpg`, met eigen ogen GEZIEN).
- Wel een nieuw beeld, dus blinde test: set `organisatie/blindtest/sets/click-bundel-gumroad-vierkant.json` tegen Hard Ops / Boxcutter Ultimate Bundle, Zen Bundle en Cleave (thumbnails uit Gumroad Discover). **GESLAAGD, gemiddelde plek 1,0** (twee rondes plek 1, Gemini), `organisatie/blindtest/uitslag/click-bundel-gumroad-vierkant-2026-12-04-0012.md` (GEZIEN). Wens: tekst iets groter voor kleine rasters; kan pas bij een nieuwe ronde van de twee hoofdbeelden zelf.
- Niet GESLAAGD: dan geen eigen thumbnail uploaden (Gumroad gebruikt dan de eerste cover) en verbeter ik hem met de opmerkingen.

## Tekst blind getest
Set `organisatie/blindtest/sets/click-bundel-gumroad-tekst.json`: naam plus eerste alinea's tegen de letterlijke tekst van Hard Ops / Boxcutter, Zen Bundle en Print It! (Gumroad, curl 4 dec). **GESLAAGD, gemiddelde plek 1,0** (twee rondes plek 1, Gemini), `organisatie/blindtest/uitslag/click-bundel-gumroad-tekst-2026-12-04-0026.md` (GEZIEN).

## Superhive
Nog niet. Click Cuts staat op Superhive nog niet open (curl 4 dec 00:20: 403, GEZIEN). Zodra hij daar live is, maak ik hier een Superhive-blok bij (Superhive heeft eigen bundels sinds 24 nov, besluiten.md 1 dec).

## Controle na plakken
```
curl -sL -A Mozilla/5.0 https://duinhouwer8.gumroad.com/l/<permalink> | grep -o 'price_cents&quot;:2900' | head -1
```
Moet één regel geven. En de pagina moet "Click Joints Pro" en "Click Cuts" als inhoud tonen.
