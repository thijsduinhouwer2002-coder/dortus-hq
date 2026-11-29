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
const LUS := preload("res://hol2/lus.gd")
const MUIS := preload("res://hol2/muis.gd")
const KADER := 2.0   # dikte van het gouden les-kader in spelpx (Daan #510 kan 2: 1 viel op 1x weg tegen het grijze vak)

static var _kleur_hoed: Array = []   # hoofdkleur per hoed uit hoeden.png, één keer uitgerekend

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
	return LUS.hoed_x(b, i)

# klikvak van een hoed in het bed: de hele paddenstoel (10 breed, met de hoed erop 14 hoog vanaf de voet)
static func hoed_rect(s, b: Dictionary, i: int) -> Rect2:
	return Rect2(hoed_x(b, i) - 4, s.kaart.TUIN - 18, 10, 16)

# Het keuzebordje: boven de plek in de verdieping; in de tuin rechts naast het bed en onder de klikgrens van 8 spelpx.
static func menu_rect(s) -> Rect2:
	var m: Dictionary = s.lus.menu
	if not m.has("opties"):
		return Rect2()   # geen bordje open (film=3 op hoogte 120 en 216 gaf hier een SCRIPT ERROR, Sanne #497)
	var n: int = m.opties.size()
	var w: float = n * CEL.x + 2
	var r: Rect2
	if m.bed:
		r = Rect2(m.plek.x + s.kaart.BED_B + 3, maxf(8.0, s.kaart.TUIN - CEL.y + 1), w, CEL.y + 2)
	else:
		r = Rect2(m.plek.x + s.kaart.PLEK / 2.0 - w / 2.0, s.kaart.voet_y(m.plek.niveau) - 13 - CEL.y - 2, w, CEL.y + 2)
		# #545 (Iris #533): past het bordje niet boven de val in beeld (strook geschoven), dan eronder, onder de vloerbalk
		var top: float = roundf(s.scroll) + 1.0
		var onder: float = s.kaart.voet_y(m.plek.niveau) + s.kaart.BALK + 1.0
		if r.position.y < top and onder + r.size.y <= top + s.spel_h - 1.0:
			r.position.y = onder
	r.position.x = clampf(r.position.x, 2.0, s.breed - 100.0 - w)
	return r

# Issue #532 (Iris #516): het bordje blijft open zolang de muis op het bordje staat, of op de plek, val of het bedvak
# waar het bij hoort (bij Gloop groeien: de troon of het plusje). wp in spelpixels van de wereld.
static func muis_houdt_bordje(s, wp: Vector2) -> bool:
	var m: Dictionary = s.lus.menu
	if m.is_empty() or wp.x < 0.0:
		return false
	if menu_rect(s).grow(1).has_point(wp):
		return true
	if m.bed:
		return bed_rect(s, m.plek).grow(1).has_point(wp)
	if m.plek.get("gloop", false):
		return MUIS.op_plus(s, wp) or MUIS.op_troon(s, wp)
	var pr := plek_rect(s, m.plek)
	if pr.grow(1).has_point(wp):
		return true
	# Iris #565: staat het bordje onder de val, dan houdt ook de strook over de vloerbalk ertussen het open
	var mr := menu_rect(s)
	return mr.position.y > pr.end.y and Rect2(pr.position.x - 1.0, pr.end.y, pr.size.x + 2.0, mr.position.y - pr.end.y).has_point(wp)

# De vier stroken van het les-kader: KADER spelpx breed, net buiten het doel.
static func les_kader(doel: Rect2) -> Array:
	var o := doel.grow(KADER)
	return [Rect2(o.position, Vector2(o.size.x, KADER)), Rect2(o.position.x, o.end.y - KADER, o.size.x, KADER),
		Rect2(o.position, Vector2(KADER, o.size.y)), Rect2(o.end.x - KADER, o.position.y, KADER, o.size.y)]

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
		var oud: Dictionary = lus.menu
		lus.menu = {}
		var v_nu: Dictionary = _vak_onder(s, p)
		if not v_nu.is_empty():
			if is_same(v_nu.plek, oud.plek) and v_nu.bed == oud.bed:
				return true     # Daan #535 kan 2: nog eens op dezelfde val of plek sluit het bordje, ook als de muis daar blijft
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

