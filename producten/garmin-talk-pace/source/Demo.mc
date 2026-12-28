import Toybox.Lang;
import Toybox.Math;
import Toybox.System;

// Alleen voor schermbeelden (Bouw.DEMO): verzonnen loper. Rondes duren hier 6 seconden in plaats van 2 minuten,
// en alles behalve de eerste telling en de uitslag gaat drie keer zo snel.
module Demo {
    const HARTEN = [72, 119, 127, 135, 143, 151, 158];
    const ADEMS = [21.0, 14.9, 13.6, 11.9, 10.6, 9.3, 8.2];
    var begin as Number = 0;
    var extra as Number = 0;
    var vorige as Number = 0;
    var start as Number = 0;
    var volledig as Array<Array<Float> > = [] as Array<Array<Float> >;

    // De klok loopt gewoon, maar tijdens het lopen twintig keer zo snel.
    function klok() as Number {
        return System.getTimer() + extra;
    }

    function versnel(p as Proef) as Void {
        var nu = System.getTimer();
        if (start == 0) { start = nu; }
        var snel = p.fase == Fase.LOOP ? 19 : (p.ronde > 0 && p.fase != Fase.UITSLAG && p.fase != Fase.THUIS ? 2 : 0);
        if (vorige != 0) { extra += (nu - vorige) * snel; }
        vorige = nu;
        if (p.fase == Fase.THUIS && nu - start > 6000 && p.ronde == 0) { p.beginTest(); }
        if (p.fase == Fase.STA && p.inFase() > 4000) { p.knop(); }
        if (p.fase == Fase.UITSLAG && p.inFase() > 12000) { p.beginRustig(); }
        if (p.fase == Fase.RUSTIG && p.inFase() > 45000) { p.terugNaarThuis(false); }
    }

    function hart(p as Proef) as Number {
        if (p.fase == Fase.RUSTIG) {
            var g = p.grens;
            return (g == null ? 148 : g) + (p.inFase() < 15000 ? -9 : 7) + (p.inFase() / 1000) % 2;
        }
        var i = p.ronde < HARTEN.size() ? p.ronde : HARTEN.size() - 1;
        if (p.fase != Fase.LOOP || i == 0) { return HARTEN[i]; }
        var d = p.inFase().toFloat() / p.rondeDuur() * 1.6;
        if (d > 1) { d = 1.0; }
        return (HARTEN[i - 1] + (HARTEN[i] - HARTEN[i - 1]) * d).toNumber();
    }

    var afstand as Float = 0.0;
    var vorigeMeting as Number = 0;

    // Per ronde een vast tempo. De klok loopt hier versneld, dus we rekenen met de echte tijd ertussen.
    function meters(p as Proef) as Float {
        var i = p.ronde < HARTEN.size() ? p.ronde : HARTEN.size() - 1;
        var nu = klok();
        var dt = (nu - vorigeMeting) / 1000.0;
        vorigeMeting = nu;
        afstand += (2.0 + (HARTEN[i] - 110) * 0.0165) * dt;
        return afstand.toFloat();
    }

    // Zet kunstmatig luidheid en stem klaar; Oor.meet rekent er echt mee.
    function praat(p as Proef) as Void {
        var i = p.ronde < ADEMS.size() ? p.ronde : ADEMS.size() - 1;
        p.oor.wis();
        var tot = 4.6 + ADEMS[i];
        begin = klok();
        for (var t = 0.0; t < tot + 1.6; t += 0.04) {
            var praat = t > 4.6 && t < tot;
            // Lettergrepen: ongeveer vier per seconde, niet allemaal even hard.
            var k = (t / 0.24).toNumber();
            var golf = Math.sin(t / 0.24 * Math.PI).abs() * (0.55 + 0.45 * ((k * 37) % 11) / 10.0);
            p.oor.luid.add((praat ? 38 + 28 * golf : 22 + 3 * golf).toFloat());
            p.oor.stem.add(praat && golf > 0.15 ? 0.9 : 0.2);
        }
        volledig = [p.oor.luid, p.oor.stem] as Array<Array<Float> >;
        p.oor.luid = [] as Array<Float>;
        p.oor.stem = [] as Array<Float>;
    }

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
