# Hol 2.0 proef (Olaf, #388, ontwerp Sanne: producten/steam-hol/ontwerp-hol2/LEESMIJ.md). Alleen op tak hol2-proef.
# Kernlus (#462): bouwen, vangen, hoed in de tuin, oogsten, samensmelten en dieper staan in lus.gd en lus_teken.gd; film=2 toont de eerste 2 minuten.
# Een strook van 120 spelpx: tuin, maaiveld, verdieping 1 en 2; een derde verdieping eronder zie je door te schuiven
# met het muiswiel. Klik in het hol en Gloop loopt erheen via de ladders; klik op de stuurknop links van het bord voor de besturen-stand (WASD of
# pijltjes, W/S klimt, gouden rand, stopt bij Esc, klik buiten of 10 s geen toets). Gloop scharrelt zelf met de tabel.
# Retro: tekenen op breedte x spel_h spelpixels en vergroten met een heel getal (rekstand viewport), figuren op hele px.
# Startargumenten na "--": hoogte=120 (120, 168 of 216 spelpixels = 2, 3 of 4 verdiepingen in beeld; andere getallen
# gaan naar de dichtstbijzijnde; het venster is hoogte x schaal) duur=<s> log=<pad> zaad=<n>
# film=1 schaal=<n> fps=<n> toetsproef=1 (Gloop staat stil tot de besturen-stand, voor de Windows-run van #401)
extends Node2D

const KAART := preload("res://hol2/kaart.gd")
const GLOOP := preload("res://hol2/gloop2.gd")
const HELD := preload("res://hol2/held2.gd")
const BORD := preload("res://hol2/bord.gd")
const FOCUS := preload("res://hol2/focus.gd")
const MUIS := preload("res://hol2/muis.gd")
const FILM := preload("res://hol2/film.gd")
const LUS := preload("res://hol2/lus.gd")
const LUS_T := preload("res://hol2/lus_teken.gd")
const TUINW := preload("res://hol2/tuinwijzer.gd")
const HOOGTES := [120, 168, 216]   # Height = aantal verdiepingen (ontwerpblad punt 1, Sanne #401)
const SOORTEN := ["held0", "held1", "held2", "dief", "bard", "heks", "ridder"]
const NAMEN := ["Bert", "Lot", "Fenna", "Joost", "Mira", "Kees", "Ada", "Wout", "Noor", "Pim", "Saar", "Teun"]

var hoogte := 120
var schaal := 1
var breed := 1920
var spel_h := 120
var duur := 0.0
var log_pad := ""
var film := false
var toetsproef := false
var film_meer := false      # film=3: punt 8b (opwaarderen en Gloop groeien), liefst met hoogte=168
var film_lus := false       # film=2: het script van de kernlus (#462) in plaats van dat van #401
var fps := 12
var zaad := 0
var rng := RandomNumberGenerator.new()
var t := 0.0

var kaart
var wereld: Node2D
var leven: Node2D
var scherm_laag: Node2D
var gloop
var helden: Array = []
var tex_tegels: Texture2D
var tex_fig: Dictionary = {}
var info: Dictionary = {}
var lus                     # kernlus (#462): goud, hoeden, bouwen, tuin (lus.gd)
var bak: SubViewport
var goud: int:
	get: return lus.goud if lus else 0
var hoeden: Array:          # soorten hoeden op de toren naast de troon
	get: return lus.hoeden if lus else []
var poef: Array = []        # [{pos, t}]
var volgende_held := 2.0
var held_n := 0

var scroll := 0.0
var scroll_doel := 0.0
var max_scroll := 0.0
var muis_t := -100.0
var besturen := false
var toets_t := 0.0
var links := false
var rechts := false
var beelden := 0
var meet_t := 0.0
var film_stap := 0
var muis_film := Vector2(-1, -1)    # film=1: waar de muis staat (geen echte muis in de film)
var muis_scherm := Vector2(-1, -1)  # muis in spelpixels van het scherm, of -1 als hij niet boven het hol is
var muis_n := 0                      # muisbewegingen die aankwamen in de laatste 10 s
var muis_vorig := Vector2(-2, -2)    # muis.gd: vorige plek, en wanneer hij voor het laatst bewoog (3 s regel)
var muis_beweeg_t := -100.0

func log_regel(r: String) -> void:
	print(r)
	if log_pad == "":
		return
	var f := FileAccess.open(log_pad, FileAccess.READ_WRITE if FileAccess.file_exists(log_pad) else FileAccess.WRITE)
	if f:
		f.seek_end()
		f.store_line("%.1f %s" % [t, r])

