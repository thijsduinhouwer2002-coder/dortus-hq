import trimesh, glob, numpy as np, sys
ok=True
for f in sorted(glob.glob('out/*.stl')):
    m=trimesh.load(f); e=m.extents
    line=f"{f[4:]:34s} wt={m.is_watertight} vol={m.volume:9.1f} bodies={m.body_count:2d} ext={'x'.join(f'{v:.2f}' for v in e)}"
    if not m.is_watertight or m.volume<=0: ok=False; line+=" FOUT"
    if f.endswith('_block.stl'):
        s=m.section(plane_origin=[0,0,2.5],plane_normal=[0,0,1]); p,_=s.to_2D()
        holes=[pp for pp in p.polygons_full]
        ints=[ (np.ptp(np.array(i.coords)[:,0])) for poly in holes for i in poly.interiors]
        line+=" gaten="+",".join(f"{v:.2f}" for v in sorted(ints))
    print(line)
print("ALLES OK" if ok else "FOUT")
