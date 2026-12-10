"""Buchseiten für Akt 3 „Die Wahrheit am Steg“ (Seite 53–74). Nutzt die Helfer aus build_farbe und akt2_book."""
import random
from reportlab.lib.utils import simpleSplit
from reportlab.pdfbase import pdfmetrics
import akt3_data as A
import akt2_book as A2

B = None
c = None


def _init(mod):
    global B, c
    B, c = mod, mod.c


def box(y, h, fill=(0.99, 0.95, 0.85)):
    c.setFillColorRGB(*fill); c.roundRect(B.ML, y - h, B.W - B.ML - B.MR - 40, h, 6, fill=1, stroke=0); c.setFillGray(0)


# ---------------- Einstieg ----------------
def opener():
    y = B.H - B.MT - 10
    c.setFont("SansB", 9); c.setFillGray(0.45); c.drawString(B.ML, y, "AKT 3  ·  FÜR BEIDE"); c.setFillGray(0)
    y -= 46; c.setFont("SansB", 34); c.drawString(B.ML, y, A.TITLE)
    y -= 22; c.setFont("SerifI", 12); c.setFillGray(0.3); c.drawString(B.ML, y, "Die Nacht, Minute für Minute · " + A.DATE_LINE); c.setFillGray(0)
    y -= 30
    bw = B.W - B.ML - B.MR
    bh = B.lines_h(A.LAGEBERICHT, "Serif", 10.8, bw - 50, 15.6) + 4 * 8 + 110
    c.setFillColorRGB(0.99, 0.98, 0.94); c.setStrokeGray(0.75); c.setLineWidth(0.6)
    c.rect(B.ML, y - bh, bw, bh, fill=1, stroke=1); c.setFillGray(0)
    c.setFont("FormB", 8.6); c.setFillGray(0.4)
    c.drawString(B.ML + 24, y - 22, "KRIMINALPOLIZEI SEEBRÜCK  ·  AZ 31 Js 0926/BR  ·  LAGEBERICHT NR. 3"); c.setFillGray(0)
    yy = B.text(B.ML + 24, y - 48, bw - 50, A.LAGEBERICHT, "Serif", 10.8, 15.6, gap=8)
    B.fc(B.INK); c.setFont("SerifBI", 17); c.drawString(B.ML + 24, yy - 14, "J. Wendland"); c.setFillGray(0)
    c.setFont("Form", 9); c.drawString(B.ML + 24, yy - 30, "Jutta Wendland, Erste Kriminalhauptkommissarin")
    B.stamp(B.W - B.MR - 110, y - bh + 40, "AKT 3", -5, 16)
    B.new_page()


def task():
    y = B.doc_head("AKT 3  ·  FÜR BEIDE", A.TITLE, "Euer Auftrag für Akt 3")
    y = B.text(B.ML, y, B.W - B.ML - B.MR,
               "Die Akten stehen auf Seite 56 bis 69: links Rot, rechts Blau. Vier davon öffnet ihr in der Web-App – zwei davon "
               "mit der Kamera eures Handys. Tragt alles, was eine Uhrzeit hat, in den Zeitstrahl auf Seite 70 ein.",
               "Serif", 10.6, 15) - 6
    for (k, qq, opts) in A.Q:
        bh = 30 + len(opts) * 22 + 10
        c.setStrokeGray(0); c.setLineWidth(1); c.rect(B.ML, y - bh, B.W - B.ML - B.MR, bh, fill=0, stroke=1)
        c.setFont("SansB", 9); c.setFillGray(0.4); c.drawString(B.ML + 14, y - 18, k.upper()); c.setFillGray(0)
        c.setFont("SansB", 12); c.drawString(B.ML + 80, y - 18, qq)
        yy = y - 44
        for i, o in enumerate(opts, 1):
            c.setLineWidth(0.8); c.rect(B.ML + 80, yy - 3, 11, 11, fill=0, stroke=1)
            c.setFont("SansB", 10.5); c.drawString(B.ML + 100, yy, f"{i}")
            c.setFont("Serif", 10.6); c.drawString(B.ML + 116, yy, o)
            yy -= 22
        y -= bh + 14
    B.text(B.ML, y - 4, B.W - B.ML - B.MR,
           "Habt ihr euch auf alle drei Antworten geeinigt? Dann prüft sie in der Web-App – wie, steht auf Seite 71. "
           "Erst danach lest ihr die Auflösung.", "SerifI", 10.4, 14.5)
    B.new_page()


