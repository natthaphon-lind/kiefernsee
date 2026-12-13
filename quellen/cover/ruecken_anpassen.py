"""Fertiges Gesamtcover an neue Seitenzahl anpassen (Rücken breiter/schmaler), ohne das Cover neu zu bauen.
Aufruf: python3 ruecken_anpassen.py <alt.pdf> <neu.pdf> <alte Seiten> <neue Seiten>
Schnitt knapp rechts der linken Falz im einfarbigen Rücken; Rücken + Vorderseite rücken um die Differenz nach rechts."""
import sys
from pypdf import PdfReader, PdfWriter, PageObject, Transformation
from pypdf.generic import ContentStream, NameObject, DecodedStreamObject
src, out, old_pages, new_pages = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
PAPER = 0.002252; IN = 72
d = (new_pages - old_pages) * PAPER * IN
xc = (0.125 + 8.5) * IN + 2   # Schnitt knapp rechts der linken Falz, im einfarbigen Rücken (nicht durch die Rückenschrift)
r = PdfReader(src); p = r.pages[0]
W, H = float(p.mediabox.width), float(p.mediabox.height)
w = PdfWriter()
new = w.add_blank_page(width=W + d, height=H)
# Rücken-Hintergrund (Navy) für die Fuge
bg = PdfWriter().add_blank_page(width=W + d, height=H)
navy = b"q 0.051 0.094 0.176 rg %.4f 0 %.4f %.4f re f Q" % (xc - 2, d + 4, H)
def clipped(page, x0, x1):
    q = PdfReader(src).pages[0]
    cs = q.get_contents().get_data()
    data = b"q %.4f 0 %.4f %.4f re W n\n" % (x0, x1 - x0, H) + cs + b"\nQ"
    s = DecodedStreamObject(); s.set_data(data)
    q[NameObject("/Contents")] = s
    return q
L = clipped(p, 0, xc); R = clipped(p, xc, W)
s = DecodedStreamObject(); s.set_data(navy); new[NameObject("/Contents")] = w._add_object(s)
new.merge_page(L)
new.merge_transformed_page(R, Transformation().translate(d, 0))
for k in ("/Title", "/Author"):
    pass
w.add_metadata({"/Title": "Ermittlungsfall Campingplatz – Cover", "/Author": "Natthaphon Lind"})
w.write(out)
print("neu %.4f x %.4f in, Rücken %.4f in" % ((W + d) / IN, H / IN, new_pages * PAPER))
