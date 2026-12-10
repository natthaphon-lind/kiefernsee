"""Buchseiten für das Finale „Die Anklage“ (Seite 65–78)."""
import re
from reportlab.lib.utils import simpleSplit
import finale_data as F
import akt2_book as A2

B = None
c = None

AKT1_ROT = [("R-1", "Bericht zum Leichenfund"), ("R-2", "Asservatenverzeichnis"), ("R-3", "Rundgangsprotokoll"),
            ("R-4", "Vernehmung Rita Schäfer"), ("R-5", "Wetterdaten und Notruf")]
AKT1_BLAU = [("B-1", "Protokoll der Versammlung"), ("B-2", "Chat der Dauercamper"), ("B-3", "Sprachnachricht"),
             ("B-4", "Novas Story"), ("B-5", "Schwarzes Brett")]
FIN_ROT = [("R-18", "Hubert und sein Geheimfach"), ("R-19", "Zweite Durchsuchung Büro Böttcher")]
FIN_BLAU = [("B-18", "Brandners Notizbuch"), ("B-19", "E-Mail Böttcher an Brandner")]


def _init(mod):
    global B, c
    B, c = mod, mod.c


def _clean(t):
    return re.sub(r"\s*[🔒📷🔓]", "", t)


def all_files():
    import portal_akt2 as P2, portal_akt3 as P3
    rot = AKT1_ROT + [(a, _clean(b)) for _k, a, b in P2.ROT_NAV2 + P3.ROT_NAV3] + FIN_ROT
    blau = AKT1_BLAU + [(a, _clean(b)) for _k, a, b in P2.BLAU_NAV2 + P3.BLAU_NAV3] + FIN_BLAU
    return rot, blau


def opener():
    y = B.H - B.MT - 10
    c.setFont("SansB", 9); c.setFillGray(0.45); c.drawString(B.ML, y, "FINALE  ·  FÜR BEIDE"); c.setFillGray(0)
    y -= 46; c.setFont("SansB", 38); c.drawString(B.ML, y, F.TITLE)
    y -= 22; c.setFont("SerifI", 12); c.setFillGray(0.3); c.drawString(B.ML, y, "Das Verhör · " + F.DATE_LINE); c.setFillGray(0)
    y -= 30
    bw = B.W - B.ML - B.MR
    bh = B.lines_h(F.LAGEBERICHT, "Serif", 10.8, bw - 50, 15.6) + 4 * 8 + 110
    c.setFillColorRGB(0.99, 0.98, 0.94); c.setStrokeGray(0.75); c.setLineWidth(0.6)
    c.rect(B.ML, y - bh, bw, bh, fill=1, stroke=1); c.setFillGray(0)
    c.setFont("FormB", 8.6); c.setFillGray(0.4)
    c.drawString(B.ML + 24, y - 22, "KRIMINALPOLIZEI SEEBRÜCK  ·  AZ 31 Js 0926/BR  ·  LAGEBERICHT NR. 4"); c.setFillGray(0)
    yy = B.text(B.ML + 24, y - 48, bw - 50, F.LAGEBERICHT, "Serif", 10.8, 15.6, gap=8)
    B.fc(B.INK); c.setFont("SerifBI", 17); c.drawString(B.ML + 24, yy - 14, "J. Wendland"); c.setFillGray(0)
    c.setFont("Form", 9); c.drawString(B.ML + 24, yy - 30, "Jutta Wendland, Erste Kriminalhauptkommissarin")
    B.stamp(B.W - B.MR - 110, y - bh + 40, "FINALE", -5, 16)
    B.new_page()


