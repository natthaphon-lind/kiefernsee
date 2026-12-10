"""Gesamtcover (Rückseite + Rücken + Vorderseite) für KDP-Taschenbuch.

Ermittlungsfall Campingplatz · 8,5 x 11 in · 100 Seiten · Standardfarbe (0,002252 in/Seite)
Aufruf: python3 build_cover.py <arbeitsordner> <ausgabe.pdf>   (GUIDES=1 zeichnet Hilfslinien)

Arbeitsordner braucht:
  cover_v2_x4.png   Vorderseite, mit upscale.py (Real-ESRGAN x4plus, ncnn/CPU) aus cover_v2.jpg (1082x1400) hochskaliert
  sp-020.png, sp-021.png   Buchseiten 20/21 als Beispiel-Doppelseite (pdftoppm -f 20 -l 21 -r 150 -png <Innenteil.pdf> sp)
Bei neuer Seitenzahl PAGES anpassen: Rücken = Seiten x 0,002252 in.
"""
import os, sys
from PIL import Image, ImageFilter, ImageEnhance
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

WORK = sys.argv[1].rstrip("/") + "/"
OUT = sys.argv[2]
FONTS = os.environ.get("KIEF_FONTS", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fonts")).rstrip("/") + "/"

# ---------- Maße (Zoll) ----------
PAGES = 100
PAPER = 0.002252            # KDP Standardfarbe
TRIM_W, TRIM_H = 8.5, 11.0
BLEED = 0.125
SPINE = PAGES * PAPER       # 0,2252 in
FULL_W = 2 * BLEED + 2 * TRIM_W + SPINE
FULL_H = 2 * BLEED + TRIM_H
IN = 72.0
W, H = FULL_W * IN, FULL_H * IN
B = BLEED * IN
BACK_R = (BLEED + TRIM_W) * IN          # rechte Kante Rückseite = Falz links
SPINE_R = BACK_R + SPINE * IN           # Falz rechts
DPI = 300

for n, f in [("Pop", "Poppins-Regular"), ("PopM", "Poppins-Medium"), ("PopB", "Poppins-Bold"),
             ("Lora", "Lora-Regular"), ("LoraB", "Lora-Bold"), ("LoraI", "Lora-Italic"),
             ("Mono", "LiberationMono-Bold")]:
    pdfmetrics.registerFont(TTFont(n, FONTS + f + ".ttf"))

NAVY = (13 / 255, 24 / 255, 45 / 255)
PAPER_C = (0.95, 0.93, 0.89)
RED = (0.78, 0.13, 0.13)
BLUE = (0.13, 0.33, 0.70)
AMBER = (0.98, 0.78, 0.30)

c = canvas.Canvas(OUT, pagesize=(W, H), initialFontName="Pop", initialFontSize=10)
c.setTitle("Ermittlungsfall Campingplatz – Cover")
c.setAuthor("Natthaphon Lind")

# ---------- Vorderseite: hochskaliertes Originalbild ----------
src = Image.open(WORK + "cover_v2_x4.png").convert("RGB")
front_w_in = TRIM_W + BLEED
fw, fh = round(front_w_in * DPI), round(FULL_H * DPI)
# auf Höhe skalieren, Breite mittig beschneiden
sc = fh / src.height
tmp = src.resize((round(src.width * sc), fh), Image.LANCZOS)
cut = (tmp.width - fw) // 2
SHIFT = round(0.10 * DPI)   # Motiv 0,1 in tiefer: Autorname sonst nur 0,07 in im Sicherheitsbereich
front = Image.new("RGB", (fw, fh))
front.paste(tmp.crop((cut, 0, cut + fw, fh - SHIFT)), (0, SHIFT))
front.paste(tmp.crop((cut, 0, cut + fw, SHIFT)).transpose(Image.FLIP_TOP_BOTTOM), (0, 0))  # nur im Beschnitt
front = front.filter(ImageFilter.UnsharpMask(radius=1.2, percent=40, threshold=2))


def engrave(img, txt, cx, cy, height, angle):
    """Bonus-Rätsel: Nummer in das Vorhängeschloss gravieren (dunkle Kerbe + helle Kante)."""
    from PIL import ImageDraw, ImageFont
    f = ImageFont.truetype(FONTS + "LiberationSans-Bold.ttf", int(height * 1.35))
    pad = int(height)
    w = int(f.getlength(txt)) + 2 * pad
    layer = Image.new("RGBA", (w, int(height * 2) + 2 * pad), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.text((pad + 2, pad + 3), txt, font=f, fill=(255, 236, 180, 120))   # Lichtkante
    d.text((pad, pad), txt, font=f, fill=(70, 45, 12, 190))              # Kerbe
    layer = layer.filter(ImageFilter.GaussianBlur(0.9))
    layer = layer.rotate(angle, resample=Image.BICUBIC, expand=True)
    img.paste(layer, (int(cx - layer.width / 2), int(cy - layer.height / 2)), layer)


# Bonus „Der Umschlag“: Anfang der Schloss-Nummer 47319 (Rest „…19“ steht hinten mit Bleistift)
engrave(front, "Nr. 473", *[float(v) for v in os.environ.get("LOCK", "1050,2915").split(",")], 34, -8.5)
front.save(WORK + "front_300dpi.jpg", quality=95, subsampling=0, dpi=(DPI, DPI))
c.drawImage(WORK + "front_300dpi.jpg", SPINE_R, 0, front_w_in * IN, H)

# ---------- Rückseite: Hintergrund aus dem Frontmotiv ----------
bw = round((TRIM_W + BLEED) * DPI)
back = front.transpose(Image.FLIP_LEFT_RIGHT).resize((bw, fh))
back = back.filter(ImageFilter.GaussianBlur(45))
back = ImageEnhance.Brightness(back).enhance(0.9)
navy = Image.new("RGB", back.size, tuple(int(v * 255) for v in NAVY))
back = Image.blend(back, navy, 0.62)
back.save(WORK + "back_bg_300dpi.jpg", quality=92, dpi=(DPI, DPI))
c.drawImage(WORK + "back_bg_300dpi.jpg", 0, 0, (TRIM_W + BLEED) * IN, H)

# Navy-Leiste unten wie auf der Vorderseite (läuft über den Rücken)
BAR_H = float(os.environ.get("BAR_H", "61"))
c.setFillColorRGB(*NAVY)
c.rect(0, 0, W, BAR_H, fill=1, stroke=0)
c.saveState()                                   # weicher Übergang oben
for i in range(8):
    c.setFillColorRGB(*NAVY, alpha=0.5 - i * 0.06); c.rect(SPINE_R, BAR_H + i, W - SPINE_R, 1, fill=1, stroke=0)
c.restoreState()


def icon(kind, x, y, s):
    """Einfache Linien-Icons, x/y = linke untere Ecke, s = Größe."""
    c.saveState(); c.setStrokeColorRGB(1, 1, 1); c.setFillColorRGB(1, 1, 1); c.setLineWidth(s * 0.13)
    c.setLineCap(1)
    if kind == "ohr":
        p = c.beginPath(); p.arc(x + s * 0.08, y + s * 0.2, x + s * 0.92, y + s * 1.05, 0, 180); c.drawPath(p, stroke=1, fill=0)
        c.roundRect(x, y, s * 0.26, s * 0.5, s * 0.08, fill=1, stroke=0)
        c.roundRect(x + s * 0.74, y, s * 0.26, s * 0.5, s * 0.08, fill=1, stroke=0)
    elif kind == "handy":
        c.setLineWidth(s * 0.11); c.roundRect(x + s * 0.2, y, s * 0.55, s, s * 0.1, fill=0, stroke=1)
        c.circle(x + s * 0.475, y + s * 0.12, s * 0.05, fill=1, stroke=0)
    elif kind == "lupe":
        c.circle(x + s * 0.4, y + s * 0.6, s * 0.3, fill=0, stroke=1)
        c.setLineWidth(s * 0.2); c.line(x + s * 0.62, y + s * 0.38, x + s * 0.95, y + s * 0.05)
    c.restoreState()


# Leiste Vorderseite (Vektor, ersetzt die Bildleiste)
FS = 15.5
items = [("ohr", "Zeugen anhören"), ("handy", "Spuren am Handy"), ("lupe", "Täter überführen")]
isz, igap, sep = 15, 6, 22
tot = sum(isz + igap + pdfmetrics.stringWidth(t, "LoraB", FS) for _, t in items) + sep * 2
fx = SPINE_R + (TRIM_W * IN - tot) / 2
by = B + (BAR_H - B) / 2 - FS * 0.34
for k, (ic, t) in enumerate(items):
    icon(ic, fx, by - 2, isz); fx += isz + igap
    c.setFillColorRGB(1, 1, 1); c.setFont("LoraB", FS); c.drawString(fx, by, t)
    fx += pdfmetrics.stringWidth(t, "LoraB", FS)
    if k < 2:
        c.circle(fx + sep / 2, by + FS * 0.3, 1.8, fill=1, stroke=0); fx += sep

# ---------- Buchrücken ----------
c.setFillColorRGB(*NAVY)
c.rect(BACK_R - 1, 0, SPINE * IN + 2, H, fill=1, stroke=0)
c.saveState()
c.translate((BACK_R + SPINE_R) / 2, H / 2)
c.rotate(-90)                       # Lesrichtung von oben nach unten
size = 6.8
t1, t2 = "ERMITTLUNGSFALL CAMPINGPLATZ", "NATTHAPHON LIND"
gap = 18
w1 = pdfmetrics.stringWidth(t1, "PopB", size)
w2 = pdfmetrics.stringWidth(t2, "PopM", size * 0.92)
x0 = -(w1 + gap + w2) / 2
base = -size * 0.36                 # Versalhöhe optisch mittig
c.setFillColorRGB(1, 1, 1); c.setFont("PopB", size); c.drawString(x0, base, t1)
c.setFillColorRGB(*AMBER); c.setFont("PopM", size * 0.92); c.drawString(x0 + w1 + gap, base, t2)
c.restoreState()


# ---------- Rückseite: Inhalte ----------
def wrap(text, font, size, width):
    lines, cur = [], ""
    for word in text.split():
        t = (cur + " " + word).strip()
        if pdfmetrics.stringWidth(t, font, size) <= width:
            cur = t
        else:
            lines.append(cur); cur = word
    if cur:
        lines.append(cur)
    return lines


def para(x, y, width, text, font, size, lead, color=(1, 1, 1)):
    c.setFillColorRGB(*color); c.setFont(font, size)
    for ln in wrap(text, font, size, width):
        c.drawString(x, y, ln); y -= lead
    return y


L = B + 0.5 * IN                      # linker Satzrand (0,5 in ab Beschnitt)
R = BACK_R - 0.5 * IN                 # rechter Satzrand
CW = R - L
TOP = H - B - 0.45 * IN

# Klebestreifen mit Slogan (wie Vorderseite)
c.saveState()
c.translate(L - 6, TOP - 30)
c.rotate(1.2)
sw = CW + 12
c.saveState(); c.setFillColorRGB(0, 0, 0, 0.35); c.rect(3, -4, sw, 40, fill=1, stroke=0); c.restoreState()
c.setFillColorRGB(*PAPER_C); c.rect(0, 0, sw, 40, fill=1, stroke=0)
c.setFillColorRGB(0.14, 0.14, 0.14); c.setFont("Mono", 19.5)
c.drawCentredString(sw / 2, 13, "Zwei Ermittler. Zwei Akten. Ein Täter.")
# Bonus „Der Umschlag“: Rest der Schloss-Nummer, mit Bleistift ans Streifenende gekritzelt
c.saveState(); c.translate(sw - 22, 6); c.rotate(-7)
c.setFillColorRGB(0.42, 0.42, 0.44); c.setFont("LoraI", 12); c.drawCentredString(0, 0, "…19")
c.restoreState()
c.restoreState()

y = TOP - 66
c.setFillColorRGB(*AMBER); c.setFont("PopB", 10.5)
c.drawString(L, y, "FALL 1  ·  AUSVERKAUF AM KIEFERNSEE")
y -= 24
c.setFillColorRGB(1, 1, 1); c.setFont("LoraB", 19)
c.drawString(L, y, "Samstagmorgen, 6:42 Uhr. Ein Toter im Schilf.")
y -= 25
y = para(L, y, CW,
         "Neben einem treibenden Tretboot liegt Holger Brandner – der Investor, der den Campingplatz am "
         "Kiefernsee in ein Glamping-Resort verwandeln wollte. Am Abend zuvor hat er sich auf der "
         "Platzversammlung keine Freunde gemacht. Die Dauercamper hätten gehen müssen.",
         "Lora", 13, 18.5)
y -= 6
y = para(L, y, CW,
         "Hauptkommissarin Wendland hat die Unterlagen geteilt: Einer von euch bekommt Akte Rot, der andere "
         "Akte Blau. Keiner hat das ganze Bild. Nur wenn ihr redet, kommt ihr dem Täter auf die Spur.",
         "Lora", 13, 18.5)

# Doppelseite als Beispiel: Rot links, Blau rechts (für Rot auf dem Kopf)
y -= 16
sp_h = 3.0 * IN
pw = sp_h * 8.5 / 11
px = L
for i, f in enumerate(["sp-020.png", "sp-021.png"]):
    im = Image.open(WORK + f)
    bpx = round(im.width * BLEED / (TRIM_W + BLEED))      # Beschnitt abschneiden
    bpy = round(im.height * BLEED / FULL_H)
    if i == 0:   # linke Seite: Beschnitt links
        im = im.crop((bpx, bpy, im.width, im.height - bpy))
    else:
        im = im.crop((0, bpy, im.width - bpx, im.height - bpy))
    c.drawImage(ImageReader(im), px + i * pw, y - sp_h, pw, sp_h)
c.saveState(); c.setFillColorRGB(0, 0, 0, 0.18); c.rect(px + pw - 4, y - sp_h, 8, sp_h, fill=1, stroke=0); c.restoreState()
c.setStrokeColorRGB(1, 1, 1); c.setLineWidth(0.6); c.rect(px, y - sp_h, 2 * pw, sp_h, fill=0, stroke=1)

# Beschriftung neben der Doppelseite
lx = px + 2 * pw + 16
lw = R - lx
ly = y - 8
c.setFillColorRGB(*RED); c.roundRect(lx, ly - 15, 64, 19, 4, fill=1, stroke=0)
c.setFillColorRGB(1, 1, 1); c.setFont("PopB", 9.5); c.drawString(lx + 8, ly - 9, "AKTE ROT")
ly = para(lx, ly - 34, lw, "liest die linke Seite.", "Lora", 11.5, 15)
ly -= 8
c.setFillColorRGB(*BLUE); c.roundRect(lx, ly - 15, 68, 19, 4, fill=1, stroke=0)
c.setFillColorRGB(1, 1, 1); c.setFont("PopB", 9.5); c.drawString(lx + 8, ly - 9, "AKTE BLAU")
ly = para(lx, ly - 34, lw, "sitzt gegenüber und liest die rechte – für Rot steht sie auf dem Kopf.",
          "Lora", 11.5, 15)
ly -= 8
para(lx, ly, lw, "So bleibt jede Spur geheim, bis ihr sie dem anderen verratet.", "LoraI", 11.5, 15,
     (0.85, 0.88, 0.94))

# USP-Liste
y -= sp_h + 30
c.setFillColorRGB(*AMBER); c.setFont("PopB", 10.5); c.drawString(L, y, "SO ERMITTELT IHR")
y -= 20
USPS = [
    (RED, "Für 2 Spieler", "oder zwei Teams – ihr sitzt euch gegenüber, jeder mit seiner eigenen Akte."),
    (BLUE, "Buch + Handy", "Im Ermittlerportal hört ihr Zeugen, scannt Spuren und prüft eure Antworten."),
    (AMBER, "Drei Akte und ein Finale", "mit Verhör – ihr legt die Beweise selbst vor."),
    ((0.55, 0.80, 0.55), "Nichts wird ausgeschnitten:", "Das Buch bleibt heil und lässt sich weitergeben. "
                                            "Mit Übungsfall, Hinweisen in drei Stufen und Punkteduell."),
]
for col, head, rest in USPS:
    c.setFillColorRGB(*col); c.circle(L + 5, y + 4, 4.5, fill=1, stroke=0)
    c.setFillColorRGB(1, 1, 1)
    hw = pdfmetrics.stringWidth(head + " ", "PopB", 12.5)
    words = (rest).split()
    # erste Zeile hinter der fett gesetzten Überschrift
    first, i = "", 0
    while i < len(words) and pdfmetrics.stringWidth(first + " " + words[i], "Pop", 12.5) <= CW - 18 - hw:
        first = (first + " " + words[i]).strip(); i += 1
    c.setFont("PopB", 12.5); c.drawString(L + 18, y, head)
    c.setFont("Pop", 12.5); c.drawString(L + 18 + hw, y, first)
    y -= 17
    if i < len(words):
        y = para(L + 18, y, CW - 18, " ".join(words[i:]), "Pop", 12.5, 17)
    y -= 5

# Hinweis: was man braucht
y -= 6
c.setFillColorRGB(0.85, 0.88, 0.94); c.setFont("PopM", 10)
c.drawString(L, y, "Ihr braucht: 2 Smartphones mit Kamera und Internet und einen Stift.")

# Autor unten links in der Leiste
c.setFillColorRGB(1, 1, 1); c.setFont("LoraB", 13)
c.drawString(L, B + 0.25 * IN + 8, "Natthaphon Lind")

# Barcode-Feld unten rechts: 2 x 1,2 in, 0,25 in vom Beschnitt (KDP setzt den Barcode hier ein)
bc_w, bc_h = 2.0 * IN, 1.2 * IN
bc_x = BACK_R - 0.25 * IN - bc_w
bc_y = B + 0.25 * IN
c.setFillColorRGB(1, 1, 1); c.rect(bc_x, bc_y, bc_w, bc_h, fill=1, stroke=0)
if os.environ.get("GUIDES"):
    c.setFillColorRGB(0.6, 0.6, 0.6); c.setFont("Pop", 8)
    c.drawCentredString(bc_x + bc_w / 2, bc_y + bc_h / 2, "Barcode (setzt KDP ein)")

# ---------- Hilfslinien (nur Prüfansicht) ----------
if os.environ.get("GUIDES"):
    c.setStrokeColorRGB(1, 0, 1); c.setLineWidth(0.5)
    c.rect(B, B, W - 2 * B, H - 2 * B)                 # Beschnitt
    c.line(BACK_R, 0, BACK_R, H); c.line(SPINE_R, 0, SPINE_R, H)
    c.setStrokeColorRGB(0, 1, 1)
    c.rect(B + 9, B + 9, BACK_R - B - 18, H - 2 * B - 18)            # 0,125 in Sicherheitsabstand
    c.rect(SPINE_R + 9, B + 9, W - B - SPINE_R - 18, H - 2 * B - 18)
    c.line(BACK_R + 4.5, 0, BACK_R + 4.5, H); c.line(SPINE_R - 4.5, 0, SPINE_R - 4.5, H)

c.showPage()
c.save()
print(f"Gesamtcover {FULL_W:.4f} x {FULL_H:.4f} in, Rücken {SPINE:.4f} in -> {OUT}")