def howto():
    y = B.doc_head("AKT 3  ·  FÜR BEIDE", "Neue Werkzeuge", "Euer Handy wird zum Ermittlungsgerät")
    items = [
        ("R-14", "Der Spurenscanner", "Akte Rot hält die Handykamera über ein leeres Blatt im Buch. Der Scanner der Web-App macht "
         "sichtbar, was jemand ins Blatt darüber geschrieben hat. Mit Foto-Upload, falls die Kamera streikt."),
        ("B-13", "Die Van-Kamera", "Akte Blau sieht sich die Clips aus Novas Van-Kamera an. Aber stimmt deren Uhr? "
         "Findet es heraus und tragt die echte Uhrzeit ein. Dann gibt die Kriminaltechnik das vergrößerte Standbild frei."),
        ("R-15", "Das Kassenjournal", "Akte Rot durchsucht die Kiosk-Kasse nach einer Artikelnummer. Auf dem Bon fehlen zwei Ziffern, "
         "die Preisliste hat Akte Blau."),
        ("B-15", "Das gesperrte Handy", "Akte Blau entsperrt ein Handy mit einer sechsstelligen PIN. Was die PIN ist, weiß Akte Rot. "
         "Die Zahlen dazu stehen in Akte Blau."),
    ]
    for no, t, d in items:
        h = B.lines_h(d, "Serif", 10.2, B.W - B.ML - B.MR - 120, 14.2) + 40
        c.setStrokeGray(0.75); c.setLineWidth(1); c.roundRect(B.ML, y - h, B.W - B.ML - B.MR, h, 6, fill=0, stroke=1)
        B.fc(B.NIGHT); c.roundRect(B.ML + 14, y - 40, 76, 24, 4, fill=1, stroke=0)
        c.setFillGray(1); c.setFont("SansB", 11); c.drawCentredString(B.ML + 52, y - 32, no); c.setFillGray(0)
        c.setFont("SansB", 13); c.drawString(B.ML + 104, y - 30, t)
        B.text(B.ML + 104, y - 48, B.W - B.ML - B.MR - 120, d, "Serif", 10.2, 14.2, gap=0)
        y -= h + 12
    c.setFillColorRGB(0.99, 0.95, 0.85); c.roundRect(B.ML, y - 96, B.W - B.ML - B.MR, 96, 6, fill=1, stroke=0); c.setFillGray(0)
    c.setFont("SansB", 11.5); c.drawString(B.ML + 14, y - 22, "Fehlversuche kosten Punkte")
    B.text(B.ML + 14, y - 40, B.W - B.ML - B.MR - 28,
           "Der erste Fehlversuch in einem Rätsel ist frei, jeder weitere kostet 1 Punkt. Wer rät, statt zu ermitteln, zahlt drauf. "
           "Und denkt daran: Kamera und Kasse lügen nicht – aber ihre Uhren können falsch gehen.", "Serif", 10.2, 14.2)
    B.new_page()


# ---------------- AKTE ROT ----------------
def r13():
    B.akte_tab("rot")
    y = B.doc_head("R-13  ·  AKTE ROT", "Das Kontrollgerät des Wachmanns", "Sicherheitsdienst Ruppert · Auslesung Montag, 28.09.")
    y = B.text(B.ML, y, B.W - B.ML - B.MR - 40, A.WAECHTER_INTRO, "Serif", 10.2, 14.2) - 6
    bw = B.W - B.ML - B.MR - 40
    c.setFillColorRGB(0.93, 0.95, 0.93); c.rect(B.ML, y - 20, bw, 20, fill=1, stroke=0); c.setFillGray(0)
    c.setFont("MonoB", 9); c.drawString(B.ML + 8, y - 14, "ZEIT"); c.drawString(B.ML + 60, y - 14, "KONTROLLPUNKT"); c.drawString(B.ML + 200, y - 14, "NOTIZ IM GERÄT")
    y -= 20
    for t, kp, n in A.WAECHTER:
        nh = max(B.lines_h(n, "Mono", 8.6, bw - 210, 11), 11) if n else 11
        h = nh + 8
        c.setFont("MonoB", 9.4); c.drawString(B.ML + 8, y - 13, t)
        c.setFont("Mono", 9.2); c.drawString(B.ML + 60, y - 13, kp)
        if n:
            B.text(B.ML + 200, y - 13, bw - 210, n, "Mono", 8.6, 11, gap=0)
        c.setStrokeGray(0.8); c.setLineWidth(0.4); c.line(B.ML, y - h, B.ML + bw, y - h)
        y -= h
    y -= 8
    y = B.text(B.ML, y, bw, A.WAECHTER_WEGE, "SerifI", 9.6, 13) - 6
    A2.rule(y + 6)
    c.setFont("SansB", 11); c.drawString(B.ML, y - 10, "Befragung Sven Ruppert")
    y = A2.head_line(y - 26, A.SVEN_HEAD, 8.2)
    A2.qa_block(y, A.SVEN, size=9.2, lead=12.6)
    B.new_page()