def ablauf():
    y = B.doc_head("FINALE  ·  FÜR BEIDE", "So läuft das Finale", "Drei Schritte bis zum Urteil")
    steps = [
        ("1", "Die letzten Akten", "Lest R-18 und R-19 (Rot) sowie B-18 und B-19 (Blau) und erzählt euch, was drinsteht. "
         "Danach gibt es keine neuen Spuren mehr."),
        ("2", "Die Anklage", "Füllt gemeinsam die Anklageschrift auf Seite 72 aus: Wer, wie, warum – und die Bonusfrage. "
         "Dann versiegelt Akte Rot die Anklage in der Web-App. Ab jetzt lässt sie sich nicht mehr ändern."),
        ("3", "Das Verhör", "Angelika Wohlfahrt lügt fünfmal. Jedes Mal legt ihr das passende Beweisstück vor: Akte Rot scannt in "
         "der Web-App das Aktenetikett unten rechts auf der Akte. Hält das Beweisstück in Akte Blau, dreht Akte Blau das Buch "
         "einfach zu Akte Rot. Falsches Beweisstück: Sie blockt, und es kostet 1 Punkt."),
        ("4", "Urteil und Beförderung", "Nach dem Geständnis lest ihr die Auflösung. Die Web-App öffnet eure Siegel aus allen Akten, "
         "zählt die Sterne und befördert euch. Akte Blau holt sich die Sterne per QR-Code vom Handy der Spielleitung."),
    ]
    for no, t, d in steps:
        h = B.lines_h(d, "Serif", 10.3, B.W - B.ML - B.MR - 90, 14.4) + 38
        c.setStrokeGray(0.75); c.setLineWidth(1); c.roundRect(B.ML, y - h, B.W - B.ML - B.MR, h, 6, fill=0, stroke=1)
        B.fc(B.ROT); c.circle(B.ML + 32, y - 28, 15, fill=1, stroke=0)
        c.setFillGray(1); c.setFont("SansB", 15); c.drawCentredString(B.ML + 32, y - 33, no); c.setFillGray(0)
        c.setFont("SansB", 13); c.drawString(B.ML + 64, y - 26, t)
        B.text(B.ML + 64, y - 44, B.W - B.ML - B.MR - 90, d, "Serif", 10.3, 14.4, gap=0)
        y -= h + 12
    c.setFillColorRGB(0.99, 0.95, 0.85); c.roundRect(B.ML, y - 84, B.W - B.ML - B.MR, 84, 6, fill=1, stroke=0); c.setFillGray(0)
    c.setFont("SansB", 11.5); c.drawString(B.ML + 14, y - 22, "Kein Netz für die Kamera?")
    B.text(B.ML + 14, y - 40, B.W - B.ML - B.MR - 28,
           "Ihr könnt das Aktenzeichen auch eintippen, zum Beispiel „R-14“. Die Liste aller Akten steht auf der nächsten Seite.",
           "Serif", 10.3, 14.4)
    B.new_page()


def beweisliste():
    y = B.doc_head("FINALE  ·  FÜR BEIDE", "Alle Akten auf einen Blick", "Eure Beweismittel fürs Verhör")
    rot, blau = all_files()
    colw = (B.W - B.ML - B.MR - 20) / 2
    for k, (lab, items, col) in enumerate([("AKTE ROT", rot, B.ROT), ("AKTE BLAU", blau, B.BLAU)]):
        x = B.ML + k * (colw + 20); yy = y
        B.fc(col); c.rect(x, yy - 20, colw, 20, fill=1, stroke=0)
        c.setFillGray(1); c.setFont("SansB", 10); c.drawString(x + 8, yy - 14, lab); c.setFillGray(0)
        yy -= 34
        for code, t in items:
            c.setFont("MonoB", 9.6); c.drawString(x + 6, yy, code)
            c.setFont("Serif", 9.8); c.drawString(x + 50, yy, t[:38])
            c.setStrokeGray(0.85); c.setLineWidth(0.4); c.line(x, yy - 5, x + colw, yy - 5)
            yy -= 21
    B.new_page()


