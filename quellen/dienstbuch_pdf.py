"""Dienstbuch als A4-PDF zum Ausdrucken (Download über dienstbuch.html). Aufruf: python3 dienstbuch_pdf.py"""
import os
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import simpleSplit

BASE = os.path.dirname(os.path.abspath(__file__))
F = os.path.join(BASE, "fonts") + "/"
for n, p in [("Sans", "Poppins-Regular.ttf"), ("SansB", "Poppins-Bold.ttf"), ("Serif", "Lora-Regular.ttf"), ("SerifI", "Lora-Italic.ttf")]:
    pdfmetrics.registerFont(TTFont(n, F + p))
OUT = os.environ.get("KIEF_DB_OUT", os.path.join(BASE, "..", "dienstbuch.pdf"))
W, H = A4; M = 40
c = canvas.Canvas(OUT, pagesize=A4)
c.setTitle("Dienstbuch · Ermittlungsfall Campingplatz"); c.setAuthor("Natthaphon Lind")
NIGHT = (0.09, 0.13, 0.2)
c.setFont("SansB", 8); c.setFillGray(0.45); c.drawString(M, H - 48, "ERMITTLUNGSFALL CAMPINGPLATZ · NACH DEM FALL"); c.setFillGray(0)
c.setFont("SansB", 24); c.drawString(M, H - 78, "Das Dienstbuch")
c.setFont("SerifI", 11); c.setFillGray(0.35); c.drawString(M, H - 96, "Wer hat am Kiefernsee ermittelt?"); c.setFillGray(0)
y = H - 120
txt = ("Ein Buch, viele Ermittler: Tragt hier ein, wer den Fall gelöst hat. Legt das Blatt ins Buch und gebt beides weiter – "
       "die Web-App startet mit „Neues Spiel“ von vorn, euer Dienstgrad bleibt auf eurem Handy.")
c.setFont("Serif", 10.5)
for l in simpleSplit(txt, "Serif", 10.5, W - 2 * M):
    c.drawString(M, y, l); y -= 15
y -= 10
bw = W - 2 * M
heads = [("Datum", 0.14), ("Akte Rot", 0.25), ("Akte Blau", 0.25), ("Sterne", 0.12), ("Dienstgrad danach", 0.24)]
c.setFillColorRGB(*NIGHT); c.rect(M, y - 22, bw, 22, fill=1, stroke=0); c.setFillGray(1)
x = M
for h, f in heads:
    c.setFont("SansB", 9.4); c.drawString(x + 6, y - 15, h); x += bw * f
c.setFillGray(0); y -= 22
rh = 46
while y - rh > 70:
    c.setStrokeGray(0.6); c.setLineWidth(0.6); c.rect(M, y - rh, bw, rh, fill=0, stroke=1)
    x = M
    for _h, f in heads[:-1]:
        x += bw * f; c.line(x, y, x, y - rh)
    y -= rh
c.setFont("SerifI", 9); c.setFillGray(0.45)
c.drawString(M, 50, "Ermittlungsfall Campingplatz – Das Krimispiel zu zweit · Kopieren für den eigenen Gebrauch erlaubt.")
c.showPage(); c.save()
print(OUT)
