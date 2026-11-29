# Hol 2.0 proef, kernlus (Olaf, #462, ontwerp Sanne: producten/steam-hol/ontwerp-hol2/LEESMIJ.md punt 8, bouwblad K).
# Wat je doet: klik op een lege kamer en bouw een valluik of stekelput (in de tuin een tuinbed); een gevallen held geeft
# goud en zijn hoed groeit in een tuinbed uit tot een hoedpaddenstoel die je met één klik oogst; twee gelijke vallen
# naast elkaar in één kamer smelten tot één brede val; bij 38 hoeden op de toren gaat verdieping 3 open (bij 80 de 4e).
# Een held die de schat haalt, pakt goud en vlucht zonder hoed (Daan #463 moet 1: daarom loont een val).
# Alleen spelregels en stand, geen tekenen (dat doet lus_teken.gd), zodat de headless koper hem ook kan draaien.
extends RefCounted

# Getallen: GOK uit het bouwblad, vastgezet met de headless koper (platformen/steam/data/hol2-kernlus/LEESMIJ.md).
const START_GOUD := 25
const PRIJS := {"luik": 20, "stekels": 35, "bed": 25}
const KANS := {"luik": 0.5, "stekels": 0.8}
const BREED_KANS := 0.15
const GOUD_VANG := 9
const GOUD_BREED := 3
const STEEL := 2            # goud dat een held van de schat pakt als niemand hem vangt
# Iris #498 punt 1 (Sanne, #497): in de eerste 3 minuten pakt een held niets van de schat. De helden die binnenkwamen
# voor je eerste val stond, haalden anders allemaal de schat en je goud liep van 23 naar 5 (42 tot 209 s niets te kopen).
const STEEL_VANAF := 180.0
const GROEI := 60.0         # s tot een hoed rijp is
const OOGST := 5
const PLEK_BED := 2         # hoeden per tuinbed
const DIEPER := {3: 38, 4: 80}   # verdieping: hoeden op de toren
const MENU_DUUR := 5.0
const HELD_MIN := 8.0       # s tussen twee helden (GOK, met de koper vastgezet op 8 tot 13)
const HELD_MAX := 13.0
const ZEKER := 30.0         # s zonder vangst, dan valt de volgende held zeker (zoals main, #134)
# Punt 8b (Sanne, Daan #481): na verdieping 3 iets om te kopen. Opwaarderen: niveau 2 kost 2x en niveau 3 4x de
# bouwprijs (brede val het dubbele), per niveau +10 procentpunt vangkans (hoogstens 95%) en +2 goud per vangst.
# Gloop groeien aan de troon: 45, 65, 85 (#499, was 100, 200, 400), per groei +2 goud per oogst en 2 spelpx groter (20 tot 26).
const OP_KEER := {2: 2, 3: 4}
const OP_KANS := 0.10
const OP_GOUD := 2
var GLOOP_PRIJS: Array = [45, 65, 85]   # var zodat koper_hol2.gd andere prijzen kan proberen (#499)
const GLOOP_OOGST := 2
const HELD_START := 120.0   # in de eerste 2 minuten komen ze vaker (om de 4 tot 7 s), zodat je eerste val snel iets doet

# Iris #498 punt 1: zolang er nog geen val staat, lopen er hoogstens 2 helden in het hol (anders zit het vol met
# helden die al langs je plek zijn en komt je eerste val pas na minuten aan de beurt); daarna 10 zoals altijd.
func max_helden() -> int:
	return 2 if kaart.vallen.is_empty() else 10

func held_wacht(rng: RandomNumberGenerator) -> float:
	return rng.randf_range(4.0, 7.0) if t < HELD_START else rng.randf_range(HELD_MIN, HELD_MAX)

