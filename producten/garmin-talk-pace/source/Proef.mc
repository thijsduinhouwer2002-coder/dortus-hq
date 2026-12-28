import Toybox.Activity;
import Toybox.ActivityRecording;
import Toybox.Application;
import Toybox.Attention;
import Toybox.Lang;
import Toybox.Position;
import Toybox.Sensor;
import Toybox.System;

module Fase {
    enum {
        THUIS,       // beginscherm
        STA,         // stilstaan, uitleg
        ADEM,        // diep inademen, microfoon loopt al
        TEL,         // hardop tellen
        KORT,        // niet goed gehoord of te kort
        SCORE,       // uitkomst van deze ronde
        LOOP,        // ronde lopen
        UITSLAG,     // de grens
        RUSTIG       // rustige loop onder de grens
    }
}

// Het verloop van de test en van de rustige loop. Tekenen gebeurt in TalkView.
class Proef {
    const ADEM_MS = 4000;       // tijd om je pols op te tillen en vol te ademen
    const EERSTE_MS = 180000;
    const RONDE_MS = 120000;
    const SCORE_MS = 8000;
    const TEL_MAX_MS = 40000;
    const MAX_RONDES = 8;
    const MIN_RUST = 6.0;      // korter dan dit is geen volle adem

    var fase as Number = Fase.THUIS;
    var sinds as Number = 0;
    var oor as Oor;
    var mic as Mic;

    var rust as Float?;        // seconden tellen op een adem, stilstaand
    var duur as Float = 0.0;   // van de laatste keer tellen
    var procent as Float = 0.0;
    var hart as Number?;
    var hartRonde as Float = 0.0;
    var ronde as Number = 0;
    var punten as Array<Array<Float> > = [] as Array<Array<Float> >;
    var uitslag as Array<Float>?;
    var genoeg as Boolean = true;
    var losseCheck as Boolean = false;
    hidden var puntErbij as Boolean = false;   // telde de laatste meting mee?
    hidden var onderbroken as Boolean = false; // menu geopend tijdens het praten

    var grens as Number?;
    var plusmin as Float = 0.0;
    var tempo as Float?;       // m/s bij de grens, null als onbekend
    var vorigTempo as Float?;  // van de test hiervoor
    hidden var helling as Float = 0.0;
    hidden var grensFijn as Float = 0.0;
    hidden var snelheid as Float = 0.0;
    hidden var meters as Array<Array<Float> > = [] as Array<Array<Float> >;  // [seconden, meters]

    var boven as Boolean = false;
    hidden var bovenSinds as Number = 0;
    hidden var bovenTril as Number = 0;

    hidden var harten as Array<Number> = [] as Array<Number>;
    hidden var hartTik as Number = 0;
    hidden var meetTik as Number = 0;
    hidden var gehoord as Array<Float>?;
    var opname as ActivityRecording.Session?;

    function initialize() {
        oor = new Oor();
        mic = new Mic(oor);
        var g = Application.Storage.getValue("grens");
        if (g instanceof Lang.Number) { grens = g; }
        var p = Application.Storage.getValue("plusmin");
        if (p instanceof Lang.Float) { plusmin = p; }
        var t = Application.Storage.getValue("tempo");
        if (t instanceof Lang.Float) { tempo = t; }
        var h = Application.Storage.getValue("helling");
        if (h instanceof Lang.Float) { helling = h; }
        var gf = Application.Storage.getValue("grensFijn");
        if (gf instanceof Lang.Float) { grensFijn = gf; }
        var r = Application.Storage.getValue("rust");
        if (r instanceof Lang.Float) { rust = r; }
    }

    function klok() as Number {
        return Bouw.DEMO ? Demo.klok() : System.getTimer();
    }

    function inFase() as Number {
        return klok() - sinds;
    }

    function naar(f as Number) as Void {
        fase = f;
        onderbroken = false;
        sinds = klok();
    }

