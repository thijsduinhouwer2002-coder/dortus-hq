# Keuring blender-gewrichten: toets tweede gewricht met Exploded view, 24-12-2026, automatische keurder
Wat ik keurde: commit 70c569c27 (producten/blender-gewrichten/architectuur.md en e2e/toetsen_fouten.py)
Akkoord: ja

## Deel A: doet het wat beloofd is?
Opdracht: het commitbericht (toets voor een tweede gewricht met Exploded view, uitleg bijgewerkt) en `ontwerp.md`.

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De diff bevat alleen een toets en documentatie. De add-oncode (`gewricht.NAAR_ECHT`, `in_beeld`, `naar_echt`) staat er niet in. | Feit | Hoog | Een git-log die laat zien dat die code in een eerdere commit staat. |
| 2 | De toets plaatst een eerste gewricht met Exploded view aan, leest de verschuiving van deel B, zet de cursor op de beeldplek en roept `plaats(in_beeld=True)` aan. Daarna eist hij twee nieuwe delen, een verschuiving boven 5 mm en een kogelcentrum binnen 12 mm van de bedoelde plek (z = 40). Dat past bij de beschrijving in architectuur.md. | Feit | Hoog | n.v.t. |
| 3 | De toets slaagt, en `in_beeld` en `delta_location.z` bestaan zoals de toets ze gebruikt. Er is geen run of log meegestuurd. | Vermoeden | Midden | Een groene e2e-run in 4.2.23 en 5.2.3 met de regel "tweede gewricht met Exploded view: op de echte plek". |
| 4 | De toets filtert op namen die beginnen met `lang_B_` en eist er precies twee. Als het eerste gewricht ook zulke namen heeft, kan de telling vals slagen of falen. | Vermoeden | Laag | Het toetslog met de namen van de objecten. |
| 5 | De toets controleert niet of de delen van het tweede gewricht gesloten zijn en of de passing klopt. Hij toetst alleen de plek. | Feit | Hoog | Een extra controle met `is_gesloten` en `cj_passing`. |

## Deel B: houdt het zich aan onze regels?

| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | De toets is nieuw. Er is geen bestaande toets aangepast of verzwakt. | Feit | Hoog | Tests niet aanpassen om te slagen |
| 2 | architectuur.md is bijgewerkt met `NAAR_ECHT` en `_renderstand`, en de zin over `los_stuk.LATER` is gecorrigeerd. | Feit | Hoog | architectuur.md bijgewerkt |
| 3 | De claim "in deze code zet nog niemand `LATER` aan" is uit de tekst niet te controleren. | Vermoeden | Midden | Een zoekopdracht naar `LATER` in de hele map. |
| 4 | architectuur.md is enorm lang. De alinea over `meld.py` staat er dubbel in en `gesloten.py` ook. Dat was al zo voor deze commit. | Feit | Hoog | Bestanden onder ±400 regels |
| 5 | `drie_mf._renderstand` staat in de documentatie, maar er is in deze diff geen toets voor. | Feit | Hoog | Toets bij elke nieuwe stap |
| 6 | Persoonsgegevens, sleutels of wachtwoorden: geen gezien. De cijfers in de diff zijn eigen toetsdrempels. | Feit | Hoog | Geen persoonsgegevens |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Er is niets te zien of te spelen in deze wijziging. Het gebruikersgedrag (tweede gewricht plaatsen terwijl Exploded view aan staat) is alleen via de toets te raden.

| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De toets dekt alleen de as "3D cursor". De standaard "View direction" met de echte kijkrichting wordt niet getoetst. | Dezelfde toets met `as_bron = "KIJK"` en een schermsessie op Xvfb. | Midden |
| 2 | De toets laat de cursor en `uit_elkaar` na afloop anders achter. Dat kan latere toetsen beïnvloeden. | Cursor en instelling vooraf bewaren en daarna terugzetten. | Klein |

## Deel C: is het goed genoeg?
Niet van toepassing: geen beeld, winkeltekst of ander klantmateriaal in deze wijziging, dus geen blinde test en geen cijfers.

| Vraag | Cijfer | Waarom |
|---|---|---|
| Top, op het niveau van de beste in de winkel? | n.v.t. | Alleen toets en documentatie. |
| Zou ik het zelf kopen of bekijken? | n.v.t. | Idem. |
| Zou Thijs er trots op zijn? | n.v.t. | Idem. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
1. Controleer de e2e-run van 70c569c. Zonder groene run in 4.2.23 en 5.2.3 is de toets niet bewezen.
2. Laat de toets ook de sluiting en de passing van het tweede gewricht controleren.
3. Voeg een variant toe met `as_bron = "KIJK"`.
4. Zet cursor en `uit_elkaar` na de toets terug.
5. Voeg een korte regel toe in CHANGELOG.md onder 0.1.16 als de fix voor het tweede gewricht met Exploded view voor de gebruiker zichtbaar is. Die staat er nu niet bij.
6. Geef `_renderstand` een eigen toets.

---
Automatische keurder, model `claude-sonnet-5-5`, 23232 tokens in, 4404 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