var kaart
var goud := START_GOUD
var hoeden: Array = []      # soorten hoeden op de toren van Gloop (de teller voor dieper)
var t := 0.0
var menu: Dictionary = {}   # open keuzebordje: {plek, bed (bool), opties [soort], t}
var les := 1                # eerste minuut: 1 bouw een val, 2 hoed groeit, 3 oogst, 0 klaar
var groot := ""             # één keer een grote regel (verdieping open), met groot_t
var groot_t := -100.0
var log_f: Callable = func(_r): pass
var gekocht: Array = []     # [t, wat] voor de meting
var geoogst: Array = []     # [t]
var open_t: Dictionary = {} # verdieping: t
var vang_t := 0.0
var flits: Dictionary = {}  # laatste koop {plek, bed, t}: lus_teken.gd tekent er kort een gouden rand om (Daan #468 kan 4)
var gloop_groei := 0        # 0 tot 3 (punt 8b)
var groei_t := -100.0       # wanneer Gloop voor het laatst groeide: hij springt één keer blij
var les_op_t := -100.0      # één keer bij verdieping 3: "Click a trap to make it stronger." (8b), tot de eerste opwaardering
var gestolen := false      # al eens goud gestolen (de grote regel bij het eerste stelen, Daan #515 kan 1)
var veranderd := false     # het vaste beeld van het hol moet opnieuw (koop of dieper), hol2.gd bakt dan opnieuw

func maak(k) -> void:
	kaart = k
	goud = START_GOUD
	# het eerste bed is er gratis: het bedplekje het dichtst bij het midden van de linkerhelft
	if not kaart.bedplekken.is_empty():
		var beste = kaart.bedplekken[0]
		for b in kaart.bedplekken:
			if absf(b.x - kaart.breed * 0.3) < absf(beste.x - kaart.breed * 0.3):
				beste = b
		beste.bed = true

# ---- bouwen ----

func opties(plek: Dictionary, bed: bool) -> Array:
	if plek.get("gloop", false):
		return ["gloop"] if gloop_groei < GLOOP_PRIJS.size() else []
	if bed:
		return ["bed"] if not plek.bed else []
	if not plek.val.is_empty():
		return ["op"] if plek.val.get("lv", 1) < 3 else []
	return ["luik", "stekels"] if plek.val.is_empty() and plek.niveau <= kaart.open_tot else []

func open_menu(plek: Dictionary, bed: bool) -> bool:
	var o := opties(plek, bed)
	if o.is_empty():
		return false
	menu = {"plek": plek, "bed": bed, "opties": o, "t": t}
	return true

# De prijs van een keuze in het bordje: bouwen (vast), opwaarderen (naar het volgende niveau) of Gloop groeien.
func prijs(soort: String, plek: Dictionary) -> int:
	match soort:
		"op":
			var v: Dictionary = plek.val
			var lv: int = v.get("lv", 1)
			if lv >= 3:
				return 999999
			return PRIJS[v.soort] * OP_KEER[lv + 1] * (2 if v.breed else 1)
		"gloop":
			return GLOOP_PRIJS[gloop_groei] if gloop_groei < GLOOP_PRIJS.size() else 999999
	return PRIJS[soort]

# Het bordje bij de troon (8b): Gloop groeien. Het is een nep-plek op de vloer bij de troon.
func gloop_plek() -> Dictionary:
	return {"x": kaart.troon_x - 6, "niveau": kaart.troon_niveau, "gloop": true, "val": {}, "bed": false}

func vang_kans(v: Dictionary) -> float:
	var k: float = KANS[v.soort] + (BREED_KANS if v.breed else 0.0) + OP_KANS * (v.get("lv", 1) - 1)
	return minf(0.95, k)