    // ---- knoppen ----

    function beginTest() as Void {
        punten = [] as Array<Array<Float> >;
        uitslag = null;
        ronde = 0;
        losseCheck = false;
        sensorenAan();
        naar(Fase.STA);
    }

    function beginRustig() as Void {
        sensorenAan();
        startLoop();
        boven = false;
        bovenSinds = 0;
        naar(Fase.RUSTIG);
    }

    function beginCheck() as Void {
        losseCheck = true;
        naarAdem();
    }

    // De grote knop: betekent op elk scherm wat er op dat scherm staat.
    function knop() as Void {
        if (fase == Fase.STA || fase == Fase.KORT) {
            naarAdem();
        } else if (fase == Fase.TEL) {
            klaarMetTellen(true);
        } else if (fase == Fase.SCORE) {
            // Opnieuw: de laatste meting telt niet.
            if (puntErbij) {
                puntErbij = false;
                punten = punten.slice(0, punten.size() - 1) as Array<Array<Float> >;
            }
            naarAdem();
        } else if (fase == Fase.LOOP) {
            if (hart != null) { naarAdem(); }
        }
    }

    // Menu open: de microfoon gaat dan altijd uit.
    function pauzeer() as Void {
        mic.stop();
        if (fase == Fase.ADEM || fase == Fase.TEL) { onderbroken = true; }
    }

    // Menu weer dicht: een afgebroken zin begint opnieuw.
    function hervat() as Void {
        if (onderbroken) { naarAdem(); }
    }

    // ---- verloop ----

    function tik() as Void {
        leesHart();
        var t = inFase();
        if (fase == Fase.ADEM) {
            if (t >= ADEM_MS) {
                tril(1);
                naar(Fase.TEL);
                gehoord = null;
            }
        } else if (fase == Fase.TEL) {
            if (klok() - meetTik >= 300) {
                meetTik = klok();
                gehoord = oor.meet();
                if (gehoord != null && gehoord[2] > 0) { klaarMetTellen(false); return; }
            }
            if (t >= TEL_MAX_MS) { klaarMetTellen(false); }
        } else if (fase == Fase.KORT) {
            // Onderweg niet blijven hangen als de loper niet drukt: gewoon door met de volgende ronde.
            if (t >= 15000 && (ronde > 0 || losseCheck)) { volgende(); }
        } else if (fase == Fase.SCORE) {
            if (t >= SCORE_MS) { volgende(); }
        } else if (fase == Fase.LOOP) {
            // Zonder hartslag telt een ronde niet mee. Dan loopt de ronde door en zegt het scherm waarom.
            if (t >= rondeDuur() && hart != null) { naarAdem(); }
        } else if (fase == Fase.RUSTIG) {
            bewaakGrens();
        }
    }

    function rondeDuur() as Number {
        return ronde == 1 ? EERSTE_MS : RONDE_MS;
    }

    // Seconden die op het scherm meelopen: tot de laatste klank, dus het getal staat stil zodra je stopt
    // en is hetzelfde als op het scherm daarna.
    function telSeconden() as Float {
        var g = gehoord;
        if (g == null) { return 0.0; }
        return g[1] - g[0];
    }

    hidden function naarAdem() as Void {
        if (ronde > 0 || losseCheck) { hartRonde = gemiddeldHart();
            // Bij opnieuw praten zijn er geen nieuwe meters: dan blijft het tempo van deze ronde staan.
            var v = gemiddeldeSnelheid();
            if (v > 0 || fase == Fase.LOOP) { snelheid = v; }
        }
        gehoord = null;
        naar(Fase.ADEM);
        if (Bouw.DEMO) { mic.begonnen = klok(); Demo.praat(self); } else { mic.start(); }
        tril(0);
    }

