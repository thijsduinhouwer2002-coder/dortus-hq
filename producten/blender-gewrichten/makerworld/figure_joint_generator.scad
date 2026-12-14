// Figure Joint Generator by Dortus (makers of Click Joints Pro for Blender)
// Ball joint and hinge with end stop for printed figures, plus a fit test strip.
// Print the test strip first: every printer is different.
// Same joint logic as the Click Joints Pro add-on: socket opening 0.98 x ball diameter,
// neck sized for the chosen swing, side bumps that sit in dimples on the hinge.
// Plain OpenSCAD (2021.01 or newer), no libraries. License: CC BY 4.0.

/* [What to make] */
// Part to generate
part = "ball"; // [ball:Ball joint (2 parts), hinge:Hinge with end stop (2 parts), test_ball:Fit test strip ball joints (5 clearances), test_hinge:Fit test strip hinges (5 clearances)]
// Gap between the parts in mm. Use the value from your test strip.
clearance = 0.20; // [0.10:0.05:0.40]

/* [Ball joint] */
// Ball diameter in mm
ball_diameter = 10; // [6:1:20]
// How far the joint can tilt from straight, in degrees
ball_swing = 30; // [20:Stiff 20, 25:Medium 25, 30:Loose 30]

/* [Hinge] */
// Bend angle where the end stop hits, in degrees
hinge_angle = 135; // [90:5:150]
// Thickness of the square hinge bars in mm
hinge_bar = 14; // [8:1:20]
// Length of each hinge bar in mm
hinge_length = 30; // [20:1:60]

/* [Labels] */
// Engrave the clearance on every part
engrave_numbers = true;

/* [Hidden] */
$fn = (part == "test_ball" || part == "test_hinge") ? 48 : 64;  // lighter for the strips
TEST_CLEARANCES = [0.10, 0.15, 0.20, 0.25, 0.30];
FONT = "Liberation Sans:style=Bold";
ENGRAVE = 0.6;
GAP = 6;         // space between parts on the plate
assembled = false; // true: parts in working position (for checking only)
pose = 0;          // turn part B by this many degrees (only with assembled = true)
only = "both";     // "a" or "b": one part only (only with assembled = true)

function label(s) = str(floor(s + 0.0001), ".", floor(s * 100 + 0.5) % 100 < 10 ? "0" : "",
                        floor(s * 100 + 0.5) % 100);

// ---------- Ball joint (sizes as in Click Joints Pro, maat.py) ----------
OPENING = 0.98;      // socket opening = 0.98 x ball diameter (was 0.85: too tight in PLA)
MARGE_STAND = 0.5;   // degrees: neck touches the rim just past the chosen swing
MARGE_HOEK = 3.0;    // funnel opens 3 degrees wider than the swing limit

function b_r(d) = d / 2;
function b_rk(d, s) = b_r(d) + s;
function b_open(d) = OPENING * b_r(d);
function b_lip(d, s) = sqrt(max(pow(b_rk(d, s), 2) - pow(b_open(d), 2), 0));
function b_neck(d, s, t) = b_rk(d, s) * cos(t + MARGE_STAND + atan2(b_lip(d, s), b_open(d)));
function b_limit(d, s, t) = acos(min(b_neck(d, s, t) / b_rk(d, s), 1)) - atan2(b_lip(d, s), b_open(d));
function b_wall(d) = max(1.6, 0.3 * b_r(d));
function b_outer(d, s) = b_rk(d, s) + b_wall(d);
function b_top(d, s) = b_lip(d, s) + 0.25 * b_r(d);          // socket rim above the cavity centre
function b_floor(d) = max(1.2, 0.15 * b_r(d));
function b_base_r(d) = max(1.5 * b_r(d), 10);
BASE_H = 3;
// neck long enough that the socket rim clears the base at the swing limit
function b_neck_len(d, s, t) = b_top(d, s) * cos(b_limit(d, s, t)) + b_outer(d, s) * sin(b_limit(d, s, t)) + 1;
function b_centre_a(d, s, t) = BASE_H + b_neck_len(d, s, t);
function b_centre_b(d, s) = b_floor(d) + b_rk(d, s);

module text_cut(s, size, mirror_it = false) {
    if (engrave_numbers)
        linear_extrude(ENGRAVE + 0.01)
            mirror([mirror_it ? 1 : 0, 0, 0])
                text(label(s), size = size, font = FONT, halign = "center", valign = "center");
}

