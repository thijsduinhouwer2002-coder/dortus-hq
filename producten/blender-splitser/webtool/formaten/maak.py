import trimesh, numpy as np, zipfile, io
sw = trimesh.load('/home/claude/dortus/tools/split/example-sword.stl')
print('zwaard', sw.extents, sw.is_watertight)
# Bambu-stijl 3MF: hoofdmodel met component naar los objectbestand, met draaiing en verplaatsing
v, f = sw.vertices, sw.faces
obj = ['<?xml version="1.0" encoding="UTF-8"?>\n<model unit="millimeter" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02"><resources><object id="1" type="model"><mesh><vertices>']
obj += [f'<vertex x="{a:.5f}" y="{b:.5f}" z="{c:.5f}" />' for a,b,c in v]
obj.append('</vertices><triangles>')
obj += [f'<triangle v1="{a}" v2="{b}" v3="{c}" paint_color="4"/>' for a,b,c in f]
obj.append('</triangles></mesh></object></resources><build/></model>')
root = '''<?xml version="1.0" encoding="UTF-8"?>
<model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" xmlns:BambuStudio="http://schemas.bambulab.com/package/2021" xmlns:p="http://schemas.microsoft.com/3dmanufacturing/production/2015/06" requiredextensions="p">
 <metadata name="Application">BambuStudio-01.10</metadata>
 <resources>
  <object id="2" p:UUID="x" type="model">
   <components>
    <component p:path="/3D/Objects/object_1.model" objectid="1" transform="0 1 0 -1 0 0 0 0 1 0 0 0"/>
   </components>
  </object>
 </resources>
 <build p:UUID="y">
  <item objectid="2" p:UUID="z" transform="1 0 0 0 1 0 0 0 1 128 128 40" printable="1"/>
 </build>
</model>'''
ct = '<?xml version="1.0" encoding="UTF-8"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/><Default Extension="png" ContentType="image/png"/></Types>'
rels = '<?xml version="1.0" encoding="UTF-8"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel-1" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/><Relationship Target="/Metadata/plate_1.png" Id="rel-2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/thumbnail"/></Relationships>'
with zipfile.ZipFile('zwaard-bambu.3mf','w',zipfile.ZIP_DEFLATED) as z:
    z.writestr('[Content_Types].xml', ct); z.writestr('_rels/.rels', rels)
    z.writestr('3D/3dmodel.model', root); z.writestr('3D/Objects/object_1.model', ''.join(obj))
    z.writestr('Metadata/plate_1.png', b'\x89PNG')
# tweede model: in elkaar gedraaide vorm, als OBJ (met vierhoeken) en als 3MF in centimeters
t = trimesh.creation.torus(major_radius=150, minor_radius=45, major_sections=64, minor_sections=24)
b = trimesh.creation.box((60,60,420)); b.apply_translation((150,0,100))
m = trimesh.boolean.union([t,b]) if hasattr(trimesh.boolean,'union') else t
print('vorm', m.extents, m.is_watertight)
m.export('vorm.obj')
mc = m.copy(); mc.apply_scale(0.1)
mc.export('vorm-cm.3mf')
# zet unit op centimeter in de trimesh-3mf
zin = zipfile.ZipFile('vorm-cm.3mf'); zout = zipfile.ZipFile('vorm-cm2.3mf','w',zipfile.ZIP_DEFLATED)
for n in zin.namelist():
    d = zin.read(n)
    if n.endswith('.model'):
        d = d.replace(b'unit="millimeter"', b'unit="centimeter"')
        if b'unit=' not in d[:400]: d = d.replace(b'<model ', b'<model unit="centimeter" ',1)
        print('unit in model:', b'unit="centimeter"' in d)
    zout.writestr(n, d)
zout.close()
# OBJ met vierhoeken: zwaard-quads niet nodig; maak een kubus van 500 mm met vierhoeken
open('blok.obj','w').write('''o blok
v 0 0 0
v 500 0 0
v 500 300 0
v 0 300 0
v 0 0 200
v 500 0 200
v 500 300 200
v 0 300 200
f 1 4 3 2
f 5 6 7 8
f 1 2 6 5
f 2 3 7 6
f 3 4 8 7
f -4 -8 -5 -1
''')
