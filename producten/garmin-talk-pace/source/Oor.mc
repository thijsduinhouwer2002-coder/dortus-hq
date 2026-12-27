import Toybox.Lang;
import Toybox.Math;

// Luistert naar ruw geluid (8 kHz, 16 bits, mono) en meet hoe lang iemand op een adem telt.
// Per 40 ms: hoe hard (dB) en hoeveel stem (0 tot 1). Stem herken je aan de vaste toonhoogte; adem en wind
// hebben die niet. De getallen hieronder zijn gekozen op echte opnames (zie ontwerp.md), niet op een horloge.
class Oor {
    const BLOK = 80;            // waarden per 40 ms, na terugbrengen naar 2 kHz
    const LAG_MIN = 7;          // 286 Hz
    const LAG_MAX = 27;         // 74 Hz
    const VOOR = 28;
    const STAP = 0.04;          // seconden per blok
    const V0 = 0.5;
    const BEGIN = 0.8;
    const HOUD = 0.15;
    const RAAM = 12;
    const STILTE = 1.1;         // zoveel seconden zonder stem is het einde
    const ONDER = 14.0;         // dB onder de luide stem telt nog mee
    const MIN_VERSCHIL = 14.0;  // dB tussen stem en achtergrond, anders is het niet te beoordelen
    const MAX_BLOKKEN = 1125;   // 45 seconden

    var luid as Array<Float> = [] as Array<Float>;
    var stem as Array<Float> = [] as Array<Float>;
    hidden var buf as Array<Float>;
    hidden var n as Number = 0;
    hidden var vorig as Float = 0.0;

    function initialize() {
        buf = new Array<Float>[VOOR + BLOK];
        wis();
    }

    function wis() as Void {
        for (var i = 0; i < VOOR + BLOK; i++) { buf[i] = 0.0; }
        n = 0;
        vorig = 0.0;
        luid = [] as Array<Float>;
        stem = [] as Array<Float>;
    }

    function voer(b as ByteArray) as Void {
        var einde = b.size() - 7;
        for (var i = 0; i < einde; i += 8) {
            var p = b[i] | (b[i + 1] << 8);
            if (p > 32767) { p -= 65536; }
            var q = b[i + 4] | (b[i + 5] << 8);
            if (q > 32767) { q -= 65536; }
            var m = (p + q) * 0.5;
            buf[VOOR + n] = m - vorig;
            vorig = m;
            n++;
            if (n == BLOK) { blok(); }
        }
    }

    hidden function blok() as Void {
        var s = buf;
        var e0 = 1.0;
        for (var i = VOOR; i < VOOR + BLOK; i += 2) { e0 += s[i] * s[i]; }
        var beste = 0.0;
        for (var lag = LAG_MIN; lag <= LAG_MAX; lag++) {
            var c = 0.0;
            var et = 1.0;
            for (var i = VOOR; i < VOOR + BLOK; i += 2) {
                var t = s[i - lag];
                c += s[i] * t;
                et += t * t;
            }
            if (c > 0) {
                var r = c * c / et;
                if (r > beste) { beste = r; }
            }
        }
        if (luid.size() < MAX_BLOKKEN) {
            luid.add((10.0 * Math.log(e0 / 40.0 + 1.0, 10)).toFloat());
            stem.add(Math.sqrt(beste / e0).toFloat());
        }
        for (var i = 0; i < VOOR; i++) { s[i] = s[BLOK + i]; }
        n = 0;
    }

    static function deel(rij as Array<Float>, p as Float) as Float {
        var k = rij.slice(null, null) as Array<Float>;
        k.sort(null);
        return k[((k.size() - 1) * p + 0.5).toNumber()];
    }

    // null: niet te beoordelen. Anders [begin, einde, klaar?]: seconden, en 1 als er na het einde stilte was.
    function meet() as Array<Float>? {
        var aantal = luid.size();
        if (aantal < RAAM) { return null; }
        var stemmen = [] as Array<Float>;
        for (var i = 0; i < aantal; i++) {
            if (stem[i] > 0.6) { stemmen.add(luid[i]); }
        }
        if (stemmen.size() < 4) { return null; }
        var top = deel(stemmen, 0.85);
        // Achtergrond: de stilste tiende. Een hoger deel ging fout bij wie na het tellen hard hijgt.
        if (top - deel(luid, 0.1) < MIN_VERSCHIL) { return null; }
        var drempel = top - ONDER;
        var g = new Array<Float>[aantal];
        var som = 0.0;
        var begin = -1;
        var laatst = -1;
        var klaar = 0.0;
        for (var i = 0; i < aantal; i++) {
            var m = (luid[i] > drempel && stem[i] > V0) ? stem[i] - V0 : 0.0;
            g[i] = m;
            som += m;
            if (i >= RAAM) { som -= g[i - RAAM]; }
            if (begin < 0) {
                if (som >= BEGIN) {
                    begin = i - RAAM + 1;
                    if (begin < 0) { begin = 0; }
                    while (g[begin] < 0.1) { begin++; }
                    laatst = i;
                }
            } else if (m > 0.1 && som >= HOUD) {
                laatst = i;
            } else if ((i - laatst) * STAP >= STILTE) {
                klaar = 1.0;
                break;
            }
        }
        if (begin < 0) { return null; }
        return [begin * STAP, (laatst + 2) * STAP, klaar] as Array<Float>;
    }
}