# Een lege plek, een val die nog hoger kan (8b) of een leeg bedplekje onder p.
static func _vak_onder(s, p: Vector2) -> Dictionary:
	for q in s.kaart.plekken:
		var vrij: bool = q.val.is_empty() or q.val.get("lv", 1) < 3
		if q.niveau <= s.kaart.open_tot and vrij and plek_rect(s, q).grow(1).has_point(p):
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
	# hoeden in de bedden: steeltje dat groeit met de hoed erop; rijp = een hoedpaddenstoel van 10 x 9 spelpx in de kleur
	# van de hoed, met de hoed bovenop en een licht dat aan en uit gaat (Daan #468 moet 1)
	for b in k.bedplekken:
		for i in b.hoeden.size():
			var h: Dictionary = b.hoeden[i]
			var f: float = clampf(h.t / lus.GROEI, 0.0, 1.0)
			var x: float = hoed_x(b, i)
			var voet: float = k.TUIN - 3
			if lus.rijp(h):
				_paddenstoel(s, laag, h, x, voet, i)
				continue
			var steel := int(round(1.0 + 4.0 * f))
			laag.draw_rect(Rect2(x, voet - steel, 1, steel), Color8(232, 222, 200))
			if f < 0.4:
				laag.draw_rect(Rect2(x - 1, voet - steel - 2, 3, 2), Color8(200, 120, 150))
			else:
				laag.draw_texture_rect_region(s.tex_fig.hoeden, Rect2(x - hi.anker_x + 0.0, voet - steel - hi.h, hi.w, hi.h),
					Rect2(h.soort * hi.w, 0, hi.w, hi.h), Color(1, 1, 1, 0.55 + 0.45 * f))
	_teken_voetstappen(s, laag)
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
	# Daan #547 kan 2 (Sanne, #497): noemt het doel het tuinbed, dan ademt het lege vak met een gouden rand en een
	# plusje, zodat doel (rechtsboven) en plek (links in de tuin) bij elkaar horen; klik erop opent het bordje zoals altijd
	if lus.menu.is_empty():
		var bd = lus.bed_doel_plek()
		if bd != null:
			var br: Rect2 = bed_rect(s, bd)
			var a: float = 0.4 + 0.6 * absf(sin(lus.t * 2.5))
			laag.draw_rect(br, Color(GOUD, 0.16 * a))
			laag.draw_rect(Rect2(br.position + Vector2(0.5, 0.5), br.size - Vector2.ONE), Color(GOUD, a), false, 1.0)
			var bc := (br.get_center()).floor()
			laag.draw_rect(Rect2(bc + Vector2(-2, 0), Vector2(5, 1)), Color(GOUD, a))
			laag.draw_rect(Rect2(bc + Vector2(0, -2), Vector2(1, 5)), Color(GOUD, a))
			# een gouden pijl die erboven op en neer wipt, zodat je het vak op 1x vindt tussen het gras
			var wip: float = roundf(absf(sin(lus.t * 3.0)) * 2.0)
			var pt := Vector2(bc.x, br.position.y - 2 - wip)
			laag.draw_rect(Rect2(pt.x - 1, pt.y - 7, 3, 3), GOUD)
			for i in 3:
				laag.draw_rect(Rect2(pt.x - 2 + i, pt.y - 4 + i, 5 - 2 * i, 1), GOUD)
	# net gekocht: 0,6 s een gouden flits op de plek, zodat je ziet wat je kocht (Daan #468 kan 4)
	if not lus.flits.is_empty() and lus.t - lus.flits.t < 0.6:
		var fr: Rect2 = bed_rect(s, lus.flits.plek) if lus.flits.bed else plek_rect(s, lus.flits.plek)
		var fa: float = 1.0 - (lus.t - lus.flits.t) / 0.6
		laag.draw_rect(fr, Color(GOUD, 0.35 * fa))
		laag.draw_rect(Rect2(fr.position - Vector2(0.5, 0.5), fr.size + Vector2.ONE), Color(GOUD, fa), false, 1.0)
	if not lus.menu.is_empty():
		_teken_menu(s, laag)
	_teken_les(s, laag)

