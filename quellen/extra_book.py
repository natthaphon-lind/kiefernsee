"""Zusatzseiten (Ausbau auf 100 Seiten). Nutzt die Helfer aus build_farbe und akt2_book."""
from reportlab.lib.utils import simpleSplit
from reportlab.graphics.barcode.qr import QrCodeWidget
from reportlab.graphics.shapes import Drawing
from reportlab.graphics import renderPDF
import extra_data as X
import akt2_book as A2

B = None
c = None


def _init(mod):
    global B, c
    B, c = mod, mod.c
    A2._init(mod)


def _box(x, y, w, h, fill=(0.99, 0.98, 0.94), stroke=0.75):
    c.setFillColorRGB(*fill); c.setStrokeGray(stroke); c.setLineWidth(0.6); c.rect(x, y - h, w, h, fill=1, stroke=1); c.setFillGray(0)


def _rows(y, rows, x=None, w=None, lw=104, size=10, lead=13.8):
    x = B.ML if x is None else x
    w = w or (B.W - B.ML - B.MR - 40)
    for k, v in rows:
        c.setFont("FormB", 8.8); c.drawString(x, y, k.upper())
        y = B.text(x + lw, y, w - lw, v, "Form", size, lead, gap=0) - 10
    return y


# ======================= Übungsfall (Seite 6–11) =======================
def ue_intro():
    y = B.doc_head("ÜBUNGSFALL  ·  FÜR BEIDE", "Bevor es ernst wird", "Ein Übungsfall aus der Polizeischule · etwa 10 Minuten")
    bw = B.W - B.ML - B.MR
    bh = B.lines_h(X.UE_WENDLAND, "SerifI", 11.4, bw - 60, 16.4) + 74
    _box(B.ML, y, bw, bh)
    yy = B.text(B.ML + 30, y - 30, bw - 60, X.UE_WENDLAND, "SerifI", 11.4, 16.4)
    B.fc(B.INK); c.setFont("SerifBI", 16); c.drawString(B.ML + 30, yy - 10, "J. Wendland"); c.setFillGray(0)
    y -= bh + 30
    c.setFont("SansB", 13); c.drawString(B.ML, y, "So geht der Übungsfall"); y -= 26
    for i, t in enumerate(X.UE_STEPS, 1):
        y = min(B.num_step(i, B.ML, y, t, bw, size=10.8, lead=15) - 16, y - 32)
    y -= 4
    c.setFillColorRGB(0.99, 0.95, 0.85); c.roundRect(B.ML, y - 64, bw, 64, 6, fill=1, stroke=0); c.setFillGray(0)
    c.setFont("SansB", 11); c.drawString(B.ML + 14, y - 22, "Ihr kennt das schon?")
    B.text(B.ML + 14, y - 40, bw - 28, "Dann überspringt den Übungsfall und startet direkt mit dem Prolog auf Seite 12.",
           "Serif", 10.4, 14)
    B.new_page()


def _zwerg(x, y, s=1.0, col=(0.78, 0.12, 0.14)):
    c.saveState(); c.translate(x, y); c.scale(s, s)
    c.setStrokeGray(0.25); c.setLineWidth(1)
    c.setFillColorRGB(*col); p = c.beginPath(); p.moveTo(-12, 40); p.lineTo(0, 68); p.lineTo(12, 40); p.close(); c.drawPath(p, fill=1, stroke=1)
    c.setFillColorRGB(0.95, 0.82, 0.72); c.circle(0, 33, 9, fill=1, stroke=1)
    c.setFillColorRGB(0.97, 0.97, 0.95); p = c.beginPath(); p.moveTo(-9, 30); p.lineTo(9, 30); p.lineTo(0, 12); p.close(); c.drawPath(p, fill=1, stroke=1)
    c.setFillColorRGB(0.2, 0.38, 0.62); c.roundRect(-13, 0, 26, 24, 6, fill=1, stroke=1)
    c.restoreState(); c.setFillGray(0)