def r18():
    B.akte_tab("rot")
    y = B.doc_head("R-18  ·  AKTE ROT", "Hubert und sein Geheimfach", "Friedhof Seebrück · Dienstag, 29.09.")
    y = A2.head_line(y, F.HUBERT_HEAD)
    y = B.text(B.ML, y, B.W - B.ML - B.MR - 40, F.HUBERT_INTRO, "Serif", 10.4, 14.6) - 8
    # Schnittzeichnung Hubert
    gx, gy = B.ML + 90, y - 250
    c.setStrokeGray(0.25); c.setLineWidth(1.2)
    c.setFillColorRGB(0.78, 0.12, 0.14); p = c.beginPath(); p.moveTo(gx - 34, gy + 170); p.lineTo(gx, gy + 245); p.lineTo(gx + 34, gy + 170); p.close(); c.drawPath(p, fill=1, stroke=1)
    c.setFillColorRGB(0.95, 0.82, 0.72); c.circle(gx, gy + 152, 24, fill=1, stroke=1)
    c.setFillColorRGB(0.97, 0.97, 0.95); p = c.beginPath(); p.moveTo(gx - 26, gy + 146); p.lineTo(gx + 26, gy + 146); p.lineTo(gx, gy + 96); p.close(); c.drawPath(p, fill=1, stroke=1)
    c.setFillColorRGB(0.2, 0.38, 0.62); c.roundRect(gx - 40, gy + 10, 80, 100, 18, fill=1, stroke=1)
    c.setFillColorRGB(0.95, 0.93, 0.86); c.setDash(3, 2); c.rect(gx - 28, gy + 18, 56, 62, fill=1, stroke=1); c.setDash()
    c.setFillColorRGB(0.72, 0.14, 0.12); c.rect(gx - 22, gy + 40, 44, 32, fill=1, stroke=0)
    c.setFillColorRGB(0.85, 0.75, 0.3); c.circle(gx + 10, gy + 28, 6, fill=0, stroke=1)
    c.setFillColorRGB(0.5, 0.5, 0.5); c.rect(gx - 44, gy, 88, 12, fill=1, stroke=1)
    c.setFillGray(0); c.setFont("Form", 8); c.drawString(gx + 52, gy + 60, "Geheimfach (Schnitt)")
    c.drawString(gx + 52, gy + 48, "rote Mappe, Schlüsselring"); c.drawString(gx + 52, gy + 4, "Schraubdeckel im Boden")
    tx = B.ML + 250; tw = B.W - B.MR - 40 - tx; yy = y - 4
    for k, v in F.HUBERT_FUND:
        c.setFont("FormB", 9); c.drawString(tx, yy, k.upper())
        yy = B.text(tx, yy - 13, tw, v, "Form", 9.6, 12.8, gap=0) - 10
    B.new_page()


def b18():
    B.flip(); B.akte_tab("blau")
    y = B.doc_head("B-18  ·  AKTE BLAU", "Brandners Notizbuch", "Aus der roten Mappe")
    y = B.text(B.ML, y, B.W - B.ML - B.MR - 40, F.NOTIZBUCH_HEAD, "SerifI", 10, 14) - 10
    bw = B.W - B.ML - B.MR - 40
    bh = sum(B.lines_h(v, "SerifI", 11.4, bw - 130, 16) + 18 for _, v in F.NOTIZBUCH) + 40
    c.setFillColorRGB(0.98, 0.97, 0.93); c.setStrokeGray(0.7); c.rect(B.ML, y - bh, bw, bh, fill=1, stroke=1)
    c.setStrokeColorRGB(0.85, 0.35, 0.35); c.setLineWidth(0.8); c.line(B.ML + 100, y, B.ML + 100, y - bh)
    yy = y - 30
    for d, v in F.NOTIZBUCH:
        B.fc(B.INK); c.setFont("SerifBI", 10.6); c.drawRightString(B.ML + 92, yy, d)
        yy = B.text(B.ML + 112, yy, bw - 130, v, "SerifI", 11.4, 16, gap=0) - 18
        c.setFillGray(0)
    B.new_page()


def r19():
    B.akte_tab("rot")
    y = B.doc_head("R-19  ·  AKTE ROT", "Zweite Durchsuchung bei Böttcher", "Büro der Rezeption · Dienstag, 29.09.")
    y = A2.head_line(y, F.BUERO_HEAD)
    bw = B.W - B.ML - B.MR - 40
    for k, v in F.BUERO:
        c.setFont("FormB", 9); c.drawString(B.ML, y, k.upper())
        y = B.text(B.ML + 110, y, bw - 110, v, "Form", 10, 13.6, gap=0) - 12
    # Klebezettel
    y -= 10
    c.saveState(); c.translate(B.ML + 150, y - 90); c.rotate(-4)
    c.setFillColorRGB(1, 0.93, 0.45); c.rect(-120, -70, 240, 140, fill=1, stroke=0)
    c.setFillColorRGB(0.1, 0.15, 0.45)
    for i, t in enumerate(["Fässer!!", "Erst NACH dem Verkauf", "melden. Kein Wort an B.", "– M. B."]):
        c.setFont("SerifBI", 17 if i == 0 else 14); c.drawString(-104, 40 - i * 26, t)
    c.restoreState(); c.setFillGray(0)
    c.setFont("Form", 8.2); c.drawString(B.ML + 320, y - 40, "Lichtbild 9: Klebezettel auf Seite 1")
    c.drawString(B.ML + 320, y - 52, "der Gutachten-Kopie (Original gelb)")
    B.new_page()