def hidden_sheet(x, y0, w, h):
    """Leeres Blatt aus dem IG-Block, mit rotem Kontrastpulver bestäubt. Die durchgedrückte Schrift liegt darunter in Graublau.
    Der Scanner der Web-App zeigt nur den Rot-Kanal: Das Pulver verschwindet, die Schrift wird dunkel."""
    rnd = random.Random(14)
    c.saveState()
    c.setFillColorRGB(0.2, 0.14, 0.08); c.setFillAlpha(0.18); c.rect(x + 5, y0 - 5, w, h, fill=1, stroke=0); c.setFillAlpha(1)
    c.setFillColorRGB(0.975, 0.965, 0.92); c.rect(x, y0, w, h, fill=1, stroke=0)
    p = c.beginPath(); p.rect(x, y0, w, h); c.clipPath(p, stroke=0, fill=0)
    # Abrisskante oben (Rest vom grünen Kopf)
    c.setFillColorRGB(0.12, 0.45, 0.25)
    pts = [(x, y0 + h)] + [(x + i * w / 30, y0 + h - 8 - rnd.random() * 7) for i in range(31)] + [(x + w, y0 + h)]
    pp = c.beginPath(); pp.moveTo(*pts[0])
    for q in pts[1:]:
        pp.lineTo(*q)
    pp.close(); c.drawPath(pp, fill=1, stroke=0)
    # Karos
    c.setStrokeColorRGB(0.72, 0.8, 0.86); c.setLineWidth(0.35)
    g = 14.17  # 5 mm
    k = x + 6
    while k < x + w:
        c.line(k, y0, k, y0 + h - 14); k += g
    k = y0 + 4
    while k < y0 + h - 14:
        c.line(x, k, x + w, k); k += g
    # versteckte Schrift (graublau), darüber Kontrastpulver (rote Flecken). Der Scanner zeigt nur den Rot-Kanal:
    # dort verschwindet das Pulver, und die Schrift erscheint dunkel.
    c.setFillColorRGB(0.70, 0.88, 0.92)
    size = w / 17
    yy = y0 + h - 60
    for ln in A.BLOCK_HIDDEN:
        c.setFont("MonoB", size); c.drawString(x + 22 + rnd.uniform(-4, 4), yy, ln)
        yy -= size * 1.75
    import math
    for _ in range(4200):  # feine graublaue Tarnpunkte, im Scanner zu klein, um zu stören
        c.setFillColorRGB(0.70, 0.88, 0.92)
        c.circle(x + rnd.random() * w, y0 + rnd.random() * (h - 14), rnd.choice((0.35, 0.5, 0.6)), fill=1, stroke=0)
    for _ in range(140):  # graublaue Tarnstriche
        px, py = x + rnd.random() * w, y0 + rnd.random() * (h - 14); a = rnd.uniform(0, 6.28); L = rnd.uniform(3, 9)
        c.setStrokeColorRGB(0.70, 0.88, 0.92); c.setLineWidth(0.5); c.line(px, py, px + L * math.cos(a), py + L * math.sin(a))
    for _ in range(3600):
        px, py = x + rnd.random() * w, y0 + rnd.random() * (h - 14)
        cr = rnd.uniform(0.86, 0.97); c.setFillColorRGB(cr, cr * rnd.uniform(0.35, 0.6), cr * rnd.uniform(0.35, 0.6))
        c.setFillAlpha(rnd.uniform(0.75, 1))
        c.circle(px, py, rnd.choice((0.8, 1.2, 1.6, 2.2, 3.0)), fill=1, stroke=0)
    for _ in range(1300):
        px, py = x + rnd.random() * w, y0 + rnd.random() * (h - 14)
        a = rnd.uniform(0, 6.28); L = rnd.uniform(5, 18)
        cr = rnd.uniform(0.86, 0.97); c.setStrokeColorRGB(cr, cr * 0.5, cr * 0.5); c.setStrokeAlpha(rnd.uniform(0.7, 1))
        c.setLineWidth(rnd.uniform(1.0, 2.6)); c.line(px, py, px + L * math.cos(a), py + L * math.sin(a))
    c.setFillAlpha(1); c.setStrokeAlpha(1)
    c.restoreState()
    # Ecken-Marken für den Scanner
    c.setStrokeGray(0.25); c.setLineWidth(1.4)
    for (cx, cy, dx, dy) in [(x, y0 + h, 1, -1), (x + w, y0 + h, -1, -1), (x, y0, 1, 1), (x + w, y0, -1, 1)]:
        c.line(cx - dx * 6, cy, cx + dx * 16, cy); c.line(cx, cy - dy * 6, cx, cy + dy * 16)
    c.setFont("FormB", 7); c.setFillGray(0.4); c.drawRightString(x + w, y0 - 12, "ASSERVAT 14 · BLATT 1 · SCANBEREICH"); c.setFillGray(0)


def r14():
    B.akte_tab("rot")
    y = B.doc_head("R-14  ·  AKTE ROT", "Das leere Blatt", "Asservat 14 · Kriminaltechnik Seebrück, Montag, 28.09.")
    y = B.text(B.ML, y, B.W - B.ML - B.MR - 40, A.BLOCK_INTRO + " " + A.BLOCK_KT, "Serif", 10, 13.8) - 4
    bw = B.W - B.ML - B.MR - 40
    hh = B.lines_h(A.BLOCK_HOWTO, "Serif", 9.6, bw - 130, 13) + 20
    qs = 84
    B.qr(B.ML + bw - qs - 4, y - qs - 4, qs, B.PORTAL + "#r14", "portal")
    B.text(B.ML, y - 4, bw - 130, A.BLOCK_HOWTO, "SerifI", 9.6, 13)
    y -= max(hh, qs + 30) + 6
    sw = bw - 30; sh = y - 70
    hidden_sheet(B.ML + 15, y - sh, sw, sh)
    B.new_page()


