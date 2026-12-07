"""Beweegproef: A en B in werkstand, B gedraaid; overlap-volume met manifold3d."""
import subprocess, sys, tempfile, trimesh, os
# Gebruik: python3 beweegproef.py hinge 0.3 "hinge_angle=135" "0,134,135.4"  (nodig: openscad, trimesh, manifold3d)
S = os.path.join(os.path.dirname(os.path.abspath(__file__)), "figure_joint_generator.scad")
TMP = tempfile.mkdtemp()
def stl(name, defs):
    out = os.path.join(TMP, name + ".stl")
    if not os.path.exists(out):
        subprocess.run(["openscad", "-o", out] + sum([["-D", d] for d in defs], []) + [S], check=True, capture_output=True)
    return trimesh.load(out)
def overlap(part, s, extra, pose):
    base = [f'part="{part}"', f"clearance={s}", "assembled=true"] + extra
    a = stl(f"{part}_{s}_{'_'.join(extra)}_a", base + ['only="a"'])
    b = stl(f"{part}_{s}_{'_'.join(extra)}_b_{pose}", base + ['only="b"', f"pose={pose}"])
    i = trimesh.boolean.intersection([a, b], engine="manifold")
    return 0.0 if i.is_empty else i.volume
part, s, extra, poses = sys.argv[1], sys.argv[2], sys.argv[3].split(",") if sys.argv[3] else [], sys.argv[4].split(",")
for p in poses:
    print(part, s, extra, "pose", p, "overlap mm3 %.4f" % overlap(part, s, extra, p), flush=True)