func koop(plek: Dictionary, soort: String) -> bool:
	if soort in ["op", "gloop"]:
		return _koop_meer(plek, soort)
	if goud < PRIJS[soort]:
		return false
	if soort == "bed":
		if plek.bed:
			return false
		plek.bed = true
	else:
		if not plek.val.is_empty() or plek.niveau > kaart.open_tot:
			return false
		var v := {"x": plek.x + 2, "niveau": plek.niveau, "soort": soort, "open": 0.0, "kans": KANS[soort],
			"w": 12, "breed": false, "plekken": [plek], "lv": 1}
		plek.val = v
		kaart.vallen.append(v)
		_smelt(plek)
	if soort != "bed" and not gekocht.any(func(g): return g[1] != "bed"):
		vang_t = t   # de klok voor "zeker" begint alleen bij de allereerste val (Daan #468 kan 1)
	goud -= PRIJS[soort]
	veranderd = true
	gekocht.append([t, soort])
	flits = {"plek": plek, "bed": soort == "bed", "t": t}
	menu = {}
	log_f.call("HOL2 koop %s op %s x %d (goud %d)" % [soort, "tuin" if soort == "bed" else "verdieping %d" % plek.niveau, plek.x, goud])
	return true

# Opwaarderen of Gloop groeien (8b): zelfde bordje, zelfde gouden flits.
func _koop_meer(plek: Dictionary, soort: String) -> bool:
	if opties(plek, false).is_empty():
		return false
	var pr := prijs(soort, plek)
	if goud < pr:
		return false
	goud -= pr
	var wat := ""
	if soort == "gloop":
		gloop_groei += 1
		groei_t = t
		wat = "gloop groeit naar %d px" % (20 + 2 * gloop_groei)
	else:
		var v: Dictionary = plek.val
		v.lv = v.get("lv", 1) + 1
		v.kans = vang_kans(v)
		les_op_t = -100.0
		wat = "%s%s op verdieping %d x %d naar niveau %d (kans %d%%)" % ["brede " if v.breed else "", v.soort, v.niveau,
			v.x, v.lv, roundi(v.kans * 100.0)]
	veranderd = true
	gekocht.append([t, soort])
	flits = {"plek": plek.val.plekken[0] if soort == "op" else plek, "bed": false, "t": t, "gloop": soort == "gloop"}
	menu = {}
	log_f.call("HOL2 koop %s (goud %d)" % [wat, goud])
	return true

# Twee dezelfde vallen naast elkaar in één kamer worden één brede val met één luik over beide plekken.
func _smelt(plek: Dictionary) -> void:
	for p in kaart.plekken:
		if p == plek or p.kamer != plek.kamer or p.val.is_empty():
			continue
		var a: Dictionary = p.val
		var b: Dictionary = plek.val
		if a.breed or a.soort != b.soort or a.get("lv", 1) > 1:   # een opgewaardeerde val smelt niet (8b)
			continue
		kaart.vallen.erase(a)
		kaart.vallen.erase(b)
		var x0: int = mini(p.x, plek.x)
		var v := {"x": x0 + 2, "niveau": plek.niveau, "soort": b.soort, "open": 0.0,
			"kans": minf(0.95, KANS[b.soort] + BREED_KANS), "w": 2 * kaart.PLEK - 4, "breed": true, "plekken": [p, plek], "lv": 1}
		p.val = v
		plek.val = v
		kaart.vallen.append(v)
		log_f.call("HOL2 samensmelten: brede %s op verdieping %d x %d" % [b.soort, plek.niveau, x0])
		return

# ---- vangen en de hoed ----

func vang(soort_hoed: int, val: Dictionary) -> void:
	goud += GOUD_VANG + (GOUD_BREED if val.get("breed", false) else 0) + OP_GOUD * (val.get("lv", 1) - 1)
	vang_t = t
	kaart.zeker = false
	var bed = vrij_bed()
	if bed != null:
		bed.hoeden.append({"soort": soort_hoed, "t": 0.0})
	else:
		hoeden.append(soort_hoed)   # alle bedden vol: meteen naar de toren (Daan #463 moet 3, GOK)
	if les == 1:
		les = 2
	_dieper()

