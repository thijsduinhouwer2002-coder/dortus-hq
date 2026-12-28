import Toybox.Lang;
import Toybox.Math;
import Toybox.Test;

// Nagemaakt geluid als ruwe bytes: 'stem' is een toon van 140 Hz met boventoon, 'adem' is ruis.
(:test)
module Geluid {
    var zaad as Number = 7;

    function ruis() as Float {
        zaad = (zaad * 1103 + 12345) % 65536;
        return zaad / 32768.0 - 1.0;
    }

    // stukken: [seconden, stemsterkte, ruissterkte]
    function maak(oor as Oor, stukken as Array<Array<Float> >) as Void {
        var b = new [4000]b;
        var k = 0;
        var t = 0;
        for (var s = 0; s < stukken.size(); s++) {
            var n = (stukken[s][0] * 8000).toNumber();
            for (var i = 0; i < n; i++) {
                var h = t * 2 * Math.PI * 140 / 8000;
                var x = stukken[s][1] * (Math.sin(h) + 0.6 * Math.sin(3 * h)) + stukken[s][2] * ruis();
                var v = x.toNumber() & 0xFFFF;
                b[k] = v & 0xFF;
                b[k + 1] = v >> 8;
                k += 2;
                t++;
                if (k == 4000) { oor.voer(b); k = 0; }
            }
        }
    }
}

(:test)
function hoortEenAdem(logger as Test.Logger) as Boolean {
    var o = new Oor();
    Geluid.maak(o, [[1.0, 0.0, 60.0], [3.0, 2500.0, 60.0], [2.0, 0.0, 60.0]] as Array<Array<Float> >);
    var m = o.meet();
    logger.debug("adem: " + m);
    return m != null && (m[0] - 1.0).abs() < 0.2 && (m[1] - 4.0).abs() < 0.2 && m[2] == 1.0;
}

(:test)
function hijgenTeltNiet(logger as Test.Logger) as Boolean {
    var o = new Oor();
    Geluid.maak(o, [[1.0, 0.0, 60.0], [2.0, 2500.0, 60.0], [2.0, 0.0, 1200.0]] as Array<Array<Float> >);
    var m = o.meet();
    logger.debug("hijgen: " + m);
    return m != null && (m[1] - 3.0).abs() < 0.25;
}

(:test)
function alleenRuisIsNiets(logger as Test.Logger) as Boolean {
    var o = new Oor();
    Geluid.maak(o, [[4.0, 0.0, 1500.0]] as Array<Array<Float> >);
    return o.meet() == null;
}

(:test)
function grensOpEenLijn(logger as Test.Logger) as Boolean {
    var u = Grens.bepaal([[120.0, 71.0], [130.0, 62.0], [140.0, 53.0], [150.0, 44.0]] as Array<Array<Float> >);
    logger.debug("grens: " + u);
    return u != null && (u[0] - 146.7).abs() < 0.2 && u[1] >= 4 && u[1] < 4.5;
}

(:test)
function grensNegeertUitschieter(logger as Test.Logger) as Boolean {
    var u = Grens.bepaal([[120.0, 71.0], [128.0, 63.8], [135.0, 20.0], [143.0, 50.3], [151.0, 43.1], [157.0, 37.7]] as Array<Array<Float> >);
    logger.debug("grens met uitschieter: " + u);
    return u != null && (u[0] - 146.7).abs() < 3;
}

(:test)
function grensZwijgtZonderSpreiding(logger as Test.Logger) as Boolean {
    return Grens.bepaal([[140.0, 60.0], [142.0, 50.0], [144.0, 45.0]] as Array<Array<Float> >) == null
        && Grens.bepaal([[120.0, 60.0], [150.0, 50.0]] as Array<Array<Float> >) == null
        && Grens.bepaal([[120.0, 50.0], [135.0, 55.0], [150.0, 60.0]] as Array<Array<Float> >) == null;
}

(:test)
function testLooptTotUitslag(logger as Test.Logger) as Boolean {
    var p = new Proef();
    p.punten = [[120.0, 71.0], [130.0, 62.0]] as Array<Array<Float> >;
    p.ronde = 2;
    if (p.genoegGemeten()) { return false; }
    p.punten = [[120.0, 71.0], [130.0, 62.0], [150.0, 45.0], [154.0, 44.0]] as Array<Array<Float> >;
    return p.genoegGemeten();
}

(:test)
function tempoHoortBijDeGrens(logger as Test.Logger) as Boolean {
    var p = [[120.0, 71.0, 2.2], [130.0, 62.0, 2.4], [140.0, 53.0, 2.6], [150.0, 44.0, 2.8]] as Array<Array<Float> >;
    var v = Grens.tempo(p, 145.0);
    logger.debug("tempo: " + v);
    return v != null && (v - 2.7).abs() < 0.01 && TalkView.minuten(372.0).equals("6:10") && TalkView.minuten(299.0).equals("5:00");
}

(:test)
function geenTempoZonderAfstand(logger as Test.Logger) as Boolean {
    return Grens.tempo([[120.0, 71.0, 0.0], [130.0, 62.0, 0.0], [140.0, 53.0, 0.0]] as Array<Array<Float> >, 130.0) == null
        && Grens.tempo([[120.0, 71.0, 2.8], [130.0, 62.0, 2.6], [140.0, 53.0, 2.4]] as Array<Array<Float> >, 130.0) == null;
}

(:test)
function grensSchuiftKleinBeetje(logger as Test.Logger) as Boolean {
    // Makkelijker praten dan verwacht op 145: de grens gaat iets omhoog, maar nooit met een sprong.
    var a = Grens.schuif(148.0, -0.9, 145.0, 56.0);
    var b = Grens.schuif(148.0, -0.9, 145.0, 90.0);
    logger.debug("schuif: " + a + " en " + b);
    return (a - 149.75).abs() < 0.01 && b == 148.0;
}

// De simulator crasht als een test de echte microfoon start en meteen weer stopt. Snel uit en aan zit
// daarom in de microfoonproef (bouw/luister.sh); hier gaat het om het verloop van de app.
(:test)
class NepMic extends Mic {
    function initialize(o as Oor) {
        Mic.initialize(o);
    }
    function start() as Void {
        aan = true;
    }
    function stop() as Void {
        aan = false;
    }
}

(:test)
function geenHartslagTeltNiet(logger as Test.Logger) as Boolean {
    // Een ronde zonder hartslag komt niet in de uitslag, en opnieuw doen wist de goede ronde ervoor niet.
    var p = new Proef();
    p.mic = new NepMic(p.oor);
    p.rust = 20.0;
    p.ronde = 2;
    p.punten = [[120.0, 71.0, 2.2]] as Array<Array<Float> >;
    p.hartRonde = 0.0;
    p.verwerk(10.0);
    var zonder = p.punten.size() == 1 && p.fase == Fase.SCORE;
    p.knop();
    p.mic.stop();
    return zonder && p.punten.size() == 1 && p.fase == Fase.ADEM;
}

(:test)
function menuZetMicrofoonUit(logger as Test.Logger) as Boolean {
    var p = new Proef();
    p.mic = new NepMic(p.oor);
    p.naar(Fase.STA);
    p.knop();
    var aan = p.mic.aan;
    p.pauzeer();
    var uit = !p.mic.aan && p.fase == Fase.ADEM;
    p.hervat();
    var weer = p.fase == Fase.ADEM && p.mic.aan;
    p.pauzeer();
    p.naar(Fase.THUIS);
    p.hervat();
    return aan && uit && weer && p.fase == Fase.THUIS && !p.mic.aan;
}
