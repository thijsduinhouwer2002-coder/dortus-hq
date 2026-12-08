// Click Joints Generator: print-in-place joints for poseable figures
// Ball joints, hinges with a real end stop, and a clearance test strip.
// Made by Dortus. Want these joints cut into your own figure in Blender?
// See Click Joints: https://dortus.com/click-joints/?utm_source=makerworld&utm_medium=generator
// Plain OpenSCAD, no libraries. License: see the model page.

/* [Joint] */
// What to make
joint_type = "hinge"; // [ball:Ball joint, hinge:Hinge with end stop, strip:Clearance test strip with 5 joints, set:Set of 2 ball joints + 2 hinges + test strip]
// Ball diameter (ball joint) or arm width (hinge), in mm
size = 12; // [8:1:30]
// Gap between the moving parts, in mm. Print the test strip first: every printer is different.
clearance = 0.2; // [0.05:0.05:0.6]
// Number of copies (fewer if they do not fit on the plate; a set always has 2 of each)
count = 1; // [1:1:6]

/* [Hinge] */
// The hinge bends from straight (0) up to this angle and stops there
end_angle = 120; // [30:5:150]
// Length of each arm from the pin, in mm (0 = automatic)
arm_length = 0; // [0:1:60]

/* [Ball joint] */
// On: the ball prints inside its socket, one part. Off: two parts that you press together (the socket has four slots so its rim can flex).
print_in_place = true;

/* [Test strip] */
// Joint used on the test strip (0.10 / 0.15 / 0.20 / 0.25 / 0.30 mm)
strip_joint = "hinge"; // [hinge:Hinge with end stop, ball:Ball joint]
// Engrave the clearance on each joint
show_labels = true;
// Extra text on the strip, for example your printer and filament (empty = none)
strip_text = "";

/* [Quality] */
// Smoothness of curves (higher is smoother but slower)
detail = 64; // [32:8:96]

/* [Hidden] */
$fn = detail;
eps = 0.01;
FONT = "Liberation Sans:style=Bold";
STRIP_CLEARANCES = [0.10, 0.15, 0.20, 0.25, 0.30];
EF = 0.25;      // first-layer inset (elephant foot) on every part, in mm
EF_H = 0.3;     // height of that inset
LABEL_DEPTH = 0.6;
MIN_WALL = 1.2; // thinnest wall we allow, in mm
GAP = 4;        // space between parts on the plate
PLATE = 235;    // keep everything inside this square (mm), so it fits a 256 mm bed

W = max(8, min(30, size));
C = max(0.05, min(0.6, clearance));
N = max(30, min(150, end_angle));

function fmt(c) = let(h = round(c * 100)) str(floor(h / 100), ".", floor(h / 10) % 10, h % 10);

// ---------------------------------------------------------------- helpers

// Extrude a 2D shape to height h with a small inset on the first layer,
// so neighbouring parts do not fuse through elephant foot.
module ef_extrude(h) {
    union() {
        translate([0, 0, EF_H]) linear_extrude(h - EF_H) children();
        linear_extrude(EF_H + eps) offset(delta = -EF) children();
    }
}

module label(t, sz) {
    text(t, size = sz, font = FONT, halign = "center", valign = "center");
}

// ---------------------------------------------------------------- hinge
// The hinge lies flat on the bed and bends in the bed plane, around a
// vertical pin. Part A holds the pin (hourglass shape: foot cone, waist,
// cap cone, all 45 degrees so nothing needs support). Part B has the eye
// around the pin. The end stop is the edge of B's arm meeting A's body:
// straight 2D walls, so the stop angle is exact and needs no support.