func steel() -> int:
	if t < STEEL_VANAF:
		return 0
	var n := mini(goud, STEEL)
	goud -= n
	# Daan #515 kan 1: het eerste stelen na 3 minuten komt niet meer stil; één keer de grote regel (concept, tekst van Thijs)
	if n > 0 and not gestolen:
		gestolen = true
		groot = "A HERO STOLE %d GOLD!" % n
		groot_t = t
	return n

func vrij_bed():
	for b in kaart.bedplekken:
		if b.bed and b.hoeden.size() < PLEK_BED:
			return b
	return null

# waar hoed i in een bed staat: 10 spelpx uit elkaar, zodat twee paddenstoelen van 10 breed over de randen van het bed steken
static func hoed_x(b: Dictionary, i: int) -> float:
	return b.x + 3 + i * 10

func rijp(h: Dictionary) -> bool:
	return h.t >= GROEI

func oogst(bed: Dictionary, i: int, door: String) -> bool:
	if i < 0 or i >= bed.hoeden.size() or not rijp(bed.hoeden[i]):
		return false
	var h: Dictionary = bed.hoeden[i]
	bed.hoeden.remove_at(i)
	goud += OOGST + GLOOP_OOGST * gloop_groei
	hoeden.append(h.soort)
	geoogst.append(t)
	if les in [2, 3]:
		les = 0
	log_f.call("HOL2 oogst door %s: hoed %d (goud %d, hoeden %d)" % [door, h.soort, goud, hoeden.size()])
	_dieper()
	return true

func _dieper() -> void:
	for v in DIEPER:
		if kaart.open_tot == v - 1 and v <= kaart.n_verd and hoeden.size() >= DIEPER[v]:
			kaart.open_tot = v
			veranderd = true
			kaart.troon_niveau = v   # de schat zakt mee: helden lopen langer en langs meer vallen
			open_t[v] = t
			groot = "FLOOR %d IS OPEN!" % v
			if v == 3:
				les_op_t = t
			groot_t = t
			log_f.call("HOL2 dieper: verdieping %d open bij %d hoeden" % [v, hoeden.size()])

# ---- elke stap ----

func werk(delta: float, gloop) -> void:
	t += delta
	if not kaart.vallen.is_empty() and t - vang_t > ZEKER:
		kaart.zeker = true
	for b in kaart.bedplekken:
		for i in range(b.hoeden.size() - 1, -1, -1):
			var h: Dictionary = b.hoeden[i]
			h.t += delta
			# Gloop oogst zelf als hij langs een rijpe paddenstoel in de tuin scharrelt (bouwblad K stap 4)
			if gloop != null and rijp(h) and gloop.niveau == 0 and not gloop.klimt and absf(gloop.x - hoed_x(b, i)) < 6.0:
				oogst(b, i, "Gloop")
			elif les == 2 and rijp(h):
				les = 3
	if not menu.is_empty() and t - menu.t > MENU_DUUR:
		menu = {}

# Iris #498 punt 3: zolang de muis op het bordje staat, blijft het open (hol2.gd roept dit elke stap aan).
func menu_houd_open() -> void:
	if not menu.is_empty():
		menu.t = t

