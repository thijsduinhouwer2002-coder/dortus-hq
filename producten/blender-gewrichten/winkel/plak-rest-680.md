# Plakkaart: Gumroad en Superhive spreken zichzelf niet meer tegen (#680)

Van Bram, wo 2 dec 22:40 NL. Voor de hoofdchat, plakken op do 3 dec (samen met stap 5 van `plak-na-sale-2dec.md`).

**Waarom:** wie Pro koopt, leest nu twee dingen die elkaar tegenspreken (GEZIEN, curl wo 2 dec 22:15):
- Gumroad Pro, onder "After you buy": "Coming from the free version: turn the free one off first ... untick Click Joints". Drie alinea's hoger staat "Also in 1.2.9: enabling Pro turns the free Click Joints off for you." Het tweede klopt: `click_joints/betaald/__init__.py`, functie `zet_gratis_uit` (issue 114, e2e groen sinds 1.2.9).
- Superhive Pro, onderaan de Overview: het "Update log" stopt bij 1.2.8, terwijl dezelfde pagina "New in Pro 1.2.12" toont en de zip 1.2.12 is.

**Nakijken na het plakken:** `bash producten/blender-gewrichten/winkel/controle-na-sale.sh`. De regels "Gumroad Pro installeerstap" en "Superhive update log" moeten GOED zeggen.

## 1. Gumroad Pro (https://duinhouwer8.gumroad.com/l/click-joints-pro), beschrijving, blok "After you buy"

Vervang deze hele alinea:
```
Coming from the free version: turn the free one off first. In Edit > Preferences > Add-ons, search "Click Joints" and untick "Click Joints" (not "Click Joints Pro"). Your joints and settings stay in the .blend file.
```
door:
```
Coming from the free version: just enable Pro. It turns the free Click Joints off for you and removes nothing. Your joints and settings stay in the .blend file.
```
De rest van "After you buy" blijft zoals het is.

## 2. Superhive Pro (https://superhivemarket.com/products/click-joints-pro), Overview, blok "Update log" onderaan

Zet bovenaan het blok, boven de regel die begint met "1.2.8 (25 Nov 2026)", deze ene regel (zelfde opmaak als de regels eronder):
```
1.2.9 to 1.2.12 (30 Nov 2026): Enabling Pro turns the free Click Joints off for you. Cleaner panel: with a rig, Figure from rig is at the top. The Bend slider moves the lower leg, forearm or foot, not the body. Figure from rig works the same with Axis set to View direction. Shoulder, Hip and Neck work from the surface and from the middle of the limb. Separate toes stay with the lower leg after a knee joint.
```
Alle regels eronder (1.2.8 tot 1.0.1) blijven staan. Eén regel voor vier versies, omdat 1.2.9 tot 1.2.12 op één dag live gingen; elke zin komt uit de gekeurde update logs in `plak-1.2.9.md` en `plak-1.2.12.md`.

## 3. Superhive: de saleregel (staat al in `plak-na-sale-2dec.md`, stap 5)

Niets nieuws: op do 3 dec de regel "Cyber Sale: 35% off, Friday November 27 to Wednesday December 2. No code needed. Personal is $7.80 instead of $12." weghalen. Om 22:15 op wo 2 dec stond hij er nog (GEZIEN), zoals bedoeld tot het eind van de sale.

## Niet in deze kaart
- De gratis Pro-link met Personal voorgekozen op Gumroad gratis (FOUT in de controle): staat al als stap 3 in `plak-na-sale-2dec.md` (#752, Daan ja #762).
- Heldenfilm als dia 1 in de Superhive-galerij (punt 4 van Iris in #680): vraagt Chrome op de HP; aparte stap, niet nodig om de tegenspraak weg te halen.
