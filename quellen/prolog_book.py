"""Prolog vor Akt 1 (Harry 13.12.): kleine Geschichte über den Platz und seine Leute – Doppelseite, für beide.
Bewusst ohne Spuren: kein Steg/Lasur, keine Mappe, kein Hubert, kein Wind, keine Uhrzeiten nach 22 Uhr."""

KICKER = "PROLOG  ·  FÜR BEIDE"
TITEL = "Der letzte Sommerabend am Kiefernsee"
UNTER = "Freitag, 25. September – der Tag davor"

TEXT_LINKS = """Wer zum Kiefernsee will, biegt hinter Seebrück auf einen Sandweg ab, so schmal, dass sich zwei Wohnwagen nur mit gutem Willen begegnen. Dann kommen die Kiefern, dann die Schranke, und dann riecht es nach Harz, Holzkohle und See. Den Platz gibt es seit über fünfzig Jahren. Manche Parzellen werden vererbt wie anderswo ein Haus.
An diesem Freitag ist der Sommer eigentlich vorbei, aber das hat ihm keiner gesagt. Die Abende sind golden, das Wasser ist noch warm genug für Mutige. Wie jeden Morgen hat Rita Schäfer mit dem Lastenrad die Brötchen am Ufer entlang ausgefahren. Rita betreibt den Kiosk und weiß genau, wer morgens Mohnbrötchen bestellt und wer heimlich Croissants. Von ihrer Parzelle oberhalb des Stegs sieht sie den See, bevor ihn irgendwer sonst sieht.
Auf Parzelle 7 sitzt Angelika Wohlfahrt unter ihrem Vorzelt und schreibt die Tagesordnung für heute Abend ins Reine. Angelika ist seit 1998 hier: Sprecherin der Dauercamper, Schriftführerin, Gedächtnis des Platzes. Wenn am Kiefernsee jemand niest, weiß sie, wer es war und warum."""

TEXT_RECHTS = """Auf Parzelle 14 heizt Siggi Kowalski schon nachmittags den Grill vor. Aus seinem Radio läuft Schlager, wie immer eine Spur zu laut. Siggi ist gegen alles, was neu ist. Gegen das neue WLAN-Schild war er auch.
Marco Lenz, der Hausmeister, ist überall gleichzeitig: hier ein tropfender Wasserhahn, da eine klemmende Schranke. Er hat für jede Tür einen Schlüssel und für jeden ein Nicken.
Mark Böttcher, der Betreiber, sitzt in der Rezeption über Papieren und sieht müde aus. Dreißig Jahre Rasenmähen und Beschwerden. Gesagt hat er es noch keinem direkt, aber alle wissen es: Er will verkaufen.
Sven Ruppert vom Sicherheitsdienst dreht schon seine Runden, bevor sein Dienst beginnt, mit Klemmbrett und Taschenlampe. Er nimmt beides sehr ernst.
Und auf Stellplatz G2 filmt Nova Sommer, Vanlife-Influencerin, mit ihrem Hund Pepper die goldene Stunde überm Wasser. „Hidden Gem“, sagt sie in ihr Handy. Die Dauercamper wissen noch nicht, ob sie das gut finden sollen.
Am Nachmittag rollt ein Mercedes mit Frankfurter Kennzeichen über den Sandweg. Holger Brandner steigt aus: Sakko, Lederslipper, Sonnenbrille. Er hat Mietchalet 3 bis Sonntag gebucht und einen Plan. Aus dem Campingplatz soll ein Glamping-Resort werden. Safarizelte statt Vorzelte. Und die Dauercamper? Für die ist im Plan kein Platz. Er schüttelt Hände, die nicht zurückschütteln, und lobt die Aussicht, als gehöre sie ihm schon.
Um sieben ist die Seeklause voller als bei jedem Sommerfest. Was dort gesagt wird, steht im Protokoll. Wie es sich angefühlt hat, steht nirgends: Stühle, die zu laut gerückt werden. Eine Stimme, die bricht. Ein Mann im Sakko, der lächelt, als hätte er schon gewonnen.
Danach wird es still am See. Auf den Parzellen brennen die Lichterketten, irgendwo wird noch geflüstert. Um 22 Uhr schließt Sven Ruppert die Schranke. Nachtruhe.
Am nächsten Morgen um 6:42 Uhr radelt Rita Schäfer mit ihren Brötchen am Ufer entlang. Und sieht im Schilf etwas, das dort nicht hingehört."""

FOTO = "prolog_camping.jpg"   # ChatGPT, 13.12., ohne Steg/Schrift/Zwerge
IMG_W, IMG_H = 1536, 1024
SCHLUSS = "Ab jetzt seid ihr dran."
ANRUF_TITEL = "Euer Handy klingelt."
ANRUF_TEXT = ("Ihr seid auf dem Weg zum Kiefernsee, da ruft Hauptkommissarin Wendland an. "
              "Akte Rot scannt den Code, stellt laut, und ihr hört gemeinsam zu. Danach blättert ihr um: Dort liegt euer erster Auftrag.")
ANRUF_KLEIN = "Web-App: Anruf Wendland  ·  ca. 50 Sekunden"


def build(B):
    c = B.c
    bw = B.W - B.ML - B.MR
    # linke Seite: Titel, Foto, Anfang
    y = B.doc_head(KICKER, TITEL, UNTER)
    ph = bw * IMG_H / IMG_W
    B.photo(FOTO, B.ML, y - ph, bw, ph,
            caption="Dauercamper-Parzellen am Kiefernsee, Freitagabend")
    y -= ph + 34
    y = B.text(B.ML, y, bw, TEXT_LINKS, "Serif", 11, 16, gap=8)
    B.new_page()
    # rechte Seite: Fortsetzung
    y = B.H - B.MT - 10
    y = B.text(B.ML, y, bw, TEXT_RECHTS, "Serif", 11, 15.8, gap=7.5)
    # Schlusskasten mit QR: Anruf von Wendland (Audio in der Web-App, #anruf)
    qs = 100
    bh = 150
    top = y - 4
    c.setFillColorRGB(0.99, 0.95, 0.85); c.setStrokeColorRGB(0.85, 0.65, 0.2); c.setLineWidth(0.8)
    c.roundRect(B.ML, top - bh, bw, bh, 5, fill=1, stroke=1); c.setFillGray(0)
    qx = B.ML + bw - qs - 22
    B.qr(qx, top - 18 - qs, qs, B.PORTAL + "#anruf", "portal")
    tx = B.ML + 18; tw = qx - tx - 26
    ty = top - 28
    c.setFont("SansB", 10.5); c.drawString(tx, ty, SCHLUSS)
    ty -= 24
    c.setFont("SansB", 14); c.drawString(tx, ty, ANRUF_TITEL)
    ty -= 22
    ty = B.text(tx, ty, tw, ANRUF_TEXT, "Serif", 10.5, 15, gap=0)
    c.setFont("Sans", 8); c.setFillGray(0.35); c.drawString(tx, top - bh + 14, ANRUF_KLEIN); c.setFillGray(0)
    B.new_page()