func _lees_argumenten() -> void:
	for a in OS.get_cmdline_user_args():
		var kv := a.split("=", true, 1)
		if kv.size() != 2:
			continue
		match kv[0]:
			"hoogte": hoogte = hoogte_stap(int(kv[1]))
			"duur": duur = float(kv[1])
			"log": log_pad = kv[1]
			"zaad": zaad = int(kv[1])
			"film":
				film = kv[1] in ["1", "2", "3"]
				film_lus = kv[1] in ["2", "3"]
				film_meer = kv[1] == "3"
			"toetsproef": toetsproef = kv[1] == "1"
			"les3": set_meta("film_les", kv[1] == "1")   # film=3 les3=1: de les van verdieping 3 blijft staan (Daan #503)
			"tuin3": set_meta("film_tuin", kv[1] == "1")  # film=3 tuin3=1: rijpe hoeden in de tuin, tuinwijzer (#545)
			"schaal": schaal = maxi(1, int(kv[1]))
			"fps": fps = maxi(4, int(kv[1]))

func _ready() -> void:
	schaal = 0
	_lees_argumenten()
	var scherm := DisplayServer.screen_get_usable_rect()
	if schaal == 0:
		schaal = maxi(1, int(round(DisplayServer.screen_get_size().y / 1080.0)))
	var m := maten(hoogte, schaal, scherm.size)
	schaal = m.schaal
	breed = m.breed
	spel_h = m.spel_h
	var venster_h: int = m.venster_h
	rng.seed = zaad if zaad != 0 else int(Time.get_unix_time_from_system())
	if log_pad != "" and FileAccess.file_exists(log_pad):
		DirAccess.remove_absolute(log_pad)
	Engine.max_fps = fps
	if not film:
		OS.low_processor_usage_mode = true
	get_viewport().transparent_bg = true
	if schaal > 1:
		# op een scherm met schaal 2 of meer: tekenen op spelpixels en vergroten met een heel getal; op schaal 1 is
		# dat een extra kopie per beeld voor niets (meting #388), dan tekenen we direct
		var w := get_window()
		w.content_scale_size = Vector2i(breed, spel_h)
		w.content_scale_mode = Window.CONTENT_SCALE_MODE_VIEWPORT
		w.content_scale_aspect = Window.CONTENT_SCALE_ASPECT_KEEP
		w.content_scale_stretch = Window.CONTENT_SCALE_STRETCH_INTEGER
	DisplayServer.window_set_size(Vector2i(scherm.size.x, venster_h))
	DisplayServer.window_set_position(Vector2i(scherm.position.x, scherm.position.y + scherm.size.y - venster_h))

	info = JSON.parse_string(FileAccess.get_file_as_string("res://hol2/kunst/kunst.json"))
	tex_tegels = load("res://hol2/kunst/tegels.png")
	for s in SOORTEN + ["gloop", "hoeden"]:
		tex_fig[s] = load("res://hol2/kunst/%s.png" % s)

	var n_verd: int = m.n_verd
	wereld = Node2D.new()
	add_child(wereld)
	kaart = Node2D.new()
	kaart.set_script(KAART)
	kaart.tex = tex_tegels
	kaart.vak = info.tegels
	# de vaste achtergrond (duizenden tegels) één keer bakken in een eigen beeld en daarna als één plaatje tekenen;
	# anders stuurt Godot elk beeld alle tegels opnieuw naar de kaart (meting #388: +65 procent CPU)
	bak = SubViewport.new()
	bak.size = Vector2i(breed, KAART.hoogte_wereld(n_verd))
	bak.transparent_bg = true
	bak.render_target_update_mode = SubViewport.UPDATE_ONCE
	bak.canvas_item_default_texture_filter = Viewport.DEFAULT_CANVAS_ITEM_TEXTURE_FILTER_NEAREST
	add_child(bak)
	bak.add_child(kaart)
	kaart.maak(breed, n_verd, rng)
	lus = LUS.new()
	lus.log_f = log_regel
	lus.maak(kaart)
	var achter := Sprite2D.new()
	achter.centered = false
	achter.texture = bak.get_texture()
	wereld.add_child(achter)
	max_scroll = maxf(0.0, KAART.hoogte_wereld(n_verd) - spel_h)
	leven = Node2D.new()
	leven.draw.connect(_teken_leven)
	wereld.add_child(leven)
	scherm_laag = Node2D.new()
	scherm_laag.draw.connect(_teken_scherm)
	add_child(scherm_laag)

	gloop = GLOOP.new()
	gloop.rng = rng
	gloop.log_f = log_regel
	gloop.helden_ref = helden
	gloop.zet(kaart, kaart.troon_niveau, kaart.troon_x - 8)
	gloop.kies()
	_muisvlak()
	var gp: Vector2 = (gloop.pos() + Vector2(0, -8)) * schaal
	log_regel("HOL2 gloop venster x=%d y=%d" % [int(gp.x), int(gp.y)])
	var kp: Vector2 = (BORD.knop_rect(self).get_center()) * schaal
	log_regel("HOL2 stuurknop venster x=%d y=%d" % [int(kp.x), int(kp.y)])
	log_regel("HOL2 start hoogte=%d schaal=%d spelpixels=%dx%d verdiepingen=%d wereld=%d venster=%s zaad=%d" % [hoogte, schaal,
		breed, spel_h, n_verd, KAART.hoogte_wereld(n_verd), DisplayServer.window_get_size(), rng.seed])