# Het volgende doel in gewone woorden, rechts naast het goud (spelerstekst is concept tot Thijs hem schrijft).
func doel() -> String:
	if kaart.vallen.is_empty():
		return "BUILD A TRAP"
	# Daan #503 moet 1: zolang de les 'make it stronger' staat (30 s of tot de eerste opwaardering), zegt het doel
	# hetzelfde, ook als er een hoed rijp is of nog een verdieping 4 komt
	if les_op_actief() and not goedkoopste_op().is_empty():
		return "UPGRADE A TRAP: %d" % prijs("op", goedkoopste_op())
	# Iris #516 (Sanne, #497): na verdieping 3 staat er eerst iets wat je nu kunt betalen; HARVEST A HAT alleen als er
	# niets te kopen is (op 710 s stond er 152 goud met doel HARVEST A HAT, terwijl Gloop groeien 45 kostte)
	if kaart.open_tot >= 3:
		var nu := koopbaar()
		if nu == "":
			nu = bed_koopbaar()
		if nu != "":
			return nu
	# Iris #533 tweede punt (Sanne, #497): vóór verdieping 3 noemde niets het tuinbed (zij vond het op 702 s door toeval,
	# daarna 21 naar 38 hoeden in 320 s) en stond er op 1001 s HARVEST A HAT met 118 goud. Na de eerste minuut wijst het
	# doel daarom naar een bed als alle bedden vol zitten, er nog een plekje is en je het kunt betalen (na verdieping 3
	# als er verder niets te kopen is).
	elif les == 0:
		var bed := bed_koopbaar()
		if bed != "":
			return bed
	for b in kaart.bedplekken:
		for h in b.hoeden:
			if rijp(h):
				return "HARVEST A HAT"
	for v in DIEPER:
		if kaart.open_tot == v - 1 and v <= kaart.n_verd:
			return "%d/%d HATS: DIG DEEPER" % [hoeden.size(), DIEPER[v]]
	# na verdieping 3 (8b): het goedkoopste wat je nog niet kunt betalen (concept, tekst is van Thijs)
	var op := goedkoopste_op()
	var g := prijs("gloop", {})
	if op.is_empty() and g > 99999:
		return "BUILD MORE TRAPS"
	if not op.is_empty() and prijs("op", op) <= g:
		return "UPGRADE A TRAP: %d" % prijs("op", op)
	return "GROW GLOOP: %d" % g

# Vóór verdieping 3 (Iris #533): een tuinbed als alle bedden vol zitten (nieuwe hoeden gaan dan zonder oogst en zonder
# 5 goud meteen naar de toren), er nog een leeg plekje in de tuin is en je 25 goud hebt; anders "".
func bed_koopbaar() -> String:
	if vrij_bed() != null or goud < PRIJS["bed"]:
		return ""
	for b in kaart.bedplekken:
		if not b.bed:
			return "BUILD A HAT BED: %d" % PRIJS["bed"]
	return ""

# Daan #547 kan 2 (Sanne, #497): het lege bedplekje waar het doel BUILD A HAT BED naar wijst (het eerste lege), of
# null. Het doel staat rechtsboven en het vak links in de tuin (±1800 px uit elkaar op 1x), dus het vak licht op.
func bed_doel_plek():
	if not doel().begins_with("BUILD A HAT BED"):
		return null
	for b in kaart.bedplekken:
		if not b.bed:
			return b
	return null

# Na verdieping 3: het goedkoopste wat je nu kunt betalen (opwaarderen of Gloop groeien), of "".
func koopbaar() -> String:
	var op := goedkoopste_op()
	var po: int = prijs("op", op) if not op.is_empty() else 999999
	var g := prijs("gloop", {})
	if po <= g and po <= goud:
		return "UPGRADE A TRAP: %d" % po
	if g < po and g <= goud:
		return "GROW GLOOP: %d" % g
	return ""

# De les van verdieping 3 staat 30 s, of tot de eerste opwaardering (zelfde grens als lus_teken).
func les_op_actief() -> bool:
	return les_op_t >= 0.0 and t - les_op_t <= 30.0

# De val met de goedkoopste volgende opwaardering (een plek ervan), of {}.
func goedkoopste_op() -> Dictionary:
	var beste := {}
	for v in kaart.vallen:
		if v.get("lv", 1) < 3 and (beste.is_empty() or prijs("op", v.plekken[0]) < prijs("op", beste)):
			beste = v.plekken[0]
	return beste

