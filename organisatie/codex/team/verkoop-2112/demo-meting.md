# PRO-2112-I: houdt de meting de twee demo-links uit elkaar? (rol 5, ma 21 dec 2026, herzien 13:21 NL na keuring)

Intern. Niets aan de meter veranderd, niets gecommit. Het voorstel hieronder is alleen een diff (niet toegepast), getest op kopieën in een kladmap. Herzien na `PRO-2112-I-keuring.md` (NIET AKKOORD, 5 moet-punten); wat er per punt veranderd is, staat onderaan.

## Vraag
De demo-mail (demo.md r38 en r39) krijgt twee links met dezelfde bron: `utm_source=pro-demo&utm_medium=mail`, met als verschil alleen `utm_content` (`demo-personal`, `demo-studio`) en de Gumroad-optie. Kan de meting zien (1) welke licentie er verkocht is en (2) via welke link er gekocht is, los van elkaar?

## Antwoord: nu niet
- `verkoop_rij()` in `organisatie/controle/scorebord_bronnen.py` (r285) bewaart van een verkoop alleen utm_source, utm_medium en utm_campaign. `utm_content` en de gekozen optie (`variants`) vallen weg; ze staan ook niet in `organisatie/meten/verkopen.csv` (GEZIEN, kolomkop).
- `gumroad_dagen()` in `meters/bronnen.py` (r204) telt per dag alleen per utm_source. Beide demo-links tellen samen als `pro-demo`.
- Het bedrag helpt niet: met een korting, of als de koper in Gumroad van optie wisselt, kunnen Personal en Studio hetzelfde bedrag hebben (zie de proef).

## Wat Gumroad teruggeeft, en het echte gat
- De openbare Gumroad-docs (gumroad.com/api, gezien door de keurder met curl) noemen bij een verkoop `utm_source`, `utm_medium`, `utm_campaign`, `utm_term` en `utm_content`, elk "omitted when the purchase was not driven by a UTM link", en ook `variants` en `variants_and_quantity`. Mijn eerste versie zei dat de docs utm_content niet noemen; dat was fout.
- Het echte gat zit in onze eigen data: in `verkopen.csv` heeft 1 van de 15 verkopen een utm (GEZIEN, 5 dec). Verkopen via een link met utm hebben vaak lege utm-velden (de keurder noemt 12 dec en 15 dec: links met utm_content, verkoop zonder utm). Of utm_content bij ons ooit terugkomt, is dus niet gezien, en voor utm_source en utm_campaign geldt hetzelfde: ze komen vaak niet mee.
- De licentie (`variants`) hangt niet af van utm. Die komt bij elke verkoop van een product met opties mee (volgens de docs; in onze data nog niet bewaard, dus nog niet gezien). Daarom is de licentie het hoofdvoorstel en de link het bijvoorstel.

## Voorstel (niet toegepast)
**Hoofdvoorstel: verkochte licentie van Click Joints Pro.**
- `scorebord_bronnen.py`: `licentie_van()` met dezelfde strenge regel als `licentie()` in `organisatie/codex/samenwerking/groei/toets_licentiemeting.py`. Alleen Click Joints Pro (product-id `qm6vZsBEN98nVHwyknacUw==`, GEZIEN in de openbare productdata), precies één optie, alleen de drie bekende labels (Personal, Studio, Supporter), anders `onbekend`. Een ander product krijgt een lege waarde. Geen afleiding uit prijs of link.
- `bronnen.py`: per betaalde Pro-verkoop met utm_source één extra maat onder dezelfde bron: `verkopen Gumroad licentie personal|studio|supporter|onbekend`. Er komen geen nieuwe bronnamen bij, dus de tabel "Per bron" in bronnen.md blijft gelijk (getest, zie onder). Er komt geen scheidingsteken in de bronnaam, dus de markdowntabellen breken niet.

**Bijvoorstel: de link (klikbron) per verkoop bewaren, niet tellen.**
- `utm_content` als kolom in de exportrij en dus in verkopen.csv: per verkoop te lezen, als Gumroad hem meegeeft.
- Bewust geen telling per utm_content in bronnen.py. `toets_free_pro.py` (Codex) eist dat de vijf Free-knoppen samen onder één bron tellen ("Kies geen winnende knop op basis van dit brontotaal"). Een telling per utm_content liet die toets falen (zelf gedraaid). Klikbron en licentie blijven zo apart: de klikbron per verkoop in de export, de licentie per verkoop én geteld.