# De maat van de strook (Daan #394 moet 1): hoogte is in spelpixels, dus op elk scherm 120 spelpx (tuin en 2
# verdiepingen); het venster is hoogte x schaal vensterpixels hoog. Past dat niet op het scherm (heel klein scherm met
# een grote schaal), dan gaat de schaal omlaag tot het past.
static func maten(h: int, s: int, scherm: Vector2i) -> Dictionary:
	s = maxi(1, s)
	while s > 1 and h * s > scherm.y / 2:
		s -= 1
	return {"schaal": s, "spel_h": h, "venster_h": h * s, "breed": int(scherm.x / s),
		"n_verd": maxi(3, int(ceil((h - 26) / 48.0)) + 1)}

# Height kiest het aantal verdiepingen: 120, 168 of 216 spelpx (tuin plus 2, 3 of 4 verdiepingen). Een ander getal
# (een oud startargument zoals 96 of 240) gaat naar de dichtstbijzijnde.
static func hoogte_stap(h: int) -> int:
	var beste: int = HOOGTES[0]
	for k in HOOGTES:
		if absi(k - h) < absi(beste - h):
			beste = k
	return beste

# Hoeveel verdiepingen (tuin = 0) staan er zonder schuiven helemaal in beeld?
static func lagen_in_beeld(spel_h: int) -> int:
	var n := 0
	while n < 8 and KAART.voet_y(n) <= spel_h:
		n += 1
	return n

func _process(delta: float) -> void:
	delta = minf(delta, 0.25)
	t += delta
	beelden += 1
	if film:
		if film_meer:
			FILM.stap_meer(self)
		elif film_lus:
			FILM.stap_lus(self)
		else:
			FILM.stap(self)
	MUIS.werk(self)
	if besturen or not toetsproef:
		gloop.werk(delta)
	# helden
	volgende_held -= delta
	if volgende_held <= 0.0 and helden.size() < lus.max_helden():
		var h = HELD.new()
		var s: String = SOORTEN[held_n % SOORTEN.size()]
		h.start(kaart, rng, s, NAMEN[held_n % NAMEN.size()], lus.held_kant(rng))
		helden.append(h)
		held_n += 1
		volgende_held = lus.held_wacht(rng)
		log_regel("HOL2 held %s (%s) komt binnen via de tuin" % [h.naam, s])
	for h in helden.duplicate():
		var e: String = h.werk(delta)
		match e:
			"val":
				lus.vang(rng.randi_range(0, 9), h.val)
				log_regel("HOL2 val: %s valt in een %s%s op verdieping %d (goud %d, hoeden %d)" % [h.naam,
					"brede " if h.val.breed else "", h.val.soort, h.niveau, goud, hoeden.size()])
			"schat":
				var n: int = lus.steel()
				if n == 0 and lus.t < lus.STEEL_VANAF:
					log_regel("HOL2 %s ziet de schat, pakt nog niets en vlucht zonder hoed (goud %d)" % [h.naam, goud])
				else:
					log_regel("HOL2 %s pakt %d goud van de schat en vlucht zonder hoed (goud %d)" % [h.naam, n, goud])
			"weg":
				log_regel("HOL2 %s gaat de tuin uit" % h.naam)
		if h.weg:
			if h.fase == "valt":
				poef.append({"pos": Vector2(h.x, kaart.voet_y(h.val.niveau) - 3), "t": 0.0})
			helden.erase(h)
	for v in kaart.vallen:
		v.open = maxf(0.0, v.open - delta)
	for p in poef.duplicate():
		p.t += delta
		if p.t > 0.5:
			poef.erase(p)
	lus.werk(delta, gloop)
	if muis_scherm.x >= 0.0 and LUS_T.muis_houdt_bordje(self, muis_scherm + Vector2(0, roundf(scroll))):
		lus.menu_houd_open()
	if gloop.groei != lus.gloop_groei:
		gloop.groei = lus.gloop_groei
		gloop.groei_t = gloop.t
	if lus.veranderd:
		lus.veranderd = false
		kaart.queue_redraw()
		bak.render_target_update_mode = SubViewport.UPDATE_ONCE
	_werk_scroll(delta)
	if besturen:
		toets_t += delta
		gloop.stuur_dx = (1 if rechts else 0) - (1 if links else 0)
		if toets_t > 10.0:
			_zet_besturen(false, "10 s geen toets")
	leven.queue_redraw()
	scherm_laag.queue_redraw()
	meet_t += delta
	if meet_t >= 10.0:
		log_regel("HOL2 beelden %d in %.1f s, helden %d, goud %d, muisbewegingen %d" % [beelden, meet_t, helden.size(), goud, muis_n])
		beelden = 0
		muis_n = 0
		meet_t = 0.0
	if duur > 0.0 and t > duur:
		log_regel("HOL2 einde na %d s, goud=%d, hoeden=%d, kopen=%d, oogsten=%d, verdiepingen open=%d" % [int(duur), goud,
			hoeden.size(), lus.gekocht.size(), lus.geoogst.size(), kaart.open_tot])
		get_tree().quit()

