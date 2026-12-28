import Toybox.Audio;
import Toybox.Lang;
import Toybox.System;

// De microfoon: geeft elk kwart seconde geluid door aan Oor. Er wordt niets bewaard of verstuurd.
class Mic {
    var oor as Oor;
    var aan as Boolean = false;
    var fout as Boolean = false;
    var begonnen as Number = 0;
    var bytes as Number = 0;

    function initialize(o as Oor) {
        oor = o;
    }

    function start() as Void {
        stop();
        oor.wis();
        fout = false;
        bytes = 0;
        begonnen = System.getTimer();
        if (Bouw.DEMO) { return; }
        // Zonder microfoon werkt de test nog: de loper drukt dan zelf op de knop.
        if (!(Toybox has :Audio)) { fout = true; return; }
        try {
            Audio.Capture.initializeAudioCapture(self as Audio.Capture.Callbacks, {
                :format => {
                    :containerFormat => Audio.CONTAINER_WAV,
                    :codec => Audio.CODEC_LPCM,
                    :frequency => Audio.FREQ_8_KHZ,
                    :channels => Audio.CHANNEL_MONO
                },
                :windowSize => 4000,
                :windowFilledBehavior => Audio.Capture.WINDOW_FILLED_CONTINUE
            });
            Audio.Capture.start();
            aan = true;
        } catch (e) {
            System.println("MIC start: " + e.getErrorMessage());
            fout = true;
            aan = false;
        }
    }

    function stop() as Void {
        if (!aan) { return; }
        aan = false;
        try {
            Audio.Capture.stop();
        } catch (e) {
            System.println("MIC stop: " + e.getErrorMessage());
        }
    }

    function onData(audioData as ByteArray) as Void {
        bytes += audioData.size();
        oor.voer(audioData);
    }

    function onError(error as Audio.Capture.Error) as Void {
        System.println("MIC fout " + error);
        fout = true;
        aan = false;
    }

    function onComplete() as Void {
        aan = false;
    }
}