# Sanne 29 nov (#497, Iris #533 tweede punt): een nieuwe speler zag niet waar de helden lopen (haar eerste 5 vallen
# links, de helden rechts, verdieping 3 pas op 1023 s). Op een lege plek waar helden langskomen staan nu voetstapjes in
# de looprichting (één rijtje per kant); een lege plek waar niemand komt wordt donker. Koper s (plek op de gok) haalt
# verdieping 3 mediaan op 691,5 s, koper v (alleen plekken met voetstapjes) op 542 s (koper_hol2.gd, 12 zaden).
const VOET := Color(0.93, 0.88, 0.76, 0.9)
static func _teken_voetstappen(s, laag: CanvasItem) -> void:
	var lus = s.lus
	var k = s.kaart
	for p in k.plekken:
		if p.niveau > k.open_tot or not p.val.is_empty():
			continue
		var kant: Array = lus.kant_cached(p)
		var voet: float = k.voet_y(p.niveau)
		if not kant[0] and not kant[1]:
			laag.draw_rect(Rect2(p.x + 1, voet - 11, k.PLEK - 2, 11), Color(0.04, 0.03, 0.05, 0.45))
			continue
		# een rijtje van 3 stapjes (2 x 1 spelpx, links en rechts voet om en om); van rechts een rij hoger
		for si in 2:
			if not kant[si]:
				continue
			var y0: float = voet - 2.0 - (3.0 if si == 1 and kant[0] else 0.0)
			for i in 3:
				var x: float = p.x + 3.0 + i * 4.0
				if si == 1:
					x = p.x + k.PLEK - 5.0 - i * 4.0
				var y: float = y0 - float(i % 2)
				laag.draw_rect(Rect2(x, y, 2, 1), VOET)
				# het teentje aan de kant waar hij heen loopt
				laag.draw_rect(Rect2(x + (2.0 if si == 0 else -1.0), y, 1, 1), Color(VOET, 0.4))

static func _teken_menu(s, laag: CanvasItem) -> void:
	var lus = s.lus
	var r := menu_rect(s)
	laag.draw_rect(r, DONKER)
	laag.draw_rect(Rect2(r.position + Vector2(0.5, 0.5), r.size - Vector2.ONE), Color(GOUD, 0.7), false, 1.0)
	for i in lus.menu.opties.size():
		var soort: String = lus.menu.opties[i]
		var c := cel_rect(s, i)
		var pr: int = lus.prijs(soort, lus.menu.plek)
		var kan: bool = lus.goud >= pr
		var mod := Color(1, 1, 1, 1.0 if kan else 0.35)
		var ic := c.position + Vector2(3, 2)
		match soort:
			"luik": _luik_icoon(laag, ic)
			"stekels": BORD._tegel(s, laag, "stekels", ic)
			"bed":
				laag.draw_rect(Rect2(ic + Vector2(0, 2), Vector2(12, 4)), Color8(58, 38, 28))
				laag.draw_rect(Rect2(ic + Vector2(0, 1), Vector2(12, 1)), Color8(110, 78, 50))
			"op":   # de val met de stippen van het volgende niveau erboven en een pijl omhoog (8b)
				var v: Dictionary = lus.menu.plek.val
				if v.soort == "luik":
					_luik_icoon(laag, ic + Vector2(0, 1))
				else:
					BORD._tegel(s, laag, "stekels", ic + Vector2(0, 1))
				BORD.stippen(laag, ic.x + 6, ic.y - 1, v.get("lv", 1) + 1)
			"gloop":   # Gloop klein met een pijl omhoog (8b)
				var gi: Dictionary = s.info.gloop
				laag.draw_texture_rect_region(s.tex_fig.gloop, Rect2(ic + Vector2(-1, -3), Vector2(10, 10)),
					Rect2(gi.anker_x - 9, gi.h - 18, 18, 18))
				for j in 3:
					laag.draw_rect(Rect2(ic + Vector2(12 - j, j - 2), Vector2(1 + 2 * j, 1)), GOUD)
				laag.draw_rect(Rect2(ic + Vector2(12, 1), Vector2(1, 4)), GOUD)
		var muis: Vector2 = s.muis_scherm + Vector2(0, roundf(s.scroll))
		if c.has_point(muis):
			laag.draw_rect(Rect2(c.position + Vector2(0.5, 0.5), c.size - Vector2.ONE), GOUD, false, 1.0)
		var prijs := str(pr)
		var px: float = c.position.x + (CEL.x - (3 + breedte(prijs))) / 2.0
		laag.draw_texture_rect_region(s.tex_tegels, Rect2(px, c.position.y + 10, 2, 2), BORD._rect("munt", s), mod)
		tekst(laag, prijs, Vector2(px + 3, c.position.y + 8), Color(GOUD, mod.a) if kan else Color(LICHT, 0.4))

