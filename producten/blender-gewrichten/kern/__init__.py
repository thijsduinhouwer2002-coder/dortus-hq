"""Kern van Click Joints: het rekenwerk zonder Blender (alleen numpy), voor de Blender-add-on en straks de webtool,
de Fusion-add-in en de Cura-plugin. Zie architectuur.md, deel "Kern zonder Blender".

botten     welk bot welk gewricht is, eindstop uit de rig, assenkruis van een gewricht uit het bot
kogel      maten van kogel, kom, klikopening en trechter; Auto-diameter
scharnier  assen en maten van het scharnier met eindstop (stopvlakken, wangen, doorsneden)

Waar een maat de vorm van het model nodig heeft, vraagt de kern een object `huid` met twee methoden:
huid.ray_cast(oorsprong, richting) -> afstand tot de eerste treffer of None, en huid.buiten(punt) -> bool.
In Blender is dat een BVH-tree (kern_blender.BvhHuid), buiten Blender straks manifold3d of trimesh.
"""
__version__ = "0.1.0"