**Wachter `toets_licentiemeting.py` bewust bijgewerkt, in dezelfde wijziging.** Die toets faalde terecht na de eerste diff ("Export gewijzigd, controleer het onderscheid opnieuw"): hij bewaakt dat de export geen licentie onderscheidt. Nieuw is hij strenger, niet losser. Voor alle 12 fictieve gevallen moet de licentie in de export gelijk zijn aan `licentie()` uit de toets, en de drie varianten mogen in de export alleen in `licentie` verschillen.

```diff
--- a/organisatie/controle/scorebord_bronnen.py
+++ b/organisatie/controle/scorebord_bronnen.py
@@ -282,6 +282,22 @@
     return _schoon(r, 40) or "onbekend"
 
 
+# Meter 21 dec (PRO-2112-I): verkochte licentie van Click Joints Pro uit variants (Gumroad /v2/sales).
+# Alleen de bekende labels van dit product, precies één optie; anders "onbekend". Ander product: leeg.
+PRO_ID = "qm6vZsBEN98nVHwyknacUw=="
+PRO_LICENTIES = {"Personal": "personal", "Studio (commercial licence, up to 5 people)": "studio", "Supporter": "supporter"}
+
+
+def licentie_van(s):
+    if s.get("product_id") != PRO_ID:
+        return ""
+    v = s.get("variants")
+    if not isinstance(v, dict) or len(v) != 1:
+        return "onbekend"
+    naam, = v.values()
+    return PRO_LICENTIES.get(naam, "onbekend") if isinstance(naam, str) else "onbekend"
+
+
 def verkoop_rij(s):
     """Eén verkoop uit /v2/sales naar een rij zonder persoonsgegevens."""
     code = s.get("offer_code") if isinstance(s.get("offer_code"), dict) else {}
@@ -300,6 +316,8 @@
         "utm_source": _schoon(s.get("utm_source")),
         "utm_medium": _schoon(s.get("utm_medium")),
         "utm_campaign": _schoon(s.get("utm_campaign")),
+        "utm_content": _schoon(s.get("utm_content")),  # welke link; in de docs, in onze data nog nooit gezien
+        "licentie": licentie_van(s),  # welke licentie verkocht is, los van de link
         "kortingscode": naam,
         "affiliate": "ja" if s.get("affiliate") else "nee",
         "terug": "ja" if (s.get("refunded") or s.get("chargedback") or s.get("partially_refunded")) else "nee",
@@ -307,7 +325,7 @@
 
 
 VERKOOP_KOLOMMEN = ["datum", "product", "bedrag", "munt", "bron", "utm_source", "utm_medium",
-                    "utm_campaign", "kortingscode", "affiliate", "terug"]
+                    "utm_campaign", "utm_content", "licentie", "kortingscode", "affiliate", "terug"]
 
 
 def gumroad_verkopen(noten, max_paginas=30):
--- a/meters/bronnen.py
+++ b/meters/bronnen.py
@@ -220,6 +220,9 @@
             if bedrag > 0:
                 t = tel.setdefault(b, [0, 0.0])
                 t[0], t[1] = t[0] + 1, t[1] + bedrag
+                if r.get("licentie"):  # PRO-2112-I: verkochte Pro-licentie als eigen maat onder dezelfde bron
+                    k = (d, b, f"verkopen Gumroad licentie {r['licentie']}")
+                    rijen[k] = ((rijen.get(k) or (0,))[0] + 1, f"GEZIEN, {bron}, betaald, niet terugbetaald, variants")
         for b, (n, som) in tel.items():
             rijen[(d, b, "verkopen Gumroad")] = (n, f"GEZIEN, {bron}, betaald, niet terugbetaald")
             rijen[(d, b, "omzet Gumroad USD")] = (round(som, 2), f"GEZIEN, {bron}, bruto")
--- a/organisatie/codex/samenwerking/groei/toets_licentiemeting.py
+++ b/organisatie/codex/samenwerking/groei/toets_licentiemeting.py
@@ -41,10 +41,15 @@
     for order, verwacht in gevallen:
         if licentie(order, pro["id"], opties) != verwacht:
             raise ValueError("Onjuiste licentie bij fictieve order")
-    rijen = [export(order) for order, _ in gevallen[:3]]
-    if not rijen[0] == rijen[1] == rijen[2]:
-        raise ValueError("Export gewijzigd, controleer het onderscheid opnieuw")
-    print("Drie varianten leveren dezelfde exportrij op. Vóór export", len(gevallen), "gevallen goed.")
+    # PRO-2112-I: de export draagt nu zelf de licentie; die moet voor elk geval gelijk zijn aan licentie() hierboven,
+    # en de drie varianten mogen alleen in licentie verschillen
+    for order, verwacht in gevallen:
+        if (export(order).get("licentie") or "onbekend") != verwacht:
+            raise ValueError("Export geeft een andere licentie dan de toets")
+    rest = [{k: v for k, v in export(order).items() if k != "licentie"} for order, _ in gevallen[:3]]
+    if not rest[0] == rest[1] == rest[2]:
+        raise ValueError("Export gewijzigd buiten licentie, controleer het onderscheid opnieuw")
+    print("Export geeft voor alle", len(gevallen), "gevallen dezelfde licentie als de toets; varianten verschillen alleen daarin.")
     print("Geen verkooptelling. Exacte veldwaarden van echte orders blijven onbevestigd.")
 
 
```

