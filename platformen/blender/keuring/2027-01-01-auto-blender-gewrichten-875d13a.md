# Keuring Joint-check waarschuwing bij 3ds Max Biped, 01-01-2027, automatische keurder
Wat ik keurde: commit 875d13ad3 (1dbfd08..875d13a), bestand `producten/blender-gewrichten/gewrichten-check/gewrichten.js`
Akkoord: ja

## Deel A: doet het wat beloofd is?
De opdracht is de commitboodschap en het commentaar in de code, want `ontwerp.md` zegt hierover niets. De belofte is: bij een 3ds Max Biped geen schatting geven, maar een waarschuwing.

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | `meet()` gooit een fout zodra een bot met een Biped-naam voorkomt, en doet dan geen schatting meer. | Feit (uit de diff) | hoog | Niets nodig. |
| 2 | De regex past op "Bip01 L UpperArm", "Bip01 Spine", "Bip001 R Thigh" en op namen met een voorvoegsel als "x:Bip01 Pelvis" (door `split(":").pop()`). | Feit (regex gelezen) | midden | Een test met echte Biped-botnamen en een gewoon skelet zonder Biped. |
| 3 | Als een bot geen `naam` heeft, kan `b.naam.trim()` zelf een fout geven. | Vermoeden | laag | Kijken of `herken` dezelfde aanname doet, of een uitslag met een bot zonder naam. |
| 4 | De metingen in het commentaar (vrouw 7 voorspeld, 2 echt; schouder zaagt door de borst) staan alleen als bewering in de code. | Vermoeden | midden | Het logboek met die meting. Het staat in de commitboodschap maar niet in de wijziging. |
| 5 | Het commentaar zegt "de regel in teksten.js (ja)". Die regel is niet gewijzigd. Staat er nog dat Biped werkt, dan spreekt de pagina de check tegen. | Vermoeden | laag | `teksten.js` bekijken op de Biped-regel. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen test toegevoegd of aangepast voor de nieuwe tak. | Feit | hoog | Toetsbaar werk (kan, geen blokkade voor een kleine check) |
| 2 | Het bestand is maar zo groot als het diff laat zien. De lengte (±400 regels) is niet te zien. | Vermoeden | laag | Bestanden onder ±400 regels |
| 3 | Er staan geen persoonsgegevens of sleutels in de wijziging. | Feit | hoog | Geen persoonsgegevens |
| 4 | De foutmelding noemt "Pro 1.2.34, the version on sale now". Dat is een versienummer in zichtbare tekst dat oud wordt. Het commentaar noemt zelf dat het blok weg moet bij 1.2.38. | Feit | hoog | Klanttekst moet waar blijven (kan) |
| 5 | `architectuur.md` is niet aangepast. Voor een kleine waarschuwing in de check is dat waarschijnlijk niet nodig. | Vermoeden | midden | architectuur.md bijgewerkt |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Ik zie alleen tekst, geen scherm. Dit zijn vermoedens.

| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De melding is eerlijk en duidelijk: ze zegt waarom er geen schatting komt. Dat is beter dan een verkeerd getal. | Niets. | klein |
| 2 | De melding is een doodlopend einde: ze zegt niet wat de gebruiker nu kan doen. | Eén zin erbij, bijvoorbeeld een ander skelet, of handmatig plaatsen. | klein |
| 3 | De tekst noemt het versienummer en woorden als "does not work well yet". Dat kan een koper afschrikken. | Het versienummer weglaten zodra de tekst wordt aangepast. | klein |

## Deel C: is het goed genoeg?
Er is geen beeld, geen blinde test en geen concurrentvoorbeeld. Een cijfer zou ik dus moeten gokken. Ik geef daarom geen cijfers. Het is een foutmelding in een check, geen eerste indruk van een klant. Daan of Iris kijkt hoe de melding er echt uitziet.

| Vraag | Cijfer 1 tot 10 | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet te beoordelen | Alleen tekst gezien. |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet te beoordelen | Een foutmelding beslist geen aankoop. |
| Zou Thijs er trots op zijn? | niet te beoordelen | Alleen tekst gezien. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
1. Een test toevoegen met een paar Biped-namen en een gewoon skelet, zodat de regex niet per ongeluk een ander skelet blokkeert.
2. Controleren of `teksten.js` niet nog beweert dat Biped werkt. Het commentaar verwijst naar die regel.
3. Het logboek met de meting meesturen. De commitboodschap noemt het, maar het zit niet in de wijziging.
4. Een zin toevoegen over wat de gebruiker nu kan doen.
5. Bij `b.naam` een vangnet inbouwen voor een bot zonder naam.
6. Het versienummer 1.2.34 uit de klanttekst halen, of zeker zijn dat het blok bij 1.2.38 echt wordt verwijderd.

---
Automatische keurder, model `claude-sonnet-5-5`, 19837 tokens in, 3593 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
