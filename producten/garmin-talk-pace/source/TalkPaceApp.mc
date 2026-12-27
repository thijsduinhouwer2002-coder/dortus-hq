import Toybox.Application;
import Toybox.Lang;
import Toybox.WatchUi;

class TalkPaceApp extends Application.AppBase {
    var proef as Proef?;

    function initialize() {
        AppBase.initialize();
    }

    function getInitialView() as [WatchUi.Views] or [WatchUi.Views, WatchUi.InputDelegates] {
        var p = new Proef();
        proef = p;
        return [new TalkView(p), new TalkDelegate(p)];
    }

    // Sluit iemand de app midden in een loop, dan bewaren we de loop in plaats van hem weg te gooien.
    function onStop(state as Dictionary?) as Void {
        var p = proef;
        if (p != null) { p.mic.stop(); p.bewaarLoop(true); }
    }
}
