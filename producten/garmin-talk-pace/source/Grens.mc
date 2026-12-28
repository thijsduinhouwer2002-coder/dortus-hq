import Toybox.Lang;
import Toybox.Math;

// Van rondes [hartslag, procent van je adem in rust] naar een hartslaggrens.
// Lijn met de middelste helling (Theil-Sen), zodat een mislukte ronde de uitslag niet omtrekt.
module Grens {
    // Bij welk deel van je rustadem praten niet meer vanzelf gaat. In Mahmod e.a. (2022) hoort 53% bij 50 en
    // 48% bij 60 procent van de hartslagreserve. Dat 47 de goede grens voor rustig lopen is, is een GOK.
    const KANTELPUNT = 47.0;
    const MIN_SPREIDING = 10;

    function midden(rij as Array<Float>) as Float {
        rij.sort(null);
        var n = rij.size();
        return n % 2 == 1 ? rij[n / 2] : (rij[n / 2 - 1] + rij[n / 2]) / 2;
    }

    // null: nog niet te zeggen. Anders [grens, plusmin, helling, hoogte].
    function bepaal(p as Array<Array<Float> >) as Array<Float>? {
        var n = p.size();
        if (n < 3) { return null; }
        var laag = p[0][0];
        var hoog = p[0][0];
        var h = [] as Array<Float>;
        for (var i = 0; i < n; i++) {
            if (p[i][0] < laag) { laag = p[i][0]; }
            if (p[i][0] > hoog) { hoog = p[i][0]; }
            for (var j = 0; j < i; j++) {
                var dx = p[i][0] - p[j][0];
                if (dx.abs() >= 3) { h.add((p[i][1] - p[j][1]) / dx); }
            }
        }
        if (hoog - laag < MIN_SPREIDING || h.size() == 0) { return null; }
        var helling = midden(h);
        if (helling > -0.15) { return null; }
        var a = [] as Array<Float>;
        for (var i = 0; i < n; i++) { a.add(p[i][1] - helling * p[i][0]); }
        var hoogte = midden(a);
        var rest = [] as Array<Float>;
        for (var i = 0; i < n; i++) { rest.add((p[i][1] - helling * p[i][0] - hoogte).abs()); }
        var g = (KANTELPUNT - hoogte) / helling;
        // Nooit zekerder dan 4 slagen: ook bij een mooie rechte lijn verschilt het per dag en per mens (GOK).
        var pm = 4.0 + 2.2 * midden(rest) / helling.abs() / Math.sqrt(n);
        // Buiten het gemeten stuk weten we het niet: dan houden we de rand aan en zijn we minder zeker.
        if (g > hoog) { pm += g - hoog; g = hoog; }
        if (g < laag) { pm += laag - g; g = laag; }
        if (pm > 15) { pm = 15.0; }
        return [g, pm.toFloat(), helling, hoogte] as Array<Float>;
    }

    // Looptempo (m/s) bij de grens, uit punten [hartslag, procent, snelheid]. null als de afstand niet te
    // vertrouwen is: minder dan drie rondes met afstand, of niet sneller bij een hogere hartslag.
    function tempo(p as Array<Array<Float> >, g as Float) as Float? {
        var q = [] as Array<Array<Float> >;
        for (var i = 0; i < p.size(); i++) {
            if (p[i].size() > 2 && p[i][2] > 1.0) { q.add(p[i]); }
        }
        if (q.size() < 3) { return null; }
        var h = [] as Array<Float>;
        var laag = q[0][2];
        var hoog = q[0][2];
        for (var i = 0; i < q.size(); i++) {
            if (q[i][2] < laag) { laag = q[i][2]; }
            if (q[i][2] > hoog) { hoog = q[i][2]; }
            for (var j = 0; j < i; j++) {
                var dx = q[i][0] - q[j][0];
                if (dx.abs() >= 3) { h.add((q[i][2] - q[j][2]) / dx); }
            }
        }
        if (h.size() == 0) { return null; }
        var helling = midden(h);
        if (helling <= 0) { return null; }
        var a = [] as Array<Float>;
        for (var i = 0; i < q.size(); i++) { a.add(q[i][2] - helling * q[i][0]); }
        var v = midden(a) + helling * g;
        return v < laag ? laag : (v > hoog ? hoog : v);
    }

    // Een losse check tijdens een rustige loop schuift de grens een klein stukje: hooguit 2 slagen per keer,
    // en een check die er meer dan 15 naast zit is eerder een mislukte meting dan een nieuwe conditie.
    function schuif(g as Float, helling as Float, hart as Float, procent as Float) as Float {
        if (helling > -0.15 || hart <= 0) { return g; }
        var d = hart + (KANTELPUNT - procent) / helling - g;
        if (d.abs() > 15) { return g; }
        d = d * 0.25;
        return g + (d > 2 ? 2.0 : (d < -2 ? -2.0 : d));
    }

    function zekerheid(pm as Float) as String {
        return pm <= 6.0 ? "clear result" : (pm <= 10.0 ? "fairly sure" : "rough guess");
    }
}