func _werk_scroll(delta: float) -> void:
	if besturen:
		# de camera volgt Gloop als hij onder de strook loopt
		scroll_doel = clampf(gloop.y - spel_h + 10.0, 0.0, max_scroll) if gloop.y > spel_h - 6 + scroll_doel else scroll_doel
		if gloop.y - 30.0 < scroll_doel:
			scroll_doel = clampf(gloop.y - 30.0, 0.0, max_scroll)
	elif t - muis_t > 10.0 and scroll_doel != rust_scroll() and not LUS_T.houdt_strook(self, rust_scroll()):
		scroll_doel = rust_scroll()   # 10 s zonder muis: terug naar de rustplek (tuin, of troon na verdieping 3); niet als les of bordje staat (#545)
		log_regel("HOL2 schuift terug naar %d" % int(scroll_doel))
	var oud := roundf(scroll)
	scroll = move_toward(scroll, scroll_doel, maxf(24.0, absf(scroll_doel - scroll) * 3.0) * delta)
	wereld.position.y = -roundf(scroll)
	if roundf(scroll) != oud and (oud < 8.0) != (roundf(scroll) < 8.0):
		_muisvlak()

# Iris #516 (Sanne, #497): na verdieping 3 staat de troon met Gloop en zijn plusje onder de rand van 120 spelpx.
# Dan is de rustplek zo ver omlaag dat de troonvloer in beeld is (de balk met goud en doel blijft bovenin staan,
# bord.gd balk_y); daarvoor de tuin (0).
func rust_scroll() -> float:
	var v: float = KAART.voet_y(kaart.troon_niveau) + 2.0
	return clampf(v - spel_h, 0.0, max_scroll) if v > spel_h else 0.0

# Klikken gaan door de lucht boven de tuin heen naar het venster erachter.
func _muisvlak() -> void:
	var top := maxi(0, 8 - int(roundf(scroll))) * schaal
	var w := DisplayServer.window_get_size()
	DisplayServer.window_set_mouse_passthrough(PackedVector2Array([Vector2(0, top), Vector2(w.x, top), Vector2(w.x, w.y), Vector2(0, w.y)]))