def r15():
    B.akte_tab("rot")
    y = B.doc_head("R-15  ·  AKTE ROT", "Kiosk-Kasse in der Rezeption", "Durchsuchung Büro Böttcher, Montag, 28.09.")
    y = B.text(B.ML, y, B.W - B.ML - B.MR - 40, A.BON_INTRO, "Serif", 10.2, 14.2) - 10
    rw, lh = 190, 13.5
    rh = lh * len(A.BON) + 30
    x0 = B.ML + 10
    c.saveState(); c.translate(x0 + rw / 2, y - rh / 2); c.rotate(-2)
    c.setFillColorRGB(0.2, 0.14, 0.08); c.setFillAlpha(0.2); c.rect(-rw / 2 + 4, -rh / 2 - 4, rw, rh, fill=1, stroke=0); c.setFillAlpha(1)
    c.setFillColorRGB(0.985, 0.98, 0.96); c.setStrokeGray(0.85); c.rect(-rw / 2, -rh / 2, rw, rh, fill=1, stroke=1)
    yy = rh / 2 - 22
    for t, st in A.BON:
        c.setFillGray(0.3)
        if st == "c":
            c.setFont("Mono", 8.6); c.drawCentredString(0, yy, t)
        elif t:
            A2.smudged(-rw / 2 + 14, yy, t, "MonoB" if st == "b" else "Mono", 9 if st == "b" else 8.6, blot=(0.8, 0.78, 0.72))
        yy -= lh
    c.restoreState(); c.setFillGray(0)
    tx = x0 + rw + 34; tw = B.W - B.MR - 40 - tx
    c.setFont("SansB", 11); c.drawString(tx, y - 10, "Zustand")
    B.text(tx, y - 28, tw, A.BON_NOTE, "Serif", 10, 14)
    y -= rh + 30
    A2.sealed_box(B.ML, y, B.W - B.ML - B.MR - 40, 230, "Kassenjournal – versiegelt",
                  A.KASSE_INTRO + " Ab dem zweiten unbekannten Artikel kostet jede Suche 1 Punkt.", "r15")
    B.new_page()


def r16():
    B.akte_tab("rot")
    y = B.doc_head("R-16  ·  AKTE ROT", "Vernehmung Angelika Wohlfahrt", "Sprecherin der Dauercamper, Parzelle 7")
    y = A2.head_line(y, A.ANGELIKA_HEAD)
    y = A2.qa_block(y, A.ANGELIKA, size=9.3, lead=12.6)
    y -= 2
    c.setFont("Mono", 9); c.drawString(B.ML, y, "Selbst gelesen, genehmigt, unterschrieben:")
    B.fc(B.INK); c.setFont("SerifBI", 15); c.drawString(B.ML + 20, y - 22, "A. Wohlfahrt"); c.setFillGray(0)
    B.new_page()


def r17():
    B.akte_tab("rot")
    y = B.doc_head("R-17  ·  AKTE ROT", "Gutachten der Rechtsmedizin", "Obduktion Holger Brandner, 58")
    y = A2.head_line(y, A.OBDUKTION_HEAD)
    bw = B.W - B.ML - B.MR - 40
    c.setFillColorRGB(0.97, 0.97, 0.98); c.setStrokeGray(0.7)
    rows_h = sum(max(B.lines_h(v, "Serif", 10, bw - 140, 14), 14) + 12 for _, v in A.OBDUKTION) + 30
    c.rect(B.ML, y - rows_h, bw, rows_h, fill=1, stroke=1); c.setFillGray(0)
    yy = y - 22
    for k, v in A.OBDUKTION:
        c.setFont("FormB", 9); c.drawString(B.ML + 14, yy, k.upper())
        yy = B.text(B.ML + 124, yy, bw - 140, v, "Serif", 10, 14, gap=0) - 12
    # Skizze Stoß
    y -= rows_h + 26
    c.setFont("SansB", 10.5); c.drawString(B.ML, y, "Skizze der Rechtsmedizin: Lage der Blutergüsse")
    y -= 14
    sx = B.ML + 60; sy = y - 170
    c.setStrokeGray(0.3); c.setLineWidth(1.2)
    c.circle(sx + 40, sy + 160, 14, fill=0, stroke=1)                    # Kopf
    c.line(sx + 40, sy + 146, sx + 40, sy + 70)                          # Rumpf
    c.line(sx + 40, sy + 130, sx + 10, sy + 95); c.line(sx + 40, sy + 130, sx + 70, sy + 95)
    c.line(sx + 40, sy + 70, sx + 22, sy); c.line(sx + 40, sy + 70, sx + 58, sy)
    B.fc(B.ROT); c.circle(sx + 30, sy + 122, 5, fill=1, stroke=0); c.circle(sx + 50, sy + 122, 5, fill=1, stroke=0); c.setFillGray(0)
    c.setStrokeGray(0.5); c.setLineWidth(0.6); c.setDash(3, 2)
    c.line(sx - 20, sy, sx + 120, sy); c.line(sx + 60, sy + 122, sx + 140, sy + 122); c.setDash()
    c.setFont("Form", 8.6); c.drawString(sx + 144, sy + 119, "1,22 m über der Fußsohle")
    c.drawString(sx + 144, sy + 105, "Abstand 28 cm, beide Hände")
    c.drawString(sx + 144, sy + 160, "Opfer: 1,86 m")
    B.new_page()


