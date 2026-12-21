# PRO-2112-I: houdt de meting de twee demo-links uit elkaar? (rol 5, ma 21 dec 2026, herzien 13:43 NL na de correctie van Codex)

Intern. Niets aan de meter veranderd, niets gecommit. Het voorstel hieronder is alleen een diff (niet toegepast), getest op kopieën in een kladmap. Ronde 1 was NIET AKKOORD (`PRO-2112-I-keuring.md`, 5 moet-punten, verwerkt). Ronde 2: Codex blokkeerde de toepassing omdat `_schoon` vrije tekst en een lijst als geldige linkcode doorliet. Dat is hieronder verwerkt (zie "Correctie Codex").

## Vraag
De demo-mail (demo.md r38 en r39) krijgt twee links met dezelfde bron: `utm_source=pro-demo&utm_medium=mail`, met als verschil alleen `utm_content` (`demo-personal`, `demo-studio`) en de Gumroad-optie. Kan de meting zien (1) welke licentie er verkocht is en (2) via welke link er gekocht is, los van elkaar?

## Antwoord: nu niet
- `verkoop_rij()` in `organisatie/controle/scorebord_bronnen.py` bewaart van een verkoop alleen utm_source, utm_medium en utm_campaign. `utm_content` en de gekozen optie (`variants`) vallen weg; ze staan ook niet in `organisatie/meten/verkopen.csv` (GEZIEN, kolomkop).
- `gumroad_dagen()` in `meters/bronnen.py` telt per dag alleen per utm_source. Beide demo-links tellen samen als `pro-demo`.
- Het bedrag helpt niet: met een korting, of als de koper in Gumroad van optie wisselt, kunnen Personal en Studio hetzelfde bedrag hebben (zie de proef).

## Wat Gumroad teruggeeft, en het echte gat
- De openbare Gumroad-docs (gumroad.com/api, gezien door de keurder met curl) noemen bij een verkoop `utm_source`, `utm_medium`, `utm_campaign`, `utm_term` en `utm_content`, elk "omitted when the purchase was not driven by a UTM link", en ook `variants` en `variants_and_quantity`.
- Het echte gat zit in onze eigen data: in `verkopen.csv` heeft 1 van de 15 verkopen een utm (GEZIEN, 5 dec). Verkopen via een link met utm hebben vaak lege utm-velden (de keurder noemt 12 dec en 15 dec). Of utm_content bij ons ooit terugkomt, is dus niet gezien. Voor utm_source en utm_campaign geldt hetzelfde: ze komen vaak niet mee.
- De licentie (`variants`) hangt niet af van utm. Daarom is de licentie het hoofdvoorstel en de link het bijvoorstel.

## Voorstel (niet toegepast)
**Hoofdvoorstel: verkochte licentie van Click Joints Pro.**
- `scorebord_bronnen.py`: `licentie_van()` met dezelfde strenge regel als `licentie()` in `organisatie/codex/samenwerking/groei/toets_licentiemeting.py`. Alleen Click Joints Pro (product-id `qm6vZsBEN98nVHwyknacUw==`, GEZIEN in de openbare productdata), precies één optie, alleen de drie bekende labels (Personal, Studio, Supporter), anders `onbekend`. Een ander product krijgt een lege waarde. Geen afleiding uit prijs of link.
- `bronnen.py`: per betaalde Pro-verkoop met utm_source één extra maat onder dezelfde bron: `verkopen Gumroad licentie personal|studio|supporter|onbekend`. Er komen geen nieuwe bronnamen bij; de tabel "Per bron" in bronnen.md blijft gelijk.

**Bijvoorstel: de link (klikbron) per verkoop bewaren, niet tellen.**
- `link_van()`: alleen voor bron `pro-demo` precies `demo-personal` of `demo-studio`, anders leeg. Geen `_schoon` meer, dus geen vrije tekst, geen lijst, geen bijna-gelijke waarde (spatie, hoofdletter). Andere bronnen krijgen altijd leeg (lijst `LINKCODES`, uit te breiden per gekeurde link).
- Bewust geen telling per utm_content in bronnen.py: `toets_free_pro.py` (Codex) eist dat de vijf Free-knoppen samen onder één bron tellen. Een telling per utm_content liet die toets falen (gedraaid in ronde 1).

**Toetsen in dezelfde wijziging.**
- `toets_licentiemeting.py` bewust strenger: voor alle 12 fictieve gevallen moet de licentie in de export gelijk zijn aan `licentie()` uit de toets, en de drie varianten mogen in de export alleen in `licentie` verschillen. De oude wachter ("Export gewijzigd") sloeg terecht aan op de eerste diff.
- `scorebord_herkomst_test.py`: nieuwe toets `DemoLink` met beide geldige waarden, vrije tekst, spatie, hoofdletters, een lijst, None, een getal, ontbrekend veld, andere bron en bron als lijst.

