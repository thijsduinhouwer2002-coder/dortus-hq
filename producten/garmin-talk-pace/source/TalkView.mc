import Toybox.Graphics;
import Toybox.Lang;
import Toybox.Math;
import Toybox.System;
import Toybox.Timer;
import Toybox.WatchUi;

class TalkView extends WatchUi.View {
    var p as Proef;
    var klok as Timer.Timer?;
    var knopnaam as String = "START";
    var grafiek as Boolean = false;
    hidden var teller as Number = 0;
    hidden var verborgen as Boolean = false;

    function initialize(proef as Proef) {
        View.initialize();
        p = proef;
    }

    function onLayout(dc as Graphics.Dc) as Void {
        Stijl.laad();
        var i = System.getDeviceSettings().inputButtons;
        if ((i & System.BUTTON_INPUT_SELECT) == 0) { knopnaam = "TAP"; }
        if (Bouw.LUISTERPROEF) { p.mic.start(); }
    }

    function onShow() as Void {
        verborgen = false;
        p.hervat();
        if (klok != null) { return; }
        var k = new Timer.Timer();
        k.start(method(:opTik), 100, true);
        klok = k;
    }

    function onHide() as Void {
        // De klok loopt door, zodat de bewaking van je hartslag niet stopt als het menu open staat.
        verborgen = true;
        // Gaat ons scherm weg, dan gaat de microfoon uit, ook als dat niet door ons menu komt.
        p.pauzeer();
    }

    function opTik() as Void {
        teller++;
        if (Bouw.LUISTERPROEF) { luisterproef(); return; }
        if (Bouw.DEMO) { Demo.versnel(p); Demo.hoor(p); grafiek = p.fase == Fase.UITSLAG && p.inFase() > 6000; }
        if (verborgen) {
            if (p.fase == Fase.RUSTIG) { p.tik(); }
            return;
        }
        p.tik();
        // Alleen het tellen beweegt vloeiend; de rest een keer per seconde, dat spaart de batterij.
        if (p.fase == Fase.TEL || p.fase == Fase.ADEM || teller % 10 == 0) { WatchUi.requestUpdate(); }
    }

    hidden function luisterproef() as Void {
        // Eerst snel uit en weer aan, zoals wanneer iemand het menu opent vlak na "Breathe in".
        if (teller == 3) { p.mic.stop(); }
        if (teller == 6) { p.mic.start(); System.println("LUISTER start " + p.mic.aan); }
        if (teller == 166) {
            p.mic.stop();
            var m = p.oor.meet();
            System.println("LUISTER bytes=" + p.mic.bytes + " blokken=" + p.oor.luid.size() + " fout=" + p.mic.fout
                + (m == null ? " niets" : " begin=" + m[0].format("%.2f") + " einde=" + m[1].format("%.2f") + " klaar=" + m[2]));
        }
    }