# De les die nu staat: {doel (Rect2 in de wereld), txt}, of {} als er geen staat (of het keuzebordje open is).
static func les_nu(s) -> Dictionary:
	var lus = s.lus
	var doel := Rect2()
	var txt := ""
	match lus.les:
		1:
			if not s.kaart.vallen.is_empty():
				return {}   # gebouwd: wacht op de eerste vangst
			var p: Dictionary = lus.les_plek()
			if p.is_empty():
				return {}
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
		0:   # 8b: één keer bij verdieping 3, tot je iets opwaardeert of na 30 s
			if not lus.les_op_actief():
				return {}
			var op: Dictionary = lus.goedkoopste_op()
			if op.is_empty():
				return {}
			doel = plek_rect(s, op)
			doel.position.y -= 1   # Daan #535 kan 1: het kader eindigt boven de vloerbalk, niet erop
			txt = "CLICK A TRAP TO MAKE IT STRONGER."
	if doel.size == Vector2.ZERO or not lus.menu.is_empty():
		return {}
	return {"doel": doel, "txt": txt}

# Issue #545 (Iris #533 zwaarste punt): de strook schuift niet vanzelf naar `naar` (spelpx) zolang het keuzebordje open
# is, of als de les die staat daar niet meer helemaal in beeld zou zijn (kader plus pijl en tekst erboven, 18 spelpx).
# Staat de les ook op de nieuwe plek in beeld (de les van de eerste minuut, met de strook terug bij de tuin), dan mag het.
static func houdt_strook(s, naar: float) -> bool:
	if not s.lus.menu.is_empty():
		return true
	var l := les_nu(s)
	if l.is_empty():
		return false
	var d: Rect2 = l.doel
	return maxf(0.0, d.position.y - 18.0) < naar or d.end.y + KADER > naar + s.spel_h

# De eerste minuut in 3 stappen: één regel, een pijl en een gouden rand (zoals main).
static func _teken_les(s, laag: CanvasItem) -> void:
	var l := les_nu(s)
	if l.is_empty():
		return
	var doel: Rect2 = l.doel
	var txt: String = l.txt
	for r in les_kader(doel):
		laag.draw_rect(r, GOUD)
	var wip := int(s.t * 3.0) % 2
	var ax := floorf(doel.get_center().x)
	var ay := doel.position.y - 6 - wip
	for i in 3:
		laag.draw_rect(Rect2(ax - 2 + i, ay + i, 5 - 2 * i, 1), GOUD)
	var w := breedte(txt)
	var tx := clampf(ax - w / 2.0, 3.0, s.breed - 100.0 - w)
	# #545: nooit boven de bovenrand van wat je ziet, ook als de strook geschoven is
	var ty := maxf(maxf(9.0, roundf(s.scroll) + 3.0), ay - 9.0)
	if ty + 7 > ay:
		tx = clampf(ax + 8.0, 3.0, s.breed - 100.0 - w)   # te weinig ruimte boven de pijl (tuin): rechts ernaast
		ty = doel.position.y
	# dicht (niet doorschijnend) en 1 px ruimer, zodat een leeg bedvak er niet doorheen prikt (Daan #468 kan 3)
	laag.draw_rect(Rect2(tx - 3, ty - 2, w + 6, 9), Color(DONKER, 1.0))
	tekst(laag, txt, Vector2(tx, ty), LICHT)

# ---- op het scherm (laag scherm, niet geschoven): doel naast het goud en de grote regel ----

static func teken_scherm(s) -> void:
	var laag: CanvasItem = s.scherm_laag
	var lus = s.lus
	var y: float = BORD.balk_y(s)
	if true:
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

# ---- kleine tekeningen ----

# De hoofdkleur van hoed `soort`: de kleur die het vaakst voorkomt, zonder bijna zwart (rand) en bijna wit (glans).
static func kleur_hoed(s, soort: int) -> Color:
	if _kleur_hoed.is_empty():
		var img: Image = s.tex_fig.hoeden.get_image()
		var w: int = s.info.hoeden.w
		for n in img.get_width() / w:
			var tel := {}
			for y in img.get_height():
				for xx in range(n * w, n * w + w):
					var c := img.get_pixel(xx, y)
					var l := c.get_luminance()
					if c.a > 0.5 and l > 0.18 and l < 0.92:
						var key := c.to_html(false)
						tel[key] = tel.get(key, 0) + 1
			var beste := "b07a48"
			for key in tel:
				if tel[key] > tel.get(beste, 0):
					beste = key
			_kleur_hoed.append(Color.html(beste))
	return _kleur_hoed[clampi(soort, 0, _kleur_hoed.size() - 1)]

