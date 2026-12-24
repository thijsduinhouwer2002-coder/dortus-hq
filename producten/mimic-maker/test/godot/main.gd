extends Node3D
var pl = []
func _ready():
	var cam = Camera3D.new(); add_child(cam); cam.look_at_from_position(Vector3(-2.5, 3.2, 9), Vector3(0, 1.1, 0))
	var l = DirectionalLight3D.new(); add_child(l); l.rotation_degrees = Vector3(-45, 30, 0); l.shadow_enabled = true
	var e = WorldEnvironment.new(); e.environment = Environment.new(); e.environment.background_mode = Environment.BG_COLOR
	e.environment.background_color = Color(.25,.27,.33); e.environment.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR; e.environment.ambient_light_color = Color(.6,.6,.7); add_child(e)
	var x = -3.2
	for n in ["chest", "stool", "food_burger"]:
		var s = load("res://" + n + "_001.glb").instantiate(); add_child(s)
		var ap = s.find_children("*", "AnimationPlayer", true, false)[0]
		var sk = s.find_children("*", "Skeleton3D", true, false)[0]
		var me = s.find_children("*", "MeshInstance3D", true, false)
		var box = me[0].global_transform * me[0].get_aabb(); print("GODOT maat ", box.size); var k = 2.2 / max(box.size.x, box.size.y, box.size.z)
		s.scale = Vector3(k,k,k); s.position.x = x; x += 3.2
		print("GODOT ", n, " clips ", ap.get_animation_list(), " botten ", sk.get_bone_count(), " meshes ", me.size(), " materialen ", me[0].mesh.get_surface_count(), " lengtes ", Array(ap.get_animation_list()).map(func(a): return snapped(ap.get_animation(a).length, .01)))
		pl.append(ap)
	for c in [["Disguise", .2], ["Idle", .4], ["Chomp", .42], ["Death", 1.5]]:
		for a in pl:
			a.play(c[0]); a.seek(c[1], true); a.pause()
		for i in 4: await get_tree().process_frame
		await RenderingServer.frame_post_draw
		get_viewport().get_texture().get_image().save_png("user://%s.png" % c[0])
	print("GODOT KLAAR"); get_tree().quit()