module ball_part(d, s, t) {
    r = b_r(d);
    cz = b_centre_a(d, s, t);
    br = b_base_r(d);
    n = b_neck(d, s, t);
    difference() {
        union() {
            cylinder(r = br, h = BASE_H);
            translate([0, 0, BASE_H - 0.01]) cylinder(r = n, h = cz - BASE_H + 0.01);
            translate([0, 0, cz]) rotate([90, 0, 0]) sphere(r = r);
        }
        translate([0, (n + br) / 2, BASE_H - ENGRAVE]) text_cut(s, min(3.6, (br - n) * 0.7));
    }
}

module socket_part(d, s, t) {
    r = b_r(d);
    rk = b_rk(d, s);
    cz = b_centre_b(d, s);
    ro = b_outer(d, s);
    lip = b_lip(d, s);
    top = cz + b_top(d, s);
    funnel = b_limit(d, s, t) + MARGE_HOEK;
    op = b_open(d);
    // funnel: cone with radius op at the lip, opening outward; starts at the cavity centre
    difference() {
        cylinder(r = ro, h = top);
        translate([0, 0, cz]) rotate([90, 0, 0]) sphere(r = rk);
        translate([0, 0, cz])
            cylinder(r1 = op - lip * tan(funnel), r2 = op + (top - cz - lip + 0.01) * tan(funnel),
                     h = top - cz + 0.01);
        translate([0, 0, -0.01]) text_cut(s, min(3.6, ro * 0.5), true);
    }
}

module ball_pair(s) {
    d = ball_diameter;
    t = ball_swing;
    if (assembled) {
        cz = b_centre_a(d, s, t);
        if (only != "b") ball_part(d, s, t);
        if (only != "a") translate([0, 0, cz]) rotate([pose, 0, 0]) rotate([180, 0, 0])
            translate([0, 0, -b_centre_b(d, s)]) socket_part(d, s, t);
    } else {
        ball_part(d, s, t);
        translate([b_base_r(d) + GAP + b_outer(d, s), 0, 0]) socket_part(d, s, t);
    }
}

// ---------- Hinge (logic of Click Joints Pro, scharnier_vorm.py and scharnier_neus.py) ----------
// Frame: X = hinge axis, Y = side the joint bends to, Z = along the bars (A below, B above).
// The pivot sits ACHTER x thickness behind the bar centre. Behind the pivot the parts meet at z = +-s/2,
// in front a wedge: stop faces at +a and -a, so the stop hits at 2a + s/r = the chosen angle.
// Middle third: the tongue of B with a knuckle and two bumps; outer thirds: the cheeks of A
// with dimples, freed by a thin saw slot so they can flex.
ACHTER = 0.15;
KNOKKEL = 0.35;
WANG = 0.20;
H_MM = 0.25;     // bump depth past the clearance
REK_MAX = 0.03;  // max strain of the cheek when it flexes
BASIS = 0.68;    // bump base radius = 0.68 x knuckle radius
ZAAG = 0.65;     // saw slot bottom at 0.65 x bar thickness below the axis

function h_w() = hinge_bar / 2;
function h_e() = ACHTER * hinge_bar;
function h_back() = -h_w() + h_e();       // back face (y), pivot at y = 0
function h_front() = h_w() + h_e();
function h_R() = KNOKKEL * h_w();
function h_Rn(s) = h_R() + s + WANG * h_w();
function h_tw() = h_w() / 3;
// the stop touches at the far edge of the stop face, at distance h_face from the axis (as in Pro: vlak_lengte)
function h_face(a) = min(h_front() / cos(a), hinge_length / sin(a));
function h_a(s) = (hinge_angle - (s / h_face(hinge_angle / 2)) * 180 / PI) / 2;
function h_L() = ZAAG * hinge_bar;
function h_t(s) = h_w() - h_tw() - s;
function h_k(s) = min(H_MM, REK_MAX * h_L() * h_L() / (1.5 * h_t(s)));
function h_cap_r(s) = (pow(BASIS * h_R(), 2) + pow(s + h_k(s), 2)) / (2 * (s + h_k(s)));
function h_cap_c(s) = h_tw() + s + h_k(s) - h_cap_r(s);   // x of the bump sphere centre

module h_slab(x0, x1) {    // 3D from a 2D profile in (y, z), x between x0 and x1
    translate([x0, 0, 0]) rotate([90, 0, 90]) linear_extrude(x1 - x0) children();
}
module h_box2d(z0, z1) { translate([h_back(), z0]) square([hinge_bar, z1 - z0]); }

