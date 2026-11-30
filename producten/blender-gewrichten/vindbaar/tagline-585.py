# Toets voor #585 (Bram, 30 nov): op welke plek staat Click Joints in het zoekvak van Blender per zoekwoord, per kandidaat-tagline.
# Blender zoekt in naam en tagline (bl_extension_ops.py, pkg_info_check_exclude_filter_ex); volgorde hier op naam (GOK).
# Gebruik: curl -s https://extensions.blender.org/api/v1/extensions/ -o ext.json && python3 vindbaar/tagline-585.py ext.json
import json,sys
d=json.load(open(sys.argv[1]))
items=[x for x in d['data'] if x.get('type')=='add-on']
print('add-ons',len(items),'totaal',len(d['data']))
us=[x for x in items if x['id']=='click_joints'][0]
print('live:',us['version'],us['tagline'])
terms=['articulated','articulat','poseable','posable','ball joint','joint','3d print','figure','action figure','bend','print']
cands={'live':us['tagline'],
 'nu 0.1.3':'Ball joints for poseable 3D print figures, with bend range',
 'A':'Ball joints for articulated 3D print figures, with bend range',
 'B':'Ball joints for articulated, poseable 3D print figures',
 'C':'Ball joints for articulated, poseable 3D prints, with bend range',
 'gekozen':'Articulated, poseable 3D print figures: ball joints, bend range'}
for k,t in cands.items():
  row=[]
  for term in terms:
    hits=sorted([x['name'] for x in items if x['id']!='click_joints' and (term in x['name'].lower() or term in x['tagline'].lower())],key=str.lower)
    ok= term in 'click joints' or term in t.lower()
    if ok:
      allh=sorted(hits+['Click Joints'],key=str.lower); row.append(f"{term}:{allh.index('Click Joints')+1}/{len(allh)}")
    else: row.append(f"{term}:-/{len(hits)}")
  print(f"{k} ({len(t)}): "+'  '.join(row))