    function onUpdate(dc as Graphics.Dc) as Void {
        dc.setColor(Graphics.COLOR_BLACK, Graphics.COLOR_BLACK);
        dc.clear();
        dc.setAntiAlias(true);
        var wit = Graphics.COLOR_WHITE;
        var acc = Stijl.accent();
        var f = p.fase;
        if (f == Fase.THUIS) {
            var g = p.grens;
            if (g == null) {
                Stijl.ring(dc, 0.0);
                Stijl.regel(dc, Stijl.groot, 0.29, "Run easy.", wit);
                Stijl.regel(dc, Stijl.groot, 0.44, "For real.", acc);
                Stijl.regel(dc, Stijl.klein, 0.59, "one test run first,", Stijl.GRIJS);
                Stijl.regel(dc, Stijl.klein, 0.67, "then it guides you", Stijl.GRIJS);
                Stijl.regel(dc, Stijl.midden, 0.82, knopnaam, acc);
            } else {
                // De test is al gedaan: hier begint een gewone loop.
                tekenPace(dc);
                Stijl.regel(dc, Stijl.klein, 0.84, knopnaam + " = run", Stijl.GRIJS);
            }
        } else if (f == Fase.STA) {
            Stijl.ring(dc, 0.0);
            Stijl.regel(dc, Stijl.klein, 0.18, "stand still and say", Stijl.GRIJS);
            zin(dc, 0.34);
            Stijl.regel(dc, Stijl.klein, 0.62, "again and again", Stijl.GRIJS);
            Stijl.regel(dc, Stijl.klein, 0.70, "in one breath", Stijl.GRIJS);
            Stijl.regel(dc, Stijl.midden, 0.83, knopnaam, acc);
        } else if (f == Fase.ADEM) {
            // De ring vult zich met je longen mee.
            Stijl.ring(dc, p.inFase().toFloat() / p.ADEM_MS);
            Stijl.regel(dc, Stijl.groot, 0.42, "Breathe in", wit);
            Stijl.regel(dc, Stijl.klein, 0.60, "watch near your mouth", Stijl.GRIJS);
        } else if (f == Fase.TEL) {
            tekenTellen(dc);
        } else if (f == Fase.KORT) {
            Stijl.ring(dc, 0.0);
            Stijl.regel(dc, Stijl.groot, 0.30, p.duur > 0 ? "Too short" : (p.mic.fout ? "No mic" : "Not heard"), wit);
            Stijl.regel(dc, Stijl.klein, 0.46, p.duur > 0 ? "fill your lungs first" : "press " + knopnaam, Stijl.GRIJS);
            Stijl.regel(dc, Stijl.klein, 0.55, p.duur > 0 ? "and keep talking" : "when you need air", Stijl.GRIJS);
            Stijl.regel(dc, Stijl.midden, 0.73, knopnaam, acc);
        } else if (f == Fase.SCORE) {
            tekenScore(dc);
        } else if (f == Fase.LOOP) {
            var d = p.inFase().toFloat() / p.rondeDuur();
            Stijl.ring(dc, d);
            // De opdracht groot: tijdens de test telt wat je moet doen, niet je hartslag.
            Stijl.regel(dc, Stijl.klein, 0.20, "test round " + p.ronde, Stijl.GRIJS);
            Stijl.regel(dc, Stijl.groot, 0.38, "Run", wit);
            Stijl.regel(dc, Stijl.groot, 0.53, p.ronde == 1 ? "very easy" : "a bit faster", wit);
            if (p.hart == null) {
                Stijl.regel(dc, Stijl.klein, 0.70, "no heart rate yet,", acc);
                Stijl.regel(dc, Stijl.klein, 0.78, "tighten your strap", acc);
            } else {
                Stijl.hartregel(dc, 0.74, hartTekst(), acc);
            }
        } else if (f == Fase.UITSLAG) {
            if (p.uitslag == null) {
                Stijl.ring(dc, 0.0);
                Stijl.regel(dc, Stijl.groot, 0.32, "No clear", wit);
                Stijl.regel(dc, Stijl.groot, 0.47, "answer yet", wit);
                Stijl.regel(dc, Stijl.klein, 0.64, "speed up more", Stijl.GRIJS);
                Stijl.regel(dc, Stijl.klein, 0.73, "each round", Stijl.GRIJS);
            } else if (grafiek) {
                tekenGrafiek(dc);
            } else {
                tekenPace(dc);
            }
        } else if (f == Fase.RUSTIG) {
            tekenRustig(dc);
        }
    }

    hidden function hartTekst() as String {
        var h = p.hart;
        return h == null ? "--" : h.toString();
    }

    hidden function zin(dc as Graphics.Dc, y as Float) as Void {
        Stijl.regel(dc, Stijl.groot, y, "This is my", Graphics.COLOR_WHITE);
        Stijl.regel(dc, Stijl.groot, y + 0.14, "easy pace", Graphics.COLOR_WHITE);
    }

    // Praten: de zin groot, de golf van je stem, en de ring loopt naar hoe lang je het in rust volhield.
    // Bewust geen getal: het gaat om praten, niet om tellen.
    hidden function tekenTellen(dc as Graphics.Dc) as Void {
        var r = p.rust;
        var vol = (p.ronde == 0 && !p.losseCheck) || r == null ? 25.0 : r;
        Stijl.ring(dc, p.telSeconden() / vol);
        Stijl.regel(dc, Stijl.klein, 0.18, "keep saying", Stijl.GRIJS);
        zin(dc, 0.34);
        var b = dc.getWidth();
        var n = 21;
        var stap = (b * 0.0265).toNumber();
        var dik = (b * 0.0125).toNumber();
        if (dik < 3) { dik = 3; }
        var x = b / 2 - stap * (n - 1) / 2 - dik / 2;
        var my = (dc.getHeight() * 0.70).toNumber();
        var tot = p.oor.luid.size();
        for (var i = 0; i < n; i++) {
            var k = tot - (n - i) * 2;
            var h = dik;
            var klank = false;
            if (k >= 0) {
                klank = p.oor.stem[k] > 0.5 || p.oor.stem[k + 1] > 0.5;
                var l = p.oor.luid[k] > p.oor.luid[k + 1] ? p.oor.luid[k] : p.oor.luid[k + 1];
                h = ((l - 28) / 38.0 * b * 0.15).toNumber();
                if (h < dik || !klank) { h = dik; }
                if (h > b * 0.15) { h = (b * 0.15).toNumber(); }
            }
            dc.setColor(klank ? Stijl.accent() : Stijl.GRIJS, Graphics.COLOR_TRANSPARENT);
            dc.fillRoundedRectangle(x + i * stap, my - h / 2, dik, h, dik / 2);
        }
        Stijl.regel(dc, Stijl.klein, 0.84, p.mic.fout ? "then press " + knopnaam : "till you need air", Stijl.GRIJS);
    }