def b19():
    B.flip(); B.akte_tab("blau")
    y = B.doc_head("B-19  ·  AKTE BLAU", "E-Mail von Mark Böttcher", "Ausdruck aus der roten Mappe")
    y = B.text(B.ML, y, B.W - B.ML - B.MR - 40, F.MAIL_HEAD, "SerifI", 10, 14) - 10
    bw = B.W - B.ML - B.MR - 40
    bh = 90 + B.lines_h(F.MAIL_TEXT, "Sans", 10.4, bw - 40, 15) + 60
    c.setFillGray(1); c.setStrokeGray(0.6); c.rect(B.ML, y - bh, bw, bh, fill=1, stroke=1); c.setFillGray(0)
    yy = y - 22
    for k, v in F.MAIL:
        c.setFont("SansB", 9.4); c.drawString(B.ML + 16, yy, k + ":"); c.setFont("Sans", 9.4); c.drawString(B.ML + 76, yy, v); yy -= 15
    c.setStrokeGray(0.8); c.line(B.ML + 10, yy + 4, B.ML + bw - 10, yy + 4)
    yy = B.text(B.ML + 16, yy - 16, bw - 40, F.MAIL_TEXT, "Sans", 10.4, 15, gap=6)
    c.setStrokeColorRGB(0.1, 0.2, 0.6); c.setLineWidth(1.4)
    c.line(B.ML + 16, y - 106 - 2, B.ML + 300, y - 106 - 2)
    y -= bh + 22
    B.fc((0.1, 0.2, 0.6)); B.text(B.ML + 20, y, bw - 40, F.MAIL_NOTE, "SerifBI", 12, 17); c.setFillGray(0)
    B.new_page()


def anklage():
    y = B.doc_head("FINALE  ·  FÜR BEIDE", "Anklageschrift", "Staatsanwaltschaft Seebrück · AZ 31 Js 0926/BR")
    y = B.text(B.ML, y, B.W - B.ML - B.MR,
               "Kreuzt gemeinsam an. Dann versiegelt Akte Rot die Anklage in der Web-App unter „Anklage“. Danach beginnt das Verhör.",
               "Serif", 10.4, 14.4) - 6
    for _k, q, opts, _r in F.ANKLAGE:
        c.setFont("SansB", 11.2); c.drawString(B.ML, y, q); y -= 19
        for o in opts:
            c.setStrokeGray(0.2); c.setLineWidth(1); c.rect(B.ML + 4, y - 2, 10, 10, fill=0, stroke=1)
            y = B.text(B.ML + 22, y, B.W - B.ML - B.MR - 30, o, "Serif", 10, 13.2, gap=0) - 5
        y -= 10
    qx = B.W - B.MR - 100
    B.qr(qx, 66, 92, B.PORTAL + "#anklage", "portal")
    c.setFont("SerifI", 10); c.drawRightString(qx - 14, 110, "Anklage versiegeln:"); c.drawRightString(qx - 14, 96, "Web-App, „Anklage“")
    B.new_page()