function h_re(w)   = w / 2;
function h_rp(w)   = max(1.5, 0.2 * w);
function h_zf(w)   = max(1.0, 0.11 * w);
function h_hw(w)   = max(1.2, 0.12 * w);
function h_rcap(w, c) = h_re(w) + 0.3 + max(MIN_WALL, 0.12 * w); // same for every clearance, so a strip has one height
function h_zct(w, c)  = h_zf(w) + h_hw(w) + (h_rcap(w, c) - h_rp(w));
function h_h(w, c)    = h_zct(w, c) + max(MIN_WALL, 0.12 * w);
function h_ra(w)      = h_re(w) + max(2.5, 0.35 * w);
function h_len(w, ln) = ln > 0 ? max(ln, h_ra(w) + 4) : 2.2 * w;

// Pin of part A as an (r, z) outline, before clearance.
function h_pin_pts(w, c) = let(rp = h_rp(w), zf = h_zf(w), hw = h_hw(w),
                               rc = h_rcap(w, c), zct = h_zct(w, c), H = h_h(w, c))
    [[0, 0], [rp + zf, 0], [rp, zf], [rp, zf + hw], [rc, zct], [rc, H - 0.05], [0, H - 0.05]];

module h_pin(w, c) {
    rp = h_rp(w); zf = h_zf(w);
    rotate_extrude() difference() {
        polygon(h_pin_pts(w, c));
        // first-layer inset on the foot
        translate([rp + zf - EF, -1]) square([10, EF_H + 1]);
    }
}

module h_hole(w, c) {
    rp = h_rp(w); zf = h_zf(w); H = h_h(w, c);
    rotate_extrude() intersection() {
        union() {
            offset(delta = c) polygon(h_pin_pts(w, c));
            translate([0, -1]) square([rp + zf + c * 1.42 + EF, EF_H + 1]);
            translate([0, H - 1]) square([h_rcap(w, c) + c, 3]);
        }
        translate([0, -2]) square([4 * w, H + 6]);
    }
}

module h_b2d(w, ln) {
    re = h_re(w);
    hull() { circle(re); translate([0, ln - re]) circle(re); }
}

// Area swept by B's outline when it turns from 0 to a degrees.
module h_sweep(w, ln, a) {
    steps = max(1, ceil(a / 5));
    for (i = [0 : steps - 1])
        hull() {
            rotate(a * i / steps) h_b2d(w, ln);
            rotate(a * (i + 1) / steps) h_b2d(w, ln);
        }
}

// The faces meet at the far end first, so the gap closes after about
// c / s radians. Subtract that so the stop lands on the set angle.
function h_sweep_angle(w, c, n) =
    let(s = sqrt(pow(h_ra(w), 2) - pow(h_re(w) + c, 2)))
    max(5, n - c / s * 180 / PI);

// ln = length of B's arm (sets the sweep), ln_a = length of A's arm (0 = same)
module h_a2d(w, c, n, ln, ln_a = 0) {
    re = h_re(w);
    la = ln_a > 0 ? ln_a : ln;
    difference() {
        union() {
            circle(h_ra(w));
            hull() { circle(re); translate([0, -(la - re)]) circle(re); }
        }
        offset(delta = c) h_sweep(w, ln, h_sweep_angle(w, c, n));
        circle(re + c);
    }
}

module h_label(w, ln, lbl) {
    if (lbl != "")
        translate([0, -(h_ra(w) + (ln - h_ra(w)) / 2), h_h(w, 0) - LABEL_DEPTH])
            linear_extrude(LABEL_DEPTH + 1)
                label(lbl, min(0.28 * w, (ln - h_ra(w)) * 0.55));
}

module hinge_part_a(w, c, n, ln, lbl = "") {
    difference() {
        union() {
            ef_extrude(h_h(w, c)) h_a2d(w, c, n, ln);
            h_pin(w, c);
        }
        h_label(w, ln, lbl);
    }
}

module hinge_part_b(w, c, ln) {
    difference() {
        ef_extrude(h_h(w, c)) h_b2d(w, ln);
        h_hole(w, c);
    }
}

module hinge(w, c, n, ln, lbl = "") {
    hinge_part_a(w, c, n, ln, lbl);
    hinge_part_b(w, c, ln);
}

