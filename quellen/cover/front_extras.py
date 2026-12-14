"""Zusätze für die Vorderseite (300 dpi, 2588 x 3375 px, Koordinaten nach der 0,1-in-Verschiebung).

- fix_prints:   Seefoto (seefoto.png, ChatGPT-Foto) als ganzer Abzug OBEN auf der roten Akte
- age_lock:     Messingschloss stark benutzt (Patina, Schmutz, Kratzer, stumpfer Bügel)
- worn_engrave: „Nr. 473“ abgegriffen, Schmutz in der Gravur (Bonus-Rätsel „Der Umschlag“)
- phone_new:    neues Handy-Foto (handy_gruen.png, ChatGPT, Grünfläche) mit echtem App-Screenshot (app_screen.png)
- phone_screen: (alt) Screenshot ins Original-Handy verzerren – nicht mehr benutzt
- sticker:      gelber Aufkleber „Rätselbuch“ durchgestrichen – „SPIEL!“
- info_bar:     Leiste unten wie auf Spielschachteln: 2 Spieler · ca. 3 Stunden · 12+ · Buch + Handy
"""
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

NAVY = (13, 24, 45); RED = (196, 28, 34); YEL = (255, 206, 40); INK = (28, 28, 30)
SS = 3
_rng = np.random.default_rng(473)


