"""Novas Van-Kamera (B-13): Serienbilder -> fertige Kamera-Clips für die Web-App.

Die Kamera hat einen Bewegungsmelder und speichert bei Bewegung Einzelbilder (ca. 1,5 Bilder/s),
wie günstige Wildkameras. Quelle: quellen/cam/frames/*.jpg (echte ChatGPT-Fotos, mit
quellen/cam/compose.py auf ein festes Startbild gesetzt).

Aufruf:  python3 quellen/cam_overlay.py
Ergebnis: video/b13-clip1.mp4 … b13-clip7.mp4 und video/b13-standbild.jpg

Die Uhrzeit wird hier eingebrannt (nicht von der KI), damit sie exakt stimmt.
Die Kamera geht 1 Stunde nach: Sie zeigt die Kamerazeit aus CAM_CLIPS, nicht die echte Zeit.
"""
import os
import shutil
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import akt3_data as A  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FRAMES = os.path.join(ROOT, "quellen", "cam", "frames")
OUT = os.path.join(ROOT, "video")
FONT = os.path.join(ROOT, "quellen", "fonts", "LiberationMono-Bold.ttf")
W, H = 960, 540
DT = 0.9                                   # Sekunden pro Serienbild
SEK = [14, 37, 9, 52, 21, 44, 6]           # Startsekunde je Clip
SERIEN = [                                 # Reihenfolge wie akt3_data.CAM_CLIPS
    ["leer", "m_1", "m_1b", "m_2", "leer"],                # 22:01 Mann mit Werkzeugtasche klopft an den Van
    ["leer", "g_1", "g_2", "g_3"],                         # 22:29 Wachmann Richtung Steg
    ["leer", "c3_1", "c3_2", "c3_3"],                      # 22:48 kleine Person mit Lampe zum Steg
    ["c4_1", "c4_2", "c4_3", "leer"],                      # 23:11 kleine Person zurück, rote Mappe
    ["leer", "h_1", "h_2", "leer"],                        # 23:28 Wachmann
    ["leer", "d_1", "d_2", "d_3", "d_4"],                  # 00:28 Frau mit Hund, Hund springt
    ["leer", "o_1", "o_2", "leer"],                        # 00:40 Mann verlässt den Van
]
LOOK = "hue=s=0.7,eq=contrast=1.06:brightness=-0.03"   # Restlicht-Farbkamera: blasse Farben, Rot bleibt erkennbar


def stamp(i):
    hhmm = A.CAM_CLIPS[i][0]
    datum = "26-09-2026" if hhmm.startswith("00") else "25-09-2026"
    h, m = (int(x) for x in hhmm.split(":"))
    start = h * 3600 + m * 60 + SEK[i]
    t = (f"%{{eif\\:mod(trunc(({start}+t)/3600)\\,24)\\:d\\:2}}\\:"
         f"%{{eif\\:mod(trunc(({start}+t)/60)\\,60)\\:d\\:2}}\\:%{{eif\\:mod(trunc({start}+t)\\,60)\\:d\\:2}}")
    common = f"fontfile='{FONT}':fontcolor=white@0.92:fontsize=24:borderw=2:bordercolor=black@0.6"
    return (f"drawtext={common}:x=22:y=18:text='CAM1  {datum}  {t}',"
            f"drawtext={common}:x=w-tw-22:y=18:text='MOTION'")


def build():
    os.makedirs(OUT, exist_ok=True)
    for i, serie in enumerate(SERIEN):
        tmp = tempfile.mkdtemp()
        lst = os.path.join(tmp, "l.txt")
        with open(lst, "w") as f:
            for n in serie:
                f.write(f"file '{os.path.join(FRAMES, n + '.jpg')}'\nduration {DT}\n")
            f.write(f"file '{os.path.join(FRAMES, serie[-1] + '.jpg')}'\n")
        dst = os.path.join(OUT, f"b13-clip{i + 1}.mp4")
        vf = f"fps=20,scale={W}:{H},{LOOK},noise=alls=10:allf=t," + stamp(i) + ",format=yuv420p"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst,
                        "-vf", vf, "-c:v", "libx264", "-preset", "slow", "-crf", "29",
                        "-movflags", "+faststart", "-an", dst], check=True)
        shutil.rmtree(tmp)
        print(dst, os.path.getsize(dst) // 1024, "KB")
    dst = os.path.join(OUT, "b13-standbild.jpg")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(FRAMES, "leer.jpg"),
                    "-vf", f"scale={W}:{H},{LOOK}", "-q:v", "4", dst], check=True)
    print(dst)


if __name__ == "__main__":
    build()