**Regeleinden.** `meters/bronnen.py` staat in git met CRLF (`git ls-files --eol`: i/crlf), de andere drie met LF. De diff hieronder is gemaakt met `git diff` op de originele bytes; de regels van het bronnen.py-deel eindigen daarom op CR LF, ook in dit bestand. Kopieer de diff dus als bytes (bijvoorbeeld het blok uit dit bestand knippen met python), niet via een editor die regeleinden gelijktrekt.

```diff
diff --git a/meters/bronnen.py b/meters/bronnen.py
index 52b5edd..16aaeff 100644
--- a/meters/bronnen.py
+++ b/meters/bronnen.py
@@ -220,6 +220,9 @@ def gumroad_dagen(rijen, noten):
             if bedrag > 0:
                 t = tel.setdefault(b, [0, 0.0])
                 t[0], t[1] = t[0] + 1, t[1] + bedrag
+                if r.get("licentie"):  # PRO-2112-I: verkochte Pro-licentie als eigen maat onder dezelfde bron
+                    k = (d, b, f"verkopen Gumroad licentie {r['licentie']}")
+                    rijen[k] = ((rijen.get(k) or (0,))[0] + 1, f"GEZIEN, {bron}, betaald, niet terugbetaald, variants")
         for b, (n, som) in tel.items():
             rijen[(d, b, "verkopen Gumroad")] = (n, f"GEZIEN, {bron}, betaald, niet terugbetaald")
             rijen[(d, b, "omzet Gumroad USD")] = (round(som, 2), f"GEZIEN, {bron}, bruto")
diff --git a/organisatie/codex/samenwerking/groei/toets_licentiemeting.py b/organisatie/codex/samenwerking/groei/toets_licentiemeting.py
index 080f0b1..e0f1798 100644
--- a/organisatie/codex/samenwerking/groei/toets_licentiemeting.py
+++ b/organisatie/codex/samenwerking/groei/toets_licentiemeting.py
@@ -41,10 +41,15 @@ def proef(root, pro):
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
 
 
diff --git a/organisatie/controle/scorebord_bronnen.py b/organisatie/controle/scorebord_bronnen.py
index bfe394e..c8ffa1f 100644
--- a/organisatie/controle/scorebord_bronnen.py
+++ b/organisatie/controle/scorebord_bronnen.py
@@ -282,6 +282,31 @@ def bron_van(referrer):
     return _schoon(r, 40) or "onbekend"
 
 
+# Meter 21 dec (PRO-2112-I): verkochte licentie van Click Joints Pro uit variants (Gumroad /v2/sales).
+# Alleen de bekende labels van dit product, precies één optie; anders "onbekend". Ander product: leeg.
+PRO_ID = "qm6vZsBEN98nVHwyknacUw=="
+PRO_LICENTIES = {"Personal": "personal", "Studio (commercial licence, up to 5 people)": "studio", "Supporter": "supporter"}
+# Welke link (utm_content): alleen deze exacte codes per bron, al het andere leeg (geen vrije tekst, geen lijst).
+LINKCODES = {"pro-demo": ("demo-personal", "demo-studio")}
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
+def link_van(s):
+    bron, code = s.get("utm_source"), s.get("utm_content")
+    if not isinstance(bron, str) or not isinstance(code, str):
+        return ""
+    return code if code in LINKCODES.get(bron, ()) else ""
+
+
 def verkoop_rij(s):
     """Eén verkoop uit /v2/sales naar een rij zonder persoonsgegevens."""
     code = s.get("offer_code") if isinstance(s.get("offer_code"), dict) else {}
@@ -300,6 +325,8 @@ def verkoop_rij(s):
         "utm_source": _schoon(s.get("utm_source")),
         "utm_medium": _schoon(s.get("utm_medium")),
         "utm_campaign": _schoon(s.get("utm_campaign")),
+        "utm_content": link_van(s),  # welke link, alleen bekende codes; in onze data nog nooit gezien
+        "licentie": licentie_van(s),  # welke licentie verkocht is, los van de link
         "kortingscode": naam,
         "affiliate": "ja" if s.get("affiliate") else "nee",
         "terug": "ja" if (s.get("refunded") or s.get("chargedback") or s.get("partially_refunded")) else "nee",
@@ -307,7 +334,7 @@ def verkoop_rij(s):
 
 
 VERKOOP_KOLOMMEN = ["datum", "product", "bedrag", "munt", "bron", "utm_source", "utm_medium",
-                    "utm_campaign", "kortingscode", "affiliate", "terug"]
+                    "utm_campaign", "utm_content", "licentie", "kortingscode", "affiliate", "terug"]
 
 
 def gumroad_verkopen(noten, max_paginas=30):
diff --git a/organisatie/controle/scorebord_herkomst_test.py b/organisatie/controle/scorebord_herkomst_test.py
index 76b4b6e..2f1b4f8 100644
--- a/organisatie/controle/scorebord_herkomst_test.py
+++ b/organisatie/controle/scorebord_herkomst_test.py
@@ -127,5 +127,18 @@ class KoopPerPlek(unittest.TestCase):  # Meter 21 dec: meetgat 8 en 4
         self.assertEqual(a.met_alle_paginas({"2026-12-19", "2026-12-20"}, g), {"2026-12-20"})
 
 
+class DemoLink(unittest.TestCase):  # PRO-2112-I: alleen exacte linkcodes voor pro-demo
+    def test_linkcode(self):
+        def rij(**kw):
+            return b.verkoop_rij(dict(VOORBEELD, **kw))["utm_content"]
+        self.assertEqual(rij(utm_source="pro-demo", utm_content="demo-personal"), "demo-personal")
+        self.assertEqual(rij(utm_source="pro-demo", utm_content="demo-studio"), "demo-studio")
+        for fout in ("onbekend", "demo-studio ", "Demo-Studio", "demo-studio extra tekst", ["demo-studio"], None, 5):
+            self.assertEqual(rij(utm_source="pro-demo", utm_content=fout), "", fout)
+        self.assertEqual(b.verkoop_rij(dict(VOORBEELD, utm_source="pro-demo"))["utm_content"], "")  # ontbreekt
+        self.assertEqual(rij(utm_source="yt", utm_content="demo-studio"), "")  # andere bron
+        self.assertEqual(rij(utm_source=["pro-demo"], utm_content="demo-studio"), "")  # bron als lijst
+
+
 if __name__ == "__main__":
     unittest.main()
```