def verhoer():
    y = B.doc_head("FINALE  ·  FÜR BEIDE", "Das Verhör", "Vernehmungsraum 2 · Dienstag, 10:00 Uhr")
    y = B.text(B.ML, y, B.W - B.ML - B.MR, F.VERHOER_INTRO, "SerifI", 10.8, 15.4) - 10
    bw = B.W - B.ML - B.MR
    bh = 260
    B.fc(B.NIGHT); c.rect(B.ML, y - bh, bw, bh, fill=1, stroke=0)
    c.setFillColorRGB(1, 0.8, 0.35); c.setFont("SansB", 9); c.drawString(B.ML + 18, y - 24, "SO GEHT'S")
    c.setFillGray(1); c.setFont("SansB", 14); c.drawString(B.ML + 18, y - 44, "Beweis vorlegen")
    yy = y - 70
    for i, t in enumerate(["Akte Rot öffnet in der Web-App „Verhör“ (oder scannt den Code). Lest Angelikas Aussage laut vor.",
                           "Überlegt gemeinsam: Welche Akte widerlegt genau diese Aussage?",
                           "Akte Rot tippt auf „Aktenetikett scannen“ und hält die Kamera auf das Etikett unten rechts auf der Akte. "
                           "Oder tippt das Aktenzeichen ein.",
                           "Richtig: Angelika gibt nach, die nächste Runde beginnt. Falsch: Sie blockt, −1 Punkt. Pro Runde gibt es einen Tipp für 1 Punkt.",
                           "Nach fünf Runden kommt das Geständnis. Erst dann umblättern."], 1):
        c.setFillColorRGB(1, 0.8, 0.35); c.setFont("SansB", 11); c.drawString(B.ML + 18, yy, f"{i}.")
        yy = B.text(B.ML + 36, yy, bw - 36 - 160, t, "Serif", 10.4, 14.2, gray=1, gap=5)
    c.setFillGray(0)
    qx, qy = B.ML + bw - 18 - 118, y - 26 - 118
    c.setFillGray(1); c.roundRect(qx - 7, qy - 27, 132, 153, 4, fill=1, stroke=0); c.setFillGray(0)
    B.qr(qx, qy, 118, B.PORTAL + "#verhoer", "portal")
    y -= bh + 20
    c.setFont("SansB", 11); c.drawString(B.ML, y, "Notizen zum Verhör"); y -= 4
    while y > 90:
        y -= 22; c.setStrokeGray(0.7); c.setLineWidth(0.5); c.line(B.ML, y, B.W - B.MR, y)
    B.new_page()


def stopp():
    y = B.doc_head("FINALE  ·  FÜR BEIDE", "Bevor ihr umblättert", "Hat Angelika gestanden?")
    y = B.text(B.ML, y, B.W - B.ML - B.MR,
               "Auf den nächsten Seiten steht, was in der Nacht wirklich geschah – und was aus allen wird. Blättert erst um, wenn die "
               "Web-App das Geständnis gezeigt hat.", "Serif", 11, 15.6) - 20
    bh = 120; by = y - bh
    B.fc(B.ROT); c.roundRect(B.ML, by, B.W - B.ML - B.MR, bh, 8, fill=1, stroke=0)
    c.setFillGray(1); c.setFont("SansB", 40); c.drawCentredString(B.W / 2, by + bh / 2 - 14, "STOPP!"); c.setFillGray(0)
    B.new_page()


def aufloesung1():
    y = B.doc_head("AUFLÖSUNG", "Was in der Nacht geschah", "Freitag, 25. bis Samstag, 26. September")
    for t, d in F.ZEITLEISTE:
        B.fc(B.ROT); c.setFont("MonoB", 10); c.drawRightString(B.ML + 44, y, t); c.setFillGray(0)
        c.setStrokeGray(0.6); c.setLineWidth(1); c.circle(B.ML + 56, y + 3, 3, fill=0, stroke=1)
        y = B.text(B.ML + 68, y, B.W - B.ML - B.MR - 70, d, "Serif", 10.2, 13.6, gap=0) - 9
    B.new_page()


def aufloesung2():
    y = B.doc_head("AUFLÖSUNG", "Die zwei Wendungen", "Warum – und wer noch gelogen hat")
    for h, t in F.GESTAENDNIS:
        B.fc(B.ROT); c.setFont("SansB", 11.5); c.drawString(B.ML, y, "Geständnis · " + h); c.setFillGray(0)
        y = B.text(B.ML, y - 16, B.W - B.ML - B.MR, t, "SerifI", 10, 13.8, gap=0) - 12
    y -= 4
    for h, t in F.AUFLOESUNG:
        B.fc(B.NIGHT); c.setFont("SansB", 11.5); c.drawString(B.ML, y, h); c.setFillGray(0)
        y = B.text(B.ML, y - 16, B.W - B.ML - B.MR, t, "Serif", 10, 13.8, gap=0) - 12
    B.new_page()