def ue_fall():
    y = B.doc_head("ÜBUNGSFALL  ·  FÜR BEIDE", X.UE_TITLE, "Kleingartenverein „Am Mühlbach“, Seebrück · Mittwoch, 16. September")
    bw = B.W - B.ML - B.MR
    y = B.text(B.ML, y, bw, X.UE_LAGE, "Serif", 10.8, 15.4) - 10
    # Fotos: Tatort (Lichtbild Ü-1) + Gustav vorher
    ph = 200; tw = ph * 1.5; gw = ph * 1122 / 1402
    sy = y - 6 - ph
    B.photo("ue_tatort.jpg", B.ML + 5, sy, tw, ph)
    B.photo("ue_gustav.jpg", B.ML + bw - 5 - gw, sy, gw, ph)
    for fx, fy, t in [(0.20, 0.30, "Parzelle 11 · Haller"), (0.78, 0.12, "Laube Krüger"),
                      (0.57, 0.47, "Tor → Vereinsweg"), (0.44, 0.93, "Sockel")]:
        tx, ty = B.ML + 5 + fx * tw, sy + (1 - fy) * ph
        c.setFont("SansB", 7.6); sw = c.stringWidth(t, "SansB", 7.6)
        tx = min(max(tx - sw / 2 - 4, B.ML + 8), B.ML + 2 + tw - sw - 8)
        c.setFillColorRGB(1, 0.86, 0.2); c.roundRect(tx, ty - 4, sw + 8, 12, 2, fill=1, stroke=0)
        c.setFillGray(0); c.drawString(tx + 4, ty - 0.5, t)
    c.setFont("Sans", 7.5); c.setFillGray(0.35)
    c.drawString(B.ML, sy - 18, "Lichtbild Ü-1: Parzelle 12, Mittwoch 9:30 Uhr. Vom Tor 600 m über den Bahnhofsweg zum Bahnhof Seebrück.")
    c.drawRightString(B.ML + bw, sy - 30, "Gustav im Sommer (Foto: Paul Krüger)")
    c.setFillGray(0)
    sy -= 30
    y = sy - 26
    c.setFont("SansB", 13); c.drawString(B.ML, y, "Wer ist wer?"); y -= 22
    for n, a, d in X.UE_CAST:
        c.setFont("SansB", 11); c.drawString(B.ML, y, n)
        c.setFont("Sans", 10); c.setFillGray(0.45); c.drawString(B.ML + 110, y, a); c.setFillGray(0)
        y = B.text(B.ML + 140, y, bw - 140, d, "Serif", 10.4, 14, gap=0) - 10
    B.new_page()


def ue_rot():
    B.akte_tab("rot")
    y = B.doc_head("Ü-R  ·  AKTE ROT", "Spurensicherung am Sockel", "Übungsfall · Parzelle 12")
    y = A2.head_line(y, X.UE_ROT_HEAD)
    y -= 6
    y = _rows(y, X.UE_ROT)
    bw = B.W - B.ML - B.MR - 40
    # Foto Haller-Schuhe + QR-Kasten „Foto Spur A“ (nur in der Web-App)
    y -= 10
    pw = (bw - 24) / 2; ph = pw / 1.5
    B.photo("ue_schuhe.jpg", B.ML + 5, y - ph, pw, ph)
    c.setFont("Sans", 7.5); c.setFillGray(0.35)
    c.drawString(B.ML, y - ph - 18, "Lichtbild Ü-3: Gartenschuhe vor Laube 11, Gr. 46")
    c.setFillGray(0)
    bx = B.ML + pw + 24; bwid = B.ML + bw - bx; bh = ph + 10
    B.fc(B.NIGHT); c.rect(bx, y - bh + 5, bwid, bh, fill=1, stroke=0)
    c.setFillColorRGB(1, 0.8, 0.35); c.setFont("SansB", 8.5); c.drawString(bx + 12, y - 14, "NUR IN DER WEB-APP")
    c.setFillGray(1); c.setFont("SansB", 12); c.drawString(bx + 12, y - 32, "Foto Spur A")
    q = 74
    B.text(bx + 12, y - 48, bwid - 24 - q - 8, X.UE_ROT_QR, "Serif", 8.8, 12, gray=1)
    c.setFillGray(0)
    qx, qy = bx + bwid - 12 - q, y - 20 - q
    c.setFillGray(1); c.roundRect(qx - 5, qy - 20, q + 10, q + 26, 4, fill=1, stroke=0); c.setFillGray(0)
    B.qr(qx, qy, q, B.PORTAL + "#uebspur", "portal")
    B.new_page()


