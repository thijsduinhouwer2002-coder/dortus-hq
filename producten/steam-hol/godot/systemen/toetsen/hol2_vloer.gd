extends RefCounted
# Olaf 30 nov 2026 (issue #588, Iris #565 nieuw a en b). Toetsregels, apart zodat toets_hol2.gd niet verder groeit:
# - a: een klik op de vloerlijn direct onder een val (de balk van 4 spelpx) opent het bordje, net als op de val zelf;
# - b: op hoogte 120, 168 en 216, bij elke open verdieping, staat een val in rust en bij de tuin nooit tegen of onder
#   de onderrand van de strook (het luik ligt in de vloerbalk, voet tot voet + 4).

const LUS_T := preload("res://hol2/lus_teken.gd")
const KAART := preload("res://hol2/kaart.gd")
const HOL2 := preload("res://hol2/hol2.gd")
const SCHUIF := preload("res://hol2/schuif.gd")

static func toets(t, k, lus) -> void:
	_klik_vloer(t, k, lus)
	_onderrand(t)
	_wiel(t)

static func _klik_vloer(t, k, lus) -> void:
	var gs := GDScript.new()
	gs.source_code = "extends RefCounted\nvar lus\nvar kaart\nvar breed := 1920.0\nvar scroll := 0.0\nvar spel_h := 120\nfunc log_regel(_r):\n\tpass\n"
	gs.reload()
	var s = gs.new()
	s.lus = lus
	s.kaart = k
	var p: Dictionary = {}
	for q in k.plekken:
		if q.niveau == 1 and not q.val.is_empty() and q.val.get("lv", 1) < 3:
			p = q
			break
	if p.is_empty():
		t.ok(false, "geen val op verdieping 1 om op de vloerlijn te klikken")
		return
	var voet: float = k.voet_y(p.niveau)
	var menu_oud: Dictionary = lus.menu
	var alles := true
	for dy in [0.5, 1.5, 2.5, 3.5]:
		lus.menu = {}
		var mp := Vector2(p.x + 6.0, voet + dy)
		var nam: bool = LUS_T.klik(s, mp)
		var goed: bool = nam and not lus.menu.is_empty() and is_same(lus.menu.plek, p)
		if not goed:
			alles = false
			t.ok(false, "klik op de vloerlijn %d,%.1f onder de val (voet %d) opent het bordje niet" % [int(mp.x), mp.y, int(voet)])
			break
	if alles:
		t.ok(true, "klik op de vloerlijn onder de val (y %d tot %d) opent zijn bordje" % [int(voet), int(voet) + k.BALK])
	# bordje open, muis op de vloerlijn onder de val: blijft open
	lus.menu = {}
	lus.open_menu(p, false)
	t.ok(LUS_T.muis_houdt_bordje(s, Vector2(p.x + 6.0, voet + 3.5)), "muis op de vloerlijn onder de val houdt het bordje open")
	# een klik op de vloer 4 spelpx naast de val gaat gewoon het hol in (Gloop loopt erheen)
	lus.menu = {}
	var naast := Vector2(p.x - 4.0, voet + 2.5)
	var vrij_naast := true
	for q in k.plekken:
		if q.niveau == p.niveau and absf(q.x - naast.x) < k.PLEK + 2:
			vrij_naast = q == p
	if vrij_naast:
		t.ok(not LUS_T.klik(s, naast) and lus.menu.is_empty(), "klik op de vloer 4 spelpx naast de val gaat het hol in")
	lus.menu = menu_oud