## Proef en tegenproef (fictieve orders, uitvoer letterlijk)
Twee fictieve Pro-orders van elk 19.00 USD met `utm_source=pro-demo`, `utm_medium=mail`, in de vorm van Gumroad /v2/sales. Proef: order 1 via demo-personal en koopt Personal; order 2 via demo-studio, maar de koper wisselt naar Personal. Tegenproef: dezelfde twee zonder `utm_content`, de ene Personal en de andere Studio (met korting naar 19.00). Elke proef gaat door verkoop_rij, dan gumroad_dagen, dan maak_md met de echte bronnen.csv eronder.

```
######## oud
== proef: via demo-personal en via demo-studio, allebei Personal gekocht, allebei 19.00
  exportrij: {'bedrag': '19.00', 'utm_source': 'pro-demo', 'utm_content': '(geen kolom)', 'licentie': '(geen kolom)'}
  exportrij: {'bedrag': '19.00', 'utm_source': 'pro-demo', 'utm_content': '(geen kolom)', 'licentie': '(geen kolom)'}
  meting: pro-demo | omzet Gumroad USD = 38.0
  meting: pro-demo | verkopen Gumroad = 2
== tegenproef: zonder utm_content, een Personal en een Studio (met korting), allebei 19.00
  exportrij: {'bedrag': '19.00', 'utm_source': 'pro-demo', 'utm_content': '(geen kolom)', 'licentie': '(geen kolom)'}
  exportrij: {'bedrag': '19.00', 'utm_source': 'pro-demo', 'utm_content': '(geen kolom)', 'licentie': '(geen kolom)'}
  meting: pro-demo | omzet Gumroad USD = 38.0
  meting: pro-demo | verkopen Gumroad = 2
######## nieuw
== proef: via demo-personal en via demo-studio, allebei Personal gekocht, allebei 19.00
  exportrij: {'bedrag': '19.00', 'utm_source': 'pro-demo', 'utm_content': 'demo-personal', 'licentie': 'personal'}
  exportrij: {'bedrag': '19.00', 'utm_source': 'pro-demo', 'utm_content': 'demo-studio', 'licentie': 'personal'}
  meting: pro-demo | omzet Gumroad USD = 38.0
  meting: pro-demo | verkopen Gumroad = 2
  meting: pro-demo | verkopen Gumroad licentie personal = 2
== tegenproef: zonder utm_content, een Personal en een Studio (met korting), allebei 19.00
  exportrij: {'bedrag': '19.00', 'utm_source': 'pro-demo', 'utm_content': '', 'licentie': 'personal'}
  exportrij: {'bedrag': '19.00', 'utm_source': 'pro-demo', 'utm_content': '', 'licentie': 'studio'}
  meting: pro-demo | omzet Gumroad USD = 38.0
  meting: pro-demo | verkopen Gumroad = 2
  meting: pro-demo | verkopen Gumroad licentie personal = 1
  meting: pro-demo | verkopen Gumroad licentie studio = 1
```

