# Hol 2.0 proef, kernlus (Olaf, #462): tekenen en klikken van de kernlus (lus.gd): het keuzebordje, het plusje op een
# lege plek, de hoeden die in de tuinbedden groeien, de les van de eerste minuut, het doel naast het goud en de grote
# regel als er een verdieping opengaat. Statische functies met hol2.gd als eerste argument (`s`).
extends RefCounted

const GOUD := Color8(246, 204, 76)
const DONKER := Color(0.08, 0.06, 0.07, 0.92)
const LICHT := Color8(236, 230, 214)
const CEL := Vector2(18, 15)
# letters van 3 x 5 (rij voor rij), cijfers uit bord.gd
const F := {
	"A": "010101111101101", "B": "110101110101110", "C": "011100100100011", "D": "110101101101110",
	"E": "111100110100111", "F": "111100110100100", "G": "011100101101011", "H": "101101111101101",
	"I": "111010010010111", "J": "001001001101010", "K": "101101110101101", "L": "100100100100111",
	"M": "101111111101101", "N": "110101101101101", "O": "010101101101010", "P": "110101110100100",
	"Q": "010101101110011", "R": "110101110101101", "S": "011100010001110", "T": "111010010010010",
	"U": "101101101101111", "V": "101101101101010", "W": "101101111111101", "X": "101101010101101",
	"Y": "101101010010010", "Z": "111001010100111", "!": "010010010000010", "'": "010010000000000",
	".": "000000000000010", ",": "000000000010100", ":": "000010000010000", "/": "001001010100100",
	" ": "000000000000000",
}
const BORD := preload("res://hol2/bord.gd")

static func _glyph(c: String) -> String:
	if F.has(c):
		return F[c]
	if c >= "0" and c <= "9":
		return BORD.CIJFERS[int(c)]
	return F[" "]

static func breedte(txt: String, k: int = 1) -> int:
	return txt.length() * 4 * k - k

static func tekst(laag: CanvasItem, txt: String, pos: Vector2, kleur: Color, k: int = 1) -> void:
	var x := pos.x
	for c in txt:
		var g := _glyph(c)
		for i in 15:
			if g[i] == "1":
				laag.draw_rect(Rect2(x + (i % 3) * k, pos.y + (i / 3) * k, k, k), kleur)
		x += 4 * k

# ---- vakken in spelpixels van de wereld ----

static func plek_rect(s, p: Dictionary) -> Rect2:
	return Rect2(p.x, s.kaart.voet_y(p.niveau) - 12, s.kaart.PLEK, 12)

static func bed_rect(s, b: Dictionary) -> Rect2:
	return Rect2(b.x - 1, s.kaart.TUIN - 10, s.kaart.BED_B + 2, 11)

static func hoed_x(b: Dictionary, i: int) -> float:
	return b.x + 4 + i * 8

static func hoed_rect(s, b: Dictionary, i: int) -> Rect2:
	return Rect2(hoed_x(b, i) - 4, s.kaart.TUIN - 13, 9, 14)

# Het keuzebordje: boven de plek in de verdieping; in de tuin rechts naast het bed en onder de klikgrens van 8 spelpx.
static func menu_rect(s) -> Rect2:
	var m: Dictionary = s.lus.menu
	var n: int = m.opties.size()
	var w: float = n * CEL.x + 2
	var r: Rect2
	if m.bed:
		r = Rect2(m.plek.x + s.kaart.BED_B + 3, maxf(8.0, s.kaart.TUIN - CEL.y + 1), w, CEL.y + 2)
	else:
		r = Rect2(m.plek.x + s.kaart.PLEK / 2.0 - w / 2.0, s.kaart.voet_y(m.plek.niveau) - 13 - CEL.y - 2, w, CEL.y + 2)
	r.position.x = clampf(r.position.x, 2.0, s.breed - 100.0 - w)
	return r

static func cel_rect(s, i: int) -> Rect2:
	var r := menu_rect(s)
	return Rect2(r.position + Vector2(1 + i * CEL.x, 1), CEL)

# ---- klikken (p in spelpixels van de wereld); true als de kernlus de klik nam ----