static func _onderrand(t) -> void:
	var rng := RandomNumberGenerator.new()
	for h in HOL2.HOOGTES:
		var m: Dictionary = HOL2.maten(h, 1, Vector2i(1920, 1080))
		var n: int = m.n_verd
		var k = KAART.new()
		rng.seed = 13
		k.maak(1920, n, rng)
		var max_s: float = maxf(0.0, KAART.hoogte_wereld(n) - h)
		for open in range(2, mini(n, 4) + 1):
			k.open_tot = open
			k.troon_niveau = open
			var standen := {"rust": SCHUIF.rust_voor(k, h, max_s), "tuin": k.heel_scroll(0.0, h, max_s)}
			for naam in standen:
				var v: float = standen[naam]
				var mis := ""
				var gezien := 0
				for q in k.plekken:
					if q.niveau > open:
						continue
					var f: float = KAART.voet_y(q.niveau)
					if f - 2.0 >= v + h:
						continue   # helemaal onder de strook: schuiven om te zien
					gezien += 1
					if f + KAART.BALK > v + h:
						mis = "val op verdieping %d (vloer %d tot %d) staat op de onderrand %d" % [q.niveau, int(f), int(f) + KAART.BALK, int(v + h)]
						break
				t.ok(mis == "" and v >= 0.0 and v <= max_s, "hoogte %d, %d open, %s (schuif %d): %d vallen helemaal in beeld%s" % [h, open, naam,
					int(v), gezien, "" if mis == "" else ", maar " + mis])
		k.free()

# #596 (Daan #590 kan 1): wiel (12) en pijltje (48) omhoog en omlaag, vanaf tuin en rust, komen nooit tot rust met de
# vloerbalk van een open verdieping half onder de onderrand; omlaag komt de strook onderaan, omhoog weer bij het begin.
# Tuin, rust, wiel en pijltje liggen allemaal op 2 mod 12 (vloer 22 + 48n), dus het gat zit in een start na de
# besturen-stand, waar de camera Gloop volgt en op elke hele spelpx kan staan: daarom ook vanaf elke hele stand.
static func _wiel(t) -> void:
	var rng := RandomNumberGenerator.new()
	for h in HOL2.HOOGTES:
		var m: Dictionary = HOL2.maten(h, 1, Vector2i(1920, 1080))
		var n: int = m.n_verd
		var k = KAART.new()
		rng.seed = 13
		k.maak(1920, n, rng)
		var max_s: float = maxf(0.0, KAART.hoogte_wereld(n) - h)
		var mis := ""
		var standen := 0
		for open in range(2, mini(n, 4) + 1):
			k.open_tot = open
			k.troon_niveau = open
			var lo: float = k.heel_scroll(0.0, h, max_s)
			for d in [12.0, 48.0]:
				var begin := [lo, SCHUIF.rust_voor(k, h, max_s)]
				for x in range(int(lo), int(max_s) + 1):
					begin.append(float(x))
				for start0 in begin:
					var start: float = start0
					for richting in [1.0, -1.0, 1.0]:
						var v: float = start
						for i in 60:
							var nu: float = maxf(SCHUIF.stap(k, h, max_s, v, d * richting), lo)
							standen += 1
							if (nu - v) * richting < 0.0:
								mis = "stap %+d vanaf %d gaat de verkeerde kant op (%d)" % [int(d * richting), int(v), int(nu)]
							for niv in range(1, open + 1):
								var f: float = KAART.voet_y(niv)
								if f < nu + h and f + KAART.BALK > nu + h and nu < max_s:
									mis = "%d open, stap %+d vanaf %d: rust %d, vloer van verdieping %d (%d tot %d) half op de onderrand %d" % [
										open, int(d * richting), int(v), int(nu), niv, int(f), int(f) + KAART.BALK, int(nu + h)]
							v = nu
							if mis != "":
								break
						if mis == "" and richting > 0.0 and v < max_s:
							mis = "%d open, 60 stappen van %d omlaag komen niet onderaan (%d van %d)" % [open, int(d), int(v), int(max_s)]
						if mis == "" and richting < 0.0 and v > lo:
							mis = "%d open, 60 stappen van %d omhoog komen niet bovenaan (%d, begin %d)" % [open, int(d), int(v), int(lo)]
						start = v
						if mis != "":
							break
					if mis != "": break
				if mis != "": break
			if mis != "": break
		t.ok(mis == "", "hoogte %d: wiel en pijltje, %d rustplekken, nooit een vloer half op de onderrand%s" % [h, standen,
			"" if mis == "" else ", maar " + mis])
		k.free()
