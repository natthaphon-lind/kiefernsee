"""Anlage 3 zum Gutachten 1996: Flurkarten-Auszug (Liegenschaftskataster-Stil) mit Handeintragungen von Hartwig.
Alle Flurstücksnummern, Straßen und Koordinaten sind frei erfunden.
Lage passt zum heutigen Luftbild: See rechts, Schilf im Norden/Nordosten, Steg am Westufer, Gaststätte oben links,
Zufahrt/Rezeption unten links."""
import math
import random


def draw(c, x0, y0, mw, mh):
    iy0, ih = y0 + 24, mh - 50

    def P(u, v):
        return x0 + u * mw, iy0 + (1 - v) * ih

    def poly(pts, fill=None, stroke=(0.12, 0.12, 0.12), lw=0.7, close=True):
        p = c.beginPath(); p.moveTo(*P(*pts[0]))
        for q in pts[1:]:
            p.lineTo(*P(*q))
        if close:
            p.close()
        if fill:
            c.setFillColorRGB(*fill)
        c.setStrokeColorRGB(*stroke); c.setLineWidth(lw)
        c.drawPath(p, fill=1 if fill else 0, stroke=1)

    def gpoints(pts):
        c.setStrokeColorRGB(0.12, 0.12, 0.12); c.setFillColorRGB(1, 1, 1); c.setLineWidth(0.5)
        for q in pts:
            a, b = P(*q); c.circle(a, b, 1.5, fill=1, stroke=1)

    def lab(u, v, t, size=7.6, font="Form", rot=0, col=(0.1, 0.1, 0.1)):
        a, b = P(u, v)
        c.saveState(); c.translate(a, b); c.rotate(rot); c.setFillColorRGB(*col); c.setFont(font, size)
        c.drawCentredString(0, -size / 3, t); c.restoreState()

    def house(u, v, w, h, nr=None, rot=0):
        a, b = P(u, v)
        c.saveState(); c.translate(a, b); c.rotate(rot)
        c.setFillColorRGB(0.72, 0.72, 0.72); c.setStrokeColorRGB(0.1, 0.1, 0.1); c.setLineWidth(0.6)
        c.rect(-w * mw / 2, -h * ih / 2, w * mw, h * ih, fill=1, stroke=1)
        if nr:
            c.setFillColorRGB(0.1, 0.1, 0.1); c.setFont("Form", 6.4); c.drawCentredString(0, -2.2, nr)
        c.restoreState()

    # Papier (Kopie)
    c.setFillColorRGB(0.985, 0.985, 0.975); c.setStrokeColorRGB(0.2, 0.2, 0.2); c.setLineWidth(0.8)
    c.rect(x0, y0, mw, mh, fill=1, stroke=1)
    random.seed(11)
    c.setFillColorRGB(0.55, 0.55, 0.55)
    for _ in range(260):
        a = x0 + random.random() * mw; b = y0 + random.random() * mh
        c.circle(a, b, random.uniform(0.12, 0.45), fill=1, stroke=0)

    c.saveState()
    p = c.beginPath(); p.rect(x0, iy0, mw, ih); c.clipPath(p, stroke=0)

    lake = [(0.5, 0.13), (0.62, 0.115), (0.8, 0.12), (1.02, 0.14), (1.02, 0.56), (0.9, 0.6), (0.75, 0.56),
            (0.6, 0.48), (0.52, 0.38), (0.5, 0.25)]
    # Straßen (weiß mit Doppellinie)
    road = [(0.16, 1.02), (0.16, 0.16), (0.02, 0.16), (-0.02, 0.16), (-0.02, 0.2), (0.2, 0.2), (0.2, 1.02)]
    poly(road, fill=(1, 1, 1), lw=0.8)
    poly([(-0.02, 0.91), (1.02, 0.91), (1.02, 0.96), (-0.02, 0.96)], fill=(1, 1, 1), lw=0.8)
    # Flurstücke
    parcels = [
        [(0.0, 0.0), (0.42, 0.0), (0.42, 0.16), (0.0, 0.16)],                  # 409/2 Gaststätte
        [(0.42, 0.0), (1.0, 0.0), (1.0, 0.14), (0.8, 0.12), (0.62, 0.115), (0.5, 0.13), (0.42, 0.16)],  # 415/2 Tankstelle/Ufer
        [(0.2, 0.2), (0.45, 0.2), (0.5, 0.25), (0.52, 0.38), (0.6, 0.48), (0.6, 0.62), (0.2, 0.62)],  # 412/1 Zeltwiese
        [(0.2, 0.62), (0.6, 0.62), (0.6, 0.91), (0.2, 0.91)],                    # 412/4
        [(0.6, 0.48), (0.75, 0.56), (0.9, 0.6), (1.0, 0.58), (1.0, 0.91), (0.6, 0.91)],  # 416 Strand
        [(0.0, 0.2), (0.16, 0.2), (0.16, 0.91), (0.0, 0.91)],                    # 410 Wald
    ]
    for pp in parcels:
        poly(pp, lw=0.7)
    # Untergeordnete Grenzen (Teilung 412/1 - 412/3)
    poly([(0.2, 0.42), (0.55, 0.42)], close=False, lw=0.5)
    poly([(0.4, 0.62), (0.4, 0.91)], close=False, lw=0.5)
    # See
    poly(lake, fill=(0.93, 0.93, 0.93), lw=0.9)
    # Schilf-Signatur (Kataster: kleine Büschel)
    random.seed(5)
    def reed(u, v):
        a, b = P(u, v); c.setStrokeColorRGB(0.15, 0.15, 0.15); c.setLineWidth(0.45)
        for d in (-2.2, 0, 2.2):
            c.line(a + d, b, a + d * 1.4, b + 5)
    for _ in range(46):
        reed(random.uniform(0.52, 0.99), random.uniform(0.125, 0.165))
    for _ in range(44):
        reed(random.uniform(0.8, 0.99), random.uniform(0.17, 0.3))
    # Wald-Signatur
    random.seed(8)
    for _ in range(34):
        vv = random.uniform(0.24, 0.88)
        if 0.53 < vv < 0.63: vv += 0.12
        a, b = P(random.uniform(0.02, 0.14), vv)
        c.setStrokeColorRGB(0.15, 0.15, 0.15); c.setLineWidth(0.45); c.circle(a, b, 2.4, fill=0, stroke=1)
        c.line(a, b - 2.4, a, b - 5)
    # Flurstück 417 (Schilf im Wasser) – dick umrandet wie im Gutachten markiert
    poly([(0.78, 0.13), (1.0, 0.14), (1.0, 0.32), (0.84, 0.32)], lw=1.8, stroke=(0.05, 0.05, 0.05))
    # Grenzpunkte
    gp = [(0.42, 0.0), (0.42, 0.16), (0.2, 0.2), (0.45, 0.2), (0.2, 0.42), (0.55, 0.42), (0.2, 0.62), (0.6, 0.62),
          (0.4, 0.62), (0.4, 0.91), (0.6, 0.91), (0.2, 0.91), (0.16, 0.2), (0.16, 0.91), (0.6, 0.48), (0.9, 0.6),
          (0.5, 0.13), (0.62, 0.115), (0.8, 0.12), (0.78, 0.13), (0.84, 0.32), (1.0, 0.32)]
    gpoints(gp)
    # Gebäude
    house(0.09, 0.07, 0.1, 0.07)              # Gaststätte
    house(0.26, 0.08, 0.04, 0.035)                  # Nebengebäude
    house(0.84, 0.05, 0.07, 0.045)             # Tankstelle
    house(0.235, 0.86, 0.055, 0.045)           # Rezeption
    house(0.31, 0.86, 0.03, 0.03)                   # Sanitär
    house(0.3, 0.3, 0.05, 0.03)                     # Sanitär Zeltwiese
    # Steg
    c.setFillColorRGB(1, 1, 1); poly([(0.475, 0.245), (0.6, 0.245), (0.6, 0.258), (0.475, 0.258)], fill=(1, 1, 1), lw=0.7)
    # Beschriftungen Flurstücke
    for (u, v, t) in [(0.3, 0.12, "409/2"), (0.55, 0.075, "415/2"), (0.34, 0.33, "412/1"), (0.34, 0.52, "412/3"),
                      (0.3, 0.76, "412/4"), (0.5, 0.76, "412/5"), (0.8, 0.75, "416"), (0.08, 0.58, "410"),
                      (0.8, 0.48, "418"), (0.95, 0.29, "417")]:
        lab(u, v, t, 8.2)
    lab(0.8, 0.42, "Kiefernsee", 9, "Form")
    lab(0.18, 0.55, "Am Kiefernsee", 7.4, "Form", rot=90)
    lab(0.38, 0.935, "Seebrücker Straße", 7.6)
    lab(0.56, 0.235, "Steg", 6.6)
    # Koordinaten am Rand (erfunden)
    c.setFillColorRGB(0.2, 0.2, 0.2); c.setFont("Form", 6)
    a, b = P(0.005, 0.985); c.drawString(a, b, "5384610")
    a, b = P(0.0, 0.62); c.saveState(); c.translate(a + 7, b); c.rotate(90); c.drawString(0, 0, "4512088"); c.restoreState()
    c.restoreState()

    # Nordpfeil (Norden oben, wie im Luftbild)
    nx, ny = P(0.08, 0.8)
    c.setFillColorRGB(1, 1, 1); c.setStrokeColorRGB(0.1, 0.1, 0.1); c.setLineWidth(0.7)
    c.circle(nx, ny, 15, fill=1, stroke=1)
    p = c.beginPath(); p.moveTo(nx, ny + 12); p.lineTo(nx - 5, ny - 8); p.lineTo(nx, ny - 4); p.lineTo(nx + 5, ny - 8); p.close()
    c.setFillColorRGB(0.1, 0.1, 0.1); c.drawPath(p, fill=1, stroke=0)
    c.setFont("FormB", 8); c.drawCentredString(nx, ny + 17, "N")

    # ----- Handeintragungen Hartwig (Kugelschreiber) -----
    red = (0.75, 0.12, 0.12); blue = (0.12, 0.22, 0.6)
    # Kreis um das Fasslager
    cx, cy = P(0.9, 0.23)
    c.setStrokeColorRGB(*red); c.setLineWidth(1.4)
    p = c.beginPath()
    for k in range(0, 380, 8):
        t = math.radians(k); r = 30 + 3 * math.sin(3 * t)
        q = (cx + r * 1.25 * math.cos(t), cy + r * math.sin(t))
        p.moveTo(*q) if k == 0 else p.lineTo(*q)
    c.drawPath(p, stroke=1, fill=0)
    c.setLineWidth(2)
    c.line(cx - 7, cy - 7, cx + 7, cy + 7); c.line(cx - 7, cy + 7, cx + 7, cy - 7)
    # Pfeil + Notiz
    ax, ay = P(0.66, 0.36)
    c.setLineWidth(1.1); c.line(ax + 6, ay + 4, cx - 34, cy - 14)
    c.line(cx - 34, cy - 14, cx - 40, cy - 12); c.line(cx - 34, cy - 14, cx - 37, cy - 19)
    c.setFillColorRGB(*red); c.setFont("SerifBI", 10.5)
    c.drawRightString(ax + 10, ay - 10, "Fasslager im Schilf!")
    c.setFont("SerifI", 9); c.drawRightString(ax + 10, ay - 22, "ca. 12 Fässer Altöl – nicht betreten")
    # Tankstelle-Notiz
    tx, ty = P(0.76, 0.05)
    c.setFillColorRGB(*blue); c.setFont("SerifI", 8.5); c.drawRightString(tx, ty - 3, "ehem. Bootstankstelle →")
    # Kopf- und Fußleiste
    c.setFillColorRGB(1, 1, 1); c.setStrokeColorRGB(0.2, 0.2, 0.2); c.setLineWidth(0.6)
    c.rect(x0, y0 + mh - 26, mw, 26, fill=1, stroke=1)
    c.setFillColorRGB(0.1, 0.1, 0.1); c.setFont("FormB", 8.2)
    c.drawString(x0 + 6, y0 + mh - 11, "Auszug aus dem Liegenschaftskataster · Flurkarte")
    c.setFont("Form", 7.2)
    c.drawString(x0 + 6, y0 + mh - 21, "Gemarkung Seebrück · Flur 3 · Anlage 3 zum Gutachten Hartwig vom 16.03.1996")
    c.setFillColorRGB(1, 1, 1); c.rect(x0, y0, mw, 24, fill=1, stroke=1)
    c.setFillColorRGB(0.1, 0.1, 0.1); c.setFont("Form", 7.4); c.drawString(x0 + 6, y0 + 9, "Maßstab 1:2500")
    sx = x0 + 74; sl = 120
    for i in range(4):
        c.setFillColorRGB(*((0.1, 0.1, 0.1) if i % 2 == 0 else (1, 1, 1)))
        c.rect(sx + i * sl / 4, y0 + 9, sl / 4, 4, fill=1, stroke=1)
    c.setFillColorRGB(0.1, 0.1, 0.1); c.setFont("Form", 6.2)
    for i, t in enumerate(["0", "25", "50", "75", "100 m"]):
        c.drawString(sx + i * sl / 4 - 2, y0 + 15.5, t)
    # Stempel Hartwig
    sx0, sy0 = x0 + mw - 56, y0 + 72
    c.saveState(); c.translate(sx0, sy0); c.rotate(-12)
    c.setStrokeColorRGB(0.2, 0.3, 0.7); c.setFillColorRGB(0.2, 0.3, 0.7); c.setLineWidth(1.3); c.setFillAlpha(0.85); c.setStrokeAlpha(0.85)
    c.circle(0, 0, 38, fill=0, stroke=1); c.circle(0, 0, 28, fill=0, stroke=1)
    c.setFont("FormB", 6.4)
    txt = "INGENIEURBÜRO HARTWIG · SEEBRÜCK · "
    for i, ch in enumerate(txt):
        ang = 90 - i * 360 / len(txt)
        c.saveState(); c.rotate(ang - 90); c.translate(0, 31); c.drawCentredString(0, 0, ch); c.restoreState()
    c.setFont("FormB", 7); c.drawCentredString(0, 2, "Baugrund")
    c.drawCentredString(0, -7, "Altlasten")
    c.restoreState()
    c.setFillColorRGB(*blue); c.setFont("SerifBI", 13); c.drawString(sx0 - 118, sy0 - 30, "Hartwig")
    c.setFillGray(0)
