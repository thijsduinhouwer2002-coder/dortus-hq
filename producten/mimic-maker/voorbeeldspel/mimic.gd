extends Node3D
## Put this on a GLB made with Props That Bite. Set `target` to your player.
## Asleep it looks like the normal prop. Come close and it wakes up, hops after you and bites.

signal bite            ## the teeth close and the target is in reach

@export var target: Node3D
@export var wake_distance := 2.6
@export var bite_distance := 1.7
@export var give_up_distance := 7.5
@export var speed := 2.7

enum { ASLEEP, WAKING, HUNTING, BITING, HIDING }
var state := ASLEEP
var anim: AnimationPlayer


func _ready() -> void:
	anim = find_children("*", "AnimationPlayer", true, false)[0]
	for clip in ["Disguise", "Idle", "Hop"]:           # these three repeat
		anim.get_animation(clip).loop_mode = Animation.LOOP_LINEAR
	anim.animation_finished.connect(_clip_done)
	anim.play("Disguise")
	add_to_group("mimics")


func _process(delta: float) -> void:
	if not target:
		return
	var way := target.global_position - global_position
	way.y = 0
	if state == HUNTING or state == BITING:            # keep some room between two of them
		for other in get_tree().get_nodes_in_group("mimics"):
			var gap: Vector3 = global_position - other.global_position
			gap.y = 0
			if other != self and gap.length() < 1.7:
				global_position += gap.normalized() * (1.7 - gap.length()) * min(1.0, delta * 6)
	match state:
		ASLEEP:
			if way.length() < wake_distance:
				_go(WAKING, "Wake")
		HUNTING:
			_turn(way, delta)
			if way.length() < bite_distance:
				_bite()
			elif way.length() > give_up_distance:
				_go(HIDING, "Hide")
			else:
				# only move while it is in the air
				var t := anim.current_animation_position / anim.current_animation_length
				if t > .2 and t < .85:
					global_position += way.normalized() * speed * delta / .65


func _bite() -> void:
	_go(BITING, "Chomp")
	await get_tree().create_timer(anim.get_animation("Chomp").length * .5).timeout
	if state == BITING and global_position.distance_to(target.global_position) < bite_distance + .5:
		bite.emit()


func _clip_done(clip: StringName) -> void:
	if clip == &"Wake" or clip == &"Chomp":
		_go(HUNTING, "Hop")
	elif clip == &"Hide":
		_go(ASLEEP, "Disguise")


func _go(next: int, clip: String) -> void:
	state = next
	anim.play(clip)


func _turn(way: Vector3, delta: float) -> void:
	rotation.y = lerp_angle(rotation.y, atan2(way.x, way.z), min(1.0, delta * 6))     # the face looks to +Z
