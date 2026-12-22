# Keuring FREE-HULP-2212 (gratis Click Joints 0.1.14), 22 dec 2026, keurder TEAM-DORTUS

Wat ik keurde: deel A en B van `free-hulp-2212.md`. C en D alleen op feitelijke fouten.

- **A1, zin over het voorbeeldfiguur. Akkoord: nee** (moet 1)
- **A2, exportregel. Akkoord: ja**
- **A3, blok Click Joints Pro weg. Akkoord: ja** (de tekst klopt; de reden bij 6.1 in de notitie is te sterk, zie kan 1)
- **B, hulptekst. Akkoord: nee** (moet 2)

Hoe gekeurd: live pagina en platformregels met curl (22 dec, rond 06:50 NL), code uit de uitgebrachte zip 0.1.14 (sha256 00280f68...16f6f6c, gelijk aan de link op de live pagina), menu's gelezen in Blender 5.3.0 en deels 4.2.23 (`C:\Users\thijs\tools\blender`; in Program Files staat geen Blender). Blender niet gestart.

## Moet (blokkeert akkoord)

**Moet 1, A1.** De nieuwe tekst mist inzoomen en zet de volgorde verkeerd om.
- Het figuur is 117 mm, de startkubus 2 m. Zonder Frame Selected is het in een nieuw bestand een stipje. De proef noemt Frame Selected uitdrukkelijk (punt 1), A1 niet.
- Eerst staat er dat Load sample character het figuur toevoegt, daarna pas dat je de kubus "first" verbergt. Wie van boven naar beneden werkt, laadt eerst en klikt dan de kubus aan. Dan is het figuur niet meer actief, en Place joint werkt op het actieve object (`gewricht.py` r311).

Vervangtekst voor het hele blok "Nieuw" van A1:
```
No model yet? In a new file, click the start cube and press H to hide it. Then click Load sample character and choose View > Frame Selected to zoom in on the small figure. Put the 3D cursor on a knee with Shift + right click and click Place joint. Before the next joint, turn off Exploded view and click the part you want to cut.
```

**Moet 2, B, de laatste twee regels.** "Check step 6" laat de cursor op de oude plek staan.
- Met Exploded view aan staat het lijf verschoven (1,5 keer de kogeldiameter, `uit_elkaar.py` r14 en r20) en is de cursor op die verschoven plek gezet. Wie alleen stap 6 doet en weer op Place joint klikt, snijdt op de verkeerde hoogte of krijgt opnieuw een weigering. Stap 8 moet dus ook opnieuw.
- Bij "Too close" is er niets gesneden (`CANCELLED`, r390 tot 395). "Wrong spot? Press Ctrl + Z" direct eronder maakt dan een eerdere handeling ongedaan, bijvoorbeeld de klik op het lijf. Ctrl + Z hoort alleen bij een snede op de verkeerde plek.

Vervangtekst voor de laatste twee regels (B blijft 12 regels):
```
Too close to another joint? Do steps 6, 7 and 8 again. Too thin here at the second knee? Do steps 7 and 8 again.
Cut in the wrong place? Press Ctrl + Z, then set the 3D cursor again.
```

## Kan (mag later)

1. **A3, notitie:** "Regel 6.1 staat in de beschrijving alleen links naar external funding platforms toe" staat er niet zo. 6.1 verbiedt reclame in de Blender-UI en zegt dat links naar funding platforms in de beschrijving mogen; over winkellinks in de beschrijving zegt hij niets. Regel 6.2 draagt A3 alleen al. Vervang door: "Regel 6.1 noemt voor de beschrijving alleen links naar funding platforms; een winkellink wordt niet genoemd. Regel 6.2 is de harde reden."
2. **A3, plaatsen:** laat een lege regel staan tussen "- Tested on Blender 4.2 LTS and 5.2 LTS" en "Support: thijs@dortus.com". Anders kan Markdown Support bij het laatste lijstpunt trekken.
3. **B stap 9:** Export STL staat helemaal onderaan een hoog paneel, dat na het eerste gewricht nog langer wordt. Op een klein scherm valt hij waarschijnlijk buiten beeld. Voorstel: "9. Scroll down in the Click Joints tab and click Export STL. The folder click_joints now has three files: two lower legs and the rest of the figure."
4. **B stap 2:** duidelijker is "Your STL files will go into a folder click_joints next to it." Dan sluit het aan op stap 9.
5. **C2, paneelregel:** "Hidden inside Cube: click Cube, press H" is 39 tekens, boven de eigen grens van rond 35. Een langere objectnaam maakt het erger. Over twee regels zetten.
6. **C2, reden:** dat er verder niets aan de scène verandert, staat in de toelichting in de code (`voorbeeld.py` r8 en 9), niet in de knop of zijn tooltip. De gebruiker krijgt die belofte dus niet te zien.