def ue_blau():
    B.flip(); B.akte_tab("blau")
    y = B.doc_head("Ü-B  ·  AKTE BLAU", "Befragungen", "Übungsfall · Mittwochvormittag")
    y = A2.head_line(y, X.UE_BLAU_HEAD) - 4
    for name, rows in X.UE_BLAU:
        c.setFont("SansB", 11.5); c.drawString(B.ML, y, name); y -= 16
        y = A2.qa_block(y, rows, size=9.6, lead=13) - 8
    y -= 4
    bw = B.W - B.ML - B.MR - 40
    B.fc(B.NIGHT); c.rect(B.ML, y - 150, bw, 150, fill=1, stroke=0)
    c.setFillColorRGB(1, 0.8, 0.35); c.setFont("SansB", 9); c.drawString(B.ML + 16, y - 22, "NUR IN DER WEB-APP")
    c.setFillGray(1); c.setFont("SansB", 13); c.drawString(B.ML + 16, y - 42, "Klassenblog der 5b · gesperrt")
    B.text(B.ML + 16, y - 62, bw - 32 - 130, X.UE_BLAU_QR, "Serif", 9.8, 13.4, gray=1)
    c.setFillGray(0)
    qx, qy = B.ML + bw - 16 - 100, y - 16 - 100
    c.setFillGray(1); c.roundRect(qx - 6, qy - 24, 112, 130, 4, fill=1, stroke=0); c.setFillGray(0)
    B.qr(qx, qy, 100, B.PORTAL + "#ueb", "portal")
    B.new_page()


def ue_code():
    y = B.doc_head("ÜBUNGSFALL  ·  FÜR BEIDE", "Übungsfall lösen", "Drei Fragen. Kein Punktabzug.")
    bw = B.W - B.ML - B.MR
    for k, q, opts in X.UE_Q:
        bh = 30 + len(opts) * 19 + 6
        c.setStrokeGray(0); c.setLineWidth(1); c.rect(B.ML, y - bh, bw, bh, fill=0, stroke=1)
        c.setFont("SansB", 9); c.setFillGray(0.4); c.drawString(B.ML + 14, y - 18, k.upper()); c.setFillGray(0)
        c.setFont("SansB", 12.5); c.drawString(B.ML + 80, y - 18, q)
        yy = y - 44
        for i, o in enumerate(opts, 1):
            c.setLineWidth(0.8); c.rect(B.ML + 80, yy - 3, 11, 11, fill=0, stroke=1)
            c.setFont("SansB", 10.5); c.drawString(B.ML + 100, yy, f"{i}")
            c.setFont("Serif", 10.8); c.drawString(B.ML + 116, yy, o)
            yy -= 19
        y -= bh + 12
    y -= 6
    bh = 170
    B.fc(B.NIGHT); c.rect(B.ML, y - bh, bw, bh, fill=1, stroke=0)
    c.setFillColorRGB(1, 0.8, 0.35); c.setFont("SansB", 9); c.drawString(B.ML + 18, y - 24, "SO PRÜFT IHR")
    c.setFillGray(1); c.setFont("SansB", 14); c.drawString(B.ML + 18, y - 44, "Erst einigen, dann prüfen.")
    yy = y - 70
    for i, t in enumerate(["Kreuzt gemeinsam je eine Antwort an.",
                           "Einer öffnet in der Web-App „Übungsfall“ (oder scannt den Code) und wählt dieselben Antworten.",
                           "Die Web-App sagt euch, ob es stimmt, und erklärt die Lösung. Im echten Fall kostet jeder Fehlversuch Punkte."], 1):
        c.setFillColorRGB(1, 0.8, 0.35); c.setFont("SansB", 11); c.drawString(B.ML + 18, yy, f"{i}.")
        yy = B.text(B.ML + 36, yy, bw - 36 - 160, t, "Serif", 10.6, 14.6, gray=1, gap=5)
    c.setFillGray(0)
    qx, qy = B.ML + bw - 18 - 110, y - 26 - 110
    c.setFillGray(1); c.roundRect(qx - 7, qy - 27, 124, 145, 4, fill=1, stroke=0); c.setFillGray(0)
    B.qr(qx, qy, 110, B.PORTAL + "#uebcode", "portal")
    B.new_page()