static func klik(s, p: Vector2) -> bool:
	var lus = s.lus
	if not lus.menu.is_empty():
		for i in lus.menu.opties.size():
			if cel_rect(s, i).has_point(p):
				var soort: String = lus.menu.opties[i]
				if not lus.koop(lus.menu.plek, soort):
					s.log_regel("HOL2 te weinig goud voor %s (%d)" % [soort, lus.goud])
				return true
		lus.menu = {}
		if not _vak_onder(s, p).is_empty():
			return klik(s, p)   # meteen een andere plek: daar het bordje openen
		return true             # klik ernaast sluit het bordje
	for b in s.kaart.bedplekken:
		for i in b.hoeden.size():
			if hoed_rect(s, b, i).grow(1).has_point(p) and lus.oogst(b, i, "klik"):
				return true
	var v: Dictionary = _vak_onder(s, p)
	if v.is_empty():
		return false
	if lus.open_menu(v.plek, v.bed):
		s.log_regel("HOL2 keuzebordje open op %s x %d" % ["tuin" if v.bed else "verdieping %d" % v.plek.niveau, v.plek.x])
	return true

static func _vak_onder(s, p: Vector2) -> Dictionary:
	for q in s.kaart.plekken:
		if q.niveau <= s.kaart.open_tot and q.val.is_empty() and plek_rect(s, q).grow(1).has_point(p):
			return {"plek": q, "bed": false}
	for b in s.kaart.bedplekken:
		if not b.bed and bed_rect(s, b).grow(1).has_point(p):
			return {"plek": b, "bed": true}
	return {}

# ---- tekenen in de wereld (laag leven) ----

static func teken_leven(s) -> void:
	var laag: CanvasItem = s.leven
	var lus = s.lus
	var k = s.kaart
	var hi: Dictionary = s.info.hoeden
	# hoeden in de bedden: steeltje dat groeit, de hoed erop; rijp = hoedpaddenstoel met een glimmer
	for b in k.bedplekken:
		for i in b.hoeden.size():
			var h: Dictionary = b.hoeden[i]
			var f: float = clampf(h.t / lus.GROEI, 0.0, 1.0)
			var x: float = hoed_x(b, i)
			var steel := int(round(1.0 + 4.0 * f))
			var voet: float = k.TUIN - 3
			laag.draw_rect(Rect2(x, voet - steel, 1, steel), Color8(232, 222, 200))
			if f < 0.4:
				laag.draw_rect(Rect2(x - 1, voet - steel - 2, 3, 2), Color8(200, 120, 150))
			else:
				var w: float = hi.w
				var hh: float = hi.h
				laag.draw_texture_rect_region(s.tex_fig.hoeden, Rect2(x - hi.anker_x + 0.0, voet - steel - hh, w, hh),
					Rect2(h.soort * w, 0, w, hh), Color(1, 1, 1, 0.55 + 0.45 * f))
			if lus.rijp(h):
				var g := int(s.t * 4.0 + i) % 4
				var o: Array = [Vector2(-3, -9), Vector2(3, -10), Vector2(4, -6), Vector2(-4, -6)]
				laag.draw_rect(Rect2(Vector2(x, voet - steel) + o[g], Vector2(1, 1)), GOUD)
				if h.t > lus.GROEI + 120.0:   # al 2 min rijp: een tweede glimmer (Daan #463 kan 2)
					laag.draw_rect(Rect2(Vector2(x, voet - steel) + o[(g + 2) % 4], Vector2(1, 1)), LICHT)
	# plusje op een lege plek onder de muis
	if lus.menu.is_empty() and s.muis_scherm.x >= 0.0:
		var wp: Vector2 = s.muis_scherm + Vector2(0, roundf(s.scroll))
		var v: Dictionary = _vak_onder(s, wp)
		if not v.is_empty():
			var r: Rect2 = bed_rect(s, v.plek) if v.bed else plek_rect(s, v.plek)
			laag.draw_rect(Rect2(r.position + Vector2(0.5, 0.5), r.size - Vector2.ONE), GOUD, false, 1.0)
			var c := (r.get_center()).floor()
			laag.draw_rect(Rect2(c + Vector2(-2, 0), Vector2(5, 1)), GOUD)
			laag.draw_rect(Rect2(c + Vector2(0, -2), Vector2(1, 5)), GOUD)
	if not lus.menu.is_empty():
		_teken_menu(s, laag)
	_teken_les(s, laag)

