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
	# de wandtint per thema (Mila #688) vult de hele kamer onder de bouwplekken (die worden erna getekend); die telt
	# niet als dekkend vlak, maar moet wel doorzichtig blijven (onder 0,5) zodat de stenen zichtbaar blijven
	var tint: Array = load("res://hol2/sier.gd").WAND_TINT.values()
	for c in tint:
		t.ok(c.a < 0.5, "sier: wandtint doorzichtig (a=%.2f)" % c.a)
	var dek: Array = op.rects.filter(func(a): return a[1].a >= 0.3 and not tint.has(a[1]))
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
	# Sanne 1 dec (#686, Daan #712 kan 2): de aarde tussen de kamers is niet meer kaal, maar alles daar blijft uit de
	# kamers en boven de 20 spelpx waar helden lopen
	var S = load("res://hol2/sier.gd")
	var ao := Opnemer.new()
	S.doek = ao
	S._aarde_vol(k)
	var in_kamer := 0
	var te_laag := 0
	for a in ao.rects:
		var rr: Rect2 = a[0]
		var v: int = k.niveau_bij(rr.position.y)
		for km in k.kamers:
			if km.niveau == v and rr.intersects(Rect2(km.x0 - 2, k.voet_y(v) - k.VERD, km.x1 - km.x0 + 4, k.VERD)):
				in_kamer += 1
		if rr.end.y > k.voet_y(v) - 20:
			te_laag += 1
	t.ok(S.aarde_n >= 20 and in_kamer == 0 and te_laag == 0, "sier: aarde vol (%d dingen), nooit in een kamer (%d) of waar helden lopen (%d)" % [S.aarde_n, in_kamer, te_laag])
	# Iris #594: elke kamer een eigen stuk, buren nooit gelijk, en het meeste daarvan heeft echt plek
	var met_stuk := 0
	var buren_gelijk := 0
	var vorige := ""
	for ki in k.kamers.size():
		var km: Dictionary = k.kamers[ki]
		var st: String = S.STUK[ki % S.STUK.size()]
		if ki > 0 and k.kamers[ki - 1].niveau == km.niveau and st == vorige:
			buren_gelijk += 1
		vorige = st
		if km.niveau > k.open_tot:
			continue
		if S.plek_stuk(k, ki).vrij:
			met_stuk += 1
	t.ok(buren_gelijk == 0 and met_stuk * 3 >= open_kamers * 2, "sier: eigen stuk in %d van %d open kamers, buren nooit gelijk (%d)" % [met_stuk, open_kamers, buren_gelijk])
	# Iris #594: vleermuizen bewegen, blijven in hun kamer onder het plafond, en het fakkellicht flakkert zacht
	var L = load("res://hol2/sier_leven.gd")
	var buiten := 0
	var stil := 0
	for ki in k.kamers.size():
		var km: Dictionary = k.kamers[ki]
		var y0: float = k.voet_y(km.niveau) - k.VERD + 3
		var a: Vector2 = L.vleermuis(3.0, ki, km, y0).pos
		if a == L.vleermuis(4.0, ki, km, y0).pos and not L.vleermuis(3.0, ki, km, y0).hangt:
			stil += 1
		for tt in range(0, 60):
			var b: Dictionary = L.vleermuis(tt * 0.37, ki, km, y0)
			var p: Vector2 = b.pos
			var top: float = p.y if b.hangt else p.y - 3
			if p.x - 5 < km.x0 or top < y0 or p.x + 6 > km.x1 or p.y + 5 > k.voet_y(km.niveau) - 14:
				buiten += 1
	var fl_min := 1.0
	var fl_max := 0.0
	for i in 400:
		var f: float = L.flakker(i * 0.05, i % 7)
		fl_min = minf(fl_min, f)
		fl_max = maxf(fl_max, f)
	t.ok(buiten == 0 and stil == 0 and fl_min > 0.02 and fl_max < 0.14 and fl_max - fl_min > 0.05,
		"sier: vleermuis in kamer onder het plafond (%d buiten), beweegt (%d stil), licht %.2f tot %.2f" % [buiten, stil, fl_min, fl_max])
	# Daan #602 moet 1: elk eigen stuk is minstens 14 spelpx hoog (groter dan vlag 12, ton 9 en kist 7) en blijft binnen
	# zijn breedte, zodat het op ware maat leest en nooit over een bouwplek valt
	var klein := []
	for st in S.STUK:
		var o := Opnemer.new()
		S.doek = o
		if st == "spin":
			S._spin(k, 0, 0)
		else:
			S._stuk(k, st, 0, 100)
		var bb := Rect2()
		for a in o.rects:
			bb = a[0] if bb.size == Vector2.ZERO else bb.merge(a[0])
		if bb.size.y < 14 or bb.position.x < -1 or bb.end.x > S.BREED[st] + 1:
			klein.append("%s %dx%d" % [st, bb.size.x, bb.size.y])
	t.ok(klein.is_empty(), "sier: elk eigen stuk minstens 14 spelpx hoog en binnen zijn breedte (%s)" % ", ".join(klein))
	# Daan #617 moet 1: het thema in de hele kamer. Elke open kamer met een eigen stuk heeft er minstens 2 kleinere
	# themastukken bij (nachtkastje, munthoopjes, tafel, leesstoel, speren, webjes, kapot schild, spiegel ...)
	S.teken(k, Opnemer.new())
	var dun := []
	var met := 0
	for ki in k.kamers.size():
		if k.kamers[ki].niveau > k.open_tot or not S.plek_stuk(k, ki).vrij:
			continue
		met += 1
		if S.thema_n.get(ki, 0) < 2:
			dun.append("kamer %d: %d" % [ki, S.thema_n.get(ki, 0)])
	t.ok(met > 0 and dun.is_empty(), "sier: elke kamer met een eigen stuk heeft minstens 2 themastukken erbij (%d kamers; te dun: %s)" % [met, ", ".join(dun)])
	# Daan #631 moet 1: bibliotheek en spinnenkamer op het niveau van de andere zes; daar minstens 3 themastukken
	var dun2 := []
	var n2 := 0
	for ki in k.kamers.size():
		var st2: String = S.STUK[ki % S.STUK.size()]
		if not (st2 in ["boeken", "spin"]) or k.kamers[ki].niveau > k.open_tot or not S.plek_stuk(k, ki).vrij:
			continue
		n2 += 1
		if S.thema_n.get(ki, 0) < 3:
			dun2.append("%s kamer %d: %d" % [st2, ki, S.thema_n.get(ki, 0)])
	t.ok(n2 > 0 and dun2.is_empty(), "sier: bibliotheek en spinnenkamer minstens 3 themastukken (%d kamers; te dun: %s)" % [n2, ", ".join(dun2)])
	# Iris #655 punt 1 en 2: geen lege kamer meer (alleen de troonkamer mag zonder eigen stuk), en komt een thema
	# twee keer terug in één strook, dan staat het de tweede keer aan de andere kant (geen stempel)
	var leeg := []
	var stempel := []
	var kant := {}
	for ki in k.kamers.size():
		var km3: Dictionary = k.kamers[ki]
		if km3.niveau > k.open_tot:
			continue
		var p3: Dictionary = S.plek_stuk(k, ki)
		var troonkamer: bool = km3.niveau == k.troon_niveau and km3.x1 > k.troon_x - 40
		if not p3.vrij and not troonkamer:
			leeg.append(str(ki))
		if p3.vrij:
			if kant.has(p3.stuk) and kant[p3.stuk] == p3.links and not p3.get("geschoven", false):
				stempel.append("%s kamer %d" % [p3.stuk, ki])
			kant[p3.stuk] = p3.links
	t.ok(leeg.is_empty() and stempel.is_empty(), "sier: elke open kamer een eigen stuk (leeg: %s) en een thema dat terugkomt staat gespiegeld (stempel: %s)" % [", ".join(leeg), ", ".join(stempel)])