def ue_learn():
    y = B.doc_head("ÜBUNGSFALL  ·  FÜR BEIDE", "Bestanden!", "Vier Dinge, die ihr für den echten Fall mitnehmt")
    bw = B.W - B.ML - B.MR
    for i, (h, t) in enumerate(X.UE_LEARN, 1):
        hh = B.lines_h(t, "Serif", 10.6, bw - 90, 15) + 40
        c.setStrokeGray(0.75); c.setLineWidth(1); c.roundRect(B.ML, y - hh, bw, hh, 6, fill=0, stroke=1)
        B.fc(B.NIGHT); c.circle(B.ML + 32, y - 28, 15, fill=1, stroke=0)
        c.setFillGray(1); c.setFont("SansB", 15); c.drawCentredString(B.ML + 32, y - 33, str(i)); c.setFillGray(0)
        c.setFont("SansB", 12.5); c.drawString(B.ML + 64, y - 26, h)
        B.text(B.ML + 64, y - 44, bw - 90, t, "Serif", 10.6, 15, gap=0)
        y -= hh + 14
    y -= 20
    B.fc(B.ROT); c.roundRect(B.ML, y - 120, bw, 120, 8, fill=1, stroke=0)
    c.setFillGray(1); c.setFont("SansB", 22); c.drawCentredString(B.W / 2, y - 52, "Jetzt wird es ernst.")
    c.setFont("Serif", 12); c.drawCentredString(B.W / 2, y - 78, "Blättert um: Der Fall beginnt.")
    c.setFillGray(0)
    B.new_page()


def uebungsfall():
    ue_intro(); ue_fall()      # 6 | 7
    ue_rot(); ue_blau()        # 8 | 9
    ue_code(); ue_learn()      # 10 | 11


# ======================= Nebenspur Rita (Akt 3) =======================
def rita_r1():
    B.akte_tab("rot")
    y = B.doc_head("R-17  ·  NACHTRAG 1", "Der Sack im Container", "Altkleidercontainer an der Schranke")
    y = A2.head_line(y, X.CONT_HEAD) - 2
    y = A2.qa_block(y, X.CONT_AUSSAGE, size=9.6, lead=13) - 10
    A2.rule(y + 4); y -= 14
    c.setFont("SansB", 11.5); c.drawString(B.ML, y, "Sicherstellung"); y -= 18
    y = _rows(y, X.CONT_FUND)
    # Foto der Spurensicherung
    y -= 4
    pw = B.W - B.ML - B.MR - 40 - 10; ph = min(pw / 1.5, y - 90); pw = ph * 1.5
    B.photo("container.jpg", B.ML + 5, y - ph, pw, ph,
            caption="Lichtbild: Altkleidercontainer an der Schranke, Asservat 23 nach der Entnahme (Montag, 14:05 Uhr)")
    B.new_page()


def rita_b1():
    B.flip(); B.akte_tab("blau")
    y = B.doc_head("B-17  ·  NACHTRAG 1", "Rita und die rote Jacke", "Zweite Befragung am Montag")
    y = A2.head_line(y, X.RITA3_HEAD) - 2
    y = A2.qa_block(y, X.RITA3, size=9.6, lead=13) - 12
    A2.rule(y + 4); y -= 14
    c.setFont("SansB", 11.5); c.drawString(B.ML, y, "Chat auf Siggis Handy"); y -= 16
    y = A2.head_line(y, X.RITA3_CHAT_HEAD, 8.2) - 4
    B.chat_export(B.ML, y, B.W - B.ML - B.MR - 40, X.RITA3_CHAT, "Siggi", [("Gerät", "Smartphone S. Kowalski, freiwillig vorgelegt"),
                  ("Chat", "Privatchat mit Rita Schäfer")], photo_name="handy_siggi.jpg", ph=150, own_label="S. Kowalski", size=9.4, lead=12.4)
    B.new_page()