func _unhandled_input(event: InputEvent) -> void:
	if event is InputEventMouseButton and event.pressed:
		var p: Vector2 = event.position + Vector2(0, roundf(scroll))
		match event.button_index:
			MOUSE_BUTTON_WHEEL_UP, MOUSE_BUTTON_WHEEL_DOWN:
				muis_t = t
				var d := -12.0 if event.button_index == MOUSE_BUTTON_WHEEL_UP else 12.0
				scroll_doel = clampf(scroll_doel + d, 0.0, max_scroll)
				log_regel("HOL2 schuif naar %d" % int(scroll_doel))
			MOUSE_BUTTON_LEFT:
				muis_t = t
				if BORD.knop_rect(self).grow(1).has_point(event.position):
					_zet_besturen(not besturen, "stuurknop")
				elif MUIS.klik_pijl(self, event.position):
					pass
				elif TUINW.klik(self, event.position):   # Daan #552: schermcoordinaten, vóór de klik in het hol
					pass
				else:
					_klik(p)
			MOUSE_BUTTON_RIGHT:
				# proef: geen menu of systeemvak, rechtsklik stopt (staat in LEES-MIJ-EERST.txt)
				log_regel("HOL2 stop met rechtsklik")
				get_tree().quit()
	elif event is InputEventMouseMotion:
		muis_t = t
		MUIS.beweging(self)
	elif event is InputEventKey and besturen:
		# plek op het toetsenbord (WASD ook op azerty); zonder scancode (sommige hulpprogramma's) de letter zelf
		var k: int = event.physical_keycode if event.physical_keycode != KEY_NONE else event.keycode
		if event.pressed:
			toets_t = 0.0
		match k:
			KEY_A, KEY_LEFT: links = event.pressed
			KEY_D, KEY_RIGHT: rechts = event.pressed
			KEY_W, KEY_UP:
				if event.pressed and not event.echo:
					gloop.klim_toets(true)
			KEY_S, KEY_DOWN:
				if event.pressed and not event.echo:
					gloop.klim_toets(false)
			KEY_ESCAPE:
				if event.pressed:
					_zet_besturen(false, "Esc")

func _klik(p: Vector2) -> void:
	if LUS_T.klik(self, p):
		return
	# Iris #516 tweede punt: het knipperende plusje boven de troon opent het groeibordje (lag 7 spelpx boven het klikvak)
	if MUIS.op_plus(self, p) and lus.open_menu(lus.gloop_plek(), false):
		log_regel("HOL2 klik op het plusje: bordje Gloop groeien (%d)" % lus.prijs("gloop", {}))
		return
	if MUIS.op_gloop(self, p):
		log_regel("HOL2 klik op Gloop (in het echte spel opent dit zijn kaartje; sturen gaat met de stuurknop)")
		return
	if MUIS.op_troon(self, p):
		# 8b: de troon opent het bordje om Gloop te laten groeien (in het echte spel zit dit op zijn kaartje)
		if lus.open_menu(lus.gloop_plek(), false):
			log_regel("HOL2 klik op de troon: bordje Gloop groeien (%d)" % lus.prijs("gloop", {}))
		else:
			log_regel("HOL2 klik op de troon (Gloop is al zo groot als hij kan)")
		return
	var n: int = kaart.niveau_bij(p.y)
	log_regel("HOL2 klik op %d,%d: niveau %d" % [int(p.x), int(p.y), n])
	gloop.bestuurd = false
	gloop.klik_naar(n, p.x)
	gloop.bestuurd = besturen

func _zet_besturen(aan: bool, waarom: String) -> void:
	if aan == besturen:
		return
	besturen = aan
	gloop.bestuurd = aan
	gloop.stop()
	links = false
	rechts = false
	toets_t = 0.0
	# alleen in deze stand pakt het spel de focus; anders blijft het venster no_focus (nooit toetsen van het werk)
	var f := ""
	if aan:
		f = "vorig venster " + FOCUS.neem()   # onthouden waar je werkte, vóór het hol de focus pakt
	DisplayServer.window_set_flag(DisplayServer.WINDOW_FLAG_NO_FOCUS, not aan)
	if aan:
		DisplayServer.window_move_to_foreground()
		get_window().grab_focus()
	else:
		gloop.doet = ""
		gloop.kies()
		# Daan #394 moet 2: no_focus aan geeft de focus niet terug; het hulpje zet het vorige venster weer vooraan
		# (niet bij "klik buiten": dan koos je zelf al een ander venster)
		if waarom != "klik buiten":
			f = "focus " + FOCUS.terug()
	log_regel("HOL2 besturen %s (%s) gloop x=%d niveau=%d %s" % ["aan" if aan else "uit", waarom, int(gloop.x), gloop.niveau, f])

func _notification(what: int) -> void:
	if what == NOTIFICATION_APPLICATION_FOCUS_OUT or what == NOTIFICATION_WM_WINDOW_FOCUS_OUT:
		if besturen:
			_zet_besturen(false, "klik buiten")

func _teken_leven() -> void:
	BORD.teken_leven(self)
	LUS_T.teken_leven(self)

func _teken_scherm() -> void:
	BORD.teken_scherm(self)
	LUS_T.teken_scherm(self)
	TUINW.teken(self, scherm_laag)
