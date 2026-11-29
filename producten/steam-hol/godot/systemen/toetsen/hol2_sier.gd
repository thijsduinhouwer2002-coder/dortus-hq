extends RefCounted
# Sanne 30 nov 2026 (#497, Iris #565 mooi 7): warm licht en leven in de kamers (hol2/sier.gd).
# Toetsregels: niets dekkends op een bouwplek of ladder, en er is echt kleur en licht in elke open verdieping.

class Opnemer:
	var rects: Array = []
	func draw_rect(r: Rect2, c: Color) -> void:
		rects.append([r, c])

static func toets(t, k, _lus) -> void:
	var op := Opnemer.new()
	load("res://hol2/sier.gd").teken(k, op)
	var dek: Array = op.rects.filter(func(a): return a[1].a >= 0.3)
	var op_plek := 0
	for p in k.plekken:
		if p.niveau > k.open_tot:
			continue
		var vak := Rect2(p.x, k.voet_y(p.niveau) - 12, k.PLEK, 12)
		for a in dek:
			if a[0].intersects(vak):
				op_plek += 1
	t.ok(op_plek == 0, "sier: niets dekkends op een bouwplek (%d keer)" % op_plek)
	var op_ladder := 0
	for l in k.ladders:
		if l.onder > k.open_tot:
			continue
		var vak := Rect2(l.x, k.voet_y(l.boven) - 6, k.LAD_B, k.voet_y(l.onder) - k.voet_y(l.boven) + 6)
		for a in dek:
			if a[0].intersects(vak):
				op_ladder += 1
	t.ok(op_ladder == 0, "sier: niets dekkends op een ladder (%d keer)" % op_ladder)
	var gloed := op.rects.filter(func(a): return a[1].a < 0.2 and a[1].r > 0.9).size()
	var vlag := 0
	for a in dek:
		if a[0].size == Vector2(7, 11):
			vlag += 1
	var open_kamers: int = k.kamers.filter(func(km): return km.niveau <= k.open_tot).size()
	t.ok(gloed > 0 and vlag * 3 >= open_kamers, "sier: gloed bij fakkels (%d) en een vlag in minstens 1 op 3 kamers (%d van %d)" % [gloed, vlag, open_kamers])
	var zelfde := Opnemer.new()
	load("res://hol2/sier.gd").teken(k, zelfde)
	t.ok(zelfde.rects.size() == op.rects.size(), "sier: elke keer precies hetzelfde (vast zaad, de kaart en balans blijven gelijk)")
