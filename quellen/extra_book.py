"""Zusatzseiten (Ausbau auf 100 Seiten). Nutzt die Helfer aus build_farbe und akt2_book."""
from reportlab.lib.utils import simpleSplit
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
        y = B.num_step(i, B.ML, y, t, bw, size=10.8, lead=15) - 16
    y -= 4
    c.setFillColorRGB(0.99, 0.95, 0.85); c.roundRect(B.ML, y - 64, bw, 64, 6, fill=1, stroke=0); c.setFillGray(0)
    c.setFont("SansB", 11); c.drawString(B.ML + 14, y - 22, "Ihr kennt das schon?")
    B.text(B.ML + 14, y - 40, bw - 28, "Dann überspringt den Übungsfall und startet direkt mit Akt 1 auf Seite 12.",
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
    # Skizze: drei Parzellen, Weg, Tor
    sh = 190; sx = B.ML; sy = y - sh
    c.setFillColorRGB(*B.GRASS); c.setStrokeGray(0.6); c.rect(sx, sy, bw, sh, fill=1, stroke=1)
    pw = (bw - 40) / 3
    for i, (nr, name) in enumerate([("11", "Haller"), ("12", "Krüger"), ("13", "leer")]):
        px = sx + 10 + i * (pw + 10)
        c.setFillColorRGB(0.97, 0.95, 0.88); c.rect(px, sy + 60, pw, sh - 70, fill=1, stroke=1)
        c.setFillColorRGB(0.75, 0.6, 0.45); c.rect(px + pw - 62, sy + sh - 56, 52, 40, fill=1, stroke=1)
        c.setFillGray(0); c.setFont("SansB", 10); c.drawString(px + 8, sy + sh - 24, f"Parzelle {nr}")
        c.setFont("Form", 8.5); c.drawString(px + 8, sy + sh - 36, name); c.drawString(px + pw - 58, sy + sh - 66, "Laube")
        if nr == "12":
            c.setFillColorRGB(0.55, 0.45, 0.35); c.rect(px + 30, sy + 76, 34, 34, fill=1, stroke=0)
            c.setFillGray(0); c.setFont("Form", 8); c.drawString(px + 22, sy + 66, "Beet mit Sockel")
            c.setFillColorRGB(0.6, 0.6, 0.6); c.circle(px + 47, sy + 93, 7, fill=1, stroke=0)
            c.setStrokeGray(0.3); c.setLineWidth(1.4); c.line(px + pw / 2 - 12, sy + 60, px + pw / 2 + 12, sy + 60)
            c.setFillGray(0); c.drawString(px + pw / 2 - 10, sy + 48, "Tor")
    c.setFillColorRGB(0.85, 0.8, 0.7); c.rect(sx, sy + 10, bw, 26, fill=1, stroke=0)
    c.setFillGray(0.2); c.setFont("FormB", 8.5); c.drawString(sx + 10, sy + 19, "VEREINSWEG")
    c.drawRightString(sx + bw - 10, sy + 19, "→ Bahnhofsweg (600 m) → Bahnhof Seebrück")
    c.setFillGray(0)
    y = sy - 26
    c.setFont("SansB", 13); c.drawString(B.ML, y, "Wer ist wer?"); y -= 22
    for n, a, d in X.UE_CAST:
        c.setFont("SansB", 11); c.drawString(B.ML, y, n)
        c.setFont("Sans", 10); c.setFillGray(0.45); c.drawString(B.ML + 110, y, a); c.setFillGray(0)
        y = B.text(B.ML + 140, y, bw - 140, d, "Serif", 10.4, 14, gap=0) - 10
    B.new_page()


def _boot(x, y, s=1):
    c.saveState(); c.translate(x, y); c.scale(s, s)
    c.setFillColorRGB(0.45, 0.35, 0.25); c.roundRect(-5, -11, 10, 22, 5, fill=1, stroke=0)
    c.setFillColorRGB(0.98, 0.85, 0.2); c.circle(0, 6, 2.2, fill=1, stroke=0)
    c.restoreState()


def ue_rot():
    B.akte_tab("rot")
    y = B.doc_head("Ü-R  ·  AKTE ROT", "Spurensicherung am Sockel", "Übungsfall · Parzelle 12")
    y = A2.head_line(y, X.UE_ROT_HEAD)
    y -= 6
    y = _rows(y, X.UE_ROT)
    # Skizze Abdrücke
    y -= 8
    bw = B.W - B.ML - B.MR - 40
    _box(B.ML, y, bw, 120, fill=(0.93, 0.9, 0.84))
    c.setFont("FormB", 8.5); c.drawString(B.ML + 10, y - 16, "SKIZZE SPUR A + B  (Maßstab grob)")
    c.setFillColorRGB(0.6, 0.6, 0.6); c.circle(B.ML + 40, y - 70, 14, fill=1, stroke=0)
    c.setFillGray(0); c.setFont("Form", 8); c.drawCentredString(B.ML + 40, y - 98, "Sockel")
    for k in range(9):
        _boot(B.ML + 80 + k * 34, y - 62 - (k % 2) * 16, 0.9)
    c.setStrokeColorRGB(0.4, 0.3, 0.2); c.setLineWidth(1); c.setDash(4, 3)
    c.line(B.ML + 70, y - 46, B.ML + 400, y - 46); c.line(B.ML + 70, y - 96, B.ML + 400, y - 96); c.setDash()
    c.setFillGray(0); c.drawString(B.ML + 410, y - 74, "→ Gartentor")
    c.setFont("Form", 7.5); c.drawString(B.ML + 80, y - 112, "Gestrichelt: Radspuren (Bollerwagen). Kreis gelb: Entenkopf im Profil.")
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
    c.setFillGray(1); c.setFont("SansB", 13); c.drawString(B.ML + 16, y - 42, "Ein Fund aus dem Internet")
    B.text(B.ML + 16, y - 62, bw - 32 - 130, X.UE_BLAU_QR, "Serif", 10.4, 14.4, gray=1)
    c.setFillGray(0)
    qx, qy = B.ML + bw - 16 - 100, y - 16 - 100
    c.setFillGray(1); c.roundRect(qx - 6, qy - 24, 112, 130, 4, fill=1, stroke=0); c.setFillGray(0)
    B.qr(qx, qy, 100, B.PORTAL + "#ueb", "portal")
    B.new_page()


def ue_code():
    y = B.doc_head("ÜBUNGSFALL  ·  FÜR BEIDE", "Übungsfall lösen", "Zwei Fragen. Kein Punktabzug.")
    bw = B.W - B.ML - B.MR
    for k, q, opts in X.UE_Q:
        bh = 30 + len(opts) * 22 + 10
        c.setStrokeGray(0); c.setLineWidth(1); c.rect(B.ML, y - bh, bw, bh, fill=0, stroke=1)
        c.setFont("SansB", 9); c.setFillGray(0.4); c.drawString(B.ML + 14, y - 18, k.upper()); c.setFillGray(0)
        c.setFont("SansB", 12.5); c.drawString(B.ML + 80, y - 18, q)
        yy = y - 44
        for i, o in enumerate(opts, 1):
            c.setLineWidth(0.8); c.rect(B.ML + 80, yy - 3, 11, 11, fill=0, stroke=1)
            c.setFont("SansB", 10.5); c.drawString(B.ML + 100, yy, f"{i}")
            c.setFont("Serif", 10.8); c.drawString(B.ML + 116, yy, o)
            yy -= 22
        y -= bh + 16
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
    c.setFont("Serif", 12); c.drawCentredString(B.W / 2, y - 78, "Blättert um: Akt 1 beginnt.")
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
    # Container-Skizze
    y -= 6
    bx = B.ML + 20; by = y - 130
    c.setFillColorRGB(0.35, 0.5, 0.35); c.roundRect(bx, by, 120, 120, 6, fill=1, stroke=0)
    c.setFillColorRGB(0.2, 0.3, 0.2); c.rect(bx + 30, by + 80, 60, 14, fill=1, stroke=0)
    c.setFillGray(1); c.setFont("SansB", 9); c.drawCentredString(bx + 60, by + 50, "ALTKLEIDER")
    c.setFillColorRGB(0.15, 0.3, 0.7); c.ellipse(bx + 150, by + 10, bx + 220, by + 70, fill=1, stroke=0)
    c.setFillColorRGB(0.85, 0.25, 0.25); c.ellipse(bx + 170, by + 58, bx + 200, by + 80, fill=1, stroke=0)
    c.setFillGray(0); c.setFont("Form", 8); c.drawString(bx + 230, by + 40, "Asservat 23: blauer Müllsack,")
    c.drawString(bx + 230, by + 28, "oben die rote Jacke")
    B.new_page()


def rita_b1():
    B.flip(); B.akte_tab("blau")
    y = B.doc_head("B-17  ·  NACHTRAG 1", "Rita und die rote Jacke", "Zweite Befragung am Montag")
    y = A2.head_line(y, X.RITA3_HEAD) - 2
    y = A2.qa_block(y, X.RITA3, size=9.6, lead=13) - 12
    A2.rule(y + 4); y -= 14
    c.setFont("SansB", 11.5); c.drawString(B.ML, y, "Chat auf Siggis Handy"); y -= 16
    y = A2.head_line(y, X.RITA3_CHAT_HEAD, 8.2) - 4
    bw = B.W - B.ML - B.MR - 40
    for who, t, msg in X.RITA3_CHAT:
        msg = B.noemo(msg)
        own = who == "Siggi"
        lines = simpleSplit(msg, "Sans", 9.8, bw * 0.62 - 20)
        h = 16 + len(lines) * 13 + 6
        x = B.ML + (bw * 0.38 if own else 0)
        c.setFillColorRGB(*((0.86, 0.95, 0.84) if own else (0.95, 0.95, 0.95))); c.roundRect(x, y - h, bw * 0.62, h, 6, fill=1, stroke=0)
        c.setFillGray(0.3); c.setFont("SansB", 8.4); c.drawString(x + 10, y - 12, who); c.drawRightString(x + bw * 0.62 - 10, y - 12, t)
        c.setFillGray(0); yy = y - 26
        for ln in lines:
            c.setFont("Sans", 9.8); c.drawString(x + 10, yy, ln); yy -= 13
        y -= h + 8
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
    # Mikroskop-Skizze
    c.setFont("SansB", 10.5); c.drawString(B.ML, y, "Unter dem Mikroskop (200-fach)"); y -= 14
    r = 62
    for i, (lab, col, curly) in enumerate([("Fasern unter den Nägeln", (0.45, 0.08, 0.1), True),
                                            ("Asservat 23 (Rita)", (0.9, 0.3, 0.3), False)]):
        cx = B.ML + 80 + i * 220; cy = y - r - 6
        c.setFillColorRGB(0.98, 0.97, 0.93); c.setStrokeGray(0.4); c.setLineWidth(1.2); c.circle(cx, cy, r, fill=1, stroke=1)
        c.setStrokeColorRGB(*col); c.setLineWidth(2)
        for k in range(6):
            p = c.beginPath(); x0 = cx - 50; y0 = cy - 40 + k * 16; p.moveTo(x0, y0)
            for s in range(1, 11):
                dy = (5 if s % 2 else -5) if curly else 0.6 * (s % 3 - 1)
                p.lineTo(x0 + s * 10, y0 + dy + (k % 2) * 2)
            c.saveState(); p2 = c.beginPath(); p2.circle(cx, cy, r - 2); c.clipPath(p2, stroke=0, fill=0); c.drawPath(p, stroke=1, fill=0); c.restoreState()
        c.setFillGray(0); c.setFont("Form", 8.6); c.drawCentredString(cx, cy - r - 14, lab)
        c.setFont("Form", 7.6); c.setFillGray(0.4)
        c.drawCentredString(cx, cy - r - 26, "gekräuselt, Schuppen sichtbar: Wolle" if curly else "glatt, gleichmäßig: Kunstfaser"); c.setFillGray(0)
    B.new_page()


def rita_b2():
    B.flip(); B.akte_tab("blau")
    y = B.doc_head("B-17  ·  NACHTRAG 2", "Ritas Fitnessarmband", "Schlafprotokoll Freitag auf Samstag")
    y = A2.head_line(y, X.ARMBAND_HEAD) - 8
    bw = B.W - B.ML - B.MR - 40
    # Handy-Ansicht
    pw, ph = 230, 300
    px = B.ML; py = y - ph
    c.setFillGray(0.12); c.roundRect(px, py, pw, ph, 22, fill=1, stroke=0)
    c.setFillColorRGB(0.1, 0.16, 0.28); c.roundRect(px + 10, py + 14, pw - 20, ph - 28, 14, fill=1, stroke=0)
    c.setFillGray(1); c.setFont("SansB", 12); c.drawString(px + 24, py + ph - 42, "Schlaf · Fr 25.09.")
    c.setFont("Sans", 9); c.setFillColorRGB(0.7, 0.8, 0.95); c.drawString(px + 24, py + ph - 58, "6 Std. 11 Min. · erholsam")
    # Balken 22–5 Uhr
    gx, gy, gw = px + 24, py + ph - 140, pw - 48
    for k, (a, b, lvl) in enumerate([(22.68, 23.33, 1), (23.33, 25.17, 2), (25.17, 28.87, 1)]):
        x0 = gx + (a - 22) / 7 * gw; x1 = gx + (b - 22) / 7 * gw
        c.setFillColorRGB(*((0.35, 0.55, 0.95) if lvl == 2 else (0.55, 0.75, 1))); c.rect(x0, gy, x1 - x0, 20 + lvl * 14, fill=1, stroke=0)
    c.setFillColorRGB(0.7, 0.8, 0.95); c.setFont("Sans", 7.5)
    for h, lab in [(22, "22"), (24, "0"), (26, "2"), (28, "4"), (29, "5")]:
        c.drawCentredString(gx + (h - 22) / 7 * gw, gy - 12, lab)
    yy = gy - 36
    for t, v in X.ARMBAND:
        c.setFillGray(1); c.setFont("MonoB", 8.6); c.drawString(px + 24, yy, t)
        c.setFont("Sans", 8.6); c.drawString(px + 108, yy, v); yy -= 15
    c.setFillGray(0)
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
        B.new_page()


# ======================= Epilog-Seiten =======================
def zeitung():
    y = B.H - B.MT - 6
    bw = B.W - B.ML - B.MR
    c.setFillColorRGB(0.97, 0.96, 0.92); c.rect(B.ML - 10, 60, bw + 20, y - 50, fill=1, stroke=0); c.setFillGray(0)
    c.setFont("SerifB", 30); c.drawCentredString(B.W / 2, y - 30, "Seebrücker Anzeiger")
    c.setLineWidth(1.4); c.line(B.ML, y - 40, B.W - B.MR, y - 40); c.setLineWidth(0.5); c.line(B.ML, y - 44, B.W - B.MR, y - 44)
    c.setFont("Form", 8.5); c.drawString(B.ML, y - 56, X.ZEITUNG_DATE); c.drawRightString(B.W - B.MR, y - 56, "1,90 €")
    y -= 92
    c.setFont("SerifB", 23); c.drawString(B.ML, y, X.ZEITUNG_TITLE); y -= 22
    y = B.text(B.ML, y, bw, X.ZEITUNG_LEAD, "SerifB", 11.4, 15.6) - 6
    colw = (bw - 20) / 2
    paras = X.ZEITUNG_TEXT.split("\n")
    yl = B.text(B.ML, y, colw, "\n".join(paras[:2]), "Serif", 9.8, 13.4, gap=6)
    yr = B.text(B.ML + colw + 20, y, colw, paras[2], "Serif", 9.8, 13.4, gap=6) - 10
    c.setStrokeGray(0.5); c.line(B.ML + colw + 10, y + 10, B.ML + colw + 10, min(yl, yr - 150))
    _box(B.ML + colw + 20, yr, colw, 150, fill=(1, 1, 1), stroke=0.4)
    c.setFont("SansB", 11); c.drawString(B.ML + colw + 30, yr - 20, X.ZEITUNG_BOX_TITLE)
    B.text(B.ML + colw + 30, yr - 38, colw - 20, X.ZEITUNG_BOX, "Serif", 9.4, 12.8)
    y = min(yl, yr - 150) - 20
    c.setLineWidth(1); c.setStrokeGray(0); c.line(B.ML, y + 8, B.W - B.MR, y + 8)
    c.setFont("SansB", 9); c.drawString(B.ML, y - 8, "KURZ NOTIERT"); y -= 26
    for h, t in X.ZEITUNG_KURZ:
        c.setFont("SansB", 9.6); c.drawString(B.ML, y, h + ":")
        y = B.text(B.ML + 80, y, bw - 80, t, "Serif", 9.6, 13, gap=0) - 8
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
    for r in range(8):
        rh = 58
        c.setStrokeGray(0.6); c.setLineWidth(0.6); c.rect(B.ML, y - rh, bw, rh, fill=0, stroke=1)
        x = B.ML
        for _h, f in heads[:-1]:
            x += bw * f; c.line(x, y, x, y - rh)
        y -= rh
    c.setFont("SerifI", 9.6); c.setFillGray(0.4)
    c.drawString(B.ML, y - 18, "Tipp: Mit Bleistift oder Kuli – dieses Blatt darf voll werden."); c.setFillGray(0)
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
    # Seite 1: Akte des nächsten Falls
    y = B.H - B.MT - 10
    c.setFont("SansB", 9); c.setFillGray(0.45); c.drawString(B.ML, y, "VORSCHAU"); c.setFillGray(0)
    y -= 40; c.setFont("SansB", 32); c.drawString(B.ML, y, "Euer nächster Fall")
    y -= 22; c.setFont("SerifI", 12); c.setFillGray(0.3); c.drawString(B.ML, y, "Die Akte liegt schon auf Wendlands Schreibtisch."); c.setFillGray(0)
    y -= 40
    bw = B.W - B.ML - B.MR
    # Aktendeckel
    c.setFillColorRGB(0.86, 0.76, 0.55); c.setStrokeColorRGB(0.6, 0.5, 0.3); c.roundRect(B.ML + 30, y - 380, bw - 60, 380, 6, fill=1, stroke=1)
    c.setFillColorRGB(0.8, 0.7, 0.5); c.roundRect(B.ML + 30, y - 6, 140, 26, 6, fill=1, stroke=0)
    c.setFillGray(0.2); c.setFont("FormB", 9); c.drawString(B.ML + 44, y + 4, "KRIMINALPOLIZEI SEEBRÜCK")
    c.setFillGray(0); c.setFont("Mono", 10); c.drawString(B.ML + 56, y - 40, "AZ 31 Js 1005/HO  ·  VERSCHLUSSSACHE")
    yy = B.text(B.ML + 56, y - 80, bw - 120, X.VORSCHAU, "SerifI", 12.4, 18)
    B.fc(B.INK); c.setFont("SerifBI", 17); c.drawString(B.ML + 56, yy - 10, "J. Wendland"); c.setFillGray(0)
    B.stamp(B.W - B.MR - 120, y - 330, "DEMNÄCHST", -8, 18)
    B.new_page()
    # Seite 2: Dienstnummer + Dank
    y = B.doc_head("BIS ZUM NÄCHSTEN FALL", "Euer Ausweis zählt weiter", "Sterne, Dienstgrad, Dienstnummer")
    y = B.text(B.ML, y, bw, X.VORSCHAU_NOTE, "Serif", 10.8, 15.4) - 16
    for lab in ["Akte Rot · Dienstnummer", "Akte Blau · Dienstnummer"]:
        c.setFont("SansB", 10); c.drawString(B.ML, y, lab)
        c.setStrokeGray(0.4); c.setLineWidth(0.8); c.rect(B.ML + 180, y - 10, 220, 28, fill=0, stroke=1)
        y -= 50
    y -= 40
    c.setFont("SansB", 18); c.drawCentredString(B.W / 2, y, "Fall gelöst.")
    c.setFont("SerifI", 11.5); c.setFillGray(0.35); c.drawCentredString(B.W / 2, y - 24, "Danke, dass ihr ermittelt habt.")
    c.drawCentredString(B.W / 2, y - 42, "Wie hat euch der Fall gefallen? Eine Rezension hilft uns sehr.")
    c.drawCentredString(B.W / 2, y - 60, "Und sie hilft anderen Ermittlerteams, diesen Fall zu finden."); c.setFillGray(0)
    B.new_page()
