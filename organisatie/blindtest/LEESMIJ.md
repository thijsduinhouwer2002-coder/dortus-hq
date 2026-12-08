# Blinde test door Gemini en ChatGPT (besluit Thijs 24 nov 2026 20:19)

Waarom: Claude die Claude keurt ziet dezelfde dingen niet. Twee andere modellen beoordelen ons beeld **blind**: tussen 3 concurrenten, zonder namen, in wisselende volgorde, met de vraag welke ze als klant het eerst zouden kopen. "Is dit mooi?" vragen we nooit: daar zegt elk model ja op.

**Sinds 26 nov 2026 15:30 (hoofdchat, Thijs 12:19: geen geld bijleggen voor Gemini):** alleen ChatGPT is rechter; GESLAAGD = bij ChatGPT gemiddeld plek 2 of beter. Omdat er maar één model kijkt, keurt Daan het beeld daarna altijd ook (skill `kijken`). Gemini komt terug als er gratis of met ja van Thijs weer tegoed is.

**Sinds 27 nov 2026 09:10 (hoofdchat, Thijs: gratis AI, niet bijbetalen):** ChatGPT staat uit (tegoed op). Rechter is Gemini via de gratis laag (sleutel uit een AI Studio-project zonder betaalgegevens). GESLAAGD = bij Gemini gemiddeld plek 2 of beter, plus altijd een ja van Daan. GitHub Models geprobeerd: bestaat niet meer (gestopt 30 jul 2026).

**Sinds 8 dec 2026 (Thijs: "blinde keuring zonder gemini of wat anders verzinnen"):** de test valt niet meer stil op het Gemini-quotum.
- Valt het gekozen Gemini-model weg (HTTP 429), dan wacht de test 25 seconden en probeert hij daarna de andere Gemini-modellen (elk model heeft een eigen quotum).
- Tweede rechter: **Mistral** (gratis laag, zonder betaalgegevens), zodra het geheim `MISTRAL_API_KEY` er staat. Zonder geheim doet hij niet mee.
- GESLAAGD = elke rechter die antwoordde geeft gemiddeld plek 2 of beter. Een rechter zonder antwoord blokkeert niet meer (staat als LET OP in de uitslag). Daan keurt altijd na.
- Gaf geen enkele rechter antwoord, dan komt de set in `wachtrij.txt` en draait de workflow hem elk uur (minuut 23) vanzelf opnieuw. **Niet zelf herstarten**: lees de volgende run gewoon de uitslag.

**Regel:** een nieuw hoofdbeeld, omslag of thumbnail gaat pas live als het bij beide rechters gemiddeld op plek 2 of beter staat. Niet geslaagd: terug naar de maker met de zinnen "Over ons" en "Beter maken" uit de uitslag.

**Hoe:**
1. Maak of kopieer een set in `sets/<naam>.json`: `titel`, `rol` (wie de klant is, in het Engels), `ons` (een of meer kandidaten met openbare url) en precies 3 `concurrenten` (hun hoofdbeeld, openbare url; de beste in die winkel, zie `organisatie/lat/`).
2. Push: de workflow `blindtest.yml` draait vanzelf voor gewijzigde sets. Of start hem met de setnaam (skill `actions`).
3. Uitslag in `uitslag/<set>-<datum>.md` en in de samenvatting van de run.

Kosten: een paar cent per run (GOK). Sleutels staan als GitHub-geheimen, nooit in de repo. Agents draaien deze test zelf; Thijs kijkt alleen naar wat geslaagd is.

**Ook voor tekst (Thijs 24 nov 21:24: "vergelijken met de beste concurrenten met alles wat ze doen"):** geef een item `"tekst": "..."` in plaats van `"url"` (bijvoorbeeld titel plus eerste alinea van de winkelpagina, letterlijk van de concurrent met curl). Zo testen we ook winkelteksten blind. Video: neem het eerste beeld (thumbnail) als url. Speelgevoel van Hats: schermen of het eerste beeld van een speelfilmpje naast dat van Rusty's Retirement en co.

Later (Thijs 24 nov 21:24): op grote momenten een test met echte mensen via PickFu ($15 tot $30), Thijs maakt het account en betaalt.