// ---------------------------------------------------------------- ball joint
// Socket on the bed, ball inside, stem pointing up. The ball has a 45 degree
// cone underneath (teardrop) so it prints without support. The cavity is the
// ball (plus clearance) swept over the tilt range, so the ball turns freely.

function b_r(d)  = d / 2;
function b_rs(d) = max(1.5, 0.4 * b_r(d));          // stem radius
function b_wall(d) = max(1.6, 0.25 * b_r(d));
function b_rso(d, c) = b_r(d) + c + b_wall(d);     // socket outer radius
function b_phi(pip) = pip ? 30 : 25;               // lip height, degrees above the middle
function b_hl(d, c, pip) = (b_r(d) + c) * sin(b_phi(pip));
function b_tilt(d, c, pip) = acos((b_rs(d) + c) / (b_r(d) + c)) - b_phi(pip);
function b_trunc(d, pip) = pip ? 0.5 : 0.414 * b_r(d); // radius of the flat under the cone
function b_bottom(rb, tr) = -(sqrt(2) * rb - tr);  // z of that flat
function b_floor(d) = max(MIN_WALL, 0.15 * b_r(d));
function b_lim_h(d) = max(3, 0.5 * d);

// Ball with its cone, centred at the origin.
module b_ball(rb, tr) {
    zb = b_bottom(rb, tr);
    union() {
        sphere(rb);
        translate([0, 0, zb])
            cylinder(h = -zb - rb / sqrt(2), r1 = tr, r2 = rb / sqrt(2));
    }
}

// Side view of the ball with its cone (both halves), centred at the origin.
module b_ball2d(rb, tr) {
    zb = b_bottom(rb, tr);
    union() {
        circle(rb);
        polygon([[-rb / sqrt(2), -rb / sqrt(2)], [rb / sqrt(2), -rb / sqrt(2)], [tr, zb], [-tr, zb]]);
    }
}

// Cavity: the side view swept over the tilt range, then turned around the
// axis. A solid of revolution is much faster than a 3D hull of spheres.
module b_cavity(d, c, pip) {
    rb = b_r(d) + c;
    tr = b_trunc(d, pip) + c * 0.414;
    t = b_tilt(d, c, pip) + 3;
    steps = 6;
    rotate_extrude() intersection() {
        hull() for (i = [-steps : steps]) rotate(t * i / steps) b_ball2d(rb, tr);
        translate([0, -3 * rb]) square([3 * rb, 6 * rb]);
    }
}

// lowest point of the cavity, relative to the ball centre
function b_cav_low(d, c, pip) = let(rb = b_r(d) + c, tr = b_trunc(d, pip) + c * 0.414)
    -sqrt(pow(b_bottom(rb, tr), 2) + tr * tr);

function b_sock_bot(d, c, pip) = b_cav_low(d, c, pip) - b_floor(d);

module b_socket(d, c, pip, ef = true) {
    rso = b_rso(d, c);
    hl = b_hl(d, c, pip);
    zb = b_sock_bot(d, c, pip);
    rb = b_r(d);
    difference() {
        translate([0, 0, zb]) union() {
            cylinder(h = EF_H + eps, r = ef ? rso - EF : rso);
            translate([0, 0, EF_H]) cylinder(h = hl - zb - EF_H - 0.6, r = rso);
            translate([0, 0, hl - zb - 0.6 - eps]) cylinder(h = 0.6 + eps, r1 = rso, r2 = rso - 0.6);
        }
        b_cavity(d, c, pip);
        // two-part socket: four slits so the lip can flex when you push the ball in
        if (!pip)
            for (a = [0, 90]) rotate(a)
                translate([-(rso + 1), -0.4, -0.2 * rb]) cube([2 * rso + 2, 0.8, rb + 10]);
    }
    // The tip of the ball starts in the air. Right under it the floor sits
    // one layer (0.2 mm) lower, like the top of a support, so the first
    // layer has something to land on. With the default clearance the cavity
    // floor already sits there; with a bigger clearance a short post fills
    // the gap. No ball point ever reaches that deep, whatever the tilt.
    if (pip && c > 0.2) {
        tip = b_bottom(rb, b_trunc(d, true));
        translate([0, 0, zb + 0.5])
            cylinder(h = tip - 0.2 - zb - 0.5, r = b_trunc(d, true) + 0.6);
    }
}

