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
const GROEI := 60.0         # s tot een hoed rijp is
const OOGST := 5
const PLEK_BED := 2         # hoeden per tuinbed
const DIEPER := {3: 38, 4: 80}   # verdieping: hoeden op de toren
const MENU_DUUR := 5.0
const HELD_MIN := 8.0       # s tussen twee helden (GOK, met de koper vastgezet op 8 tot 13)
const HELD_MAX := 13.0
const ZEKER := 30.0         # s zonder vangst, dan valt de volgende held zeker (zoals main, #134)
const HELD_START := 120.0   # in de eerste 2 minuten komen ze vaker (om de 4 tot 7 s), zodat je eerste val snel iets doet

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
	if bed:
		return ["bed"] if not plek.bed else []
	return ["luik", "stekels"] if plek.val.is_empty() and plek.niveau <= kaart.open_tot else []

func open_menu(plek: Dictionary, bed: bool) -> bool:
	var o := opties(plek, bed)
	if o.is_empty():
		return false
	menu = {"plek": plek, "bed": bed, "opties": o, "t": t}
	return true

func koop(plek: Dictionary, soort: String) -> bool:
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
			"w": 12, "breed": false, "plekken": [plek]}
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

# Twee dezelfde vallen naast elkaar in één kamer worden één brede val met één luik over beide plekken.
func _smelt(plek: Dictionary) -> void:
	for p in kaart.plekken:
		if p == plek or p.kamer != plek.kamer or p.val.is_empty():
			continue
		var a: Dictionary = p.val
		var b: Dictionary = plek.val
		if a.breed or a.soort != b.soort:
			continue
		kaart.vallen.erase(a)
		kaart.vallen.erase(b)
		var x0: int = mini(p.x, plek.x)
		var v := {"x": x0 + 2, "niveau": plek.niveau, "soort": b.soort, "open": 0.0,
			"kans": minf(0.95, KANS[b.soort] + BREED_KANS), "w": 2 * kaart.PLEK - 4, "breed": true, "plekken": [p, plek]}
		p.val = v
		plek.val = v
		kaart.vallen.append(v)
		log_f.call("HOL2 samensmelten: brede %s op verdieping %d x %d" % [b.soort, plek.niveau, x0])
		return

# ---- vangen en de hoed ----

func vang(soort_hoed: int, val: Dictionary) -> void:
	goud += GOUD_VANG + (GOUD_BREED if val.get("breed", false) else 0)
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
	var n := mini(goud, STEEL)
	goud -= n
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
	goud += OOGST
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

# Het volgende doel in gewone woorden, rechts naast het goud (spelerstekst is concept tot Thijs hem schrijft).
func doel() -> String:
	if kaart.vallen.is_empty():
		return "BUILD A TRAP"
	for b in kaart.bedplekken:
		for h in b.hoeden:
			if rijp(h):
				return "HARVEST A HAT"
	for v in DIEPER:
		if kaart.open_tot == v - 1 and v <= kaart.n_verd:
			return "%d/%d HATS: DIG DEEPER" % [hoeden.size(), DIEPER[v]]
	return "BUILD MORE TRAPS"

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
			if q != p and q.kamer == p.kamer and not q.val.is_empty() and not q.val.breed and q.val.soort == soort:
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
