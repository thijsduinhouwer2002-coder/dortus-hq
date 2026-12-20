"""Offline proef PRO-MEETPAD-1812: klikken en behouden betaalde Pro-orders per plek op de VRoid-pagina.

Alleen fictieve gegevens uit fictief/. Leest geen productiegegevens en schrijft niets naar meters/.
Houdt uit elkaar:
  pagina en plek     (klik: data-umami-event-pagina en -plek)
  bron en campagne   (order: utm_source, utm_medium, utm_campaign, utm_content)
  klik en order      (een klik is geen verkoop; verkoop = behouden betaalde Pro-order)
Onbekend blijft onbekend: geen gok, geen toewijzing.

Gebruik: python3 meetpad.py            telt de fictieve gegevens en draait alle toetsen
"""
import csv
import os
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
PAGINA = "vroid-figure"
BRON = "dortus-" + PAGINA          # utm_source die de knoppen zelf zetten
MEDIUM = "landing"
KNOP = "koop-gumroad-pro"          # zelfde naam voor alle vier plekken (en op andere pagina's)
# plek op de pagina -> campagne in de link (live gezien op dortus.com/avatar/vroid-figure/, 18 dec)
PLEK_NAAR_CAMPAGNE = {"menu": "menu", "hero": "hero", "ways": "ways-pro", "onder": "onder"}
CAMPAGNE_NAAR_PLEK = {c: p for p, c in PLEK_NAAR_CAMPAGNE.items()}
ONBEKEND = "onbekend"                 # wel VRoid-pagina, plek niet vast te stellen
PAGINA_ONBEKEND = "pagina-onbekend"   # niet vast te stellen of het de VRoid-pagina was: telt NIET bij VRoid


