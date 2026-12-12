"""B-13: setzt die Personen aus den ChatGPT-Serienbildern passgenau auf EIN festes Startbild.

ChatGPT erzeugt bei jedem Bild Hecken/Kies leicht neu; ohne diesen Schritt "wabert" der Hintergrund.
Aufruf: python3 quellen/cam/compose.py ROHORDNER   (ROHORDNER: start_farbe.png = quellen/cam/start_farbe.png + <name>.png; Rohbilder im Projektordner Medien-Eingang/Videos-Nova-Kamera/Serienbilder-roh)
Ergebnis: quellen/cam/frames/<name>.jpg (1280×720)
"""
import os, sys
import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
# Bereich (x0, y0, x1, y1) im 1672×941-Bild, in dem die Person (mit Lampenlicht) steht
BOX = {
    "c3_1": (600, 410, 830, 760), "c3_2": (860, 400, 1130, 650), "c3_3": (1220, 410, 1360, 560),
    "c4_1": (800, 410, 1000, 830), "c4_2": (570, 430, 910, 941), "c4_3": (0, 380, 480, 941),
    "g_1": (530, 360, 920, 800), "g_2": (980, 400, 1230, 600), "g_3": (1240, 400, 1520, 580),
    "h_1": (500, 360, 820, 610), "h_2": (990, 390, 1220, 580),
    "d_1": (540, 370, 800, 680), "d_2": (860, 370, 1340, 640), "d_3": (1090, 370, 1500, 580),
    "d_4": (1270, 400, 1610, 610),
    "m_1": (570, 330, 720, 620), "m_1b": (760, 340, 1060, 880), "m_2": (1000, 140, 1672, 941),
    "o_1": (800, 130, 1600, 941), "o_2": (570, 330, 750, 610),
}
NO_WARP = {"o_1"}
FULL = {"o_1"}   # Person füllt fast das Bild: ganzes Bild nehmen, nur Helligkeit angleichen


def prep(im):
    g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255
    return cv2.GaussianBlur(cv2.resize(g, None, fx=0.25, fy=0.25), (0, 0), 2)


def align(ref, im):
    R, G = prep(ref), prep(im)
    W = np.eye(2, 3, dtype=np.float32)
    try:
        _, W = cv2.findTransformECC(R, G, W, cv2.MOTION_AFFINE,
                                    (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-5), None, 5)
    except cv2.error:
        return im
    W[:, 2] *= 4
    return cv2.warpAffine(im, W, (ref.shape[1], ref.shape[0]), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP,
                          borderMode=cv2.BORDER_REPLICATE)


def compose(raw):
    ref = cv2.imread(os.path.join(raw, "start_farbe.png"))
    H, W = ref.shape[:2]
    out_dir = os.path.join(HERE, "frames"); os.makedirs(out_dir, exist_ok=True)
    cv2.imwrite(os.path.join(out_dir, "leer.jpg"), cv2.resize(ref, (1280, 720), interpolation=cv2.INTER_AREA),
                [cv2.IMWRITE_JPEG_QUALITY, 90])
    for n, (x0, y0, x1, y1) in BOX.items():
        im = cv2.imread(os.path.join(raw, n + ".png"))
        im = cv2.resize(im, (W, H)) if im.shape[:2] != (H, W) else im
        if n not in NO_WARP:
            im = align(ref, im)
        im = im.astype(np.float32); rf = ref.astype(np.float32)
        # Helligkeit des Ausschnitts an das Startbild angleichen (Rand des Kastens vergleichen)
        ring = np.zeros((H, W), bool); ring[y0:y1, x0:x1] = True
        if n in FULL:
            ring[:] = True; ring[y0:y1, x0:x1] = False
        inner = np.zeros((H, W), bool); inner[y0 + 20:y1 - 20, x0 + 20:x1 - 20] = True
        ring &= ~inner
        gain = (rf[ring].mean(0) + 1) / (im[ring].mean(0) + 1)
        im = np.clip(im * np.clip(gain, 0.7, 1.4), 0, 255)
        a = np.zeros((H, W), np.float32); a[y0:y1, x0:x1] = 1
        if x1 >= W: a[y0:y1, x0:] = 1
        if y1 >= H: a[y0:, x0:x1] = 1
        if n in FULL:
            a[:] = 1
        else:
            a = cv2.GaussianBlur(a, (0, 0), 18)
        a = np.minimum(a * 1.6, 1)[..., None]
        out = (im * a + rf * (1 - a)).astype(np.uint8)
        cv2.imwrite(os.path.join(out_dir, n + ".jpg"), cv2.resize(out, (1280, 720), interpolation=cv2.INTER_AREA),
                    [cv2.IMWRITE_JPEG_QUALITY, 90])
        print(n)


if __name__ == "__main__":
    compose(sys.argv[1])