    hidden function tekenScore(dc as Graphics.Dc) as Void {
        var wit = Graphics.COLOR_WHITE;
        var eerste = p.ronde == 0 && !p.losseCheck;
        Stijl.ring(dc, p.procent / 100.0);
        if (eerste) {
            Stijl.regel(dc, Stijl.klein, 0.22, "you can talk for", Stijl.GRIJS);
            Stijl.regel(dc, Stijl.reus, 0.46, p.duur.toNumber().toString(), wit);
            Stijl.regel(dc, Stijl.midden, 0.67, "seconds", Stijl.accent());
            Stijl.regel(dc, Stijl.klein, 0.79, "now start running", Stijl.GRIJS);
            return;
        }
        var woord = p.procent >= 52 ? "True" : (p.procent >= 42 ? "Almost" : "Not true");
        var uitleg = p.procent >= 52 ? "this is easy for you" : (p.procent >= 42 ? "right at your limit" : "too fast to be easy");
        Stijl.regel(dc, Stijl.klein, 0.24, "\"my easy pace\"", Stijl.GRIJS);
        Stijl.regel(dc, Stijl.oordeel, 0.42, woord, wit);
        Stijl.regel(dc, Stijl.klein, 0.59, uitleg, Stijl.accent());
        Stijl.regel(dc, Stijl.klein, 0.80, knopnaam + " = redo", Stijl.GRIJS);
    }

    // Laat eerlijk zien waar de uitslag vandaan komt: elke ronde een stip, plus de lijn.
    hidden function tekenGrafiek(dc as Graphics.Dc) as Void {
        var u = p.uitslag as Array<Float>;
        var b = dc.getWidth();
        var h = dc.getHeight();
        var x0 = b * 0.20;
        var x1 = b * 0.80;
        var y0 = h * 0.27;
        var y1 = h * 0.68;
        var laag = 999.0;
        var hoog = 0.0;
        var min = Grens.KANTELPUNT;
        var max = Grens.KANTELPUNT;
        for (var i = 0; i < p.punten.size(); i++) {
            var q = p.punten[i];
            if (q[0] < laag) { laag = q[0]; }
            if (q[0] > hoog) { hoog = q[0]; }
            if (q[1] < min) { min = q[1]; }
            if (q[1] > max) { max = q[1]; }
        }
        var sx = (x1 - x0) / (hoog - laag);
        var sy = (y1 - y0) / (max - min + 4);
        var ky = y1 - (Grens.KANTELPUNT - min + 2) * sy;
        Stijl.regel(dc, Stijl.klein, 0.14, "talk time per round", Stijl.GRIJS);
        dc.setPenWidth(2);
        dc.setColor(Stijl.GRIJS, Graphics.COLOR_TRANSPARENT);
        for (var x = x0; x < x1; x += b * 0.03) { dc.drawLine(x, ky, x + b * 0.014, ky); }
        // De lijn, afgekapt binnen het vlak zodat hij nooit door de tekst loopt.
        dc.setClip(x0 - b * 0.03, y0 - b * 0.02, x1 - x0 + b * 0.06, y1 - y0 + b * 0.04);
        dc.setColor(Stijl.accent(), Graphics.COLOR_TRANSPARENT);
        dc.setPenWidth((b * 0.014).toNumber());
        dc.drawLine(x0, y1 - (u[2] * laag + u[3] - min + 2) * sy, x1, y1 - (u[2] * hoog + u[3] - min + 2) * sy);
        dc.setColor(Graphics.COLOR_WHITE, Graphics.COLOR_TRANSPARENT);
        for (var i = 0; i < p.punten.size(); i++) {
            dc.fillCircle(x0 + (p.punten[i][0] - laag) * sx, y1 - (p.punten[i][1] - min + 2) * sy, b * 0.022);
        }
        dc.clearClip();
        Stijl.regel(dc, Stijl.midden, 0.76, p.grens + " ± " + Math.round(p.plusmin).toNumber() + " bpm", Stijl.accent());
        var v = p.vorigTempo;
        Stijl.regel(dc, Stijl.klein, 0.86, v == null ? Grens.zekerheid(p.plusmin) : "last time " + tempoTekst(v), Stijl.GRIJS);
    }

    // Snelheid in m/s als tempo per kilometer of mijl, op 5 seconden afgerond: preciezer weten we het niet.
    static function tempoTekst(v as Float) as String {
        return minuten(perAfstand() / v);
    }

