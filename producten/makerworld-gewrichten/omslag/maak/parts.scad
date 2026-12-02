// Hulpbestand voor de omslag. Maak eerst gen.scad: de generator zonder de regel "output();"
// (grep -v "^output();" ../../click-joints-generator.scad > gen.scad), render dan per deel met -D part=...
include <gen.scad>
part = "ha";
ang = 0;
tilt = 0;
if (part == "ha") hinge_part_a(W, C, N, HLEN, HLABEL);
if (part == "hb") rotate([0,0,ang]) hinge_part_b(W, C, HLEN);
zb = b_sock_bot(W, C, true);
if (part == "bs") translate([0,0,-zb]) b_socket(W, C, true, true);
if (part == "bb") translate([0,0,-zb]) rotate([tilt,0,0]) b_ball_part(W, C, true);
if (part == "strip") strip(W, "hinge");
