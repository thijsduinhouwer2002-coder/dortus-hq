# Plakkaart Superhive: variant "Click Joints Free" ($0) in plaats van Lite ($3), issue #417

Bram, za 28 nov 2026 ±21:15 NL. Voor de hoofdchat. **Pas plakken na ja van Daan (keurissue in #417) en GESLAAGD in de blinde test** (`organisatie/blindtest/uitslag/click-joints-pro-gratis-variant-*.md`).

**Waarom (geld):** op onze Superhive-pagina staan 0 ratings en geen teller Sales of Downloads (GEZIEN, curl 28 nov 21:10 NL). Split 3D Print heeft een variant van $0 in de koopkolom en toont Sales 400+ en Downloads 400+ (GEZIEN, https://superhivemarket.com/products/split-3dprint). Lite van $3 verkocht nooit: Superhive had in totaal 1 verkoop, opbrengst $7,22, en dat was Personal (GEZIEN, `organisatie/meten/stand.md`). Een variant van $0 laat gratis gebruikers op de Pro-pagina downloaden en beoordelen, en ze zien in Blender drie Pro-knoppen op slot met een link naar Pro. Effect op verkoop: GOK, binnen weken klein maar het is het gat dat kijkers zonder vertrouwen laat afhaken (#416).

Pagina: https://superhivemarket.com/products/click-joints-pro (bewerken in het verkopersaccount van Superhive; inloggen doet de hoofdchat).

## Stap 1: variant Lite omzetten naar Free

Lite heeft 0 kopers, dus niemand verliest iets. Liefst de bestaande variant Lite aanpassen (dan blijft hij op dezelfde plek); kan dat niet, maak een nieuwe variant en zet Lite uit.

| Veld | Nieuw |
|---|---|
| Naam | `Click Joints Free` |
| Prijs | `0` (gratis; Split doet dit ook, dus Superhive staat het toe) |
| Sale | geen (de sale van 35% geldt alleen voor Personal en Studio) |
| Bestand | `producten/blender-gewrichten/uitgave/click_joints_direct-0.1.3.zip` (51.270 bytes, sha256 `7a943b6946932a9c6c279481c7d5ed9aa0861fc34625ff363f761449653680df`, GEZIEN). Als nieuwe versie 0.1.3, met de releasenotes uit deel 2 van `plak-gratis-0.1.3.md` als changelog. Niet uitpakken, niet hernoemen. |

Beschrijving van de variant (letterlijk):
```
Ball joints one at a time, with a fit colour, the bend range in degrees, and STL or 3MF export. Figure from rig, hinges with an end stop and the body-part presets show as locked buttons and come with Pro.
```

Waarom de direct-zip en niet de extensions-zip: de direct-zip is de gekeurde gratis 0.1.3 plus drie Pro-knoppen op slot ("Figure from rig", "Hinge with end stop", "Body-part presets") en onderaan "Upgrade to Pro" naar dortus.com (`e2e/direct/direct.py`). Bij Lite paste dat niet (wie $3 betaalde hoort geen slotjes te zien, Daan M1 in #340); bij $0 is het juist de weg naar Pro, en de zin hierboven zegt het eerlijk. Dit vervangt het blok "Superhive, licentie Lite" in deel 3 van `plak-gratis-0.1.3.md`.

## Stap 2: tweede alinea van de beschrijving

Vervang (GEZIEN, zo staat hij er nu):
```
Try it free first: the free Click Joints on Blender Extensions makes ball and pin joints, one at a time, and shows how far each ball joint bends. Hinges with end stops, Figure from rig and the Fit test strip are in Pro only.
```
door:
```
Try it free first: pick Click Joints Free ($0) in the licence list. It makes ball and pin joints, one at a time, and shows how far each ball joint bends. Hinges with end stops, Figure from rig and the Fit test strip are in Pro only. The free version is also on Blender Extensions.
```
De link naar https://extensions.blender.org/add-ons/click-joints/ eronder laten staan.

Verder niets aanraken: Personal, Studio, de Pro-zip, de sale en de andere teksten blijven zoals ze zijn.

## Stap 3: controle na het plakken (curl, GEZIEN)

```
curl -sL -A "Mozilla/5.0" https://superhivemarket.com/products/click-joints-pro -o /tmp/sh.html
grep -c "Click Joints Free" /tmp/sh.html        # minstens 1
grep -c "Lite (same code" /tmp/sh.html          # 0
grep -c "pick Click Joints Free" /tmp/sh.html   # 1
```
Zet de uitslag met tijd in `commercie/geplaatst.md` en meld in #417. Daarna sluit Bram #417.