## Proef, tegenproef en linkcodes (fictieve orders, uitvoer letterlijk)
Fictieve Pro-orders van elk 19.00 USD, in de vorm van Gumroad /v2/sales. Proef: order 1 via demo-personal en koopt Personal; order 2 via demo-studio, maar de koper wisselt naar Personal. Tegenproef: dezelfde twee zonder `utm_content`, de ene Personal en de andere Studio (met korting naar 19.00). Elke proef gaat door verkoop_rij, dan gumroad_dagen, dan maak_md met de echte bronnen.csv eronder. "oud" is de code van HEAD, "nieuw" is HEAD met de diff.

```
######## oud
linkcodes (utm_source, utm_content) -> exportkolom utm_content:
  'pro-demo'   'demo-personal'              -> '(geen kolom)'
  'pro-demo'   'demo-studio'                -> '(geen kolom)'
  'pro-demo'   'onbekend'                   -> '(geen kolom)'
  'pro-demo'   'demo-studio extra tekst'    -> '(geen kolom)'
  'pro-demo'   (ontbreekt)                  -> '(geen kolom)'
  'yt'         'demo-studio'                -> '(geen kolom)'
  'pro-demo'   ['demo-studio']              -> '(geen kolom)'
== proef: via demo-personal en via demo-studio, allebei Personal, allebei 19.00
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
linkcodes (utm_source, utm_content) -> exportkolom utm_content:
  'pro-demo'   'demo-personal'              -> 'demo-personal'
  'pro-demo'   'demo-studio'                -> 'demo-studio'
  'pro-demo'   'onbekend'                   -> ''
  'pro-demo'   'demo-studio extra tekst'    -> ''
  'pro-demo'   (ontbreekt)                  -> ''
  'yt'         'demo-studio'                -> ''
  'pro-demo'   ['demo-studio']              -> ''
== proef: via demo-personal en via demo-studio, allebei Personal, allebei 19.00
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
De tabel "Per bron" is gelijk; er staat geen nieuwe "andere bron" met "onbekend" in, en er staat geen `|` in een bronnaam.

Lezing:
- Licentie: de proef geeft 2 Personal, terwijl één koper via de Studio-link kwam. De licentie wordt gemeten, niet uit de link afgeleid. De tegenproef geeft 1 Personal en 1 Studio, ook zonder utm_content en bij gelijk bedrag.
- Link: alleen de twee exacte codes bij `pro-demo` komen in de export. Al het andere wordt leeg en wordt nergens geteld.
- Het totaal `pro-demo = 2` en de omzet 38.0 blijven in alle gevallen gelijk aan nu.

## Toetsen gedraaid (op kopieën van HEAD, oud en nieuw)
| Toets | Oud | Nieuw |
|---|---|---|
| scorebord_herkomst_test.py en scorebord_codes_test.py | 19 tests OK | 20 tests OK (DemoLink erbij) |
| groei/toets_licentiemeting.py | geslaagd, oude wachter: "Drie varianten leveren dezelfde exportrij op. Vóór export 12 gevallen goed." | geslaagd, nieuwe wachter: "Export geeft voor alle 12 gevallen dezelfde licentie als de toets; varianten verschillen alleen daarin." |
| groei/toets_free_pro.py (click-joints-free.zip, SHA-256 a40d4067…, zoals de toets eist) | geslaagd | geslaagd |
| groei/toets_bronretour.py | geslaagd | geslaagd, gelijke uitvoer |
| groei/toets_deelretour.py | 16 proeven goed | 16 proeven goed |
| groei/toets_verkoopdag.py | 14 goed, 4 afwijkende exportdagen | gelijk aan oud (bestond al, los van dit voorstel) |
| maak_md (bronnen.md) | | alleen extra regels in "Per dag", zie boven |

Letterlijke laatste regels van de groei-toetsen:
```
## oud groei
  toets_licentiemeting: Geen verkooptelling. Exacte veldwaarden van echte orders blijven onbevestigd.
  toets_bronretour: tt-neck-d vast True bezoek bij retour False [(1.0, 19.0), (1.0, 19.0), (0.0, 0.0)]
  toets_deelretour: 16 proeven goed
  toets_verkoopdag: 14 proeven goed. Afwijkende exportdagen bij geldige tijden: 4
  toets_free_pro: Fictief, vijf knoppen samen onder free-addon: ['panel', 'teller', 'whole-figure-in-one-click', 'knees-and-elbows-that-stop', 'body-part-buttons--no-rig']