# ---------------- AKTE BLAU ----------------
def b13():
    B.flip(); B.akte_tab("blau")
    y = B.doc_head("B-13  ·  AKTE BLAU", "Novas Van-Kamera", "Clips der Nacht 25./26.09., übergeben am Montag")
    y = B.text(B.ML, y, B.W - B.ML - B.MR - 40, A.CAM_INTRO, "Serif", 10.4, 14.6) - 4
    y = B.text(B.ML + 20, y, B.W - B.ML - B.MR - 80, A.CAM_NOVA, "SerifI", 10.4, 14.6) - 10
    # kleines Standbild-Raster als Andeutung
    bw = B.W - B.ML - B.MR - 40
    fw, fh = (bw - 30) / 4, (bw - 30) / 4 * 0.6
    rnd = random.Random(13)
    for i in range(4):
        fx = B.ML + i * (fw + 10)
        c.setFillColorRGB(0.08, 0.13, 0.1); c.rect(fx, y - fh, fw, fh, fill=1, stroke=0)
        for _ in range(90):
            g = rnd.uniform(0.15, 0.35); c.setFillColorRGB(g * 0.6, g, g * 0.7)
            c.circle(fx + rnd.random() * fw, y - rnd.random() * fh, 0.6, fill=1, stroke=0)
        c.setFillColorRGB(0.6, 0.9, 0.6); c.setFont("Mono", 6.5); c.drawString(fx + 4, y - 9, "CAM1  REC ●")
        c.setFillColorRGB(0.35, 0.55, 0.35); c.rect(fx, y - fh * 0.55, fw, 2, fill=1, stroke=0)
    c.setFillGray(0)
    c.setFont("SansB", 10); c.drawString(B.ML, y - fh - 16, "7 Clips mit Bewegung · Nachtsicht · ohne Ton")
    y -= fh + 34
    A2.sealed_box(B.ML, y, bw, 250, "Die Clips – versiegelt", A.CAM_HOWTO + " Ab dem zweiten Fehlversuch kostet jeder Versuch 1 Punkt.", "b13", qsize=104)
    B.new_page()


def b14():
    B.flip(); B.akte_tab("blau")
    y = B.doc_head("B-14  ·  AKTE BLAU", "Durchsuchung zweier Parzellen", "Spurensicherung Seebrück")
    y = B.text(B.ML, y, B.W - B.ML - B.MR - 40, A.DURCHSUCHUNG_HEAD, "SerifI", 10, 14) - 8
    bw = B.W - B.ML - B.MR - 40
    nr = 1
    for head, items in A.DURCHSUCHUNG:
        B.fc(B.BLAU); c.rect(B.ML, y - 22, bw, 22, fill=1, stroke=0)
        c.setFillGray(1); c.setFont("SansB", 11); c.drawString(B.ML + 10, y - 15, head); c.setFillGray(0)
        y -= 34
        for it in items:
            c.setFont("MonoB", 9); c.drawString(B.ML + 6, y, f"{nr:02d}")
            y = B.text(B.ML + 34, y, bw - 40, it, "Form", 9.8, 13.2, gap=0) - 7
            nr += 1
        y -= 12
    B.new_page()