def lees(naam):
    with open(os.path.join(HIER, "fictief", naam), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


# ---------- klikken ----------
def klik_plek(e):
    """Plek van een klik op de VRoid-pagina, None als de klik niet bij deze meting hoort, anders ONBEKEND."""
    if e["event"] != KNOP:
        return None                       # andere knop (Studio, gratis): niet deze meting
    pagina = e["pagina"].strip()
    if not pagina:
        return PAGINA_ONBEKEND            # pagina ontbreekt: niet aan VRoid toewijzen, wel zichtbaar
    if pagina != PAGINA:
        return None                       # zelfde knopnaam op een andere pagina
    plek = e["plek"].strip()
    return plek if plek in PLEK_NAAR_CAMPAGNE else ONBEKEND


# ---------- orders ----------
def order_plek(o):
    """Plek waar de koper op de VRoid-pagina klikte, volgens de utm van de order.
    None = aantoonbaar niet de VRoid-pagina; ONBEKEND = VRoid-pagina, plek onbekend;
    PAGINA_ONBEKEND = niet vast te stellen of het de VRoid-pagina was."""
    bron, medium, camp = o["utm_source"].strip(), o["utm_medium"].strip(), o["utm_campaign"].strip()
    inhoud = o["utm_content"].strip()
    knop = BRON + "-" + MEDIUM + "-"
    # utm_content eerst: utm-door.js zet daar de waarden van de knop zelf als de bezoeker een eigen bron meebracht,
    # ook als die meegebrachte bron toevallig dortus-vroid-figure is (gedeelde link). De VRoid-links hebben zelf geen utm_content.
    if inhoud:
        if inhoud.startswith(knop):
            return CAMPAGNE_NAAR_PLEK.get(inhoud[len(knop):], ONBEKEND)
        if inhoud.startswith("dortus-"):
            return None                   # knop op een andere eigen pagina
        return PAGINA_ONBEKEND            # utm_content die niet van onze knoppen komt: niet gokken
    if bron == BRON and medium == MEDIUM:
        return CAMPAGNE_NAAR_PLEK.get(camp, ONBEKEND)    # 'ways' zonder -pro of leeg: onbekend
    if bron == BRON:
        return ONBEKEND                   # van de VRoid-pagina, maar medium of campagne klopt niet
    if not bron:
        return PAGINA_ONBEKEND            # ontbrekende bron: niet gokken
    if bron.startswith("dortus-"):
        return None                       # andere eigen pagina (zelfde knopnaam, andere bron)
    return PAGINA_ONBEKEND                # externe bron zonder knopspoor: kan VRoid zijn, kan niet


def order_status(o):
    """'behouden', 'gratis', 'terug', 'geen-pro' of ONBEKEND (refundstatus ontbreekt)."""
    if o["product"].strip() != "pro":
        return "geen-pro"
    try:
        bedrag = int(o["bedrag_cent"].strip())
    except (ValueError, AttributeError):
        return ONBEKEND                   # leeg of onleesbaar bedrag: niet als gratis of betaald raden
    t = o["terug"].strip()
    if bedrag < 0:
        # negatief bedrag: alleen terug als de terugbetaling vaststaat, anders onbekend (niet gratis, niet betaald)
        return "terug" if t == "ja" else ONBEKEND
    if bedrag == 0:
        return "gratis"                   # gratis code is geen betaling
    if t == "ja":
        return "terug"
    if t != "nee":
        return ONBEKEND
    return "behouden"


VELDEN = ("tijd", "product", "bedrag_cent", "munt", "utm_source", "utm_medium", "utm_campaign",
          "utm_content", "kortingscode", "terug")


def ontdubbel(orders, leeg=None):
    """Eén regel per order_id. Precies dezelfde regel twee keer = één order.
    Zelfde id met verschillende inhoud = conflict: telt niet, wordt gemeld.
    Randspaties om order_id tellen niet (" A" en "A" zijn één order); interne spaties en
    hoofdletters wel ("A B" en "AB", "a" en "A" zijn verschillend).
    Lege id (ook alleen witruimte) telt niet mee en gaat naar de lijst leeg, als die is meegegeven."""
    gezien, conflict, uit = {}, set(), []
    for o in orders:
        k = (o.get("order_id") or "").strip()
        if not k:
            if leeg is not None:
                leeg.append(o)
            continue
        o = dict(o, order_id=k)
        sleutel = tuple(o[v] for v in VELDEN)
        if k in gezien:
            if gezien[k] != sleutel:
                conflict.add(k)
            continue
        gezien[k] = sleutel
        uit.append(o)
    return [o for o in uit if o["order_id"] not in conflict], sorted(conflict)


def tel(events, orders):
    plekken = list(PLEK_NAAR_CAMPAGNE) + [ONBEKEND, PAGINA_ONBEKEND]
    klik = {p: 0 for p in plekken}
    for e in events:
        p = klik_plek(e)
        if p is not None:
            klik[p] += 1
    leeg = []
    uniek, conflict = ontdubbel(orders, leeg)
    verkoop = {p: 0 for p in plekken}
    niet = {"gratis": 0, "terug": 0, "status-onbekend": 0}
    for o in uniek:
        p, s = order_plek(o), order_status(o)
        if p is None or s == "geen-pro":
            continue
        if s == "behouden":
            verkoop[p] += 1
        else:
            niet["status-onbekend" if s == ONBEKEND else s] += 1
    return {"klik": klik, "behouden_pro": verkoop, "niet_geteld_vroid": niet, "conflict_ids": conflict,
            "leeg_id": len(leeg)}


# ---------- toetsen ----------
def toetsen():
    rij = []
    def t(naam, verwacht, gekregen):
        rij.append((naam, verwacht, gekregen, verwacht == gekregen))

    ev = {e["event_id"]: e for e in lees("events.csv")}
    orders = lees("orders.csv")
    od = {}
    for o in orders:
        od.setdefault(o["order_id"], o)

    # 1 alle vier plekken, klik en order apart
    for eid, plek in (("e01", "menu"), ("e02", "hero"), ("e03", "ways"), ("e04", "onder")):
        t(f"klik {eid} plek {plek}", plek, klik_plek(ev[eid]))
    for oid, plek in (("o01", "menu"), ("o02", "hero"), ("o03", "ways"), ("o04", "onder")):
        t(f"order {oid} campagne {od[oid]['utm_campaign']} -> plek", plek, order_plek(od[oid]))
    t("ways -> ways-pro: plek ways linkt naar campagne", "ways-pro", PLEK_NAAR_CAMPAGNE["ways"])
    t("ways -> ways-pro: doorgegeven bron, knop in utm_content (o05)", "ways", order_plek(od["o05"]))
    t("campagne 'ways' zonder -pro is geen plek (o11)", ONBEKEND, order_plek(od["o11"]))
    t("klik met plek 'ways-pro' (campagnenaam) is geen plek (e10)", ONBEKEND, klik_plek(ev["e10"]))
    # 2 zelfde knopnaam op andere pagina
    t("klik koop-gumroad-pro op click-joints telt niet voor VRoid (e06)", None, klik_plek(ev["e06"]))
    t("order bron dortus-click-joints campagne hero telt niet voor VRoid (o06)", None, order_plek(od["o06"]))
    t("klik zonder pagina: pagina onbekend, niet VRoid-hero (e08)", PAGINA_ONBEKEND, klik_plek(ev["e08"]))
    t("Studio-knop op VRoid-hero telt niet als Pro-klik (e09)", None, klik_plek(ev["e09"]))
    # 3 dubbele order
    uniek, conflict = ontdubbel(orders)
    t("dubbele order o07 telt één keer", 1, sum(1 for o in uniek if o["order_id"] == "o07"))
    alt = dict(od["o07"]); alt["bedrag_cent"] = "0"
    u2, c2 = ontdubbel([od["o07"], alt])
    t("zelfde id met andere inhoud: conflict, telt niet", (0, ["o07"]), (len(u2), c2))
    # 4 gratis code
    t("gratis code o08: status gratis", "gratis", order_status(od["o08"]))
    t("gratis code o08: plek wel bekend, verkoop niet", "onder", order_plek(od["o08"]))
    # 5 refund
    t("refund o09: status terug", "terug", order_status(od["o09"]))
    t("refundstatus leeg o15: onbekend, niet behouden", ONBEKEND, order_status(od["o15"]))
    # 6 ontbrekende bron
    t("order zonder bron o10: pagina onbekend", PAGINA_ONBEKEND, order_plek(od["o10"]))
    t("externe bron zonder utm_content o13: pagina onbekend", PAGINA_ONBEKEND, order_plek(od["o13"]))
    t("VRoid-bron zonder campagne o14: onbekend", ONBEKEND, order_plek(od["o14"]))
    t("Studio-order o12 is geen Pro", "geen-pro", order_status(od["o12"]))
    # na keuring: meegebrachte VRoid-bron, utm_content wint (o16), bedrag leeg (o17), gedeeltelijke korting (o18),
    # hoofdletters (o19), vreemde utm_content (o20), utm_content van andere eigen pagina (o21)
    t("meegebrachte bron dortus-vroid-figure/hero, knop menu in utm_content (o16)", "menu", order_plek(od["o16"]))
    t("bedrag leeg o17: onbekend, niet gratis", ONBEKEND, order_status(od["o17"]))
    t("gedeeltelijke korting o18: behouden betaald", "behouden", order_status(od["o18"]))
    t("hoofdletters in bron o19: geen gok, pagina onbekend", PAGINA_ONBEKEND, order_plek(od["o19"]))
    t("utm_content niet van onze knop o20: pagina onbekend", PAGINA_ONBEKEND, order_plek(od["o20"]))
    t("utm_content van andere eigen pagina o21: niet VRoid", None, order_plek(od["o21"]))
    # totaal over alle fictieve gegevens
    r = tel(list(ev.values()), orders)
    t("totaal kliks per plek", {"menu": 1, "hero": 2, "ways": 1, "onder": 1, ONBEKEND: 2, PAGINA_ONBEKEND: 1},
      r["klik"])  # onbekend e07 e10, pagina onbekend e08
    t("totaal behouden betaalde Pro per plek",
      {"menu": 2, "hero": 2, "ways": 2, "onder": 2, ONBEKEND: 2, PAGINA_ONBEKEND: 4}, r["behouden_pro"])
    # menu o01 o16, hero o02 o07, ways o03 o05, onder o04 o18, onbekend o11 o14,
    # pagina onbekend o10 o13 o19 o20
    t("niet geteld als verkoop", {"gratis": 1, "terug": 1, "status-onbekend": 2}, r["niet_geteld_vroid"])  # o15 o17
    t("geen conflicten in de fictieve set", [], r["conflict_ids"])
    # vervolg B: order_id aan de invoer (randspaties, leeg, hoofdletters, interne spatie), negatief bedrag
    a = dict(od["o01"], order_id="A")     # behouden betaalde Pro, plek menu
    def meet(rijen):
        x = tel([], rijen)
        return sum(x["behouden_pro"].values()), len(x["conflict_ids"]), x["leeg_id"]
    t("randspatie ' A' na 'A': één order", (1, 0, 0), meet([a, dict(a, order_id=" A")]))
    t("randspatie ' A' voor 'A': één order", (1, 0, 0), meet([dict(a, order_id=" A"), a]))
    t("randspatie 'A ' met andere inhoud: conflict, telt niet", (0, 1, 0),
      meet([a, dict(a, order_id="A ", terug="ja")]))
    t("lege id: telt niet, apart zichtbaar", (0, 0, 1), meet([dict(a, order_id="")]))
    t("id met alleen witruimte: telt niet, apart zichtbaar", (0, 0, 1), meet([dict(a, order_id="  ")]))
    t("lege id naast geldige: alleen geldige telt", (1, 0, 1), meet([a, dict(a, order_id=" ")]))
    t("hoofdletters verschillend: 'A' en 'a' zijn twee orders", (2, 0, 0), meet([a, dict(a, order_id="a")]))
    t("interne spatie verschillend: 'A B' en 'AB' zijn twee orders", (2, 0, 0),
      meet([dict(a, order_id="A B"), dict(a, order_id="AB")]))
    t("ontdubbel geeft order_id zonder randspaties terug", ["A"],
      [o["order_id"] for o in ontdubbel([dict(a, order_id=" A ")])[0]])
    t("negatief bedrag zonder terugbetaling: onbekend", ONBEKEND,
      order_status(dict(a, bedrag_cent="-1900", terug="nee")))
    t("negatief bedrag, terugstatus leeg: onbekend", ONBEKEND,
      order_status(dict(a, bedrag_cent="-1900", terug="")))
    t("negatief bedrag met vastgestelde terugbetaling: terug", "terug",
      order_status(dict(a, bedrag_cent="-1900", terug="ja")))
    t("bedrag 0 blijft gratis", "gratis", order_status(dict(a, bedrag_cent="0")))
    t("geen lege id in de fictieve set", 0, r["leeg_id"])
    return rij, r


if __name__ == "__main__":
    rij, r = toetsen()
    goed = sum(1 for x in rij if x[3])
    print("| # | geval | verwacht | gekregen | uitslag |")
    print("|---|---|---|---|---|")
    for i, (n, v, g, ok) in enumerate(rij, 1):
        print(f"| {i} | {n} | {v} | {g} | {'GOED' if ok else 'FOUT'} |")
    print(f"\n{goed} van {len(rij)} toetsen goed")
    print("\nTelling fictieve gegevens:", r)
    sys.exit(0 if goed == len(rij) else 1)