## Deel A: doet het wat beloofd is?

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De oude tekst van A1 en A2 staat elk precies een keer letterlijk op de live pagina. Het blok van A3 staat er ook, als kop met twee alinea's en twee links. De nieuwe teksten passen op die plek | feit | hoog | curl op de pagina |
| 2 | A1: kubus over het figuur, Exploded view uit en het juiste deel aanklikken kloppen met proef en code. Inzoomen ontbreekt en de volgorde is dubbelzinnig (moet 1) | feit | hoog | proef punt 1 en 2; `gewricht.py` r311 en r466 tot 472 |
| 3 | A2 klopt: een gekozen map gaat voor, anders `click_joints` naast de .blend, en zonder opgeslagen bestand een tijdelijke map. Geldt voor STL en 3MF | feit | hoog | `exporteer.py`, `exportmap` en `hint` |
| 4 | A3: regel 6.2 is letterlijk goed geciteerd ("Last updated: 10 August 2026"). Het blok toont functies van Pro. De zip 0.1.14 heeft geen map `betaald` | feit | hoog | curl; inhoud van de zip |
| 5 | A3: besluit r103 (11 dec 17:58, Pro-alinea weg) en `geplaatst.md` r609 (12 dec 10:23, toch met Pro-alinea) kloppen | feit | hoog | beide regels gelezen |
| 6 | Zonder het blok blijft de beschrijving heel: geen andere zin verwijst ernaar. De vijf stilstaande beelden die ik bekeek (galerij, omslag en startbeeld van de film) tonen geen Pro. De film zelf heb ik niet afgespeeld | feit | hoog, film niet gezien | film afspelen |
| 7 | Andere regels: 3.1 (duidelijke beschrijving) wordt met A1 en A2 beter gevolgd. B heeft geen link, prijs of Pro en raakt 6.1 en 6.3 niet | feit | hoog | tekst naast de regels |

### B stap voor stap, vanuit File > New > General

| Stap | Oordeel | Bron |
|---|---|---|
| 1 | Klopt. Na H is de kubus verborgen. Een linkerklik verzet de 3D-cursor niet, dus het figuur komt straks in het midden | standaard keymap 5.3.0 |
| 2 | Klopt. Het menu heet "Save As..." in 4.2 en 5.3 | `space_topbar.py` |
| 3 | Klopt. N opent de zijbalk; het tabblad en de knop heten zo. Daarna is het figuur geselecteerd en actief | `paneel.py`, `voorbeeld.py` |
| 4 | Klopt. "Frame Selected", "Viewpoint" en "Front" bestaan in 4.2 en 5.3. Het gezicht van het figuur kijkt naar voren | `space_view3d.py`, `voorbeeld.py` |
| 5 | Klopt. Het midden van de knie zit op 26 van 117 mm (22%); een kwart (29 mm) valt nog in de knie (18,5 tot 33,5 mm). Daarna is niets geselecteerd en is het onderbeen actief | `voorbeeld.py`, proef punt 2 |
| 6 | Klopt. Exploded view staat standaard aan; uit zet het lijf terug | `eigenschappen.py`, `uit_elkaar.py` |
| 7 | Klopt en is nodig. Het lijf heeft de tweede knie nog | proef punt 2 |
| 8 | Klopt. In de proef lukte de tweede snede op deze manier | proef punt 2 |
| 9 | Klopt. Het tussendeel is na de tweede snede verborgen en gaat niet mee: drie bestanden, twee onderbenen en de rest | `gewricht.py` r459, `exporteer.delen` |
| slot | Klopt niet genoeg (moet 2) | zie boven |

Een beginner die alles in een keer goed doet, komt volgens code en proef bij drie STL's uit. Waar het nog mis kan gaan: een klik net naast de knie (stap 5 en 8), het onderbeen aanklikken in plaats van het lijf (stap 7), en de Export-knop niet zien (stap 9).

## Deel B: houdt het zich aan onze regels?

| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | B is 12 regels met de kop, zonder link, prijs of Pro. A1 en A2 noemen alleen gratis functies | feit | hoog | opdracht |
| 2 | Geen "print", "klikt" of "houdt een pose", geen persoonsgegevens, geen gedachtestreepjes in de klanttekst | feit | hoog | CLAUDE.md 2, 5 en 8; claimlijst C3 |
| 3 | De Pro-zin die A3 weghaalt, is ook verboden claim A1 uit de claimlijst | feit | hoog | claimlijst A1 |
| 4 | De melding in `free-begin-2212.md` dat de platformtekst niet bevestigd was (HTTP 403), is ingehaald: curl geeft nu de volledige pagina | feit | hoog | |