    static function minuten(sec as Float) as String {
        var s = (Math.round(sec / 5) * 5).toNumber();
        return (s / 60) + ":" + (s % 60).format("%02d");
    }

    static function perAfstand() as Float {
        if (Bouw.DEMO) { return 1000.0; }
        return System.getDeviceSettings().paceUnits == System.UNIT_STATUTE ? 1609.34 : 1000.0;
    }

    // De uitslag waar het om draait: jouw talking pace. Zonder bruikbare afstand (loopband) alleen de hartslag.
    hidden function tekenPace(dc as Graphics.Dc) as Void {
        var g = p.grens as Number;
        var v = p.tempo;
        Stijl.ring(dc, 1.0);
        if (v == null) {
            Stijl.regel(dc, Stijl.klein, 0.22, "you can talk under", Stijl.GRIJS);
            Stijl.regel(dc, Stijl.reus, 0.46, g.toString(), Graphics.COLOR_WHITE);
            Stijl.hartregel(dc, 0.67, "bpm", Stijl.accent());
            return;
        }
        Stijl.regel(dc, Stijl.klein, 0.22, "your talking pace", Stijl.GRIJS);
        Stijl.regel(dc, Stijl.reus, 0.44, tempoTekst(v), Graphics.COLOR_WHITE);
        Stijl.regel(dc, Stijl.klein, 0.62, perAfstand() > 1000 ? "min per mile" : "min per km", Stijl.GRIJS);
        Stijl.hartregel(dc, p.fase == Fase.THUIS ? 0.73 : 0.77, "under " + g, Stijl.accent());
    }

    // Rustig lopen: in een blik goed of te hard. Te hard draait de kleuren om, dat zie je ook in beweging.
    hidden function tekenRustig(dc as Graphics.Dc) as Void {
        var g = p.grens as Number;
        var h = p.hart;
        var wit = Graphics.COLOR_WHITE;
        var acc = Stijl.accent();
        if (p.boven) {
            var zwart = Graphics.COLOR_BLACK;
            dc.setColor(acc, acc);
            dc.clear();
            Stijl.regel(dc, Stijl.groot, 0.24, "Slow down", zwart);
            Stijl.regel(dc, Stijl.reus, 0.47, hartTekst(), zwart);
            Stijl.hartregel(dc, 0.67, "bpm", zwart);
            Stijl.regel(dc, Stijl.klein, 0.80, "easy is under " + g, zwart);
            return;
        }
        if (grafiek && !Bouw.DEMO) { tekenLoop(dc); return; }
        if (h == null) {
            Stijl.ring(dc, 0.0);
            Stijl.regel(dc, Stijl.groot, 0.36, "No heart", wit);
            Stijl.regel(dc, Stijl.groot, 0.50, "rate yet", wit);
            Stijl.regel(dc, Stijl.klein, 0.68, "tighten your strap", acc);
            return;
        }
        // De ring is vol op de grens; hij begint 50 slagen eronder.
        var d = (h - g + 50) / 50.0;
        Stijl.ring(dc, d < 0 ? 0.0 : d);
        Stijl.regel(dc, Stijl.groot, 0.24, h > g ? "A bit high" : "Easy", wit);
        Stijl.regel(dc, Stijl.reus, 0.47, hartTekst(), wit);
        Stijl.hartregel(dc, 0.67, "bpm", acc);
        Stijl.regel(dc, Stijl.klein, 0.80, "easy is under " + g, Stijl.GRIJS);
    }

    // Tweede scherm tijdens de rustige loop: tijd, afstand en tempo.
    hidden function tekenLoop(dc as Graphics.Dc) as Void {
        var i = Toybox.Activity.getActivityInfo();
        var t = i != null && i.timerTime != null ? (i.timerTime as Number) / 1000 : 0;
        var m = i != null && i.elapsedDistance != null ? i.elapsedDistance as Float : 0.0;
        var v = i != null && i.currentSpeed != null ? i.currentSpeed as Float : 0.0;
        var mijl = perAfstand() > 1000;
        var uur = t / 3600;
        Stijl.ring(dc, 0.0);
        Stijl.regel(dc, Stijl.groot, 0.28, (uur > 0 ? uur + ":" + (t / 60 % 60).format("%02d") : (t / 60).toString()) + ":" + (t % 60).format("%02d"), Graphics.COLOR_WHITE);
        Stijl.regel(dc, Stijl.groot, 0.50, (m / perAfstand()).format("%.2f") + (mijl ? " mi" : " km"), Graphics.COLOR_WHITE);
        Stijl.regel(dc, Stijl.groot, 0.72, (v > 0.8 ? tempoTekst(v) : "--") + (mijl ? " /mi" : " /km"), Stijl.accent());
    }
}