# Sanne 29 nov (#497, Iris #533 tweede punt): voor de voetstapjes op lege plekken. route_kant per plek, opnieuw
# berekend als de schat zakt (troon_niveau), want dan lopen de helden anders. Sleutel: x en niveau van de plek.
var _kant_cache: Dictionary = {}
var _kant_troon := -1
func kant_cached(plek: Dictionary) -> Array:
	if _kant_troon != kaart.troon_niveau:
		_kant_cache.clear()
		_kant_troon = kaart.troon_niveau
	var key := Vector2i(int(plek.x), int(plek.niveau))
	if not _kant_cache.has(key):
		_kant_cache[key] = route_kant(plek)
	return _kant_cache[key]

# Hoe vaak een held over deze plek loopt: 0, 1 of 2 (van links en van rechts binnen); voor de pijl en de koper.
func route(plek: Dictionary) -> int:
	var k := route_kant(plek)
	return int(k[0]) + int(k[1])

# Van welke kant komt een held over deze plek: [van links, van rechts].
func route_kant(plek: Dictionary) -> Array:
	var uit := [false, false]
	for si in 2:
		var start: float = -12.0 if si == 0 else kaart.breed + 12.0
		var n := 0
		var x: float = start
		var lv := 0
		while lv < kaart.troon_niveau:
			var l: Dictionary = kaart.ladder_tussen(lv, lv + 1, x)
			if l.is_empty():
				break
			var lx: float = l.x + kaart.LAD_B / 2.0
			if lv == plek.niveau and _tussen(plek, x, lx):
				n += 1
			x = lx
			lv += 1
		if lv == plek.niveau and lv == kaart.troon_niveau and _tussen(plek, x, kaart.troon_x - 4):
			n += 1
		uit[si] = n > 0
	return uit

# Tijdens de les (nog geen vangst) komen helden langs je eerste val; daarna van een willekeurige kant.
func held_kant(rng: RandomNumberGenerator) -> int:
	if les != 1 or kaart.vallen.is_empty():
		return -1
	var k := route_kant(kaart.vallen[0].plekken[0])
	if k[0] and k[1]:
		return -1
	if k[0]:
		return 0
	return 1 if k[1] else -1

func _tussen(plek: Dictionary, a: float, b: float) -> bool:
	var m: float = plek.x + kaart.PLEK / 2.0
	return m > minf(a, b) and m < maxf(a, b)

# De beste lege plek voor een val (meeste helden erlangs, dan naast een val van dezelfde soort, dan dicht bij de troon).
func beste_plek(soort: String) -> Dictionary:
	var beste := {}
	var score := -1.0
	for p in kaart.plekken:
		if not p.val.is_empty() or p.niveau > kaart.open_tot:
			continue
		var r := route(p)
		if r == 0:
			continue
		var s: float = r * 10.0 + p.niveau * 3.0
		for q in kaart.plekken:
			if q != p and q.kamer == p.kamer and not q.val.is_empty() and not q.val.breed and q.val.soort == soort and q.val.get("lv", 1) == 1:
				s += 15.0
		s -= absf(p.x - kaart.troon_x) / 1000.0
		if s > score:
			score = s
			beste = p
	return beste

# De plek voor de eerste val (les stap 1): een plek op verdieping 1 waar helden snel langskomen (dicht bij een ladder
# uit de tuin), zodat de eerste val binnen ±30 s iets doet.
func les_plek() -> Dictionary:
	var beste := {}
	var d := INF
	for p in kaart.plekken:
		if p.niveau != 1 or not p.val.is_empty() or route(p) == 0:
			continue
		# looptijd van de dichtste rand van de tuin naar de ladder omlaag en dan naar de plek
		var a := INF
		var kant := route_kant(p)
		for si in 2:
			var rand: float = 0.0 if si == 0 else float(kaart.breed)
			var l: Dictionary = kaart.ladder_tussen(0, 1, rand)
			if kant[si] and not l.is_empty():
				a = minf(a, absf(rand - l.x) + absf(p.x - l.x))
		if a < d:
			d = a
			beste = p
	return beste if not beste.is_empty() else beste_plek("luik")