// Stem height where the cone flares out to the limb, so the limb clears
// the socket top at full tilt.
function b_zf(d, c, pip) = let(t = b_tilt(d, c, pip) + 3, hl = b_hl(d, c, pip),
                               rso = b_rso(d, c), rs = b_rs(d), g = 0.6)
    max((hl + g + rs * sin(t)) / cos(t), (hl + g + rso * sin(t)) / cos(t) - (rso - rs));

module b_ball_part(d, c, pip) {
    rb = b_r(d); rs = b_rs(d); rso = b_rso(d, c);
    zf = b_zf(d, c, pip);
    union() {
        b_ball(rb, b_trunc(d, pip));
        cylinder(h = zf + eps, r = rs);
        translate([0, 0, zf]) cylinder(h = rso - rs, r1 = rs, r2 = rso);
        translate([0, 0, zf + rso - rs - eps]) cylinder(h = b_lim_h(d) - 0.6, r = rso);
        translate([0, 0, zf + rso - rs + b_lim_h(d) - 0.6 - 2 * eps])
            cylinder(h = 0.6, r1 = rso, r2 = rso - 0.6);
    }
}

// Ball joint, placed with its bottom on z = 0.
module ball_joint(d, c, pip, ef = true) {
    zb = b_sock_bot(d, c, pip);
    if (pip) {
        translate([0, 0, -zb]) { b_socket(d, c, true, ef); b_ball_part(d, c, true); }
    } else {
        translate([0, 0, -zb]) b_socket(d, c, false);
        // ball part stands on the flat under its cone
        translate([2 * b_rso(d, c) + GAP, 0, -b_bottom(b_r(d), b_trunc(d, false))])
            b_ball_part(d, c, false);
    }
}

function ball_fp(d, c, pip) = [pip ? 2 * b_rso(d, c) : 4 * b_rso(d, c) + GAP, 2 * b_rso(d, c)];

// ---------------------------------------------------------------- test strip

function s_w(w) = min(w, 16);   // keep the strip on the plate
function s_len(w) = h_ra(s_w(w)) + 0.9 * s_w(w);   // B arm: long enough to grip
function s_len_a(w) = h_ra(s_w(w)) + 1;            // A arm: short, it joins the bar
function s_pitch_h(w) = s_len(w) + h_ra(s_w(w)) + 3; // a bent B arm must not reach the next joint
function s_back(w) = show_labels ? max(8, 0.5 * s_w(w)) : 5; // depth of the bar that joins the A parts
function s_text_h(w) = strip_text == "" ? 0 : 7;
S_ANGLE = min(N, 120);  // the strip tests clearance; past 120 a bent arm would cut through the bar