    hidden function klaarMetTellen(zelfGedrukt as Boolean) as Void {
        var ms = klok() - mic.begonnen;
        var teller = inFase();
        mic.stop();
        var g = oor.meet();
        var d = null as Float?;
        if (zelfGedrukt) {
            // De knop is het eerlijkste einde. Het begin komt van de microfoon, en anders van het startsein.
            var b = g != null ? g[0] : (ms - teller) / 1000.0 + 0.4;
            d = (ms / 1000.0 - b - 0.3).toFloat();
        } else if (g != null) {
            d = g[1] - g[0];
        }
        verwerk(d);
    }

    function verwerk(d as Float?) as Void {
        var eerste = ronde == 0 && !losseCheck;
        if (d == null || d < 0.5 || (eerste && d < MIN_RUST)) {
            duur = d == null ? 0.0 : d;
            naar(Fase.KORT);
            tril(2);
            return;
        }
        duur = d;
        puntErbij = false;
        if (eerste) {
            rust = d;
            procent = 100.0;
            Application.Storage.setValue("rust", d);
        } else {
            var r = rust;
            procent = r == null ? 0.0 : 100.0 * d / r;
            if (!losseCheck && hartRonde > 0) {
                punten.add([hartRonde, procent, snelheid] as Array<Float>);
                puntErbij = true;
            }
        }
        naar(Fase.SCORE);
        tril(procent < 42 ? 2 : 1);
    }

    hidden function volgende() as Void {
        if (losseCheck) {
            if (fase == Fase.SCORE && helling < 0) {
                grensFijn = Grens.schuif(grensFijn, helling, hartRonde, procent);
                grens = Toybox.Math.round(grensFijn).toNumber();
                Application.Storage.setValue("grensFijn", grensFijn);
                Application.Storage.setValue("grens", grens as Number);
            }
            losseCheck = false;
            naar(Fase.RUSTIG);
            return;
        }
        if (ronde > 0 && genoegGemeten()) { rondAf(); return; }
        ronde++;
        if (ronde == 1) { startLoop(); }
        naar(Fase.LOOP);
        tril(1);
    }

    // Klaar als het twee keer te zwaar was, of een keer veel te zwaar, of na acht rondes.
    function genoegGemeten() as Boolean {
        var n = punten.size();
        if (ronde >= MAX_RONDES) { return true; }
        if (n < 3) { return false; }
        var zwaar = 0;
        for (var i = 0; i < n; i++) {
            if (punten[i][1] < 38) { zwaar += 2; } else if (punten[i][1] < Grens.KANTELPUNT) { zwaar++; }
        }
        return zwaar >= 2;
    }

    function rondAf() as Void {
        mic.stop();
        uitslag = Grens.bepaal(punten);
        var u = uitslag;
        if (u != null) {
            grens = Toybox.Math.round(u[0]).toNumber();
            plusmin = u[1];
            grensFijn = u[0];
            helling = u[2];
            vorigTempo = tempo;
            tempo = Grens.tempo(punten, u[0]);
            Application.Storage.setValue("grensFijn", grensFijn);
            Application.Storage.setValue("helling", helling);
            if (tempo != null) { Application.Storage.setValue("tempo", tempo as Float); }
            else { Application.Storage.deleteValue("tempo"); }
            Application.Storage.setValue("grens", grens as Number);
            Application.Storage.setValue("plusmin", plusmin);
        }
        naar(Fase.UITSLAG);
        tril(1);
    }

    hidden function bewaakGrens() as Void {
        var h = hart;
        var g = grens;
        if (h == null || g == null || h <= g) {
            boven = false;
            bovenSinds = 0;
            return;
        }
        var nu = klok();
        if (bovenSinds == 0) { bovenSinds = nu; bovenTril = 0; }
        // Pas na 15 seconden: hartslag op de pols springt.
        if (nu - bovenSinds >= 15000) {
            boven = true;
            if (bovenTril == 0 || nu - bovenTril >= 60000) { bovenTril = nu; tril(2); }
        }
    }