def wertung():
    y = B.doc_head("FINALE  ·  FÜR BEIDE", "Urteil und Beförderung", "Eure Sterne für die Ermittlerlaufbahn")
    y = B.text(B.ML, y, B.W - B.ML - B.MR,
               "Akte Rot öffnet in der Web-App „Wertung“. Dort öffnen sich alle Siegel: Wer hatte wann den richtigen Verdacht? "
               "Jeder bekommt seine eigenen Sterne. Akte Blau scannt danach den Beförderungs-Code vom Handy der Spielleitung.",
               "Serif", 10.6, 15) - 10
    bw = B.W - B.ML - B.MR
    for t, s in F.STERNE:
        c.setFont("Serif", 10.6); c.drawString(B.ML + 10, y, t)
        B.fc((0.75, 0.55, 0.1)); c.setFont("SansB", 10.6); c.drawRightString(B.ML + bw - 10, y, s); c.setFillGray(0)
        c.setStrokeGray(0.85); c.setLineWidth(0.4); c.line(B.ML, y - 6, B.ML + bw, y - 6)
        y -= 24
    y -= 10
    c.setFont("SansB", 11.5); c.drawString(B.ML, y, "Dienstgrade"); y -= 18
    for st, r in [(0, "Kommissaranwärter/in"), (3, "Kriminalkommissar/in"), (6, "Kriminaloberkommissar/in"),
                  (10, "Kriminalhauptkommissar/in"), (15, "Erste/r Kriminalhauptkommissar/in"), (21, "Kriminalrat/Kriminalrätin")]:
        c.setFont("MonoB", 10); c.drawString(B.ML + 10, y, f"ab {st:>2} Sternen" if st else "Start"); c.setFont("Serif", 10.4); c.drawString(B.ML + 110, y, r)
        y -= 17
    y -= 8
    B.text(B.ML, y, bw - 140, "Eure Sterne laufen über alle Fälle der Reihe weiter. Neues Handy oder neuer Band? "
           "Gebt einfach eure Dienstnummer vom Ausweis ein.", "SerifI", 10.2, 14)
    B.qr(B.W - B.MR - 110, 70, 100, B.PORTAL + "#wertung", "portal")
    B.new_page()


def epilog():
    y = B.doc_head("EPILOG", "Ein letzter Brief", "Kriminalpolizei Seebrück, Freitag, 2. Oktober")
    bw = B.W - B.ML - B.MR
    bh = B.lines_h(F.EPILOG, "SerifI", 12.4, bw - 60, 18) + 120
    c.setFillColorRGB(0.99, 0.98, 0.94); c.setStrokeGray(0.75); c.rect(B.ML, y - bh, bw, bh, fill=1, stroke=1); c.setFillGray(0)
    yy = B.text(B.ML + 30, y - 40, bw - 60, F.EPILOG, "SerifI", 12.4, 18)
    B.fc(B.INK); c.setFont("SerifBI", 18); c.drawString(B.ML + 30, yy - 14, "J. Wendland"); c.setFillGray(0)
    y -= bh + 40
    c.setFont("SansB", 16); c.drawCentredString(B.W / 2, y, "Fall gelöst.")
    c.setFont("SerifI", 11); c.setFillGray(0.35); c.drawCentredString(B.W / 2, y - 20, "Danke, dass ihr ermittelt habt.")
    c.drawCentredString(B.W / 2, y - 36, "Wie hat euch der Fall gefallen? Eine Rezension hilft uns sehr."); c.setFillGray(0)
    B.new_page()


def build(mod):
    _init(mod)
    B.ACTLABEL[0] = "Finale"
    opener()                     # 65
    ablauf(); beweisliste()      # 66 | 67
    r18(); b18()                 # 68 | 69
    r19(); b19()                 # 70 | 71
    anklage(); verhoer()         # 72 | 73
    stopp()                      # 74
    aufloesung1(); aufloesung2() # 75 | 76
    wertung(); epilog()          # 77 | 78