maak_md, oud tegen nieuw, met de echte bronnen.csv plus de fictieve dag: het enige verschil zit in de tabel "Per dag".
```
proef:      + | 2026-12-22 | pro-demo | verkopen Gumroad licentie personal | 2 |
tegenproef: + | 2026-12-22 | pro-demo | verkopen Gumroad licentie personal | 1 |
            + | 2026-12-22 | pro-demo | verkopen Gumroad licentie studio | 1 |
```
De tabel "Per bron" is gelijk, en er staat geen nieuwe "andere bron" met "onbekend" in.

Lezing:
- Licentie: de proef geeft 2 Personal, terwijl één koper via de Studio-link kwam. De licentie wordt dus gemeten, niet uit de link afgeleid. De tegenproef geeft 1 Personal en 1 Studio, ook zonder utm_content en bij gelijk bedrag.
- Klikbron: in de proef staat demo-personal en demo-studio per verkoop in de exportrij; in de tegenproef is die leeg. Een lege klikbron wordt nergens als 0 of als Personal geteld.
- Het totaal `pro-demo = 2` en de omzet 38.0 zijn in alle vier de gevallen gelijk aan nu.

## Toetsen gedraaid (op kopieën, oud en nieuw)
| Toets | Oud | Nieuw |
|---|---|---|
| scorebord_herkomst_test.py en scorebord_codes_test.py | OK | OK |
| groei/toets_licentiemeting.py | geslaagd (oude wachter) | geslaagd (bijgewerkte wachter, 12 gevallen) |
| groei/toets_free_pro.py (met click-joints-free.zip, SHA-256 a40d4067…, zoals de toets eist) | geslaagd | geslaagd (de telling per utm_content liet hem falen, daarom geschrapt) |
| groei/toets_bronretour.py | geslaagd | geslaagd, gelijke uitvoer |
| groei/toets_deelretour.py | 16 proeven goed | 16 proeven goed |
| groei/toets_verkoopdag.py | 14 goed, 4 afwijkende exportdagen | gelijk aan oud (die afwijking bestond al, los van dit voorstel) |
| maak_md (bronnen.md) | | alleen extra regels in "Per dag", zie boven |

## Aanvulling buiten de meter (goedkoop, niet bewezen)
Geef in demo.md elke link ook een eigen `utm_campaign` (`demo-personal`, `demo-studio`). De huidige code bewaart utm_campaign al per verkoop, en scorebord.md toont hem in "Herkomst" (scorebord.py r251). Volgens de docs geldt voor utm_campaign dezelfde voorwaarde als voor utm_content, en in onze data blijft utm vaak leeg. Het is dus geen bewijs en geen garantie, alleen een kleine extra kans om de link te zien. Het is een wijziging aan de mailtekst, en die gaat apart langs de keuring.

## Wat er na de keuring veranderd is
1. Testkoop: helemaal weggehaald. Bewijs komt alleen uit een echte verkoop.
2. Docs-zin: verbeterd. De docs noemen utm_content wel; het gat is onze eigen data (1 van 15 verkopen met utm).
3. utm_campaign: "die komt wel terug" vervangen door "zelfde voorwaarde, niet gezien in onze data".
4. bronnen.md: geen nieuwe bronnamen meer (licentie is een maat onder dezelfde bron) en geen `|`. Met maak_md nagekeken: "Per bron" is gelijk. De utm_content-telling is helemaal geschrapt (botste ook met toets_free_pro).
5. toets_licentiemeting.py staat genoemd en is in dezelfde diff bewust strenger gemaakt.
Overgenomen uit "mag": de strenge licentieregel uit de toets (in plaats van waarden aan elkaar plakken en afkappen op 40 tekens), en alleen Click Joints Pro telt mee.
