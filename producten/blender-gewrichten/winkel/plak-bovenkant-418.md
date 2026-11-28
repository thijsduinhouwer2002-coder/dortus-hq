# Plakkaart bovenkant Pro-pagina, Superhive en Gumroad (issue #418) CONCEPT

Bram, za 28 nov 2026 ±21:25 NL. **Nog niet plakken.** Eerst de blinde test (`organisatie/blindtest/sets/click-joints-pro-bovenkant.json`: A huidig, B en C nieuw, tegen Cleave, Split 3D Print en JointLab), dan de winnaar hier invullen, dan keuring Daan. Na de plak van 1.2.9 (ma 30 nov) en #417 (Free $0), omdat beide in hetzelfde stuk tekst zitten.

**Waarom (geld):** 114 bezoekers op Superhive in november, 1 koper (GEZIEN, hoofdchat 28 nov 18:10). Het eerste scherm zegt nu "Rig in. Joints out.", een alinea van ±85 woorden en dan release-notes voor wie al kocht; de route zonder rig staat in de laatste zin. Cleave opent met vier woorden, één zin, een film en "One-time purchase" (GEZIEN, https://superhivemarket.com/products/cleave). Wie een STL zonder rig heeft, ziet nu niet dat het ook voor hem werkt (GOK: de meeste figuurprinters).

Elke bewering hieronder is na te gaan in de add-on: Figure from rig met één knop (1.1), Knee na Shift + rechtsklik op de huid (sinds 1.2.7, GEZIEN door Iris in 1.2.8, #410), eindstop per scharnier, graden per gewricht, Fit test strip (1.2.2), 12 maanden updates (staat al op de pagina). Geen "print tested".

**Stand 28 nov 21:35:** de blinde test liep zonder uitslag: Gemini gaf HTTP 429 (gratis quotum op, GEZIEN run 46185348896). Opnieuw starten zodra het quotum terug is. Kandidaat C staat letterlijk in de set (derde item van `ons`). B en C beloven op de huid alleen de knie, en dat werkt al in 1.2.8 (Iris, #410); schouder en heup op de huid komen pas met 1.2.10 en staan er daarom niet in.

## Superhive (About), bovenkant

Vervang alles van "Rig in. Joints out." tot en met de link naar Extensions onder "Try it free first" door de winnende kandidaat (B of C uit de set, letterlijk; invullen na de uitslag). De saleregel erboven blijft tot de sale voorbij is. Onder "Try it free first" blijft de link naar https://extensions.blender.org/add-ons/click-joints/ staan met de zin "The free version is also on Blender Extensions." (uit #417). Bij B de regel "Watch it in action" als link naar https://www.youtube.com/watch?v=4-3l3MZZWPc.

Daarna: de blokken "New in Pro 1.2.x" en "Also new in 1.2" verplaatsen naar onderen, direct boven "Already bought Pro?". Version History op Superhive heeft dezelfde regels al. (Op ma 30 nov vervangt `plak-1.2.9.md` stap 3b het blok door "New in Pro 1.2.9"; dat werkt waar het blok ook staat.)

## Gumroad (beschrijving), bovenkant

Zelfde winnende tekst, met twee verschillen:
- "Try it free first: pick Click Joints Free ($0) in the licence list." wordt "Try it free first: get Click Joints Free for $0 at https://duinhouwer8.gumroad.com/l/click-joints-free or on Blender Extensions." (Gumroad heeft geen variant Free bij Pro; de gratis pagina bestaat, GEZIEN curl 200 om 21:25.)
- "What's new in 1.2.x" en de regel "Version 1.2.x (...)" naar onderen, direct boven "After you buy".

## Controle na het plakken (curl, GEZIEN)
```
curl -sL -A "Mozilla/5.0" https://superhivemarket.com/products/click-joints-pro | grep -c "Rig in. Joints out."   # 0
curl -sL -A "Mozilla/5.0" https://duinhouwer8.gumroad.com/l/click-joints-pro | grep -c "Rig in. Joints out."     # 0
```
En de eerste zin van de winnaar telt 1 op beide.