C en D: r94 tot 97 van `paneel.py` klopt en is gelijk aan de zip. In D heb ik docs r181, vroid r172, de gids, ja-docs r162, Gumroad, BOOTH, BlendKit en de sleeplink naar 0.1.4 nagekeken: die kloppen. itch en de twee zinnen in de README: zie de nakeuring onderaan.

## Alleen met de hand in Blender te bevestigen

Uit code of proef volgt: namen van knoppen en menu's, wat actief en geselecteerd is, de weigering met Exploded view aan, twee geslaagde sneden, drie STL's, de map.

Niet daaruit te halen, want de proef gebruikte operators en gesimuleerde snijpunten:
1. Of Shift + rechtsklik met de muis op beide knieën goed uitkomt, en hoeveel je ernaast mag zitten. De proef deed alleen Z 26 mm, recht van voren.
2. Of het figuur na stap 4 groot en vrij in beeld staat, met de zijbalk open.
3. Of een klik op het lijf in stap 7 altijd het lijf pakt.
4. Of Export STL op een laptopscherm zonder scrollen te zien is.
5. Wat Ctrl + Z precies terugzet na een snede en na een weigering.
6. De hele route in 4.2 en 5.2; de proef was alleen 5.3.0.
7. A1 vanuit de schuine beginhoek. A1 noemt Front niet; de code is voor schuin kijken gemaakt, maar deze proef deed het niet.

Een muisproef via een UI-script door een bouwer, voordat B in een zip gaat, dekt 1 tot en met 5.

## Deel C: is het goed genoeg?

Taal: korte zinnen, een handeling per stap, knopnamen zoals op het scherm. "3D cursor" wordt in B alleen in de slotregel genoemd en in A1 meteen uitgelegd door de handeling. Begrijpelijk zonder vloeiend Engels.

| Vraag | Cijfer nu | Met de moet-punten | Waarom, en waarmee vergeleken |
|---|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | A 7, B 7 | 8 | Vergeleken met [3D Print Toolbox](https://extensions.blender.org/add-ons/print3d-toolbox/), dat alleen functies opsomt en geen eerste stappen geeft. Niet naast Cleave gelegd: dat is een betaalde winkelpagina, geen hulptekst |
| Zou ik het zelf gebruiken op basis van dit? | A 6, B 7 | 8 | A1 laat je nu zoeken naar een stipje; B laat je bij een weigering vastlopen |
| Zou Thijs er trots op zijn? | 7 | 8 | Klein, eerlijk en zonder reclame |

De nakeuring gaat alleen over moet 1 en moet 2. Worden de vervangteksten letterlijk overgenomen, dan is dat genoeg voor akkoord op de tekst.

## Nakeuring

22 dec, na de wijzigingen, zelfde keurder. Alleen de gewijzigde punten; hele deel A en B opnieuw gelezen naast de vorige versie.

- **A1. Akkoord: ja.** Moet 1 letterlijk overgenomen.
- **A2. Akkoord: ja.** Ongewijzigd.
- **A3. Akkoord: ja.** De tekst is ongewijzigd; de notitie bij 6.1 klopt nu en de lege regel boven Support staat erbij.
- **B. Akkoord: ja.** Moet 2 letterlijk overgenomen. B is 12 regels met de kop. Stap 2 ("into a folder click_joints next to it") en stap 9 ("The folder click_joints now has three files") sluiten op elkaar aan en kloppen met `exporteer.py`. Stap 1 en 3 tot en met 8 zijn ongewijzigd.
- C2: de paneeltip staat nu op twee regels van 19 en 22 tekens, en de reden verwijst goed naar `voorbeeld.py` r8 en 9.
- D: de README r34 bevat beide zinnen ("the list tells you which" en "the list says why"). itch gaf HTTP 200; de stappen onder "How to use" staan er zoals gemeld, zonder iets over het tweede gewricht, opslaan of een map. Beide regels in D kloppen.

Geen moet-punten open. Het akkoord geldt voor de tekst. De muispunten onder "Alleen met de hand in Blender te bevestigen" zijn nog niet gedaan; doe die voordat B in een zip gaat.

De cijfers voor A en B gaan hiermee naar 8 (kolom "Met de moet-punten").