module strip_hinge(w) {
    sw = s_w(w); ln = s_len(w); la = s_len_a(w); p = s_pitch_h(w); bb = s_back(w);
    H = h_h(sw, 0);   // the same for every clearance
    n = len(STRIP_CLEARANCES);
    th = s_text_h(w);
    y0 = -la + 1;     // top edge of the bar
    // all A parts and the bar that joins them, as one piece
    difference() {
        union() {
            ef_extrude(H) union() {
                for (i = [0 : n - 1])
                    translate([i * p, 0]) h_a2d(sw, STRIP_CLEARANCES[i], S_ANGLE, ln, la);
                // the bar must stay out of the way of every B arm
                difference() {
                    translate([-h_ra(sw), y0 - bb - th]) square([(n - 1) * p + 2 * h_ra(sw), bb + th]);
                    for (i = [0 : n - 1]) {
                        c = STRIP_CLEARANCES[i];
                        translate([i * p, 0]) offset(delta = c) h_sweep(sw, ln, h_sweep_angle(sw, c, S_ANGLE));
                        translate([i * p, 0]) circle(h_re(sw) + c);
                    }
                }
            }
            for (i = [0 : n - 1]) translate([i * p, 0, 0]) h_pin(sw, STRIP_CLEARANCES[i]);
        }
        if (show_labels)
            for (i = [0 : n - 1])
                translate([i * p, y0 - bb / 2, H - LABEL_DEPTH])
                    linear_extrude(LABEL_DEPTH + 1) label(fmt(STRIP_CLEARANCES[i]), min(5, 0.6 * bb));
        if (strip_text != "")
            translate([((n - 1) * p) / 2, y0 - bb - th / 2, H - LABEL_DEPTH])
                linear_extrude(LABEL_DEPTH + 1) label(strip_text, 4.5);
    }
    for (i = [0 : n - 1]) translate([i * p, 0, 0]) hinge_part_b(sw, STRIP_CLEARANCES[i], ln);
}

function s_pitch_b(w) = 2 * b_rso(w, 0.3) + 3;

module strip_ball(w) {
    n = len(STRIP_CLEARANCES);
    p = s_pitch_b(w);
    rso = b_rso(w, 0.3);
    lab = show_labels ? 7 : 0;
    plate_t = 1.6;
    // joints
    for (i = [0 : n - 1]) {
        c = STRIP_CLEARANCES[i];
        translate([i * p, 0, 0]) ball_joint(w, c, true, false);
    }
    // base plate with the labels in front of each socket
    difference() {
        translate([-rso - 2, -rso - lab - s_text_h(w), 0])
            ef_extrude(plate_t) square([(n - 1) * p + 2 * rso + 4, 2 * rso + 2 + lab + s_text_h(w)]);
        // the sockets have their own floor; keep the plate out of the cavities
        for (i = [0 : n - 1]) translate([i * p, 0, -1]) cylinder(h = plate_t + 2, r = rso - 1);
        for (i = [0 : n - 1]) {
            c = STRIP_CLEARANCES[i];
            if (show_labels)
                translate([i * p, -rso - lab / 2, plate_t - LABEL_DEPTH])
                    linear_extrude(LABEL_DEPTH + 1) label(fmt(c), 4);
        }
        if (strip_text != "")
            translate([((n - 1) * p) / 2, -rso - lab - s_text_h(w) / 2, plate_t - LABEL_DEPTH])
                linear_extrude(LABEL_DEPTH + 1) label(strip_text, 4.5);
    }
}

module strip(w, kind) {
    if (kind == "ball") strip_ball(w); else strip_hinge(w);
}

function strip_fp(w, kind) = kind == "ball"
    ? [4 * s_pitch_b(w) + 2 * b_rso(w, 0.3) + 4, 2 * b_rso(w, 0.3) + 2 + (show_labels ? 7 : 0) + s_text_h(w)]
    : [4 * s_pitch_h(w) + 2 * h_ra(s_w(w)), s_len(w) + s_len_a(w) - 1 + s_back(w) + s_text_h(w)];

// ---------------------------------------------------------------- layout

function hinge_fp(w, ln) = [2 * h_ra(w), 2 * ln];

// Grid of n copies: size with a given number of columns, the column count that
// fits on the plate (or 0), and the most copies (up to n) that fit.
function grid_size(n, fp, cols) = let(rows = ceil(n / cols))
    [cols * fp[0] + (cols - 1) * GAP, rows * fp[1] + (rows - 1) * GAP];
function grid_ok(n, fp, cols) = grid_size(n, fp, cols)[0] <= PLATE && grid_size(n, fp, cols)[1] <= PLATE;
function grid_cols(n, fp) = let(ok = [for (k = [ceil(sqrt(n)) : n]) if (grid_ok(n, fp, k)) k,
                                      for (k = [1 : n]) if (grid_ok(n, fp, k)) k])
    len(ok) > 0 ? ok[0] : 0;
