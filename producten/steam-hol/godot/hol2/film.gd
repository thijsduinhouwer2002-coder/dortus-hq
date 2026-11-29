# Hol 2.0 proef (Olaf, #388, #401): het vaste script voor film=1 (lopen, muis bij Gloop, klimmen, besturen,
# schuiven met wiel en pijltje). Uit hol2.gd gehaald om dat bestand onder de 400 regels te houden.
# Statische functies met hol2.gd als eerste argument (`s`).
extends RefCounted

const KAART := preload("res://hol2/kaart.gd")
const MUIS := preload("res://hol2/muis.gd")

static func stap(s) -> void:
	var plan := [
		[5.0, func(): s._klik(Vector2(s.breed * 0.35, KAART.voet_y(2) - 5))],
		[22.0, func(): s._klik(Vector2(s.breed * 0.5, KAART.voet_y(1) - 5))],
		[28.0, func(): s.muis_film = s.gloop.pos() + Vector2(10, -6 - roundf(s.scroll))],   # muis vlak naast Gloop
		[29.0, func(): s.log_regel("HOL2 film gloop x=%d na 1 s muis" % int(s.gloop.x))],
		[30.5, func(): s.log_regel("HOL2 film gloop x=%d na 2,5 s stille muis" % int(s.gloop.x))],
		[34.0, func(): s.log_regel("HOL2 film gloop x=%d na 6 s stille muis (loopt weer)" % int(s.gloop.x))],
		[34.5, func(): s.muis_film = Vector2(-1, -1)],
		[40.0, func(): s.muis_film = s.BORD.knop_rect(s).get_center()],   # muis boven de stuurknop: uitleg
		[43.0, func(): s.muis_film = Vector2(-1, -1)],
		[45.0, func(): s._klik(Vector2(s.breed * 0.55, KAART.voet_y(0) - 5))],
		[70.0, func(): s._zet_besturen(true, "film")],
		[70.5, func(): toets(s, KEY_D, true)],
		[73.0, func(): toets(s, KEY_D, false)],
		[74.0, func(): toets(s, KEY_A, true)],
		[76.0, func(): toets(s, KEY_A, false)],
		[79.0, func(): toets(s, KEY_ESCAPE, true)],
		[82.0, func(): s._klik(Vector2(s.breed * 0.4, KAART.voet_y(3) - 5))],
		[84.0, func(): wiel(s, false, 4)],
		[100.0, func(): wiel(s, true, 4)],
		[104.0, func(): klik_scherm(s, MUIS.pijlen(s)[1].get_center())],
		[110.0, func(): klik_scherm(s, MUIS.pijlen(s)[0].get_center())],
	]
	while s.film_stap < plan.size() and s.t >= plan[s.film_stap][0]:
		plan[s.film_stap][1].call()
		s.film_stap += 1

static func toets(s, k: Key, aan: bool) -> void:
	var e := InputEventKey.new()
	e.physical_keycode = k
	e.keycode = k
	e.pressed = aan
	s._unhandled_input(e)

static func wiel(s, op: bool, n: int) -> void:
	for i in n:
		var e := InputEventMouseButton.new()
		e.button_index = MOUSE_BUTTON_WHEEL_UP if op else MOUSE_BUTTON_WHEEL_DOWN
		e.pressed = true
		s._unhandled_input(e)

# een klik op een plek in spelpixels van het scherm (zoals een echte linkerklik)
static func klik_scherm(s, p: Vector2) -> void:
	var e := InputEventMouseButton.new()
	e.button_index = MOUSE_BUTTON_LEFT
	e.pressed = true
	e.position = p
	s._unhandled_input(e)

# film=2 (#462): de eerste minuut van de kernlus zoals een speler hem doet. De muis gaat eerst naar wat hij klikt, zodat
# je het plusje en het keuzebordje ziet. Na de eerste val doet een koper elke 2 s één ding: rijpe hoed oogsten, of de
# goedkoopste val op de beste plek bouwen; op 100 s opent hij het bordje van een leeg bed en koopt dat als het kan.
static func stap_lus(s) -> void:
	var lus = s.lus
	var LT = s.LUS_T
	if s.t < 3.0:
		return
	if s.film_stap == 0:
		var p: Dictionary = lus.les_plek()
		s.muis_film = LT.plek_rect(s, p).get_center()
		s.set_meta("film_plek", p)
		s.film_stap = 1
	elif s.film_stap == 1 and s.t >= 5.0:
		s._klik(s.muis_film)
		s.film_stap = 2
	elif s.film_stap == 2 and s.t >= 6.5:
		s.muis_film = LT.cel_rect(s, 0).get_center()
		s.film_stap = 3
	elif s.film_stap == 3 and s.t >= 7.5:
		s._klik(s.muis_film)
		s.muis_film = Vector2(-1, -1)
		s.film_stap = 4
		s.set_meta("film_volgend", 20.0)
	elif s.film_stap == 4 and s.t >= s.get_meta("film_volgend"):
		s.set_meta("film_volgend", s.t + 2.0)
		if not lus.menu.is_empty():
			# een bordje staat open: de muis staat al op de keuze, nu klikken
			s._klik(s.muis_film)
			s.muis_film = Vector2(-1, -1)
			return
		for b in s.kaart.bedplekken:
			for i in b.hoeden.size():
				if lus.rijp(b.hoeden[i]):
					var r: Rect2 = LT.hoed_rect(s, b, i)
					if s.muis_film.distance_to(r.get_center()) < 1.0:
						s._klik(r.get_center())
						s.muis_film = Vector2(-1, -1)
					else:
						s.muis_film = r.get_center()   # eerst erheen, de volgende stap klikt
						s.set_meta("film_volgend", s.t + 1.0)
					return
		if s.t >= 100.0 and lus.goud >= lus.PRIJS.bed:
			for b in s.kaart.bedplekken:
				if not b.bed:
					s._klik(LT.bed_rect(s, b).get_center())
					s.muis_film = LT.cel_rect(s, 0).get_center()
					return
		var q: Dictionary = lus.beste_plek("luik")
		if not q.is_empty() and lus.goud >= lus.PRIJS.luik:
			s._klik(LT.plek_rect(s, q).get_center())
			var soort := 1 if lus.goud >= lus.PRIJS.stekels and q.niveau == 2 and s.kaart.vallen.size() > 3 else 0
			s.muis_film = LT.cel_rect(s, soort).get_center()
			s.set_meta("film_volgend", s.t + 1.2)

