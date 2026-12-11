"""Novas Van-Kamera (B-13): KI-Rohvideos -> fertige Kamera-Clips für die Web-App.

Aufruf:  python3 quellen/cam_overlay.py ROHORDNER
ROHORDNER enthält clip1.mp4 … clip7.mp4 (Reihenfolge wie akt3_data.CAM_CLIPS) und standbild.png.
Ergebnis: video/b13-clip1.mp4 … b13-clip7.mp4 und video/b13-standbild.jpg

Die Uhrzeit wird hier eingebrannt (nicht von der KI), damit sie exakt stimmt.
Die Kamera geht 1 Stunde nach: Sie zeigt die Kamerazeit aus CAM_CLIPS, nicht die echte Zeit.
"""
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import akt3_data as A  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "video")
FONT = os.path.join(ROOT, "quellen", "fonts", "LiberationMono-Bold.ttf")
W, H = 960, 540
SEK = [14, 37, 9, 52, 21, 44, 6]          # Startsekunde je Clip (sieht echter aus als :00)


def stamp(i):
    hhmm = A.CAM_CLIPS[i][0]
    datum = "26-09-2026" if hhmm.startswith("00") else "25-09-2026"
    h, m = (int(x) for x in hhmm.split(":"))
    start = h * 3600 + m * 60 + SEK[i]
    # Laufende Uhr: Startzeit + vergangene Sekunden im Clip
    t = f"%{{eif\\:mod(trunc(({start}+t)/3600)\\,24)\\:d\\:2}}\\:%{{eif\\:mod(trunc(({start}+t)/60)\\,60)\\:d\\:2}}\\:%{{eif\\:mod(trunc({start}+t)\\,60)\\:d\\:2}}"
    common = f"fontfile='{FONT}':fontcolor=white@0.92:fontsize=26:borderw=2:bordercolor=black@0.6"
    return (f"drawtext={common}:x=24:y=20:text='CAM1  {datum}  {t}',"
            f"drawtext={common}:x=w-tw-24:y=20:text='IR  REC'")


def build(src_dir):
    os.makedirs(OUT, exist_ok=True)
    for i in range(len(A.CAM_CLIPS)):
        src = os.path.join(src_dir, f"clip{i + 1}.mp4")
        dst = os.path.join(OUT, f"b13-clip{i + 1}.mp4")
        vf = (f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},"
              "hue=s=0.55,eq=contrast=1.08:brightness=-0.02,"   # Restlicht-Farbkamera: blasse Farben, Rot bleibt erkennbar
              "noise=alls=9:allf=t,fps=20," + stamp(i) + ",format=yuv420p")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-an", "-vf", vf,
                        "-c:v", "libx264", "-preset", "slow", "-crf", "27", "-pix_fmt", "yuv420p",
                        "-movflags", "+faststart", dst], check=True)
        print(dst, os.path.getsize(dst) // 1024, "KB")
    still = os.path.join(src_dir, "standbild.png")
    if os.path.exists(still):
        dst = os.path.join(OUT, "b13-standbild.jpg")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", still, "-vf",
                        f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},hue=s=0.55,eq=contrast=1.08:brightness=-0.02", "-q:v", "4", dst], check=True)
        print(dst)


if __name__ == "__main__":
    build(sys.argv[1])