def rita_r2():
    B.akte_tab("rot")
    y = B.doc_head("R-17  ·  NACHTRAG 2", "Faservergleich", "Kriminaltechnik Seebrück")
    y = A2.head_line(y, X.FASER_HEAD) - 4
    bw = B.W - B.ML - B.MR - 40
    hh = sum(B.lines_h(v, "Form", 10, bw - 140, 14) + 12 for _, v in X.FASER) + 24
    _box(B.ML, y, bw, hh, fill=(0.97, 0.97, 0.98))
    _rows(y - 22, X.FASER, x=B.ML + 14, w=bw - 14, lw=110)
    y -= hh + 24
    # Mikroskop-Aufnahmen (Fotos)
    c.setFont("SansB", 10.5); c.drawString(B.ML, y, "Unter dem Mikroskop (200-fach)"); y -= 14
    d = min((bw - 30) / 2, y - 110)
    for i, (img, lab, sub) in enumerate([("faser_wolle.jpg", "Fasern unter den Nägeln", "gekräuselt, Schuppen sichtbar: Wolle"),
                                         ("faser_acryl.jpg", "Asservat 23 (Rita)", "glatt, gleichmäßig: Kunstfaser")]):
        fx = B.ML + 5 + i * (d + 30)
        B.photo(img, fx, y - d - 4, d, d)
        c.setFillGray(0); c.setFont("Form", 8.6); c.drawCentredString(fx + d / 2, y - d - 22, lab)
        c.setFont("Form", 7.6); c.setFillGray(0.4); c.drawCentredString(fx + d / 2, y - d - 34, sub); c.setFillGray(0)
    B.new_page()


def rita_b2():
    B.flip(); B.akte_tab("blau")
    y = B.doc_head("B-17  ·  NACHTRAG 2", "Ritas Fitnessarmband", "Schlafprotokoll Freitag auf Samstag")
    y = A2.head_line(y, X.ARMBAND_HEAD) - 8
    bw = B.W - B.ML - B.MR - 40
    # Foto: Ritas Handy mit Schlafauswertung (Beweismittelbeutel)
    ph = 300; pw = ph * 1086 / 1448
    px = B.ML + 5; py = y - ph - 4
    B.photo("schlaf_handy.jpg", px, py, pw, ph)
    yy = py - 24
    c.setFont("FormB", 9); c.drawString(px, yy, "Auswertung Armband (Kriminaltechnik)"); yy -= 15
    for t, v in X.ARMBAND:
        c.setFont("MonoB", 8.6); c.drawString(px, yy, t)
        c.setFont("Form", 8.6); c.drawString(px + 84, yy, v); yy -= 13
    pw += 5
    tx = px + pw + 24; tw = B.ML + bw - tx
    yy = B.text(tx, y - 6, tw, X.ARMBAND_NOTE, "Form", 10, 14) - 10
    B.text(tx, yy, tw, X.ARMBAND_RITA, "SerifI", 10.4, 14.6)
    B.new_page()


def rita():
    rita_r1(); rita_b1()
    rita_r2(); rita_b2()


