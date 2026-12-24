extends Node3D
## Find the five coins. Some props bite. Move with the arrow keys or WASD.

const COINS := 5
var player := Node3D.new()
var body: Node3D
var push := Vector3.ZERO
var health := 3
var coins: Array[Node3D] = []
var solid: Array = []          # [node, radius]
var hud := Label.new()
var big := Label.new()
var cam := Camera3D.new()
var over := false
var hurt := 0.0
var clock := 0.0
# the route for the recording: x, z
var route := [Vector2(-5.2, 3.2), Vector2(-6.2, -1.3), Vector2(-3.6, -1.4), Vector2(-1.2, -1.5), Vector2(-.6, -2.6), Vector2(.8, 1.2), Vector2(3.4, 3.2),
	Vector2(6.2, 2.8), Vector2(6.6, .2), Vector2(5.4, -1.8), Vector2(2.6, -1.0), Vector2(1.6, 2.6), Vector2(-3.0, 3.4)]


func put(file: String, at: Vector3, turn := 0.0, radius := 0.0) -> Node3D:
	var n: Node3D = load("res://props/%s.glb" % file).instantiate()
	add_child(n)
	n.position = at
	n.rotation_degrees.y = turn
	if radius > 0:
		solid.append([n, radius])
	return n


func monster(file: String, at: Vector3, turn := 0.0) -> void:
	var n := put(file, at, turn, .75)
	n.set_script(load("res://mimic.gd"))
	n.target = player
	n.bite.connect(_bitten.bind(n))
	n._ready()
	n.set_process(true)


func ball(r: float, at: Vector3, color: Color, stretch := 1.0) -> void:
	var m := MeshInstance3D.new()
	m.mesh = SphereMesh.new()
	m.mesh.radius = r
	m.mesh.height = 2 * r * stretch
	var mat := StandardMaterial3D.new()
	mat.albedo_color = color
	mat.roughness = .6
	m.material_override = mat
	m.position = at
	body.add_child(m)


func _ready() -> void:
	# the room
	for x in range(-2, 3):
		for z in range(-1, 3):
			put("floor_tile_large", Vector3(x * 4, -.1, z * 4 - 2))
		put("wall", Vector3(x * 4, 0, -5.5))
	for z in range(-1, 3):
		put("wall", Vector3(-10.5, 0, z * 4 - 2), 90)
		put("wall", Vector3(10.5, 0, z * 4 - 2), -90)
	for x in [-6, 0, 6]:
		put("torch_mounted", Vector3(x, 2.1, -5.0))
		var l := OmniLight3D.new()
		l.position = Vector3(x, 2.9, -4.0)
		l.light_color = Color(1, .62, .3)
		l.light_energy = 3.2
		l.omni_range = 9
		add_child(l)
	# the player
	add_child(player)
	body = Node3D.new()
	player.add_child(body)
	ball(.34, Vector3(0, .42, 0), Color(.2, .45, .9), 1.25)
	ball(.27, Vector3(0, 1.0, 0), Color(.98, .8, .62))
	ball(.29, Vector3(0, 1.1, -.05), Color(.35, .2, .1), .75)
	ball(.045, Vector3(-.1, 1.0, .25), Color(.05, .05, .08))
	ball(.045, Vector3(.1, 1.0, .25), Color(.05, .05, .08))
	player.position = Vector3(-7.4, 0, 3.6)
	# normal props
	put("chest", Vector3(-6.6, 0, -3.6), 0, .8)
	put("barrel_large", Vector3(-8.6, 0, -3.8), 0, .8)
	put("box_large", Vector3(-3.6, 0, -4.2), 12, .9)
	put("barrel_large", Vector3(8.4, 0, -3.9), 0, .8)
	put("chest", Vector3(5.6, 0, -3.8), 0, .8)
	put("box_large", Vector3(8.6, 0, 4.2), -20, .9)
	put("stool", Vector3(-8.8, 0, .6), 30, .5)
	# and these are not what they seem
	monster("chest_Mimic", Vector3(-.4, 0, -4.0))
	monster("barrel_large_Mimic", Vector3(8.6, 0, .4), -90)
	monster("stool_Mimic", Vector3(-1.2, 0, 4.4), 160)
	for p in [Vector3(-6.2, .6, -1.6), Vector3(-.4, .6, -2.7), Vector3(3.6, .6, 3.4), Vector3(7.2, .6, .4), Vector3(-3.4, .6, 3.6)]:
		var c := put("coin", p)
		c.scale = Vector3.ONE * 2
		coins.append(c)
	# light, camera, text
	var sun := DirectionalLight3D.new()
	sun.rotation_degrees = Vector3(-58, 28, 0)
	sun.light_energy = .75
	sun.light_color = Color(.8, .85, 1)
	sun.shadow_enabled = true
	add_child(sun)
	var env := WorldEnvironment.new()
	env.environment = Environment.new()
	env.environment.background_mode = Environment.BG_COLOR
	env.environment.background_color = Color(.05, .045, .07)
	env.environment.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	env.environment.ambient_light_color = Color(.5, .5, .68)
	env.environment.ambient_light_energy = .7
	add_child(env)
	cam.fov = 35
	add_child(cam)
	var ui := CanvasLayer.new()
	add_child(ui)
	for l in [hud, big]:
		l.add_theme_font_size_override("font_size", 34 if l == hud else 72)
		l.add_theme_constant_override("outline_size", 12)
		l.add_theme_color_override("font_outline_color", Color(.08, .05, .1))
		ui.add_child(l)
	hud.position = Vector2(28, 20)
	big.set_anchors_and_offsets_preset(Control.PRESET_CENTER_TOP)
	big.grow_horizontal = Control.GROW_DIRECTION_BOTH
	big.position.y = 90
	big.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_text()
	_camera(1)


