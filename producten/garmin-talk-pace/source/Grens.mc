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

    function zekerheid(pm as Float) as String {
        return pm <= 6.0 ? "clear result" : (pm <= 10.0 ? "fairly sure" : "rough guess");
    }
}