## nieuw groei
  toets_licentiemeting: Geen verkooptelling. Exacte veldwaarden van echte orders blijven onbevestigd.
  toets_bronretour: tt-neck-d vast True bezoek bij retour False [(1.0, 19.0), (1.0, 19.0), (0.0, 0.0)]
  toets_deelretour: 16 proeven goed
  toets_verkoopdag: 14 proeven goed. Afwijkende exportdagen bij geldige tijden: 4
  toets_free_pro: Fictief, vijf knoppen samen onder free-addon: ['panel', 'teller', 'whole-figure-in-one-click', 'knees-and-elbows-that-stop', 'body-part-buttons--no-rig']
```

## Toepassen getoetst met de originele regeleinden
Nieuwe lege git-map met `core.autocrlf=false`, de vier bestanden als bytes uit HEAD (`git show HEAD:<pad>`; bronnen.py i/crlf, de rest i/lf). Het diff-blok uit dit bestand als bytes geknipt, `git apply --check` en `git apply` zonder whitespace-opties, daarna byte voor byte vergeleken met de kopie waarop alle toetsen hierboven draaiden. Uitslag (GEZIEN): `git apply --check` OK, `git apply` OK; alle vier bestanden bytegelijk aan de geteste kopie; meters/bronnen.py na toepassen 351 van 351 regels CRLF (geen gemengde regeleinden).

## Aanvulling buiten de meter (goedkoop, niet bewezen)
Geef in demo.md elke link ook een eigen `utm_campaign` (`demo-personal`, `demo-studio`). De huidige code bewaart utm_campaign al per verkoop, en scorebord.md toont hem in "Herkomst". Volgens de docs geldt voor utm_campaign dezelfde voorwaarde als voor utm_content, en in onze data blijft utm vaak leeg. Het is dus geen bewijs en geen garantie, alleen een kleine extra kans om de link te zien. Het is een wijziging aan de mailtekst, en die gaat apart langs de keuring.

## Wat er veranderd is
Ronde 1 (keuring, 5 moet): testkoop weg; docs-zin verbeterd; utm_campaign "niet gezien" in plaats van "komt terug"; geen nieuwe bronnamen en geen `|` in bronnen.md, utm_content-telling geschrapt; toets_licentiemeting.py genoemd en strenger. Overgenomen uit "mag": de strenge licentieregel en alleen Click Joints Pro.
Ronde 2 (Codex): `utm_content` gaat niet meer door `_schoon`, maar door `link_van()`: alleen `pro-demo` met precies `demo-personal` of `demo-studio`, anders leeg; toets DemoLink erbij; toepassen getoetst op originele regeleinden.
