# VRM naar STL (dortus.com/tools/vrm-to-stl/, tak webtool-vrm-to-stl van dortus, issue #1237)
Gratis, in de browser: VRM (VRoid, 0.x en 1.0) erin, armen omlaag of zoals in het bestand, hoogte in mm, delen aan/uit per materiaal,
"dicht maken" (voxels, binnenkant vullen, marching tetrahedra uit de holle maker) en STL eruit. Link naar Click Joints Pro met utm_source=vrmtool.
Kern: `tools/vrm-to-stl/vrm.js` (eigen GLB/VRM-lezer, skinning, houding) en `vox.js` (kopie van de nodige delen van tools/hollow/hol.js).

Testen (8 dec, alles GEZIEN):
- `node draai.mjs <avatar.vrm> <uitmap>` (MF=pad naar manifold.js 3.5.4): rest en armen omlaag, 150 en 250 mm. AvatarSample_D (CC0, VRM 0.x) en
  VRM1_Constraint_Twist_Sample (pixiv three-vrm, VRM 1.0): ALLES GOED. Armen omlaag: D 128,5 naar 47,1 mm breed.
- `python3 trimesh-check.py <uitmap>`: alle dichte STL's waterdicht, hoogte binnen 0,4 mm, 1 lichaam bij armen omlaag. Blijven er losse stukken
  over (boven 0,25% van het grootste), dan meldt de pagina "N pieces" en zegt: lijm ze na het printen.
- Armen omlaag (keurder 8 dec, moet 1): VRM 1.0-exports hebben hulpbotten naast de bovenarm onder de schouder (J_Roll, J_Aim); die draaien nu mee.
  draai.mjs controleert dat op schouderhoogte niets verder dan 15% van de hoogte opzij steekt: D en VRM 1.0 nu allebei 17,6 mm bij 150 mm (12%);
  vóór de fix zaten er vinnen tot ongeveer 30 mm. VRM 1.0 armen omlaag: 59,5 naar 44,3 mm breed.
- `ROOT=<dortus> VRM=<avatar.vrm> node pagina.mjs <uitmap>`: echte pagina in Chromium op 1366 en 390, download bewaard, 0 console-fouten, geen zijwaarts scrollen.
- Schermafdrukken in kijken/ zijn van de laatste code (ook _vrm1). Beide voorbeelden kijken naar -Y (tenen aan de voorkant van het bed).
Bekend: kruimels kleiner dan 0,25% van het grootste stuk vallen weg (haarpuntjes); kleding bij de schouder kan iets vouwen bij armen omlaag;
niets geprint (nooit beweren dat het print).
