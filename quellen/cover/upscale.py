"""Real-ESRGAN x4plus auf CPU (ncnn), gekachelt. Aufruf: python upscale.py in.png out.png"""
import sys, numpy as np, ncnn
from PIL import Image

M = "/tmp/v12/lib/python3.12/site-packages/realesrgan_ncnn_py/models/realesrgan-x4plus"
net = ncnn.Net()
net.opt.use_vulkan_compute = False
net.opt.num_threads = 4
net.load_param(M + ".param"); net.load_model(M + ".bin")

img = np.asarray(Image.open(sys.argv[1]).convert("RGB")).astype(np.float32) / 255.0
H, W, _ = img.shape
T, P, S = 192, 12, 4
out = np.zeros((H * S, W * S, 3), np.float32)
for y0 in range(0, H, T):
    for x0 in range(0, W, T):
        y1, x1 = min(y0 + T, H), min(x0 + T, W)
        ya, xa, yb, xb = max(y0 - P, 0), max(x0 - P, 0), min(y1 + P, H), min(x1 + P, W)
        tile = np.ascontiguousarray(img[ya:yb, xa:xb].transpose(2, 0, 1))
        ex = net.create_extractor()
        ex.input("data", ncnn.Mat(tile))
        _, o = ex.extract("output")
        o = np.array(o).transpose(1, 2, 0)
        oy, ox = (y0 - ya) * S, (x0 - xa) * S
        out[y0 * S:y1 * S, x0 * S:x1 * S] = o[oy:oy + (y1 - y0) * S, ox:ox + (x1 - x0) * S]
    print(f"{y1}/{H}", flush=True)
Image.fromarray((np.clip(out, 0, 1) * 255 + 0.5).astype(np.uint8)).save(sys.argv[2])
