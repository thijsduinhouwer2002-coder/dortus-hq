import Toybox.Lang;
import Toybox.Math;
import Toybox.System;

// Alleen voor schermbeelden (Bouw.DEMO): verzonnen loper. Rondes duren hier 6 seconden in plaats van 2 minuten.
module Demo {
    const HARTEN = [72, 119, 127, 135, 143, 151, 158];
    const ADEMS = [21.0, 14.9, 13.6, 11.9, 10.6, 9.3, 8.2];
    var begin as Number = 0;
    var extra as Number = 0;
    var vorige as Number = 0;

    // De klok loopt gewoon, maar tijdens het lopen twintig keer zo snel.
    function klok() as Number {
        return System.getTimer() + extra;
    }

    function versnel(p as Proef) as Void {
        var nu = System.getTimer();
        if (vorige != 0 && p.fase == Fase.LOOP) { extra += (nu - vorige) * 19; }
        vorige = nu;
        if (p.fase == Fase.THUIS && nu > 7000 && p.ronde == 0) { p.beginTest(); }
        if (p.fase == Fase.STA && p.inFase() > 4000) { p.knop(); }
        if (p.fase == Fase.UITSLAG && p.inFase() > 12000) { p.beginRustig(); }
    }

    function hart(p as Proef) as Number {
        if (p.fase == Fase.RUSTIG) {
            var g = p.grens;
            return (g == null ? 148 : g) + (p.inFase() < 9000 ? -9 : 7) + (p.inFase() / 1000) % 2;
        }
        var i = p.ronde < HARTEN.size() ? p.ronde : HARTEN.size() - 1;
        if (p.fase != Fase.LOOP || i == 0) { return HARTEN[i]; }
        var d = p.inFase().toFloat() / p.rondeDuur() * 1.6;
        if (d > 1) { d = 1.0; }
        return (HARTEN[i - 1] + (HARTEN[i] - HARTEN[i - 1]) * d).toNumber();
    }

    // Zet kunstmatig luidheid en stem klaar; Oor.meet rekent er echt mee.
    function praat(p as Proef) as Void {
        var i = p.ronde < ADEMS.size() ? p.ronde : ADEMS.size() - 1;
        p.oor.wis();
        var tot = 3.0 + ADEMS[i];
        begin = klok();
        for (var t = 0.0; t < tot + 1.6; t += 0.04) {
            var praat = t > 3.0 && t < tot;
            var golf = Math.sin(t * 21).abs();
            p.oor.luid.add((praat ? 48 + 16 * golf : 26 + 3 * golf).toFloat());
            p.oor.stem.add(praat && golf > 0.2 ? 0.9 : 0.2);
        }
        volledig = [p.oor.luid, p.oor.stem] as Array<Array<Float> >;
        p.oor.luid = [] as Array<Float>;
        p.oor.stem = [] as Array<Float>;
    }

    var volledig as Array<Array<Float> > = [] as Array<Array<Float> >;

    function hoor(p as Proef) as Void {
        if (volledig.size() < 2) { return; }
        var n = ((klok() - begin) / 40).toNumber();
        while (p.oor.luid.size() < n && p.oor.luid.size() < volledig[0].size()) {
            var i = p.oor.luid.size();
            p.oor.luid.add(volledig[0][i]);
            p.oor.stem.add(volledig[1][i]);
        }
    }
}
