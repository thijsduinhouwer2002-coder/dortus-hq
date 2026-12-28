import Toybox.Application;
import Toybox.Lang;
import Toybox.System;
import Toybox.WatchUi;

class TalkDelegate extends WatchUi.BehaviorDelegate {
    var p as Proef;

    function initialize(proef as Proef) {
        BehaviorDelegate.initialize();
        p = proef;
    }

    function onSelect() as Boolean {
        if (p.fase == Fase.THUIS) {
            if (p.grens == null) { eersteBlad(); p.beginTest(); } else { menu(); }
        } else if (p.fase == Fase.RUSTIG || p.fase == Fase.UITSLAG) {
            menu();
        } else {
            p.knop();
        }
        WatchUi.requestUpdate();
        return true;
    }

    // Een nieuwe uitslag opent altijd met het tempo, niet met de grafiek van de vorige keer.
    hidden function eersteBlad() as Void {
        var v = WatchUi.getCurrentView()[0];
        if (v instanceof TalkView) { v.grafiek = false; }
    }

    function onMenu() as Boolean {
        if (p.fase == Fase.THUIS) { menu(); }
        return true;
    }

    function onNextPage() as Boolean {
        return blader();
    }

    function onPreviousPage() as Boolean {
        return blader();
    }

    hidden function blader() as Boolean {
        if (p.fase != Fase.UITSLAG && p.fase != Fase.RUSTIG) { return false; }
        var v = WatchUi.getCurrentView()[0];
        if (v instanceof TalkView) { v.grafiek = !v.grafiek; }
        WatchUi.requestUpdate();
        return true;
    }

    function onBack() as Boolean {
        if (p.fase == Fase.THUIS) { return false; }
        if (p.fase == Fase.STA) { p.terugNaarThuis(false); WatchUi.requestUpdate(); return true; }
        menu();
        return true;
    }

    hidden function menu() as Void {
        p.pauzeer();
        var m = new WatchUi.Menu2({ :title => "Talk Pace" });
        var f = p.fase;
        if (f == Fase.THUIS) {
            if (p.grens != null) { m.addItem(new WatchUi.MenuItem("Easy run", "stay under " + p.grens, :rustig, null)); }
            m.addItem(new WatchUi.MenuItem(p.grens == null ? "Find my easy pace" : "New test", "about 20 min", :test, null));
            m.addItem(new WatchUi.MenuItem("Color", Stijl.NAMEN[Stijl.kleur], :kleur, null));
        } else {
            if (f != Fase.UITSLAG) { m.addItem(new WatchUi.MenuItem("Resume", null, :verder, null)); }
            if (f == Fase.RUSTIG && p.rust != null) { m.addItem(new WatchUi.MenuItem("Talk check", "is this still easy?", :check, null)); }
            if (f == Fase.UITSLAG && p.grens != null) { m.addItem(new WatchUi.MenuItem("Keep running", "stay under " + p.grens, :rustig, null)); }
            if (f != Fase.RUSTIG && f != Fase.UITSLAG && p.punten.size() >= 3) { m.addItem(new WatchUi.MenuItem("Finish test", null, :uitslag, null)); }
            m.addItem(new WatchUi.MenuItem("Save and stop", null, :bewaar, null));
            m.addItem(new WatchUi.MenuItem("Discard", null, :weg, null));
        }
        WatchUi.pushView(m, new KeuzeDelegate(p), WatchUi.SLIDE_UP);
    }
}

class KeuzeDelegate extends WatchUi.Menu2InputDelegate {
    var p as Proef;

    function initialize(proef as Proef) {
        Menu2InputDelegate.initialize();
        p = proef;
    }

    function onBack() as Void {
        WatchUi.popView(WatchUi.SLIDE_DOWN);
        p.hervat();
    }

    function onSelect(item as WatchUi.MenuItem) as Void {
        var id = item.getId();
        if (id == :kleur) {
            Stijl.kleur = (Stijl.kleur + 1) % Stijl.NAMEN.size();
            Application.Storage.setValue("kleur", Stijl.kleur);
            item.setSubLabel(Stijl.NAMEN[Stijl.kleur]);
            WatchUi.requestUpdate();
            return;
        }
        WatchUi.popView(WatchUi.SLIDE_DOWN);
        var v = WatchUi.getCurrentView()[0];
        if (v instanceof TalkView && (id == :rustig || id == :test)) { v.grafiek = false; }
        if (id == :test) { p.beginTest(); }
        else if (id == :rustig && p.grens != null) { p.beginRustig(); }
        else if (id == :verder) { p.hervat(); }
        else if (id == :check) { p.beginCheck(); }
        else if (id == :uitslag) { p.rondAf(); }
        else if (id == :bewaar) { p.terugNaarThuis(true); }
        else if (id == :weg) { p.terugNaarThuis(false); }
        WatchUi.requestUpdate();
    }
}
