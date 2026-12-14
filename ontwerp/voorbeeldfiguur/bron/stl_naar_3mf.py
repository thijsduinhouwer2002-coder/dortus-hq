"""Binaire STL naar 3MF (zelfde driehoeken, in mm), voor sites waar de STL te groot is om te uploaden (kit D: hoofd
en romp als 3MF op Printables, geplaatst.md 6 dec). Alleen numpy.

    python stl_naar_3mf.py <in.stl> <uit.3mf>
"""
import sys
import zipfile

import numpy as np

src, dst = sys.argv[1], sys.argv[2]
b = open(src, "rb").read()
k = int.from_bytes(b[80:84], "little")
v = np.frombuffer(b[84:84 + k * 50], dtype=np.dtype([("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")]))["v"]
punten, idx = np.unique(v.reshape(-1, 3), axis=0, return_inverse=True)
tri = idx.reshape(-1, 3)
tri = tri[(tri[:, 0] != tri[:, 1]) & (tri[:, 1] != tri[:, 2]) & (tri[:, 0] != tri[:, 2])]
vx = "".join(f'<vertex x="{x:.4f}" y="{y:.4f}" z="{z:.4f}"/>' for x, y, z in punten)
tx = "".join(f'<triangle v1="{a}" v2="{c}" v3="{d}"/>' for a, c, d in tri)
model = ('<?xml version="1.0" encoding="UTF-8"?><model unit="millimeter" xml:lang="en-US" '
         'xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02"><resources><object id="1" type="model">'
         f'<mesh><vertices>{vx}</vertices><triangles>{tx}</triangles></mesh></object></resources>'
         '<build><item objectid="1"/></build></model>')
types = ('<?xml version="1.0" encoding="UTF-8"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
         '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
         '<Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
rels = ('<?xml version="1.0" encoding="UTF-8"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Target="/3D/3dmodel.model" Id="rel0" '
        'Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr("[Content_Types].xml", types)
    z.writestr("_rels/.rels", rels)
    z.writestr("3D/3dmodel.model", model)
print(f"{src}: {k} driehoeken in, {len(tri)} uit, {len(punten)} punten -> {dst}")