# Rijpe hoedpaddenstoel, x is het midden van de steel, voet de bodem van het bed. Steel 4 x 4, hoed van de paddenstoel
# 10 breed en 5 hoog in de kleur van de hoed (rand donkerder, glans lichter), de echte hoed van 6 x 5 erbovenop.
static func _paddenstoel(s, laag: CanvasItem, h: Dictionary, x: float, voet: float, i: int) -> void:
	var c := kleur_hoed(s, h.soort)
	var rand := c.darkened(0.55)
	var glans := c.lightened(0.45)
	var steel := Color8(232, 222, 200)
	var x0 := x - 4.0
	# steel
	laag.draw_rect(Rect2(x - 1, voet - 4, 4, 4), steel)
	laag.draw_rect(Rect2(x + 2, voet - 4, 1, 4), Color8(176, 160, 140))
	laag.draw_rect(Rect2(x - 1, voet - 1, 4, 1), Color8(150, 132, 112))
	# hoed van de paddenstoel: rijen van boven naar onder (begin, breedte)
	var top := voet - 9
	var rijen := [[2, 6], [1, 8], [0, 10], [0, 10]]
	for r in rijen.size():
		laag.draw_rect(Rect2(x0 + rijen[r][0], top + r, rijen[r][1], 1), c)
		laag.draw_rect(Rect2(x0 + rijen[r][0], top + r, 1, 1), rand)
		laag.draw_rect(Rect2(x0 + rijen[r][0] + rijen[r][1] - 1, top + r, 1, 1), rand)
	laag.draw_rect(Rect2(x0 + 2, top - 1, 6, 1), rand)
	laag.draw_rect(Rect2(x0 + 1, top + 4, 8, 1), rand)          # onderkant
	laag.draw_rect(Rect2(x0 + 2, top + 1, 2, 1), glans)          # glans links boven
	laag.draw_rect(Rect2(x0 + 6, top + 2, 1, 1), glans)          # stip
	laag.draw_rect(Rect2(x0 + 4, top + 3, 1, 1), glans)
	# de echte hoed bovenop
	var hi: Dictionary = s.info.hoeden
	laag.draw_texture_rect_region(s.tex_fig.hoeden, Rect2(x - hi.anker_x + 0.0, top - 1 - hi.h, hi.w, hi.h),
		Rect2(h.soort * hi.w, 0, hi.w, hi.h))
	# rijp: een licht van 2 px dat aan en uit gaat, en een gouden glimmer die rondgaat
	if int(s.t * 2.0 + i) % 2 == 0:
		laag.draw_rect(Rect2(x0 + 2, top, 2, 1), Color(1, 1, 0.9))
	var g := int(s.t * 4.0 + i) % 4
	var o: Array = [Vector2(-5, -14), Vector2(5, -15), Vector2(6, -9), Vector2(-6, -9)]
	laag.draw_rect(Rect2(Vector2(x, voet) + o[g], Vector2(1, 1)), GOUD)
	if h.t > LUS.GROEI + 120.0:   # al 2 min rijp: een tweede glimmer (Daan #463 kan 2)
		laag.draw_rect(Rect2(Vector2(x, voet) + o[(g + 2) % 4], Vector2(1, 1)), LICHT)

# Valluik in het keuzebordje, 12 x 6 zoals de stekels (Daan #468 moet 2): twee planken met een donkere spleet in het
# midden, een scharnier aan elke kant en twee ringen bij de spleet.
static func _luik_icoon(laag: CanvasItem, p: Vector2) -> void:
	var zw := Color8(20, 16, 20)
	var hout := Color8(140, 98, 58)
	var licht := Color8(176, 122, 72)
	var naad := Color8(104, 70, 42)
	var ijzer := Color8(176, 180, 188)
	laag.draw_rect(Rect2(p, Vector2(12, 6)), zw)
	laag.draw_rect(Rect2(p + Vector2(1, 1), Vector2(10, 4)), hout)
	laag.draw_rect(Rect2(p + Vector2(1, 1), Vector2(10, 1)), licht)
	laag.draw_rect(Rect2(p + Vector2(1, 4), Vector2(10, 1)), naad)
	laag.draw_rect(Rect2(p + Vector2(5, 1), Vector2(2, 4)), zw)      # spleet
	laag.draw_rect(Rect2(p + Vector2(1, 2), Vector2(2, 1)), ijzer)   # scharnieren
	laag.draw_rect(Rect2(p + Vector2(9, 2), Vector2(2, 1)), ijzer)
	laag.draw_rect(Rect2(p + Vector2(4, 3), Vector2(1, 1)), ijzer)   # ringen
	laag.draw_rect(Rect2(p + Vector2(7, 3), Vector2(1, 1)), ijzer)
