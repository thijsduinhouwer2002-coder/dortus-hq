# Keuring D99 · Click Bind, voorstel D98 · do 24 dec 2026
**Akkoord: D98 zoals hij was NEE (7). De bijgewerkte D99-bestanden JA (8).** Niet in een browser of op een telefoon gezien. GEZIEN = zelf nagerekend, gelezen of met curl gehaald.
**Gebruik deze:** `d99-bind.patch` (basis site f5670e1, nu nog de nieuwste main) in plaats van d98-bind.patch; `ontwerp/winkelset/teksten/d99-gumroad.html`; `ontwerp/winkelset/bind-hoofdbeeld/d99-superhive.html`. Voor 0.2.5 later: `d99-bind-025.patch`, want d98-bind-025.patch past niet meer bovenop D99.

| # | Onderdeel | D98 | D99 |
|---|---|---|---|
| 1 | Waar en eerlijk | NEE, 7 | JA, 9 |
| 2 | Vijf seconden, gratis eerst, wanneer kopen | NEE, 7 | JA, 8 |
| 3 | Waarschuwing gewichten is stap 1 (site, Gumroad, Superhive) | JA, 9 | JA, 9 |
| 4 | Gumroad beter dan live; VRoid-zin weg | JA, 8 | JA, 8 |
| 5 | Engels, herhaling, links, utm, geen kerst | NEE, 7 | JA, 8 |

## 1. Cijfers (GEZIEN, eigen script op de 98 ruwe json's)
- Kloppen: 45/40/30/8, op de andere 90 klopt 37, 10 en 17, per soort 9/13, 22/46, 4/9, 6/17, 4/13, 8 van 21 zonder KayKit, 69 makers, overal Temperance. De rest (91 onder 10 s, 64 tegen 33) rekende D64 al na.
- **Kop "One click can get your character moving": JA.** Bij 90 van de 98 kreeg minstens 99% van de punten gewicht, en bij 45 was het bruikbaar. "Can" is dus eerlijk, mits "It won't save every model. 45 of our 98" boven de koopknop blijft staan. Dat is genoeg vooraan.
- **Fout, hersteld:** de avatar op het hoofdbeeld (AvatarSample_D) zit niet in de 98, de tekst wekte die indruk. Hij haalde in de eerdere meting van 20 wel "bruikbaar" (13,5% fout, 3,4% rek), dus "bound well" klopt.
- **Superhive miste** dat alle 98 met Bone Dir op Temperance zijn ingeladen. Toegevoegd.

## Vervangteksten (al verwerkt; site, Gumroad en Superhive, tenzij anders vermeld)
1. `Raise the arm bone and see the arm come along. That is what you wanted before Blender said` > `Raise the arm bone and the arm follows. That was the plan, until Blender said` ("come along" is vertaald Nederlands)
2. Eerlijk blok, na "usable start.": `Try the free check or the free fixes first. The quick ones didn't help, and you don't want to make a voxel copy by hand? Click Bind does that in one click.` (Superhive: `Try the free routes below first. ...`). Nu staat er ook wanneer kopen zin heeft.
3. Bijschrift site en Gumroad: `It isn't one of the 98 characters in our test. Of the 13 VRoid and anime avatars in that test, 4 were a usable start.`
4. Selecteren: site `select your character meshes, then Shift-click the armature that already fits them`; winkels `Then select your meshes in Object Mode and Shift-click the armature last.` Zo pakt 0.2.4 niet per ongeluk een andere rig (E34 punt 4).
5. Winkels: `a skeleton that lines up yet` > `a rig that fits yet`.
6. Alleen site: prijsblok zonder dubbele alinea (`Not sure you need it? Try the free routes below first.`); `Drop your .glb, .obj or .stl in`; Surface Heat `gave a usable start on 30 of our 98 characters`; herhaalde 45 en 30 uit de derde testalinea.
7. Alleen Gumroad, laatste vraag: `If sleeves or arms stay behind, set Separate parts to Off and bind again. Still not usable? Then use the 30-day refund.` (het geld terug stond er twee keer voluit)

## 4. Gumroad nu live (curl, 24 dec)
Er staat nog "Yes: anime-style characters like VRoid avatars", niets over 45 van 98, en "Other low-poly kits are not tested yet" klopt niet meer. In D99 is dat weg. **Let op:** ook de samenvatting zegt "Tested on VRoid avatars". Dat veld zit niet in de html: vervang het met nr 13 uit `d56-gumroad-2412.txt`. Er is nu geen korting zichtbaar.

## 5. Nagekeken
Patches passen na elkaar op een schone kopie, html sluit, ankers bestaan, eigen links geven 200, geen gedachtestreepjes, geen kersttekst. BOOTH en de bundel niet geopend.

## 0.2.5 (pas na ALLES GOED van draai_025.py)
De winkelwissels uit `d98-bind-025-winkels.txt` passen op D99. Weigeren was onvolledig. In d99-bind-025.patch hersteld; bij wissel 6 wordt NIEUW: `If a mesh is linked from another file, shares its data with another object, also follows a second rig that has only some of the same bone names,`

## Kan later
- De verborgen gegevens van de pagina noemen macOS (stond er al). Haal weg als we dat niet testen.
- Twee gratis add-ons beloven ook een klik (CageSkin, SkinReady Lite, E45). Onze zin vergelijkt met handwerk en klopt, maar is als koopreden zwakker geworden.
- Op 360 breed kijken of de koopknop niet te ver zakt.