func _camera(k: float) -> void:
	var at := Vector3(clamp(player.position.x, -4.5, 4.5), 0, clamp(player.position.z, -2.5, 2.0))
	cam.position = cam.position.lerp(at + Vector3(0, 7.6, 9.2), k)
	cam.look_at(cam.position + Vector3(0, -7.0, -9.2))


func _text() -> void:
	hud.text = "Coins %d of %d     Health %d" % [COINS - coins.size(), COINS, health]


func _keys() -> Vector3:
	if OS.has_feature("movie"):
		if route.is_empty():
			return Vector3.ZERO
		var d: Vector2 = route[0] - Vector2(player.position.x, player.position.z)
		if d.length() < .3:
			route.pop_front()
		return Vector3(d.x, 0, d.y).normalized()
	var k := Input.is_physical_key_pressed
	var x := float(k.call(KEY_D) or k.call(KEY_RIGHT)) - float(k.call(KEY_A) or k.call(KEY_LEFT))
	var z := float(k.call(KEY_S) or k.call(KEY_DOWN)) - float(k.call(KEY_W) or k.call(KEY_UP))
	return Vector3(x, 0, z).normalized()


func _process(delta: float) -> void:
	clock += delta
	for c in coins:
		c.rotation.y += delta * 3
	if over:
		if Input.is_physical_key_pressed(KEY_ENTER):
			get_tree().reload_current_scene()
			return
		_camera(min(1.0, delta * 4))
		return
	var way := _keys()
	if way.length() > 0:
		body.rotation.y = lerp_angle(body.rotation.y, atan2(way.x, way.z), min(1.0, delta * 12))
		body.position.y = abs(sin(clock * 11)) * .1
	player.position += (way * 3.6 + push) * delta
	push = push.lerp(Vector3.ZERO, min(1.0, delta * 5))
	hurt = max(0.0, hurt - delta)
	body.visible = hurt <= 0 or fmod(hurt, .16) > .06
	for s in solid:
		var d: Vector3 = player.position - s[0].global_position
		d.y = 0
		if d.length() < s[1] + .3:
			player.position += d.normalized() * (s[1] + .3 - d.length())
	player.position.x = clamp(player.position.x, -9.6, 9.6)
	player.position.z = clamp(player.position.z, -4.8, 5.4)
	for c in coins.duplicate():
		if Vector2(c.position.x - player.position.x, c.position.z - player.position.z).length() < .8:
			coins.erase(c)
			c.queue_free()
			_text()
			if coins.is_empty():
				_end("You got them all!")
	_camera(min(1.0, delta * 4))


func _bitten(by: Node3D) -> void:
	if over or hurt > 0:
		return
	health -= 1
	hurt = 1.4
	var away := player.position - by.global_position
	away.y = 0
	push = away.normalized() * 11
	_text()
	if health == 0:
		_end("Eaten by a %s" % ("chest" if "chest" in by.name else "barrel" if "barrel" in by.name else "stool"))


func _end(t: String) -> void:
	over = true
	body.visible = true
	big.text = t if OS.has_feature("movie") else t + "\nEnter: play again"
	if OS.has_feature("movie"):
		await get_tree().create_timer(2.0).timeout
		get_tree().quit()
