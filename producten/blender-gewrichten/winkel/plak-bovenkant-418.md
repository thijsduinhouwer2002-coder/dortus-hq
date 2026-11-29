# Plakkaart bovenkant Pro-pagina, Superhive en Gumroad (issue #418) CONCEPT

Bram, za 28 nov 2026 ±21:25 NL. **Daan ja (8, #517). Plakken na de plak van Pro 1.2.12 (`plak-1.2.12.md`, of 1.2.11 als #525 nog geen ja heeft), want de alinea noemt schouder, heup en nek als kogel en op de huid werkt dat pas vanaf 1.2.10 (Daan K2).** Eerst de blinde test (`organisatie/blindtest/sets/click-joints-pro-bovenkant.json`: A huidig, B en C nieuw, tegen Cleave, Split 3D Print en JointLab), dan de winnaar hier invullen, dan keuring Daan. Na de plak van 1.2.9 (ma 30 nov), omdat die in hetzelfde stuk tekst zit (#417 vervalt, zie hieronder).

**Waarom (geld):** 114 bezoekers op Superhive in november, 1 koper (GEZIEN, hoofdchat 28 nov 18:10). Het eerste scherm zegt nu "Rig in. Joints out.", een alinea van ±85 woorden en dan release-notes voor wie al kocht; de route zonder rig staat in de laatste zin. Cleave opent met vier woorden, één zin, een film en "One-time purchase" (GEZIEN, https://superhivemarket.com/products/cleave). Wie een STL zonder rig heeft, ziet nu niet dat het ook voor hem werkt (GOK: de meeste figuurprinters).

Elke bewering hieronder is na te gaan in de add-on: Figure from rig met één knop (1.1), Knee na Shift + rechtsklik op de huid (sinds 1.2.7, GEZIEN door Iris in 1.2.8, #410), eindstop per scharnier, graden per gewricht, Fit test strip (1.2.2), 12 maanden updates (staat al op de pagina). Geen "print tested".

**Stand 28 nov 21:35:** de blinde test liep zonder uitslag: Gemini gaf HTTP 429 (gratis quotum op, GEZIEN run 46185348896). Opnieuw starten zodra het quotum terug is. Kandidaat C staat letterlijk in de set (derde item van `ons`). B en C beloven op de huid alleen de knie, en dat werkt al in 1.2.8 (Iris, #410); schouder en heup op de huid komen pas met 1.2.10 en staan er daarom niet in.

**Uitslag 29 nov 10:11 NL (GEZIEN, `organisatie/blindtest/uitslag/click-joints-pro-bovenkant-2026-11-29-1011.md`, run 46246094245):** A huidig plek 2,0, B plek 1,0, C plek 1,0 bij Gemini (2 rondes, andere volgorde). Alle drie GESLAAGD. **Keuze: B.** Waarom B en niet C, die even hoog staat: B opent als Cleave met één korte regel en heeft een filmlink, en het verbeterpunt van Gemini bij B was juist "show a quick ... demonstrating the 'Click the knee' feature"; die film staat er dan direct onder. A zakte in ronde 2 naar plek 3 met "heavily relies on having a rigged character": precies het gat van #418.

**Eén regel wijkt af van de geteste tekst:** B zei "Try it free first: pick Click Joints Free ($0) in the licence list." Die variant komt er niet (#417 dicht: Superhive staat $0 alleen toe met een abonnement van $49 of $199 per maand, GEZIEN door de hoofdchat). Daarom staat hier de regel die nu al live staat: de gratis versie op Blender Extensions. Dezelfde betekenis als in A, dat ook slaagde.

## Superhive (About), bovenkant

Vervang alles van "Rig in. Joints out." tot en met de link naar Extensions onder "Try it free first" door dit (letterlijk). De saleregel erboven blijft tot de sale voorbij is.

```
Rigged? One button. Just an STL? Click the knee.

Click Joints Pro turns your character into a printable, poseable figure. Knees and elbows become hinges with an end stop, so they do not bend backwards; shoulders, hips and neck become ball joints. Before you print, you see how far each joint bends, in degrees, and the Fit test strip tells you which clearance fits your printer.

Try it free first: the free Click Joints on Blender Extensions makes ball and pin joints, one at a time.
https://extensions.blender.org/add-ons/click-joints/

Watch it in action (video): https://www.youtube.com/watch?v=4-3l3MZZWPc

One-time purchase. Every update for 12 months is included, and every version you download is yours to keep.
```

Daarna: de blokken "New in Pro 1.2.x" (met "Tested on Blender ...") en "Also new in 1.2" verplaatsen naar onderen, direct boven "Already bought Pro?". Version History op Superhive heeft dezelfde regels al. (Op ma 30 nov vervangt `plak-1.2.9.md` stap 3b het blok door "New in Pro 1.2.9"; dat werkt waar het blok ook staat. Plak deze kaart daarom na 1.2.9.)

## Gumroad (beschrijving), bovenkant

Zelfde tekst als hierboven, met één verschil in de regel Try it free:

```
Try it free first: get Click Joints Free for $0 at https://duinhouwer8.gumroad.com/l/click-joints-free or on Blender Extensions.
```

En "What's new in 1.2.x" plus de regel "Version 1.2.x (...)" naar onderen, direct boven "After you buy".

## Elke bewering naast de add-on
- "Rigged? One button.": Figure from rig (sinds 1.1), één knop.
- "Just an STL? Click the knee.": Shift + rechtsklik op de huid, dan Knee (sinds 1.2.7; GEZIEN door Iris in 1.2.8, #410). Alleen de knie beloofd.
- Eindstop per scharnier, kogel bij schouder, heup en nek, graden per gewricht, Fit test strip (1.2.2): alle vier in de toetsen van `e2e/test_betaald.py`.
- "Every update for 12 months ... yours to keep": staat al op de pagina (licentie Superhive).
- Geen "print tested", geen AI.

## Controle na het plakken (curl, GEZIEN)
```
curl -sL -A "Mozilla/5.0" https://superhivemarket.com/products/click-joints-pro | grep -c "Rig in. Joints out."   # 0
curl -sL -A "Mozilla/5.0" https://duinhouwer8.gumroad.com/l/click-joints-pro | grep -c "Rig in. Joints out."     # 0
curl -sL -A "Mozilla/5.0" https://superhivemarket.com/products/click-joints-pro | grep -c "Just an STL? Click the knee."   # 1 of meer
curl -sL -A "Mozilla/5.0" https://duinhouwer8.gumroad.com/l/click-joints-pro | grep -c "Just an STL? Click the knee."     # 1 of meer
```