def b15():
    B.flip(); B.akte_tab("blau")
    y = B.doc_head("B-15  ·  AKTE BLAU", "Das Handy von Angelika Wohlfahrt", "Kriminaltechnik Seebrück, Montag, 28.09.")
    y = B.text(B.ML, y, B.W - B.ML - B.MR - 40, A.HANDY_INTRO, "Serif", 10.4, 14.6) - 12
    px, pw, ph = B.ML + 10, 190, 330
    py = y - ph
    c.setFillGray(0.1); c.roundRect(px, py, pw, ph, 24, fill=1, stroke=0)
    c.setFillColorRGB(0.16, 0.3, 0.22); c.roundRect(px + 9, py + 12, pw - 18, ph - 24, 16, fill=1, stroke=0)
    c.setFillGray(1); c.setFont("SansB", 30); c.drawCentredString(px + pw / 2, py + ph - 70, "00:41")
    c.setFont("Sans", 8.5); c.drawCentredString(px + pw / 2, py + ph - 86, "Montag, 28. September")
    c.setFont("Sans", 9); c.drawCentredString(px + pw / 2, py + ph - 120, "PIN eingeben")
    for i in range(6):
        c.circle(px + pw / 2 - 50 + i * 20, py + ph - 136, 4, fill=0, stroke=1)
    keys = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "", "0", ""]
    c.setStrokeGray(1); c.setLineWidth(0.6)
    for i, k in enumerate(keys):
        if not k:
            continue
        cx = px + pw / 2 + ((i % 3) - 1) * 48; cy = py + ph - 170 - (i // 3) * 40
        c.circle(cx, cy, 16, fill=0, stroke=1); c.setFont("Sans", 13); c.drawCentredString(cx, cy - 4.5, k)
    c.setFillGray(0)
    tx = px + pw + 30; tw = B.W - B.MR - 40 - tx
    c.setFont("SansB", 12); c.drawString(tx, y - 20, "So geht's")
    yy = B.text(tx, y - 40, tw, "1. Akte Rot weiß, was Angelika als PIN benutzt.\n2. Die Zahlen dazu findet ihr in euren eigenen Akten.\n"
                "3. Öffnet B-15 in der Web-App (oder scannt den Code) und tippt die PIN ein. Ab dem dritten Fehlversuch kostet jeder Versuch 1 Punkt.",
                "Serif", 10.2, 14.2, gap=5)
    B.qr(tx + (tw - 110) / 2, yy - 130, 110, B.PORTAL + "#b15", "portal")
    B.new_page()


def b16():
    B.flip(); B.akte_tab("blau")
    y = B.doc_head("B-16  ·  AKTE BLAU", "Preisliste im Kiosk", "Kiosk am Kiefernsee, in der Rezeption")
    y = B.text(B.ML, y, B.W - B.ML - B.MR - 40, A.PREISLISTE_HEAD, "SerifI", 10.2, 14) - 10
    bw = B.W - B.ML - B.MR - 40
    lh = 25
    bh = lh * len(A.ARTIKEL) + 110
    c.setFillColorRGB(1, 0.99, 0.9); c.setStrokeColorRGB(0.8, 0.75, 0.55); c.setLineWidth(1.4)
    c.roundRect(B.ML + 10, y - bh, bw - 20, bh, 10, fill=1, stroke=1); c.setFillGray(0)
    B.fc(B.INK); c.setFont("SerifBI", 20); c.drawCentredString(B.ML + bw / 2, y - 36, "Preise · Kiosk")
    c.setFont("SerifI", 9.5); c.setFillGray(0.35); c.drawString(B.ML + 40, y - 60, "Art.-Nr."); c.drawString(B.ML + 120, y - 60, "Artikel")
    c.drawRightString(B.ML + bw - 50, y - 60, "Euro"); c.setFillGray(0)
    yy = y - 84
    for nr, t, p in A.ARTIKEL:
        B.fc(B.INK); c.setFont("SerifBI", 13); c.drawString(B.ML + 40, yy, nr)
        c.setFont("SerifI", 13); c.drawString(B.ML + 120, yy, t); c.drawRightString(B.ML + bw - 50, yy, p)
        c.setStrokeColorRGB(0.85, 0.8, 0.6); c.setLineWidth(0.4); c.setDash(1, 3); c.line(B.ML + 40, yy - 6, B.ML + bw - 50, yy - 6); c.setDash()
        yy -= lh
    c.setFillColorRGB(0.6, 0.12, 0.12); c.setFont("SerifBI", 11)
    B.text(B.ML + 40, yy - 6, bw - 90, A.PREISLISTE_NOTE, "SerifBI", 11, 15, gray=0.25)
    c.setFillGray(0)
    B.new_page()


def b17():
    B.flip(); B.akte_tab("blau")
    y = B.doc_head("B-17  ·  AKTE BLAU", "Zwei Nachbarinnen", "Befragungen am Montag")
    c.setFont("SansB", 11.5); c.drawString(B.ML, y, "Nova Sommer, Stellplatz G2")
    y = A2.head_line(y - 16, A.NOVA2_HEAD, 8.2)
    y = A2.qa_block(y, A.NOVA2, size=9.4, lead=12.8) - 10
    A2.rule(y + 6)
    c.setFont("SansB", 11.5); c.drawString(B.ML, y - 10, "Rita Schäfer, Parzelle 3")
    y = A2.head_line(y - 26, A.RITA2_HEAD, 8.2)
    A2.qa_block(y, A.RITA2, size=9.4, lead=12.8)
    B.new_page()


# ---------------- Gemeinsam hinten ----------------
PERSONS = ["Marco Lenz", "Nova Sommer", "Sven Ruppert", "Mark Böttcher", "Siggi Kowalski", "Rita Schäfer", "Angelika Wohlfahrt"]


def zeitstrahl():
    y = B.doc_head("AKT 3  ·  FÜR BEIDE", "Der Zeitstrahl", "Freitag 23:00 bis Samstag 1:00 Uhr · Wer war wann wo?")
    y = B.text(B.ML, y, B.W - B.ML - B.MR,
               "Tragt für jede Person ein, wo sie war und woher ihr das wisst (z. B. „Van, B-13“). Schraffiert, was belegt ist. "
               "Das graue Feld ist das Tatfenster: 23:50 bis 0:10 Uhr.", "Serif", 10.2, 14) - 6
    x0 = B.ML + 96; x1 = B.W - B.MR
    cols = 12  # 10-Minuten-Schritte
    cw = (x1 - x0) / cols
    rh = 52
    top = y - 18
    # Tatfenster
    c.setFillColorRGB(0.88, 0.88, 0.88); c.rect(x0 + 5 * cw, top - rh * len(PERSONS), 2 * cw, rh * len(PERSONS) + 18, fill=1, stroke=0); c.setFillGray(0)
    labels = ["23:00", "23:10", "23:20", "23:30", "23:40", "23:50", "0:00", "0:10", "0:20", "0:30", "0:40", "0:50", "1:00"]
    for i, l in enumerate(labels):
        c.setFont("MonoB" if l in ("23:50", "0:10") else "Mono", 7.4); c.drawCentredString(x0 + i * cw, top + 4, l)
        c.setStrokeGray(0.55 if i % 3 == 0 else 0.78); c.setLineWidth(0.5); c.line(x0 + i * cw, top, x0 + i * cw, top - rh * len(PERSONS))
    for k, p in enumerate(PERSONS):
        yy = top - k * rh
        c.setStrokeGray(0.4); c.setLineWidth(0.7); c.line(B.ML, yy, x1, yy)
        c.setFont("SansB", 9.4); c.drawString(B.ML, yy - 16, p.split()[0]); c.setFont("Sans", 8.4); c.drawString(B.ML, yy - 28, p.split()[1])
    c.line(B.ML, top - rh * len(PERSONS), x1, top - rh * len(PERSONS))
    y = top - rh * len(PERSONS) - 24
    c.setFont("SansB", 11); c.drawString(B.ML, y, "Wichtige Uhrzeiten, die ihr schon kennt")
    y = B.text(B.ML, y - 16, B.W - B.ML - B.MR,
               "23:02 Marco an Nova: „Bin da“ (B-9) · 23:09 Schlüsselkasten Fach 3 (R-8) · 23:12 Novas Foto vor der Rezeption (B-4) · "
               "23:14 Böttcher zahlt in der Seeklause (B-12) · 23:30 Boote angekettet (R-3) · 23:41 Brandners letzte Sprachnachricht (B-3) · "
               "23:47 Angelika „Hubert suchen“ (B-11) · kurz vor 0 Uhr Siggi hört Clogs (R-11) · 0:03 gelöschte Nachricht (B-11) · "
               "0:30 „Chantal“ fehlt (R-3) · 1:28 Pepper springt (B-4)", "Serif", 9.4, 13)
    B.new_page()


def solve():
    y = B.doc_head("AKT 3  ·  FÜR BEIDE", "Akt 3 lösen", "Drei Fragen. Ein Scan. Fertig.")
    for q, opts in [(k + " · " + qq, o) for k, qq, o in A.Q]:
        c.setFont("SansB", 11.5); c.setFillGray(0); c.drawString(B.ML, y, q); y -= 21
        for o in opts:
            c.setStrokeGray(0.2); c.setLineWidth(1); c.rect(B.ML + 4, y - 2, 11, 11, fill=0, stroke=1)
            c.setFont("Serif", 10.6); c.drawString(B.ML + 24, y, o); y -= 19
        y -= 12
    y -= 6
    bh = 170; bw = B.W - B.ML - B.MR
    B.fc(B.NIGHT); c.rect(B.ML, y - bh, bw, bh, fill=1, stroke=0)
    c.setFillColorRGB(1, 0.8, 0.35); c.setFont("SansB", 9); c.drawString(B.ML + 18, y - 24, "SO GEHT'S")
    c.setFillGray(1); c.setFont("SansB", 14); c.drawString(B.ML + 18, y - 44, "Einigt euch – dann prüfen.")
    yy = y - 70
    for i, t in enumerate(["Kreuzt gemeinsam je eine Antwort an.",
                           "Einer von euch öffnet in der Web-App „Akt 3 lösen“ (oder scannt den Code) und wählt dieselben Antworten. Ein Handy reicht.",
                           "Bei „Richtig!“ geht es auf Seite 74 weiter. Jeder Fehlversuch kostet 2 Punkte."], 1):
        c.setFillColorRGB(1, 0.8, 0.35); c.setFont("SansB", 11); c.drawString(B.ML + 18, yy, f"{i}.")
        yy = B.text(B.ML + 36, yy, bw - 36 - 160, t, "Serif", 10.6, 14.6, gray=1, gap=5)
    c.setFillGray(0)
    qx, qy = B.ML + bw - 18 - 118, y - 26 - 118
    c.setFillGray(1); c.roundRect(qx - 7, qy - 27, 132, 153, 4, fill=1, stroke=0); c.setFillGray(0)
    B.qr(qx, qy, 118, B.PORTAL + "#code3", "portal")
    B.new_page()


def help_page():
    y = B.doc_head("AKT 3  ·  FÜR BEIDE", "Ihr steckt fest?", "Hinweise gibt es wie immer in der Web-App")
    y = B.text(B.ML, y, B.W - B.ML - B.MR - 150,
               "Zu jeder Frage gibt es drei Stufen: kleiner Tipp, großer Tipp, Lösung. Jede Stufe kostet 1 Punkt. In der Web-App unter „Hinweise Akt 3“ (oder Code rechts scannen).", "Serif", 10.6, 15) - 4
    B.qr(B.W - B.MR - 112, y - 30, 104, B.PORTAL + "#hints3", "portal")
    y -= 40
    c.setFont("SansB", 12); c.drawString(B.ML, y, "Und wenn ein Werkzeug klemmt?"); y -= 18
    tips = [("Spurenscanner (R-14)", "Viel Licht, kein Schatten vom Handy auf dem Blatt. Das Blatt soll den Rahmen füllen. Geht die Kamera "
             "nicht, macht ein normales Foto und ladet es im Scanner hoch. Notfalls zeigt der Scanner die Schrift gegen 1 Punkt."),
            ("Van-Kamera (B-13)", "Sucht einen Clip, dessen echte Uhrzeit ihr aus einer anderen Akte kennt. Vergleicht beide Zeiten. "
             "Geht die Kamera vor oder nach? Um wie viel?"),
            ("Kassenjournal (R-15)", "Auf dem Bon steht, was verkauft wurde. Die Preisliste (B-16) sagt, welche Nummer dazu gehört."),
            ("Handy-PIN (B-15)", "Angelika verrät in ihrer Vernehmung (R-16), was die PIN ist und wie sie aufgebaut ist. "
             "Das Datum steht bei den Fundstücken der Durchsuchung (B-14).")]
    for t, d in tips:
        c.setFont("SansB", 10.8); c.drawString(B.ML, y, t)
        y = B.text(B.ML, y - 15, B.W - B.ML - B.MR - 150, d, "Serif", 10.2, 14, gap=0) - 12
    y -= 6
    c.setFillColorRGB(0.99, 0.95, 0.85); c.roundRect(B.ML, y - 72, B.W - B.ML - B.MR, 72, 6, fill=1, stroke=0); c.setFillGray(0)
    c.setFont("SansB", 11.5); c.drawString(B.ML + 14, y - 22, "Wichtig: Nur einer öffnet den Hinweis!")
    B.text(B.ML + 14, y - 40, B.W - B.ML - B.MR - 28,
           "Öffnen beide Handys dieselbe Stufe, werden 2 Punkte abgezogen statt 1. Einer öffnet und liest laut vor.", "Serif", 10.4, 14)
    B.new_page()


def solution():
    y = B.doc_head("AUFLÖSUNG AKT 3", "Die Nacht am Steg", "Erst lesen, wenn die Web-App „Richtig!“ zeigt.")
    for h, t in A.SOLUTION:
        B.fc(B.ROT); c.setFont("SansB", 12); c.drawString(B.ML, y, h); c.setFillGray(0)
        y = B.text(B.ML, y - 17, B.W - B.ML - B.MR - 10, t, "Serif", 9.8, 13.4, gap=0) - 12
    y -= 2
    bh = y - 56
    B.fc(B.NIGHT); c.rect(B.ML, y - bh, B.W - B.ML - B.MR, bh, fill=1, stroke=0); c.setFillGray(1)
    c.setFont("SansB", 9); c.setFillColorRGB(1, 0.8, 0.35); c.drawString(B.ML + 16, y - 22, "WIE ES WEITERGEHT"); c.setFillGray(1)
    c.setFont("SansB", 13); c.drawString(B.ML + 16, y - 40, "Wendland steht auf.")
    yy = B.text(B.ML + 16, y - 60, B.W - B.ML - B.MR - 32, A.WENDLAND_END, "SerifI", 9.8, 13.6, gray=1) - 4
    c.setFillGray(1); c.setFont("SansB", 10.5); c.drawString(B.ML + 16, yy, "Bevor ihr weiterspielt"); yy -= 17
    qtop = yy + 12
    for i, t in enumerate(["In der Web-App „Akt abschließen“ öffnen (oder Code scannen): Jeder versiegelt geheim seinen Hauptverdacht nach Akt 3.",
                           "Akte Blau zeigt den Übergabe-Code, Akte Rot scannt ihn.",
                           "Pause! Im Finale „Die Anklage“ sitzt ihr Angelika gegenüber."], 1):
        c.setFillColorRGB(1, 0.8, 0.35); c.setFont("SansB", 10); c.drawString(B.ML + 16, yy, f"{i}.")
        yy = B.text(B.ML + 32, yy, B.W - B.ML - B.MR - 50 - 130, t, "Serif", 9.8, 13.2, gray=1, gap=3)
    qx, qy = B.W - B.MR - 16 - 92, qtop - 92
    c.setFillGray(1); c.roundRect(qx - 7, qy - 27, 106, 127, 4, fill=1, stroke=0); c.setFillGray(0)
    B.qr(qx, qy, 92, B.PORTAL + "#akt", "portal")
    B.new_page()


def build(mod):
    _init(mod)
    B.ACTLABEL[0] = "Akt 3"
    opener()                 # 47
    task(); howto()          # 48 | 49
    r13(); b13()             # 50 | 51
    r14(); b14()             # 52 | 53
    r15(); b15()             # 54 | 55
    r16(); b16()             # 56 | 57
    r17(); b17()             # 64 | 65
    import extra_book as EB
    EB.rita()                # 66 … 69
    zeitstrahl(); solve()    # 70 | 71
    help_page(); B.notes_page()   # 72 | 73
    solution()               # 74