def _noise(size, blur=1.0, lo=0.0, hi=1.0):
    n = _rng.random((size[1], size[0])).astype(np.float32)
    im = Image.fromarray((n * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(blur))
    a = np.asarray(im).astype(np.float32) / 255
    a = (a - a.min()) / (a.max() - a.min() + 1e-6)
    return lo + a * (hi - lo)


def _shadow(base, layer, xy, off=(12, 18), blur=18, op=0.5):
    x, y = int(xy[0]), int(xy[1]); pad = blur * 3
    sh = Image.new("L", (layer.width + 2 * pad, layer.height + 2 * pad), 0)
    sh.paste(layer.split()[3], (pad, pad))
    contact = sh.filter(ImageFilter.GaussianBlur(3)).point(lambda v: v * 0.4)
    sh = sh.filter(ImageFilter.GaussianBlur(blur)).point(lambda v: v * op)
    dark = Image.new("RGB", sh.size, (10, 6, 4))
    base.paste(dark, (x - pad + off[0], y - pad + off[1]), sh)
    base.paste(dark, (x - pad + 2, y - pad + 3), contact)
    base.paste(layer, (x, y), layer)


def _quad_coeffs(dst, w, h):
    """PIL-PERSPECTIVE-Koeffizienten: Zielviereck dst (TL, TR, BR, BL) -> Quellrechteck w x h."""
    src = [(0, 0), (w, 0), (w, h), (0, h)]
    A, B = [], []
    for (x, y), (u, v) in zip(dst, src):
        A.append([x, y, 1, 0, 0, 0, -u * x, -u * y]); B.append(u)
        A.append([0, 0, 0, x, y, 1, -v * x, -v * y]); B.append(v)
    return np.linalg.solve(np.array(A, float), np.array(B, float)).tolist()


def _warp(img, dst, size):
    return img.transform(size, Image.PERSPECTIVE, _quad_coeffs(dst, img.width, img.height), Image.BICUBIC)


# ------------------------------------------------------------------ Seefoto
def tape_y(x):
    """Oberkante des Klebestreifens „Zwei Ermittler …“ (gemessen)."""
    return 1725 - 0.327 * (x - 1500)


def fix_prints(front, photo_path=None):
    orig = front.copy()
    ang = math.radians(16)
    ca, sa = math.cos(ang), math.sin(ang)
    # 1) Bildinhalt des alten Abzugs (gedrehtes Rechteck ganz im Bild) gerade ziehen
    o = (60, 1320); iw, ih = 1000, 640
    q = [o, (o[0] + iw * ca, o[1] - iw * sa), (o[0] + iw * ca + ih * sa, o[1] - iw * sa + ih * ca), (o[0] + ih * sa, o[1] + ih * ca)]
    pic = orig.transform((iw, ih), Image.QUAD, [c for p in (q[0], q[3], q[2], q[1]) for c in p], Image.BICUBIC)
    # 2) neuer Abzug: weißer Rand, leicht warmes Fotopapier
    OW, OH, bd, bb = 1390, 922, 44, 44
    iw2, ih2 = OW - 2 * bd, OH - bd - bb
    if photo_path:                                   # neues echtes Foto (ChatGPT, geprüft) statt KI-Look-Original
        ph = Image.open(photo_path).convert("RGB")
        ch = round(ph.width * ih2 / iw2); top = (ph.height - ch) // 2
        pic = ph.crop((0, top, ph.width, top + ch))
    inner = pic.resize((iw2, ih2), Image.LANCZOS)
    pr = Image.new("RGB", (OW, OH), (243, 241, 235))
    A = np.asarray(pr).astype(np.float32) * _noise((OW, OH), 0.8, 0.975, 1.01)[..., None]
    A *= np.linspace(1.0, 0.95, OW)[None, :, None]
    pr = Image.fromarray(np.clip(A, 0, 255).astype(np.uint8))
    pr.paste(inner, (bd, bd))
    d = ImageDraw.Draw(pr)
    d.rectangle((bd, bd, OW - bd - 1, OH - bb - 1), outline=(205, 203, 196), width=1)
    pr = pr.convert("RGBA")
    # leichter Glanz
    g = Image.new("L", (OW, OH), 0); ImageDraw.Draw(g).polygon([(OW * 0.55, 0), (OW * 0.75, 0), (OW * 0.35, OH), (OW * 0.15, OH)], fill=22)
    g = g.filter(ImageFilter.GaussianBlur(60))
    pr = Image.composite(Image.new("RGBA", (OW, OH), (255, 255, 255, 255)), pr, g)
    pr.putalpha(255)
    rotd = pr.rotate(16, resample=Image.BICUBIC, expand=True)
    # Ecke oben links des Abzugs liegt bei TL; Lage des gedrehten Bildes bestimmen
    TL = (-20, 1340)
    # Ecke TL des ungedrehten Bildes liegt nach Drehung um 16° (gegen den Uhrzeigersinn) bei (0, OW*sa)
    pos = (TL[0], TL[1] - OW * sa)
    _shadow(front, rotd, pos, off=(14, 20), blur=20, op=0.55)
    # 3) Klebestreifen liegt obenauf: Original unterhalb der Streifenkante zurückholen
    W, H = front.size
    yy, xx = np.mgrid[0:H, 0:W]
    m = (yy > tape_y(xx) - 1).astype(np.uint8) * 255
    m[:, 1900:] = 0
    m[:1500] = 0
    mask = Image.fromarray(m).filter(ImageFilter.GaussianBlur(1.2))
    front.paste(orig, (0, 0), mask)
    # Schatten des Streifens auf dem Abzug
    sm = Image.fromarray(((yy > tape_y(xx) - 1) & (yy < tape_y(xx) + 40) & (xx < 1650)).astype(np.uint8) * 255)
    sm = ImageChops.subtract(sm.filter(ImageFilter.GaussianBlur(10)), mask).point(lambda v: v * 0.5)
    front.paste(Image.new("RGB", front.size, (10, 6, 4)), (0, -6), sm)
    return front


# ------------------------------------------------------------------ Schloss
LOCK_BODY = [(938, 2738), (1225, 2785), (1192, 3070), (880, 3025)]       # Messingkörper (gemessen)


def age_lock(front):
    """Messingschloss stark benutzt: dunkle Patina, Flecken, Kratzer, blank gegriffene Kanten, Dellen."""
    x0, y0, x1, y1 = 860, 2520, 1250, 3090
    reg = front.crop((x0, y0, x1, y1)); w, h = reg.size
    A = np.asarray(reg).astype(np.float32)
    r, g, b = A[..., 0], A[..., 1], A[..., 2]
    mx = A.max(-1); mn = A.min(-1); sat = (mx - mn) / (mx + 1)
    body = Image.new("L", (w, h), 0)
    ImageDraw.Draw(body).polygon([(px - x0, py - y0) for px, py in LOCK_BODY], fill=255)
    brass = ((r > g) & (g > b) & (sat > 0.22)).astype(np.float32) * (np.asarray(body) / 255)
    bm = Image.fromarray((brass * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(1.5))
    M = np.asarray(bm).astype(np.float32) / 255
    # 1) Patina: dunkler, bräunlicher, matter
    lum = A.mean(-1, keepdims=True)
    al = 38 + 0.50 * lum + 0.15 * (A - lum)                     # Glanz dämpfen
    aged = al * np.array([1.12, 0.92, 0.58])
    blot = _noise((w, h), 9, 0, 1); blot2 = _noise((w, h), 2.5, 0, 1)
    grime = np.clip((blot - 0.35) * 1.8, 0, 1) * 0.62 + np.clip((blot2 - 0.55) * 3, 0, 1) * 0.25
    grime = np.clip(grime + 0.25 * np.linspace(0, 1, h)[:, None] ** 2, 0, 0.85)   # unten mehr Schmutz
    aged = aged * (1 - grime[..., None]) + np.array([40, 30, 16]) * grime[..., None]
    # Grünspan-Hauch in den Flecken
    aged += np.array([-6, 6, 2]) * np.clip((blot - 0.62) * 4, 0, 1)[..., None]
    # 2) blank gegriffene Kanten (hell, warm)
    edge = np.asarray(Image.fromarray((np.asarray(body) > 0).astype(np.uint8) * 255).filter(ImageFilter.GaussianBlur(14))).astype(np.float32) / 255
    rim = np.clip((0.9 - edge) * 3, 0, 1) * (np.asarray(body) / 255) * np.clip((_noise((w, h), 6, 0, 1) - 0.3) * 2, 0, 1)
    aged = aged * (1 - 0.45 * rim[..., None]) + A * 1.05 * 0.45 * rim[..., None]
    A2 = A * (1 - M[..., None]) + aged * M[..., None]
    reg2 = Image.fromarray(np.clip(A2, 0, 255).astype(np.uint8))
    # 3) Kratzer und Dellen
    sc = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(sc)
    for _ in range(70):                               # feine Gebrauchskratzer, meist in Wischrichtung
        cx = _rng.uniform(0, w); cy = _rng.uniform(220, h); L = _rng.uniform(5, 30)
        a = _rng.normal(0.15, 0.35) if _rng.random() < 0.7 else _rng.uniform(0, math.pi)
        col = (225, 195, 135, int(_rng.uniform(22, 55))) if _rng.random() < 0.7 else (35, 25, 10, int(_rng.uniform(25, 55)))
        d.line((cx, cy, cx + L * math.cos(a), cy + L * math.sin(a)), fill=col, width=1)
    for _ in range(4):                                # kleine Dellen
        cx = _rng.uniform(80, w - 60); cy = _rng.uniform(280, h - 60); rr = _rng.uniform(5, 9)
        d.arc((cx - rr, cy - rr * 0.7, cx + rr, cy + rr * 0.7), 20, 160, fill=(30, 20, 8, 70), width=2)
        d.arc((cx - rr, cy - rr * 0.7, cx + rr, cy + rr * 0.7), 200, 340, fill=(235, 210, 160, 70), width=1)
    sc = sc.filter(ImageFilter.GaussianBlur(0.6))
    sc.putalpha(Image.fromarray((np.asarray(sc.split()[3]).astype(np.float32) * M).astype(np.uint8)))
    reg2 = reg2.convert("RGBA"); reg2.alpha_composite(sc)
    # 4) Bügel: stumpfer, Schmutz, Kratzer
    sb = Image.new("L", (w, h), 0); sd = ImageDraw.Draw(sb)
    o = (820 - x0, 2480 - y0)                         # Bügel als Bogen (gemessen)
    sd.ellipse((140 + o[0], 55 + o[1], 418 + o[0], 540 + o[1]), fill=255)
    sd.ellipse((192 + o[0], 112 + o[1], 368 + o[0], 520 + o[1]), fill=0)
    sd.rectangle((0, 300 + o[1], w, h), fill=0)
    sb = sb.filter(ImageFilter.GaussianBlur(2))
    S = (np.asarray(sb) / 255) * (1 - M)
    B = np.asarray(reg2.convert("RGB")).astype(np.float32)
    dull = (B * 0.62 + B.mean(-1, keepdims=True) * 0.08 + np.array([14, 11, 6])) - 45 * np.clip((_noise((w, h), 4, 0, 1) - 0.45) * 2, 0, 1)[..., None]
    Sb = np.asarray(Image.fromarray((S * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5))).astype(np.float32)[..., None] / 255
    B = B * (1 - Sb) + dull * Sb
    front.paste(Image.fromarray(np.clip(B, 0, 255).astype(np.uint8)), (x0, y0))


def worn_engrave(img, txt, cx, cy, height, angle, font_path):
    """Gravur, abgegriffen: flacher, ungleichmäßig, Kanten verschliffen, kleine Kratzer."""
    f = ImageFont.truetype(font_path, int(height * 1.35))
    pad = int(height)
    w = int(f.getlength(txt)) + 2 * pad; h = int(height * 2) + 2 * pad
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).text((pad, pad), txt, font=f, fill=255)
    wear = _noise((w, h), 3.0, 0.25, 1.0) * _noise((w, h), 0.7, 0.75, 1.0)
    M = np.asarray(m).astype(np.float32) / 255 * wear
    m2 = Image.fromarray((M * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.3))
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    layer.paste(Image.new("RGBA", (w, h), (255, 236, 190, 255)), (2, 2), m2.point(lambda v: v * 0.35))
    layer.paste(Image.new("RGBA", (w, h), (46, 32, 14, 255)), (0, 0), m2.point(lambda v: v * 0.70))
    # Kratzer über die Gravur
    d = ImageDraw.Draw(layer)
    for _ in range(5):
        x0 = _rng.uniform(0, w); y0 = _rng.uniform(pad * 0.6, h - pad * 0.6); L = _rng.uniform(12, 40); a = _rng.uniform(-0.5, 0.5)
        d.line((x0, y0, x0 + L * math.cos(a), y0 + L * math.sin(a)), fill=(255, 240, 205, 38), width=1)
    layer = layer.rotate(angle, resample=Image.BICUBIC, expand=True)
    img.paste(layer, (int(cx - layer.width / 2), int(cy - layer.height / 2)), layer)


# ------------------------------------------------------------------ Handy
# Bildschirm-Ecken (gemessen): oben links, oben rechts, unten rechts, unten links
SCREEN = [(1870, 1946), (2408, 2124), (2067, 3240), (1501, 3052)]


def phone_screen(front, shot_path):
    orig = front.copy()
    shot = Image.open(shot_path).convert("RGB")
    sw = 1170; sh = int(sw * 2.06)
    bg = shot.getpixel((5, shot.height - 5))
    scr = Image.new("RGB", (sw, sh), bg)
    top = 120                                  # Platz für Statusleiste
    s2 = shot.resize((sw, int(shot.height * sw / shot.width)), Image.LANCZOS)
    scr.paste(s2, (0, top))
    d = ImageDraw.Draw(scr)
    d.text((110, 62), "23:41", font=ImageFont.truetype(FONTS + "LiberationSans-Bold.ttf", 46), fill=(25, 25, 28), anchor="lm")
    d.rounded_rectangle((sw - 190, 46, sw - 110, 80), 9, outline=(25, 25, 28), width=4)
    d.rounded_rectangle((sw - 184, 52, sw - 136, 74), 5, fill=(25, 25, 28))
    # Bildschirmmaske mit runden Ecken
    msk = Image.new("L", (sw, sh), 0); ImageDraw.Draw(msk).rounded_rectangle((0, 0, sw, sh), 105, fill=255)
    W, H = front.size
    warped = _warp(scr, SCREEN, (W, H))
    wm = _warp(msk.convert("RGB"), SCREEN, (W, H)).convert("L").filter(ImageFilter.GaussianBlur(1))
    # leichte Helligkeitsanpassung + Spiegelung der Bäume aus dem Originalfoto
    warped = Image.blend(warped, Image.new("RGB", (W, H), (0, 0, 0)), 0.04)
    refl = orig.convert("L").filter(ImageFilter.MinFilter(9)).filter(ImageFilter.GaussianBlur(28))   # Wellenlinie raus
    refl = ImageChops.subtract(refl, Image.new("L", (W, H), 30)).point(lambda v: min(255, v * 1.6))
    warped = ImageChops.screen(warped, Image.merge("RGB", [refl.point(lambda v: v * 0.18)] * 3))
    front.paste(warped, (0, 0), wm)
    # Kamera-Insel wieder drauf
    isl = Image.new("L", (W, H), 0)
    ImageDraw.Draw(isl).ellipse((2105, 2045, 2150, 2090), fill=255)
    front.paste(orig, (0, 0), isl.filter(ImageFilter.GaussianBlur(1)))
    return front


# ------------------------------------------------------------------ Aufkleber
def sticker(front, center=(2100, 1290), D=650, angle=-7, tagline=("Das Krimi-Spielbuch", "mit App")):
    S = D * SS
    L = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.ellipse((0, 0, S, S), fill=YEL + (255,))
    d.ellipse((S * 0.045, S * 0.045, S * 0.955, S * 0.955), outline=INK + (255,), width=6 * SS)
    osw = ImageFont.truetype(FONTS + "Oswald.ttf", int(S * 0.13)); osw.set_variation_by_name(b"Bold")
    d.text((S / 2, S * 0.33), "RÄTSELBUCH", font=osw, fill=INK, anchor="mm")
    st = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(st).line((S * 0.13, S * 0.37, S * 0.87, S * 0.29), fill=RED + (235,), width=int(S * 0.035))
    L.alpha_composite(st.filter(ImageFilter.GaussianBlur(SS)))
    d.text((S / 2, S * 0.59), "SPIEL!", font=ImageFont.truetype(FONTS + "Anton-Regular.ttf", int(S * 0.27)), fill=RED, anchor="mm")
    if tagline:
        ft = ImageFont.truetype(FONTS + "Oswald.ttf", int(S * 0.062)); ft.set_variation_by_name(b"SemiBold")
        for k, ln in enumerate(tagline):
            d.text((S / 2, S * (0.775 + k * 0.07)), ln, font=ft, fill=INK, anchor="mm")
    L = L.resize((D, D), Image.LANCZOS)
    A = np.asarray(L).astype(np.float32); A[..., :3] *= _noise((D, D), 0.8, 0.97, 1.02)[..., None]
    L = Image.fromarray(np.clip(A, 0, 255).astype(np.uint8), "RGBA")
    g = Image.new("RGBA", (D, D), (0, 0, 0, 0))
    ImageDraw.Draw(g).ellipse((D * 0.08, D * 0.03, D * 0.75, D * 0.40), fill=(255, 255, 255, 46))
    g = g.filter(ImageFilter.GaussianBlur(D / 20))
    L.alpha_composite(Image.composite(g, Image.new("RGBA", (D, D), (0, 0, 0, 0)), L.split()[3]))
    L = L.rotate(angle, resample=Image.BICUBIC, expand=True)
    _shadow(front, L, (center[0] - L.width / 2, center[1] - L.height / 2), off=(10, 16), blur=16, op=0.55)


# ------------------------------------------------------------------ Leiste
def info_bar(front, y0, labels=("2 SPIELER", "ca. 3 STUNDEN", "AB 12 JAHREN", "BUCH + HANDY"), age=None):
    W = front.width; H = front.height - y0; col = NAVY; WH = (255, 255, 255)
    L = Image.new("RGB", (W * SS, H * SS), col); d = ImageDraw.Draw(L)
    s = 92 * SS
    f = ImageFont.truetype(FONTS + "Oswald.ttf", 74 * SS); f.set_variation_by_name(b"Bold")
    fa = ImageFont.truetype(FONTS + "Oswald.ttf", int(s * 0.52)); fa.set_variation_by_name(b"Bold")

    def people(x, y):
        for ox, sc in ((0.0, 1.0), (0.42, 0.9)):
            cx = x + s * (0.30 + ox); r = s * 0.15 * sc
            d.ellipse((cx - r, y + s * 0.08, cx + r, y + s * 0.08 + 2 * r), fill=WH)
            d.rounded_rectangle((cx - s * 0.24 * sc, y + s * 0.44, cx + s * 0.24 * sc, y + s * 0.95), s * 0.14, fill=WH)

    def clock(x, y):
        d.ellipse((x + s * 0.05, y + s * 0.05, x + s * 0.95, y + s * 0.95), fill=WH)
        d.ellipse((x + s * 0.15, y + s * 0.15, x + s * 0.85, y + s * 0.85), fill=col)
        c = (x + s / 2, y + s / 2)
        d.line((c, (c[0], y + s * 0.25)), fill=WH, width=int(s * 0.09)); d.line((c, (x + s * 0.7, y + s * 0.6)), fill=WH, width=int(s * 0.09))

    def agebox(x, y):
        d.rounded_rectangle((x + s * 0.02, y + s * 0.1, x + s * 0.98, y + s * 0.9), s * 0.16, fill=WH)
        d.text((x + s / 2, y + s / 2 + s * 0.02), age, font=fa, fill=col, anchor="mm")

    def phone(x, y):
        d.rounded_rectangle((x + s * 0.22, y, x + s * 0.78, y + s), s * 0.1, fill=WH)
        d.rounded_rectangle((x + s * 0.29, y + s * 0.1, x + s * 0.71, y + s * 0.82), s * 0.04, fill=col)
        d.ellipse((x + s * 0.45, y + s * 0.86, x + s * 0.55, y + s * 0.95), fill=col)

    icons = [people, clock, agebox if age else None, phone]
    gap = 26 * SS; sep = 70 * SS
    widths = [(s + gap if ic else 0) + f.getlength(t) for ic, t in zip(icons, labels)]
    x = (W * SS - sum(widths) - sep * 3) / 2; cy = (H - 100 - 46) * SS   # Unterkante Symbole 100 px (0,33 in) über Beschnittkante = innerhalb Sicherheitsabstand
    for k, (ic, t) in enumerate(zip(icons, labels)):
        if ic:
            ic(x, cy - s / 2); x += s + gap
        d.text((x, cy), t, font=f, fill=WH, anchor="lm"); x += f.getlength(t)
        if k < 3:
            d.line((x + sep / 2, cy - s * 0.45, x + sep / 2, cy + s * 0.45), fill=WH, width=3 * SS); x += sep
    front.paste(L.resize((W, H), Image.LANCZOS), (0, y0))


FONTS = ""  # wird von build_cover.py gesetzt


# ------------------------------------------------------------------ neues Handy (ChatGPT-Foto mit Grünfläche)
PHONE_CENTER = (1961, 2590)     # Mitte des alten Handys (gemessen)
PHONE_ANGLE = -18.3             # im Uhrzeigersinn wie das alte Handy
PHONE_W = 690                   # Breite des Gehäuses in px (300 dpi), deckt das alte Handy ab


def phone_new(front, phone_path, shot_path):
    orig = front.copy()
    ph = Image.open(phone_path).convert("RGB")
    A = np.asarray(ph).astype(np.float32)
    mn = A.min(-1)
    alpha = np.clip((248 - mn) / 18, 0, 1)                       # weißer Hintergrund raus
    r, g, b = A[..., 0], A[..., 1], A[..., 2]
    green = np.clip((g - np.maximum(r, b) - 60) / 80, 0, 1)      # Grünfläche = Bildschirm
    ys, xs = np.nonzero(green > 0.5)
    gx0, gx1, gy0, gy1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
    gw, gh = gx1 - gx0, gy1 - gy0
    # Bildschirminhalt: Statusleiste + Screenshot, auf Grünfläche skaliert
    S = 3; sw, sh = gw * S, gh * S
    shot = Image.open(shot_path).convert("RGB")
    scr = Image.new("RGB", (sw, sh), shot.getpixel((5, shot.height - 5)))
    top = int(sh * 0.045)
    s2 = shot.resize((sw, int(shot.height * sw / shot.width)), Image.LANCZOS)
    scr.paste(s2, (0, top))
    d = ImageDraw.Draw(scr)
    fsz = int(sw * 0.038)
    d.text((sw * 0.09, top * 0.55), "23:41", font=ImageFont.truetype(FONTS + "LiberationSans-Bold.ttf", fsz), fill=(25, 25, 28), anchor="lm")
    bx = sw * 0.84; by = top * 0.55
    d.rounded_rectangle((bx, by - fsz * 0.32, bx + fsz * 1.5, by + fsz * 0.32), fsz * 0.12, outline=(25, 25, 28), width=max(2, fsz // 12))
    d.rounded_rectangle((bx + fsz * 0.12, by - fsz * 0.2, bx + fsz * 1.1, by + fsz * 0.2), fsz * 0.06, fill=(25, 25, 28))
    scr = scr.resize((gw, gh), Image.LANCZOS)
    S_full = np.array(ph).astype(np.float32)
    S_full[gy0:gy1, gx0:gx1] = S_full[gy0:gy1, gx0:gx1] * (1 - green[gy0:gy1, gx0:gx1, None]) + \
        np.asarray(scr).astype(np.float32) * green[gy0:gy1, gx0:gx1, None]
    # Grünsaum entfernen
    R, G, B = S_full[..., 0], S_full[..., 1], S_full[..., 2]
    S_full[..., 1] = np.minimum(G, np.maximum(R, B) + 8)
    # Glas: leichter Glanz diagonal
    hh, ww = mn.shape
    yy, xx = np.mgrid[0:hh, 0:ww].astype(np.float32)
    sheen = np.clip(1 - np.abs((xx - ww * 0.15) * 0.9 + (yy - hh * 0.05) * 0.35 - ww * 0.55) / (ww * 0.18), 0, 1) ** 2 * 18
    S_full += (sheen * (green > 0.2))[..., None]
    rgba = np.dstack([np.clip(S_full, 0, 255), alpha * 255]).astype(np.uint8)
    P = Image.fromarray(rgba, "RGBA")
    bx0 = int(np.nonzero(alpha.max(0) > 0.5)[0].min()); bx1 = int(np.nonzero(alpha.max(0) > 0.5)[0].max())
    sc = PHONE_W / (bx1 - bx0)
    P = P.resize((round(P.width * sc), round(P.height * sc)), Image.LANCZOS)
    P = P.rotate(PHONE_ANGLE, resample=Image.BICUBIC, expand=True)
    x, y = PHONE_CENTER[0] - P.width / 2, PHONE_CENTER[1] - P.height / 2
    # Spiegelung der Bäume aus dem Originalfoto (weich) auf dem Glas
    _shadow(front, P, (x, y), off=(18, 26), blur=22, op=0.6)
    refl = orig.convert("L").filter(ImageFilter.MinFilter(9)).filter(ImageFilter.GaussianBlur(30))
    refl = ImageChops.subtract(refl, Image.new("L", front.size, 35)).point(lambda v: min(255, v * 1.5) * 0.14)
    glass = Image.new("L", front.size, 0)
    gm = Image.fromarray((green * 255).astype(np.uint8)).resize((round(ww * sc), round(hh * sc)), Image.LANCZOS)
    gm = gm.rotate(PHONE_ANGLE, resample=Image.BICUBIC, expand=True)
    glass.paste(gm, (int(x), int(y)))
    front.paste(Image.new("RGB", front.size, (255, 255, 255)), (0, 0), ImageChops.multiply(refl, glass))
    return front