# ======================= Asservatenkammer (Finale) =======================
def asservatenkammer():
    import finale_book as FB
    rot, blau = FB.all_files()
    for lab, items, col, sub in [("AKTE ROT", rot, B.ROT, "Teil 1: alle Akten von Akte Rot"),
                                 ("AKTE BLAU", blau, B.BLAU, "Teil 2: alle Akten von Akte Blau")]:
        y = B.doc_head("FINALE  ·  FÜR BEIDE", "Asservatenkammer · " + lab.title().replace("Akte ", ""), sub)
        y = B.text(B.ML, y + 4, B.W - B.ML - B.MR,
                   "Hier liegen alle Aktenetiketten an einem Ort. Im Verhör scannt Akte Rot das passende Etikett, ohne zu blättern.",
                   "SerifI", 10, 13.6) - 4
        cols, q = 4, 50
        cw = (B.W - B.ML - B.MR) / cols; rh = 113
        for i, (code, t) in enumerate(items):
            x = B.ML + (i % cols) * cw; yy = y - (i // cols) * rh
            c.setFillColorRGB(0.97, 0.95, 0.88); c.setStrokeGray(0.6); c.setLineWidth(0.5)
            c.rect(x + 4, yy - rh + 8, cw - 8, rh - 10, fill=1, stroke=1)
            B.fc(col); c.rect(x + 4, yy - 16, cw - 8, 14, fill=1, stroke=0)
            c.setFillGray(1); c.setFont("MonoB", 9.5); c.drawString(x + 10, yy - 12, code); c.setFillGray(0)
            from reportlab.graphics.barcode.qr import QrCodeWidget
            from reportlab.graphics.shapes import Drawing
            from reportlab.graphics import renderPDF
            w = QrCodeWidget("KS:" + code.replace("-", "")); w.barWidth = q; w.barHeight = q; w.barBorder = 1
            d = Drawing(q, q); d.add(w); renderPDF.draw(d, c, x + cw / 2 - q / 2, yy - 20 - q)
            ln = simpleSplit(t, "Form", 7.6, cw - 16)[:2]
            for k, s in enumerate(ln):
                c.setFont("Form", 7.6); c.drawCentredString(x + cw / 2, yy - 82 - k * 9.5, s)
        if lab == "AKTE BLAU":
            _stopp_feld(y, cw, rh, len(items))
        B.new_page()


def _stopp_feld(y, cw, rh, n):
    """Rotes STOPP-Feld im freien Platz nach dem letzten Etikett (rechte Seite vor der Auflösung)."""
    cols = 4
    i = n if n % cols else n  # nächstes freies Feld
    span = cols - (i % cols)
    x = B.ML + (i % cols) * cw; yy = y - (i // cols) * rh
    w = span * cw - 8; h = rh - 10
    B.fc(B.ROT); c.roundRect(x + 4, yy - rh + 8, w, h, 6, fill=1, stroke=0)
    c.setFillGray(1); c.setFont("SansB", 22); c.drawCentredString(x + 4 + w / 2, yy - 40, "STOPP!")
    c.setFont("Serif", 8.4)
    for k, t in enumerate(["Dahinter: die Auflösung.", "Erst umblättern, wenn", "die Web-App das",
                           "Geständnis zeigt."]):
        c.drawCentredString(x + 4 + w / 2, yy - 58 - k * 10.5, t)
    c.setFillGray(0)


# ======================= Epilog-Seiten =======================
def zeitung():
    y = B.H - B.MT - 6
    bw = B.W - B.ML - B.MR
    ph = 520; pw = ph * 1086 / 1448
    B.photo("zeitung.jpg", B.ML + (bw - pw) / 2, y - ph, pw, ph)
    y -= ph + 26
    colw = (bw - 20) / 2
    paras = X.ZEITUNG_TEXT.split("\n")
    c.setFont("SansB", 8.4); c.setFillGray(0.35); c.drawString(B.ML, y + 4, "AUS DEM ARTIKEL"); c.setFillGray(0)
    yl = B.text(B.ML, y - 10, colw, paras[2], "Serif", 9.4, 12.8)
    c.setFont("SansB", 9.4); c.drawString(B.ML + colw + 20, y - 10, X.ZEITUNG_BOX_TITLE)
    B.text(B.ML + colw + 20, y - 24, colw, X.ZEITUNG_BOX, "Serif", 9.4, 12.8)
    B.new_page()


def dienstbuch():
    y = B.doc_head("NACH DEM FALL", "Das Dienstbuch", "Wer hat am Kiefernsee ermittelt?")
    bw = B.W - B.ML - B.MR
    y = B.text(B.ML, y, bw, X.DIENSTBUCH_INTRO, "Serif", 10.6, 15) - 10
    heads = [("Datum", 0.14), ("Akte Rot", 0.25), ("Akte Blau", 0.25), ("Sterne", 0.12), ("Dienstgrad danach", 0.24)]
    x = B.ML
    B.fc(B.NIGHT); c.rect(B.ML, y - 22, bw, 22, fill=1, stroke=0); c.setFillGray(1)
    for h, f in heads:
        c.setFont("SansB", 9.4); c.drawString(x + 6, y - 15, h); x += bw * f
    c.setFillGray(0); y -= 22
    for r in range(7):
        rh = 58
        c.setStrokeGray(0.6); c.setLineWidth(0.6); c.rect(B.ML, y - rh, bw, rh, fill=0, stroke=1)
        x = B.ML
        for _h, f in heads[:-1]:
            x += bw * f; c.line(x, y, x, y - rh)
        y -= rh
    c.setFont("SerifI", 9.6); c.setFillGray(0.4)
    c.drawString(B.ML, y - 18, "Tipp: Mit Bleistift oder Kuli – dieses Blatt darf voll werden."); c.setFillGray(0)
    # Download-Kasten (QR auf Weiterleitung dienstbuch.html -> dienstbuch.pdf)
    kh = 96; ky = y - 34 - kh
    c.setFillColorRGB(0.97, 0.97, 0.95); c.setStrokeGray(0.75); c.setLineWidth(0.8)
    c.roundRect(B.ML, ky, bw, kh, 6, fill=1, stroke=1); c.setFillGray(0)
    q = 76; qx = B.ML + bw - q - 12; qy = ky + (kh - q) / 2
    w = QrCodeWidget(B.PORTAL + X.DIENSTBUCH_PFAD); w.barWidth = q; w.barHeight = q; w.barBorder = 2
    c.setFillGray(1); c.rect(qx - 2, qy - 2, q + 4, q + 4, fill=1, stroke=0); c.setFillGray(0)
    d = Drawing(q, q); d.add(w); renderPDF.draw(d, c, qx, qy)
    c.setFont("SansB", 12); c.drawString(B.ML + 16, ky + kh - 26, "Mehr Platz für den nächsten Fall?")
    B.text(B.ML + 16, ky + kh - 46, bw - 130, "Scannt den Code: Dort gibt es das Dienstbuch als PDF zum Ausdrucken. "
           "Legt das Blatt ins Buch und tragt dort jeden weiteren Fall ein.", "Serif", 10, 14)
    B.new_page()


def loesungswege():
    for akt, titel, items in X.LOESUNG:
        y = B.doc_head("SO HÄTTET IHR ES LÖSEN KÖNNEN  ·  " + akt, titel, "Die Spurenketten – und die Fallen auf dem Weg")
        bw = B.W - B.ML - B.MR
        for frage, kette, schluss, falle in items:
            c.setFont("SansB", 12); B.fc(B.NIGHT); c.drawString(B.ML, y, frage); c.setFillGray(0); y -= 8
            # Kette
            for code, t in kette:
                y -= 19
                col = B.ROT if code.startswith("R") else B.BLAU if code.startswith("B") else (0.4, 0.4, 0.4)
                tw = c.stringWidth(code, "MonoB", 8.6) + 10
                B.fc(col); c.roundRect(B.ML + 10, y - 3, tw, 13, 3, fill=1, stroke=0)
                c.setFillGray(1); c.setFont("MonoB", 8.6); c.drawString(B.ML + 15, y, code); c.setFillGray(0)
                c.setFont("Serif", 10.6); c.drawString(B.ML + 20 + max(tw, 74), y, t)
            y -= 20
            c.setFont("SansB", 10.4); B.fc((0.1, 0.45, 0.2)); c.drawString(B.ML + 10, y, "→  " + schluss); c.setFillGray(0)
            y -= 16
            c.setFont("SansB", 9); B.fc(B.ROT); c.drawString(B.ML + 10, y, "FALLE:"); c.setFillGray(0)
            y = B.text(B.ML + 56, y, bw - 66, falle, "SerifI", 10.2, 14, gap=0) - 26
        B.new_page()


def nochmal():
    for kopf, titel, sub, items in [("NOCHMAL SPIELEN", "Noch einmal ermitteln", "Das Buch bleibt heil – der Fall geht weiter", X.NOCHMAL),
                                    ("NOCHMAL SPIELEN", "Varianten", "Mehr Leute, weniger Leute, mehr Druck", X.VARIANTEN)]:
        y = B.doc_head(kopf, titel, sub)
        bw = B.W - B.ML - B.MR
        for i, (h, t) in enumerate(items, 1):
            hh = B.lines_h(t, "Serif", 10.6, bw - 90, 15) + 42
            c.setStrokeGray(0.75); c.setLineWidth(1); c.roundRect(B.ML, y - hh, bw, hh, 6, fill=0, stroke=1)
            B.fc(B.ROT if i % 2 else B.BLAU); c.circle(B.ML + 32, y - 28, 15, fill=1, stroke=0)
            c.setFillGray(1); c.setFont("SansB", 15); c.drawCentredString(B.ML + 32, y - 33, str(i)); c.setFillGray(0)
            c.setFont("SansB", 12.5); c.drawString(B.ML + 64, y - 26, h)
            B.text(B.ML + 64, y - 44, bw - 90, t, "Serif", 10.6, 15, gap=0)
            y -= hh + 14
        if items is X.NOCHMAL:
            y -= 6
            c.setFillColorRGB(0.99, 0.95, 0.85); c.roundRect(B.ML, y - 70, bw, 70, 6, fill=1, stroke=0); c.setFillGray(0)
            c.setFont("SansB", 11); c.drawString(B.ML + 14, y - 22, "Neues Spiel in der Web-App")
            B.text(B.ML + 14, y - 40, bw - 28, "Menü „Für beide“ → „Neues Spiel“. Das löscht nur den Spielstand dieses Falls. "
                   "Ausweis, Sterne und Dienstnummer bleiben.", "Serif", 10.2, 14)
        B.new_page()


def vorschau():
    bw = B.W - B.ML - B.MR
    # Seite 101: Epilog an die Leser (Vorschau Band 2 vorerst raus, Harry 12.12.)
    y = B.doc_head(*X.LESER_HEAD)
    y = B.text(B.ML, y, bw, X.LESER_TEXT, "Serif", 11.4, 16.6, gap=9)
    B.fc(B.INK); c.setFont("SerifBI", 18); c.drawString(B.ML, y - 8, X.LESER_NAME); c.setFillGray(0)
    B.new_page()
    # Seite 102: Dienstnummer, Rezension, Kontakt
    y = B.doc_head("BIS ZUM NÄCHSTEN FALL", "Euer Ausweis zählt weiter", "Sterne, Dienstgrad, Dienstnummer")
    y = B.text(B.ML, y, bw, X.VORSCHAU_NOTE, "Serif", 10.8, 15.4) - 16
    for lab in ["Akte Rot · Dienstnummer", "Akte Blau · Dienstnummer"]:
        c.setFont("SansB", 10); c.drawString(B.ML, y, lab)
        c.setStrokeGray(0.4); c.setLineWidth(0.8); c.rect(B.ML + 180, y - 10, 220, 28, fill=0, stroke=1)
        y -= 50
    y -= 30
    c.setFont("SansB", 18); c.drawCentredString(B.W / 2, y, "Fall gelöst.")
    c.setFont("SerifI", 11.5); c.setFillGray(0.35); c.drawCentredString(B.W / 2, y - 24, "Danke, dass ihr ermittelt habt."); c.setFillGray(0)
    y -= 60
    # zwei Kästen: Rezension (QR) und Kontakt
    gap = 18; kw = (bw - gap) / 2; kh = 190
    for k, x in enumerate([B.ML, B.ML + kw + gap]):
        c.setFillColorRGB(0.97, 0.97, 0.95); c.setStrokeGray(0.75); c.setLineWidth(0.8); c.roundRect(x, y - kh, kw, kh, 6, fill=1, stroke=1); c.setFillGray(0)
    q = 96; qx = B.ML + 16; qy = y - kh + 18
    w = QrCodeWidget(B.PORTAL + X.REZENSION_PFAD); w.barWidth = q; w.barHeight = q; w.barBorder = 2
    c.setFillGray(1); c.rect(qx - 2, qy - 2, q + 4, q + 4, fill=1, stroke=0); c.setFillGray(0)
    d = Drawing(q, q); d.add(w); renderPDF.draw(d, c, qx, qy)
    c.setFont("SansB", 12); c.drawString(B.ML + 16, y - 28, "Wie hat euch der Fall gefallen?")
    B.text(B.ML + q + 28, y - 60, kw - q - 40, "Scannt den Code und schreibt eine ehrliche Rezension. Das dauert zwei Minuten und hilft sehr.", "Serif", 10, 14)
    x2 = B.ML + kw + gap + 16
    c.setFont("SansB", 12); c.drawString(x2, y - 28, "Etwas klappt nicht?")
    yy = B.text(x2, y - 52, kw - 32, "Ein Rätsel hakt oder die Web-App streikt? "
                "Schreibt mir, ich lese jede Nachricht:", "Serif", 10, 14)
    c.setFont("MonoB", 10.5); c.drawString(x2, yy - 8, X.KONTAKT_MAIL)
    B.text(x2, yy - 34, kw - 32, "Ideen für den nächsten Fall? Tragt sie in der Web-App unter „Eure Meinung“ ein.", "SerifI", 9.6, 13.4)
    B.new_page()