module h_profile_a(s) {
    a = h_a(s);
    L = hinge_length;
    intersection() {
        h_box2d(-L, 0);
        union() {
            translate([h_back(), -L]) square([-h_back(), L - s / 2]);
            polygon([[0, -L - 1], [h_front() + 1, -L - 1],
                     [h_front() + 1, (-s / 2 - (h_front() + 1) * sin(a)) / cos(a)],
                     [0, (-s / 2) / cos(a)]]);
        }
    }
}
module h_profile_b(s) {
    a = h_a(s);
    L = hinge_length;
    intersection() {
        h_box2d(0, L);
        union() {
            translate([h_back(), s / 2]) square([-h_back(), L - s / 2]);
            polygon([[0, (s / 2) / cos(a)], [h_front() + 1, (s / 2 + (h_front() + 1) * sin(a)) / cos(a)],
                     [h_front() + 1, L + 1], [0, L + 1]]);
        }
    }
}
module h_axis_cyl(r, x0, x1) { translate([x0, 0, 0]) rotate([0, 90, 0]) cylinder(r = r, h = x1 - x0); }

module hinge_a(s) {   // working position
    w = h_w();
    tw = h_tw();
    difference() {
        union() {
            h_slab(-w, w) h_profile_a(s);
            for (m = [0, 1]) mirror([m, 0, 0]) h_axis_cyl(h_Rn(s) - s / 2, tw + s, w);
        }
        h_axis_cyl(h_R() + s, -tw - s - 0.01, tw + s + 0.01);
        for (m = [0, 1]) mirror([m, 0, 0]) {
            // dimple: sphere around the bump with clearance s
            intersection() {
                translate([h_cap_c(s), 0, 0]) sphere(r = h_cap_r(s) + s, $fn = 48);
                translate([tw, -w * 2, -w * 2]) cube([w, w * 4, w * 4]);
            }
            // saw slot so the cheek can flex
            translate([tw - 0.1 * s, h_back() - 1, -h_L()]) cube([1.05 * s, hinge_bar + 2, h_L() + w]);
        }
        translate([w - ENGRAVE, (h_back() + h_front()) / 2, -hinge_length * 0.62]) rotate([90, 0, 90])
            text_cut(s, min(3.6, hinge_bar * 0.3));
    }
}

module hinge_b(s) {   // working position
    w = h_w();
    tw = h_tw();
    difference() {
        union() {
            h_slab(-w, w) h_profile_b(s);
            h_axis_cyl(h_R(), -tw, tw);
            for (m = [0, 1]) mirror([m, 0, 0])
                intersection() {   // bump on the tongue side
                    translate([h_cap_c(s), 0, 0]) sphere(r = h_cap_r(s), $fn = 48);
                    translate([tw - 0.01, -w, -w]) cube([w, w * 2, w * 2]);
                }
        }
        for (m = [0, 1]) mirror([m, 0, 0]) h_axis_cyl(h_Rn(s) + s / 2, tw, w + 1);
        translate([w - ENGRAVE, (h_back() + h_front()) / 2, hinge_length * 0.62]) rotate([90, 0, 90])
            text_cut(s, min(3.6, hinge_bar * 0.3));
    }
}

module hinge_pair(s) {
    w = h_w();
    if (assembled) {
        if (only != "b") hinge_a(s);
        if (only != "a") rotate([-pose, 0, 0]) hinge_b(s);   // positive pose bends B towards +Y
    } else {
        // both stand on the far end of their bar, joint up: prints without support
        translate([0, 0, hinge_length]) hinge_a(s);
        translate([hinge_bar + GAP, 0, hinge_length]) rotate([180, 0, 0]) hinge_b(s);
    }
}

// ---------- Plate ----------
module pair(s) { if (part == "ball" || part == "test_ball") ball_pair(s); else hinge_pair(s); }

function pitch() = (part == "test_ball")
    ? max(2 * b_base_r(ball_diameter), 2 * b_outer(ball_diameter, 0.3)) + GAP
    : hinge_bar + GAP + 6;

if (part == "ball" || part == "hinge") {
    pair(clearance);
} else {
    for (i = [0 : len(TEST_CLEARANCES) - 1])
        translate([0, i * pitch(), 0]) pair(TEST_CLEARANCES[i]);
}
