# SPDX-License-Identifier: GPL-3.0-or-later
"""The node group that opens the zipper. Plain Blender nodes, so a saved file
plays and renders on any computer, also without this add-on."""

import bpy

GROUP = "Zipper Anything"
VERSION = 2


class Tree:
    """Small helper: every method adds one node and returns its output."""

    def __init__(self, tree):
        self.tree, self.x = tree, 0

    def node(self, kind, inputs=(), **props):
        n = self.tree.nodes.new(kind)
        n.location = (self.x % 2400, -(self.x // 2400) * 320)
        self.x += 170
        for k, v in props.items():
            setattr(n, k, v)
        items = inputs.items() if isinstance(inputs, dict) else enumerate(inputs)
        for key, value in items:
            if value is None:
                continue
            sock = n.inputs[key]
            if isinstance(value, bpy.types.NodeSocket):
                self.tree.links.new(value, sock)
            else:
                sock.default_value = value
        return n

    def attr(self, name, kind="FLOAT"):
        n = self.node("GeometryNodeInputNamedAttribute", data_type=kind)
        n.inputs["Name"].default_value = name
        return next(o for o in n.outputs if o.enabled and o.name == "Attribute")

    def math(self, op, a, b=None, clamp=False):
        return self.node("ShaderNodeMath", [a, b], operation=op, use_clamp=clamp).outputs[0]

    def vec(self, op, a, b=None, scale=None):
        n = self.node("ShaderNodeVectorMath", [a, b], operation=op)
        if scale is not None:
            sock = n.inputs["Scale"]
            if isinstance(scale, bpy.types.NodeSocket):
                self.tree.links.new(scale, sock)
            else:
                sock.default_value = scale
        return n.outputs[0]

    def turn(self, v, axis, angle, centre=None):
        inputs = {"Vector": v, "Axis": axis, "Angle": angle}
        if centre is not None:
            inputs["Center"] = centre
        return self.node("ShaderNodeVectorRotate", inputs, rotation_type="AXIS_ANGLE").outputs[0]

    def switch(self, test, no, yes, kind="VECTOR"):
        n = self.node("GeometryNodeSwitch", input_type=kind)
        socks = [s for s in n.inputs if s.enabled]
        for value, sock in zip((test, no, yes), socks):
            self.tree.links.new(value, sock)
        return next(o for o in n.outputs if o.enabled)

    def at(self, geo, value, index):
        """Value of another point, by its number."""
        n = self.node("GeometryNodeSampleIndex", data_type="FLOAT_VECTOR", domain="POINT")
        self.tree.links.new(geo, n.inputs["Geometry"])
        self.tree.links.new(value, next(i for i in n.inputs if i.enabled and i.name == "Value"))
        self.tree.links.new(index, n.inputs["Index"])
        return next(o for o in n.outputs if o.enabled)

    def frame(self, geo, value, base, place):
        """Three directions of the zipper line beside this point, measured on the points of the line."""
        low = self.math("FLOOR", place)
        part = self.math("SUBTRACT", place, low)
        got = []
        for k in range(3):
            # points of the line are stored in threes: on it, a bit ahead, a bit outward
            one = self.math("ADD", self.math("ADD", base, self.math("MULTIPLY", low, 3.0)), float(k) + 0.01)
            a = self.at(geo, value, one)
            b = self.at(geo, value, self.math("ADD", one, 3.0))
            got.append(self.vec("ADD", a, self.vec("SCALE", self.vec("SUBTRACT", b, a), scale=part)))
        t = self.vec("NORMALIZE", self.vec("SUBTRACT", got[1], got[0]))
        n = self.vec("SUBTRACT", got[2], got[0])
        n = self.vec("NORMALIZE", self.vec("SUBTRACT", n, self.vec("SCALE", t, scale=self.dot(n, t))))
        return t, n, self.vec("CROSS_PRODUCT", t, n)

    def dot(self, a, b):
        return self.node("ShaderNodeVectorMath", [a, b], operation="DOT_PRODUCT").outputs["Value"]

    def carry(self, v, old, new):
        """Turn a vector along with the frame."""
        out = None
        for a, b in zip(old, new):
            part = self.vec("SCALE", b, scale=self.dot(v, a))
            out = part if out is None else self.vec("ADD", out, part)
        return out

    def pick(self, geo, kind_attr, value, op="EQUAL"):
        same = self.node("FunctionNodeCompare", data_type="INT", operation=op)
        ints = [s for s in same.inputs if s.enabled]
        self.tree.links.new(kind_attr, ints[0])
        ints[1].default_value = value
        n = self.node("GeometryNodeSeparateGeometry", domain="POINT")
        self.tree.links.new(geo, n.inputs["Geometry"])
        self.tree.links.new(same.outputs[0], n.inputs["Selection"])
        return n.outputs[0], n.outputs[1]


SOCKETS = [
    # name, type, default, min, max, subtype, tip
    ("Open", "NodeSocketFloat", 0.6, 0.0, 1.0, "FACTOR", "Where the slider is: 0 is closed, 1 is fully open"),
    ("Spread", "NodeSocketFloat", 1.0, 0.0, 1.3, "FACTOR", "How far the two sides move apart"),
    ("V Length", "NodeSocketFloat", 1.0, 0.0001, 1000.0, "DISTANCE", "How long the opening takes to reach full width"),
    ("Length", "NodeSocketFloat", 1.0, 0.0, 100000.0, "DISTANCE", "Length of the zipper"),
    ("Teeth", "NodeSocketObject", None, None, None, None, "Object used for every tooth"),
    ("Slider", "NodeSocketObject", None, None, None, None, "Object used for the slider"),
    ("Tooth Size", "NodeSocketFloat", 0.1, 0.0, 1000.0, "DISTANCE", "Size of the teeth and the slider"),
    ("Pull Swing", "NodeSocketFloat", 0.0, -1.5, 1.5, "ANGLE", "Turn the slider and its pull tab a little"),
    ("One Mesh", "NodeSocketBool", False, None, None, None, "Teeth and slider as real faces, for exporting"),
    ("Follow", "NodeSocketBool", False, None, None, None, "The model is bent by an armature or lattice first"),
]


def group():
    old = bpy.data.node_groups.get(GROUP)
    if old is not None and old.get("uz_version") == VERSION:
        return old
    ng = bpy.data.node_groups.new(GROUP, "GeometryNodeTree")
    ng["uz_version"] = VERSION
    ng.is_modifier = True
    face = ng.interface
    face.new_socket("Geometry", in_out="INPUT", socket_type="NodeSocketGeometry")
    face.new_socket("Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry")
    for name, kind, value, low, high, sub, tip in SOCKETS:
        s = face.new_socket(name, in_out="INPUT", socket_type=kind)
        s.description = tip
        if value is not None:
            if sub:
                s.subtype = sub
            if low is not None:
                s.min_value, s.max_value = low, high
            s.default_value = value
    t = Tree(ng)
    inp = t.node("NodeGroupInput").outputs
    kind = t.attr("uz_kind", "INT")
    s, ang, lean, side = (t.attr("uz_" + k) for k in ("s", "ang", "lean", "side"))
    cen, up, off, nrm, tan, ahead = (
        t.attr("uz_" + k, "FLOAT_VECTOR") for k in ("cen", "up", "off", "nrm", "tan", "fwd"))

    z = t.math("MULTIPLY", inp["Open"], inp["Length"])
    raw = t.math("DIVIDE", t.math("SUBTRACT", z, s), inp["V Length"], clamp=True)
    # smooth step
    g = t.math("MULTIPLY", t.math("MULTIPLY", raw, raw), t.math("SUBTRACT", 3.0, t.math("MULTIPLY", raw, 2.0)))
    g = t.math("MULTIPLY", g, inp["Spread"])
    a1 = t.math("MULTIPLY", ang, g)
    a2 = t.math("MULTIPLY", t.math("ADD", ang, lean), g)
    now = t.node("GeometryNodeInputPosition").outputs[0]
    # with an armature the points arrive bent: work out the movement on the straight
    # model (uz_co) and turn it along with the zipper line
    rest_co, follow = t.attr("uz_co", "FLOAT_VECTOR"), inp["Follow"]
    pos = t.switch(follow, now, rest_co)
    base, place = t.attr("uz_base"), t.attr("uz_place")
    old = t.frame(inp["Geometry"], rest_co, base, place)
    new = t.frame(inp["Geometry"], now, base, place)

    def along(v):
        return t.switch(follow, v, t.carry(v, old, new))
    p1 = t.turn(pos, tan, a1, cen)
    p2 = t.vec("SCALE", t.turn(up, tan, a1), scale=g)
    p3 = t.turn(off, tan, a2)
    goal = t.vec("ADD", t.vec("ADD", p1, p2), p3)
    goal = t.switch(follow, goal, t.vec("ADD", now, t.carry(t.vec("SUBTRACT", goal, rest_co), old, new)))
    moved = t.node("GeometryNodeSetPosition", {"Geometry": inp["Geometry"], "Position": goal}).outputs[0]

    toothp, rest = t.pick(moved, kind, 2)
    path, rest = t.pick(rest, kind, 3)
    _help, body = t.pick(rest, kind, 5)

    size = t.node("ShaderNodeCombineXYZ", [inp["Tooth Size"]] * 3).outputs[0]
    # teeth: up is the turned normal, forward is the zipper line, mirrored per side
    up_dir = along(t.turn(nrm, tan, a2))
    fwd = along(t.vec("SCALE", t.turn(ahead, tan, a1), scale=side))
    rot = t.node("FunctionNodeAxesToRotation", {"Primary Axis": up_dir, "Secondary Axis": fwd},
                 primary_axis="Z", secondary_axis="X").outputs[0]
    tooth = t.node("GeometryNodeObjectInfo", {"Object": inp["Teeth"], "As Instance": True})
    pts = t.node("GeometryNodeInstanceOnPoints", {
        "Points": toothp, "Instance": tooth.outputs["Geometry"], "Rotation": rot, "Scale": size}).outputs[0]

    curve = t.node("GeometryNodeMeshToCurve", {"Mesh": path}).outputs[0]
    margin = t.math("MULTIPLY", inp["Tooth Size"], 1.2)
    far = t.math("SUBTRACT", inp["Length"], margin)
    spot = t.math("MINIMUM", t.math("MAXIMUM", z, margin), far)
    sample = t.node("GeometryNodeSampleCurve", mode="LENGTH", data_type="FLOAT_VECTOR", use_all_curves=True)
    t.tree.links.new(curve, sample.inputs["Curves"])
    t.tree.links.new(along(nrm), next(i for i in sample.inputs if i.enabled and i.name == "Value"))
    t.tree.links.new(spot, sample.inputs["Length"])
    val = next(o for o in sample.outputs if o.enabled and o.name == "Value")
    swing = t.turn(sample.outputs["Tangent"], val, inp["Pull Swing"])
    srot = t.node("FunctionNodeAxesToRotation", {"Primary Axis": val, "Secondary Axis": swing},
                  primary_axis="Z", secondary_axis="X").outputs[0]
    slider = t.node("GeometryNodeObjectInfo", {"Object": inp["Slider"], "As Instance": True})
    point = t.node("GeometryNodeMeshLine", {"Count": 1}).outputs[0]
    placed = t.node("GeometryNodeInstanceOnPoints", {
        "Points": t.node("GeometryNodeSetPosition", {"Geometry": point, "Position": sample.outputs["Position"]}).outputs[0],
        "Instance": slider.outputs["Geometry"], "Rotation": srot, "Scale": size}).outputs[0]

    out = t.node("GeometryNodeJoinGeometry")
    for geo in (placed, pts, body):
        t.tree.links.new(geo, out.inputs[0])
    real = t.node("GeometryNodeRealizeInstances", {"Geometry": out.outputs[0]}).outputs[0]
    switch = t.node("GeometryNodeSwitch", input_type="GEOMETRY")
    socks = [s for s in switch.inputs if s.enabled]
    t.tree.links.new(inp["One Mesh"], socks[0])
    t.tree.links.new(out.outputs[0], socks[1])
    t.tree.links.new(real, socks[2])
    t.node("NodeGroupOutput", [next(o for o in switch.outputs if o.enabled)])
    return ng


def identifier(ng, name):
    for item in ng.interface.items_tree:
        if item.item_type == "SOCKET" and item.in_out == "INPUT" and item.name == name:
            return item.identifier
    raise KeyError(name)


def modifier(obj):
    if obj is None:
        return None
    for m in obj.modifiers:
        if m.type == "NODES" and m.node_group and m.node_group.get("uz_version"):
            return m
    return None


def slot(mod, name):
    """Blender 5.2 and newer keep modifier inputs as real properties, older ones as custom properties."""
    key = identifier(mod.node_group, name)
    inputs = getattr(getattr(mod, "properties", None), "inputs", None)
    return key, (getattr(inputs, key, None) if inputs is not None else None)


def put(mod, name, value):
    key, prop = slot(mod, name)
    if prop is not None:
        prop.value = value
    else:
        mod[key] = value


def read(mod, name):
    key, prop = slot(mod, name)
    return prop.value if prop is not None else mod[key]


def data_path(mod, name):
    key, prop = slot(mod, name)
    if prop is not None:
        return prop.path_from_id() + ".value"
    return 'modifiers["%s"]["%s"]' % (bpy.utils.escape_identifier(mod.name), key)


def draw(layout, mod, name, text=None, slider=True):
    key, prop = slot(mod, name)
    text = text or name
    if prop is not None:
        layout.prop(prop, "value", text=text, slider=slider)
    else:
        layout.prop(mod, '["%s"]' % key, text=text, slider=slider)