static func _teken_menu(s, laag: CanvasItem) -> void:
	var lus = s.lus
	var r := menu_rect(s)
	laag.draw_rect(r, DONKER)
	laag.draw_rect(Rect2(r.position + Vector2(0.5, 0.5), r.size - Vector2.ONE), Color(GOUD, 0.7), false, 1.0)
	for i in lus.menu.opties.size():
		var soort: String = lus.menu.opties[i]
		var c := cel_rect(s, i)
		var kan: bool = lus.goud >= lus.PRIJS[soort]
		var mod := Color(1, 1, 1, 1.0 if kan else 0.35)
		var ic := c.position + Vector2(3, 2)
		match soort:
			"luik": BORD._tegel(s, laag, "luik", ic + Vector2(0, 2))
			"stekels": BORD._tegel(s, laag, "stekels", ic)
			"bed":
				laag.draw_rect(Rect2(ic + Vector2(0, 2), Vector2(12, 4)), Color8(58, 38, 28))
				laag.draw_rect(Rect2(ic + Vector2(0, 1), Vector2(12, 1)), Color8(110, 78, 50))
		var muis: Vector2 = s.muis_scherm + Vector2(0, roundf(s.scroll))
		if c.has_point(muis):
			laag.draw_rect(Rect2(c.position + Vector2(0.5, 0.5), c.size - Vector2.ONE), GOUD, false, 1.0)
		var prijs := str(lus.PRIJS[soort])
		var px: float = c.position.x + (CEL.x - (3 + breedte(prijs))) / 2.0
		laag.draw_texture_rect_region(s.tex_tegels, Rect2(px, c.position.y + 10, 2, 2), BORD._rect("munt", s), mod)
		tekst(laag, prijs, Vector2(px + 3, c.position.y + 8), Color(GOUD, mod.a) if kan else Color(LICHT, 0.4))

# De eerste minuut in 3 stappen: één regel, een pijl en een gouden rand (zoals main).
static func _teken_les(s, laag: CanvasItem) -> void:
	var lus = s.lus
	var doel := Rect2()
	var txt := ""
	match lus.les:
		1:
			if not s.kaart.vallen.is_empty():
				return   # gebouwd: wacht op de eerste vangst
			var p: Dictionary = lus.les_plek()
			if p.is_empty():
				return
			doel = plek_rect(s, p)
			txt = "HEROES WANT GLOOP'S GOLD. BUILD A TRAP!"
		2:
			for b in s.kaart.bedplekken:
				if not b.hoeden.is_empty():
					doel = bed_rect(s, b)
					break
			txt = "A HAT! IT GROWS IN THE GARDEN."
		3:
			for b in s.kaart.bedplekken:
				for i in b.hoeden.size():
					if lus.rijp(b.hoeden[i]) and doel.size == Vector2.ZERO:
						doel = hoed_rect(s, b, i)
			txt = "CLICK THE HAT TO HARVEST."
	if doel.size == Vector2.ZERO or not lus.menu.is_empty():
		return
	laag.draw_rect(Rect2(doel.position - Vector2(0.5, 0.5), doel.size + Vector2.ONE), GOUD, false, 1.0)
	var wip := int(s.t * 3.0) % 2
	var ax := floorf(doel.get_center().x)
	var ay := doel.position.y - 5 - wip
	for i in 3:
		laag.draw_rect(Rect2(ax - 2 + i, ay + i, 5 - 2 * i, 1), GOUD)
	var w := breedte(txt)
	var tx := clampf(ax - w / 2.0, 3.0, s.breed - 100.0 - w)
	var ty := maxf(9.0, ay - 9.0)
	if ty + 7 > ay:
		tx = clampf(ax + 8.0, 3.0, s.breed - 100.0 - w)   # te weinig ruimte boven de pijl (tuin): rechts ernaast
		ty = doel.position.y
	laag.draw_rect(Rect2(tx - 2, ty - 2, w + 4, 9), DONKER)
	tekst(laag, txt, Vector2(tx, ty), LICHT)

# ---- op het scherm (laag scherm, niet geschoven): doel naast het goud en de grote regel ----

static func teken_scherm(s) -> void:
	var laag: CanvasItem = s.scherm_laag
	var lus = s.lus
	var y := 11.0 - roundf(s.scroll)
	if y > -8.0:
		var d: String = lus.doel()
		var w := breedte(d)
		var x: float = s.breed - 93.0 - w
		laag.draw_rect(Rect2(x - 3, y - 2, w + 5, 9), Color(0.08, 0.06, 0.07, 0.75))
		tekst(laag, d, Vector2(x, y), LICHT)
	if lus.t - lus.groot_t < 4.0:
		var g: String = lus.groot
		var w2 := breedte(g, 2)
		var p := Vector2(floorf((s.breed - w2) / 2.0), 30)
		laag.draw_rect(Rect2(p - Vector2(4, 3), Vector2(w2 + 8, 16)), DONKER)
		laag.draw_rect(Rect2(p - Vector2(3.5, 2.5), Vector2(w2 + 7, 15)), GOUD, false, 1.0)
		tekst(laag, g, p, GOUD, 2)
