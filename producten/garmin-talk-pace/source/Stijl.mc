import Toybox.Application;
import Toybox.Graphics;
import Toybox.Lang;
import Toybox.WatchUi;

// Kleuren, letters en de vaste vormen. Zwart, wit, grijs en precies een accentkleur.
module Stijl {
    var reus as FontResource?;
    var oordeel as FontResource?;
    var groot as FontResource?;
    var midden as FontResource?;
    var klein as FontResource?;
    var kleur as Number = 0;
    const NAMEN = ["Orange", "Lime", "Sky", "Pink"];

    (:amoled) const ACCENTEN = [0xFF9A47, 0xB6F04A, 0x5CC8FF, 0xFF7AB8];
    (:amoled) const GRIJS = 0xA3A8B0;
    (:amoled) const BAAN = 0x24272C;
    (:mip) const ACCENTEN = [0xFFAA00, 0xAAFF00, 0x55AAFF, 0xFF55AA];
    (:mip) const GRIJS = 0xAAAAAA;
    (:mip) const BAAN = 0x555555;

    function laad() as Void {
        reus = WatchUi.loadResource(Rez.Fonts.Reus) as FontResource;
        oordeel = WatchUi.loadResource(Rez.Fonts.Oordeel) as FontResource;
        groot = WatchUi.loadResource(Rez.Fonts.Groot) as FontResource;
        midden = WatchUi.loadResource(Rez.Fonts.Midden) as FontResource;
        klein = WatchUi.loadResource(Rez.Fonts.Klein) as FontResource;
        var k = Application.Storage.getValue("kleur");
        if (k instanceof Lang.Number && k >= 0 && k < ACCENTEN.size()) { kleur = k; }
    }

    function accent() as Number {
        return ACCENTEN[kleur];
    }

    // y als deel van de schermhoogte, midden van de regel.
    function regel(dc as Graphics.Dc, f as FontResource?, y as Float, s as String, k as Number) as Void {
        if (f == null) { return; }
        dc.setColor(k, Graphics.COLOR_TRANSPARENT);
        dc.drawText(dc.getWidth() / 2, (dc.getHeight() * y).toNumber(), f, s, Graphics.TEXT_JUSTIFY_CENTER | Graphics.TEXT_JUSTIFY_VCENTER);
    }

    function boog(dc as Graphics.Dc, r as Number, dik as Number, deel as Float, k as Number) as Void {
        if (deel <= 0.004) { return; }
        var mx = dc.getWidth() / 2;
        var my = dc.getHeight() / 2;
        dc.setColor(k, Graphics.COLOR_TRANSPARENT);
        dc.setPenWidth(dik);
        if (deel >= 0.996) {
            dc.drawCircle(mx, my, r);
            return;
        }
        var eind = 90.0 - 360.0 * deel;
        if (eind < 0) { eind += 360.0; }
        dc.drawArc(mx, my, r, Graphics.ARC_CLOCKWISE, 90, eind);
        var h = Toybox.Math.toRadians(eind);
        // Ronde uiteinden, een fractie smaller dan de baan, anders zie je knobbels.
        if (dik < 9) { return; }
        var k2 = dik / 2.0 - 0.8;
        dc.fillCircle(mx, my - r, k2);
        dc.fillCircle(mx + r * Toybox.Math.cos(h), my - r * Toybox.Math.sin(h), k2);
    }

    // Een hartje plus tekst, samen in het midden. Zonder hartje weet een vreemde niet dat het hartslag is.
    function hartregel(dc as Graphics.Dc, y as Float, s as String, k as Number) as Void {
        var f = midden;
        if (f == null) { return; }
        var b = dc.getWidth() * 0.036;
        var gat = dc.getWidth() * 0.022;
        var breed = dc.getTextWidthInPixels(s, f) + gat + 4 * b * 0.55 + b * 0.3;
        var x = (dc.getWidth() - breed) / 2;
        var my = dc.getHeight() * y;
        var r = b * 0.62;
        var cx = x + 2 * r;
        dc.setColor(k, Graphics.COLOR_TRANSPARENT);
        dc.fillCircle(cx - r * 0.92, my - r * 0.55, r);
        dc.fillCircle(cx + r * 0.92, my - r * 0.55, r);
        dc.fillPolygon([[cx - r * 1.78, my - r * 0.05], [cx + r * 1.78, my - r * 0.05], [cx, my + r * 1.9]] as Array<Graphics.Point2D>);
        dc.drawText(x + 4 * r + gat, my, f, s, Graphics.TEXT_JUSTIFY_LEFT | Graphics.TEXT_JUSTIFY_VCENTER);
    }

    // De ring: grijze baan met de voortgang in de accentkleur.
    function ring(dc as Graphics.Dc, deel as Float) as Void {
        var w = dc.getWidth() < dc.getHeight() ? dc.getWidth() : dc.getHeight();
        var dik = (w * 0.026).toNumber();
        var r = w / 2 - (w * 0.034).toNumber();
        dc.setPenWidth(dik);
        dc.setColor(BAAN, Graphics.COLOR_TRANSPARENT);
        dc.drawCircle(dc.getWidth() / 2, dc.getHeight() / 2, r);
        boog(dc, r, dik, deel > 1 ? 1.0 : deel, accent());
    }
}