    // ---- hartslag, loop opnemen, trillen ----

    hidden function leesHart() as Void {
        if (klok() - hartTik < 1000) { return; }
        hartTik = klok();
        var h = null as Number?;
        if (Bouw.DEMO) {
            h = Demo.hart(self);
        } else {
            var i = Activity.getActivityInfo();
            if (i != null) { h = i.currentHeartRate; }
            if (h == null) { h = Sensor.getInfo().heartRate; }
        }
        hart = h;
        if (fase == Fase.LOOP) {
            var m = Bouw.DEMO ? Demo.meters(self) : null;
            var a = Activity.getActivityInfo();
            if (m == null && a != null) { m = a.elapsedDistance; }
            if (m != null) {
                var nu = inFase() / 1000.0;
                meters.add([nu, m] as Array<Float>);
                if (nu - meters[0][0] > 60) { meters = meters.slice(1, null) as Array<Array<Float> >; }
            }
        } else if (meters.size() > 0 && fase != Fase.ADEM) {
            meters = [] as Array<Array<Float> >;
        }
        if (h != null) {
            harten.add(h);
            if (harten.size() > 15) { harten = harten.slice(1, null) as Array<Number>; }
        } else {
            harten = [] as Array<Number>;
        }
    }

    hidden function gemiddeldHart() as Float {
        if (harten.size() == 0) { return 0.0; }
        var s = 0;
        for (var i = 0; i < harten.size(); i++) { s += harten[i]; }
        return s.toFloat() / harten.size();
    }

    // Gemiddeld over de laatste minuut: dan is het tempo van de ronde gelijkmatig.
    hidden function gemiddeldeSnelheid() as Float {
        var n = meters.size();
        if (n < 2) { return 0.0; }
        var dt = meters[n - 1][0] - meters[0][0];
        return dt < 30 ? 0.0 : (meters[n - 1][1] - meters[0][1]) / dt;
    }

    hidden function sensorenAan() as Void {
        if (Bouw.DEMO) { return; }
        Sensor.setEnabledSensors([Sensor.SENSOR_HEARTRATE] as Array<Sensor.SensorType>);
        Position.enableLocationEvents(Position.LOCATION_CONTINUOUS, method(:opPlek));
    }

    function opPlek(info as Position.Info) as Void {
    }

    hidden function startLoop() as Void {
        if (Bouw.DEMO || opname != null) { return; }
        var s = ActivityRecording.createSession({
            :name => "Talk Pace",
            :sport => Activity.SPORT_RUNNING,
            :subSport => Activity.SUB_SPORT_GENERIC
        });
        s.start();
        opname = s;
    }

    function bewaarLoop(bewaren as Boolean) as Void {
        var s = opname;
        opname = null;
        if (s != null) {
            if (s.isRecording()) { s.stop(); }
            if (bewaren) { s.save(); } else { s.discard(); }
        }
        if (!Bouw.DEMO) {
            Position.enableLocationEvents(Position.LOCATION_DISABLE, method(:opPlek));
            Sensor.setEnabledSensors([] as Array<Sensor.SensorType>);
        }
    }

    function terugNaarThuis(bewaren as Boolean) as Void {
        mic.stop();
        bewaarLoop(bewaren);
        losseCheck = false;
        naar(Fase.THUIS);
    }

    // 0: tik, 1: volgende stap, 2: let op.
    function tril(soort as Number) as Void {
        if (Bouw.DEMO || !(Attention has :vibrate)) { return; }
        var v = soort == 0 ? [new Attention.VibeProfile(50, 120)]
              : soort == 1 ? [new Attention.VibeProfile(80, 350)]
              : [new Attention.VibeProfile(90, 250), new Attention.VibeProfile(0, 150), new Attention.VibeProfile(90, 250)];
        Attention.vibrate(v as Array<Attention.VibeProfile>);
    }
}