# film=3 (8b): verdieping 3 staat open; op verdieping 1 drie valluiken naast elkaar op niveau 1, 2 en 3, op verdieping 2
# drie stekelputten zo. Dan klikt de muis een vierde val aan en waardeert hem op, en daarna de troon: Gloop groeit.
static func stap_meer(s) -> void:
	var lus = s.lus
	var LT = s.LUS_T
	var k = s.kaart
	if s.film_stap == 0 and s.t >= 1.0:
		lus.les = 0
		while lus.hoeden.size() < lus.DIEPER[3]:
			lus.hoeden.append(lus.hoeden.size() % 10)
		lus._dieper()
		s.gloop.zet(k, k.troon_niveau, k.troon_x - 30)
		lus.goud = 5000
		for n in [1, 2]:
			var rij: Array = []
			for p in k.plekken:
				if p.niveau == n and not rij.any(func(q): return q.kamer == p.kamer):
					rij.append(p)
			rij.sort_custom(func(a, b): return a.x < b.x)
			for i in mini(4, rij.size()):
				lus.koop(rij[i], "luik" if n == 1 else "stekels")
				for j in (i if i < 3 else 0):
					lus.koop(rij[i], "op")
			if n == 1:
				s.set_meta("film_plek", rij[3] if rij.size() > 3 else rij[0])
		lus.goud = 130
		lus.les_op_t = -100.0
		lus.flits = {}
		if s.get_meta("film_tuin", false):   # #545: rijpe hoeden in twee bedden terwijl de strook bij de troon rust
			for b in k.bedplekken.slice(0, 2):
				b.bed = true
				b.hoeden = [{"soort": 4, "t": 999.0}, {"soort": 7, "t": 999.0}]
			lus.veranderd = true
			s.set_meta("film_les", false)
		s.log_regel("HOL2 film 8b: verdieping 1 en 2 met niveau 1, 2, 3 naast elkaar")
		s.film_stap = 1
		if s.get_meta("film_les", false):   # beeld van les en doel samen (Daan #503 moet 1): niets meer klikken
			lus.les_op_t = lus.t
			s.log_regel("HOL2 film les3: les '%s' en doel '%s'" % ["CLICK A TRAP TO MAKE IT STRONGER.", lus.doel()])
			s.film_stap = 99
	elif s.film_stap == 1 and s.t >= 4.0:
		s.muis_film = LT.plek_rect(s, s.get_meta("film_plek")).get_center() - Vector2(0, roundf(s.scroll))
		s.film_stap = 2
	elif s.film_stap == 2 and s.t >= 5.0:
		s._klik(s.muis_film + Vector2(0, roundf(s.scroll)))
		s.film_stap = 3
	elif s.film_stap == 3 and s.t >= 6.5:
		s.muis_film = LT.cel_rect(s, 0).get_center() - Vector2(0, roundf(s.scroll))
		s.film_stap = 4
	elif s.film_stap == 4 and s.t >= 8.0:
		s._klik(s.muis_film + Vector2(0, roundf(s.scroll)))
		s.muis_film = Vector2(-1, -1)
		lus.goud = 130
		s.film_stap = 5
	elif s.film_stap == 5 and s.t >= 11.0:
		var tv: float = k.voet_y(k.troon_niveau)
		s.muis_film = Vector2(k.troon_x, tv - 8 - roundf(s.scroll))
		s.film_stap = 6
	elif s.film_stap == 6 and s.t >= 12.0:
		s._klik(s.muis_film + Vector2(0, roundf(s.scroll)))
		s.film_stap = 7
	elif s.film_stap == 7 and s.t >= 13.5:
		s.gloop.zet(k, k.troon_niveau, k.troon_x - 40)   # Gloop naast de troon, zodat je hem ziet groeien
		s.muis_film = LT.cel_rect(s, 0).get_center() - Vector2(0, roundf(s.scroll))
		s.film_stap = 8
	elif s.film_stap == 8 and s.t >= 15.0:
		s._klik(s.muis_film + Vector2(0, roundf(s.scroll)))
		s.muis_film = Vector2(-1, -1)
		s.film_stap = 9
