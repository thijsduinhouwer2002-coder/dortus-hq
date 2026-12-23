# Wat doen we bij elk antwoord (F15, bijgewerkt door F19 na `KEURING.md`, 23 dec 2026)
Alle getallen komen uit de rekenkern, niet uit een print. Vraag eerst naar printer, filament en een foto. Eén melding: alleen een nieuw bestand voor die tester. **Twee testers op verschillende printers met dezelfde klacht: de standaard aanpassen.**

Nieuw bestand maken, in `testpakket/`, altijd naar een map buiten de repo:
`node maak.js TEST <map> '{"speling":0.6}'` (kling) of `node maak.js TEST <map> '{}' '{"passing":0.34}'` (greep). Het script keurt zelf en eindigt met "ALLES GOED" of "NIET VERSTUREN" met de reden.
**Zet bij elke andere knop de speling van die tester erbij** (A = 0.3, B = 0.4, C = 0.5), bijvoorbeeld `'{"speling":0.3,"klikGroef":0.55}'`. Anders krijgt iemand met kling A ineens een lossere. Het script weigert zonder.

| Antwoord | Waarschijnlijk | Knop | Nieuwe stand |
|---|---|---|---|
| **Passtuk zit vast** (0,4 en 0,5) | brim, dikke eerste laag, te veel materiaal | geen, eerst de printer | vraag: brim uit, 100% grootte, materiaalstroom ijken. Daarna passtuk opnieuw |
| Passtuk 0,4 vast, 0,5 geeft een getal | printer print te dik | `speling` | 0,9 min (mm gedeeld door 50). Voorbeeld: 15 mm geeft 0,60 |
| Passtuk 0,4 onder 13 of boven 27 mm | printer wijkt meer dan 0,14 mm af | `speling` | 0,8 min (mm gedeeld door 50). Alleen 0,20 tot 0,70 versturen |
| **Kling zit vast** | te weinig ruimte of eerste laag | `speling` | 0,1 hoger: A wordt B, B wordt C, C wordt 0,60 |
| **Te los**, een deel schiet er bovenaan uit | te veel ruimte | `speling`, daarna `overlap` | 0,1 lager: C wordt B, B wordt A, A wordt 0,20. Nog los: `{"overlap":30}` erbij |
| Gaat open maar zakt terug | stop pakt niet, vaak een naadbobbel | eerst meten, dan `stopHelling` | vraag een foto van de naad. Daarna vlakker: `{"stopHelling":0.0167}` (was 0,02) |
| Blijft open en wil niet meer dicht | stop klemt te hard | `stopHelling` | steiler: `{"stopHelling":0.025}`. Nooit met een hamer of tang laten slaan |
| **Kling breekt** tussen de laagjes | te slank, of te koud geprint | `maat` | 45 wordt 52: rekenkundig van 46 naar 73 N. De greep maakt het script mee, stuur allebei |
| Kling breekt opnieuw | te veel delen | `schalen` | `{"maat":52,"schalen":3}`: elk deel wordt 133 mm hoog |
| **Dop laat los** | lippen grijpen te weinig | `klikGroef` | nu: een druppel lijm op de dop, pas als alles los schuift. Nieuw bestand: `{"klikGroef":0.55}` (was 0,45) |
| Dop gaat er niet in, of een lip breekt | te krap | `dopSpeling` | `{"dopSpeling":0.25}`; nog te krap: `{"maat":48,"dopSpeling":0.3}` met de nieuwe greep erbij |
| **Tweede deel blijft ongeveer 10 mm uit** met de dop erop | hoort zo: de lippen van de dop zitten eronder | geen | gerust stellen, geen nieuw bestand |
| **Kling vliegt uit de greep** | kling zit 28 mm diep met 0,3 mm ruimte | `passing` | meteen laten stoppen met zwiepen. Vastlijmen, een dag laten drogen, eerst trekken. Nieuw bestand: `'{}' '{"passing":0.2}'` |
| Greep te krap / te los | passing | `passing` | 0,3 wordt 0,34 / 0,2. Vanaf 0,35 keurt de toets af; dan de bus licht schuren |

**Nagekeken op 23 dec, 14:35 (F19, op een kopie van de kern van 14:18):** elke stand voor de kling uit de tabel, met speling 0,2 tot 0,6: allemaal goed. Ook `maat` 40 en `dopSpeling` 0,3 op maat 45 werken nu; die gaven eerder een fout. Grenzen: `stopHelling` 0,0143 tot 0,0333, `klikGroef` 0,35 tot 0,6. Na een nieuwe kern keurt het script opnieuw.

## Antwoorden in het Engels
> **Fails or gets stuck:** Thank you, this is exactly what I need to know. Could you send me one photo and your printer and filament? I'll change the fit and send you a new file. You only print it if you feel like it. Your free access is safe either way.

> **Broke:** Thanks for telling me. Please stop using it and throw the pieces away, the edges can be sharp. Could you send one photo of the break first? I'll make a stronger version. No need to print again unless you want to.

> **Works:** That's great to hear, thank you! Could you send the photo and the short video, and pick A, B or C from the test card? If you don't pick one, I won't show them to anyone.

> **Second section stays out about 10 mm:** That's normal when the cap is on, nothing is wrong with your print. The cap needs that space.

> **Blade came out of the grip:** Thanks for telling me. Please stop flicking it for now. Glue the blade into the grip, let it dry for a day and pull on it before you try again. Did it hit anyone or anything?

> **Someone got hurt:** I'm sorry to hear that. Are you okay? Please stop using it. I'm telling the other testers to stop too.

Bij letsel of een afgebroken stuk dat wegschiet: dezelfde dag alle testers laten stoppen, bestanden offline, en Thijs meteen bericht.
> **To all testers:** Please stop using the test sword for now. Someone had a problem with it and I want to fix that first. Thanks for your help so far.

## Foto en filmpje
Geen letter is C. Letter, naam en mail blijven bij Thijs, nooit in de repo. Alleen het eigen bestand van de tester gebruiken en zelf openen. Staat er een gezicht of een kind op: niet gebruiken, ook niet bij A.