function grid_fit(n, fp) = n <= 1 ? 1 : grid_cols(n, fp) > 0 ? n : grid_fit(n - 1, fp);

// Place children(0) n times in a grid; fp = footprint [x, y], centred on the origin.
module grid(n, fp) {
    cols = max(1, grid_cols(n, fp) > 0 ? grid_cols(n, fp) : ceil(sqrt(n)));
    for (i = [0 : n - 1])
        translate([(i % cols) * (fp[0] + GAP), -floor(i / cols) * (fp[1] + GAP), 0]) children(0);
}

// centre of a single ball joint footprint
module ball_centred(d, c, pip) {
    translate([pip ? 0 : -(b_rso(d, c) + GAP / 2), 0, 0]) ball_joint(d, c, pip);
}

HLEN = h_len(W, arm_length);
HLABEL = show_labels ? fmt(C) : "";
COUNT = max(1, min(6, count));
N_BALL = grid_fit(COUNT, ball_fp(W, C, print_in_place));
N_HINGE = grid_fit(COUNT, hinge_fp(W, HLEN));

module output() {
    if (joint_type == "ball") {
        grid(N_BALL, ball_fp(W, C, print_in_place)) ball_centred(W, C, print_in_place);
    } else if (joint_type == "hinge") {
        grid(N_HINGE, hinge_fp(W, HLEN)) hinge(W, C, N, HLEN, HLABEL);
    } else if (joint_type == "strip") {
        strip(W, strip_joint);
    } else {
        // set: two ball joints, two hinges and one test strip
        n = 2;
        bfp = ball_fp(W, C, print_in_place);
        hfp = hinge_fp(W, HLEN);
        sfp = strip_fp(W, strip_joint);
        cols_b = ceil(sqrt(n));
        rows_b = ceil(n / cols_b);
        // hinges on the left, ball joints to their right, strip below
        grid(n, hfp) hinge(W, C, N, HLEN, HLABEL);
        translate([cols_b * (hfp[0] + GAP) - hfp[0] / 2 + bfp[0] / 2, 0, 0])
            grid(n, bfp) ball_centred(W, C, print_in_place);
        rows_h = ceil(n / cols_b);
        sy = -(rows_h - 1) * (hfp[1] + GAP) - hfp[1] / 2 - GAP - (strip_joint == "ball" ? b_rso(W, 0.3) : s_len(W));
        translate([-hfp[0] / 2 + (strip_joint == "ball" ? b_rso(W, 0.3) : h_ra(s_w(W))), sy, 0])
            strip(W, strip_joint);
    }
}

output();

// Report in the console, handy when you tweak the numbers.
if (joint_type == "hinge" || joint_type == "set")
    echo(str("Hinge: arm width ", W, " mm, thickness ", h_h(W, C), " mm, bends 0 to ", N,
             " degrees, clearance ", fmt(C), " mm"));
if (joint_type == "ball" || joint_type == "set")
    echo(str("Ball joint: ball ", W, " mm, tilts about ", round(b_tilt(W, C, print_in_place)),
             " degrees each way and turns all the way round, clearance ", fmt(C), " mm"));
if (joint_type == "ball" && N_BALL < COUNT)
    echo(str("Only ", N_BALL, " ball joints fit on the plate at this size."));
if (joint_type == "hinge" && N_HINGE < COUNT)
    echo(str("Only ", N_HINGE, " hinges fit on the plate at this size."));
if ((joint_type == "strip" || joint_type == "set") && size > 16 && strip_joint == "hinge")
    echo("Test strip: joints are capped at 16 mm wide so the strip fits on the plate.");
if ((joint_type == "strip" || joint_type == "set") && strip_joint == "hinge" && N > 120)
    echo("Test strip: hinges on the strip stop at 120 degrees.");
