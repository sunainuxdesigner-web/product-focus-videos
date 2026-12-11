# Turn a "talking strip" (one pose drawn 2-4 times where ONLY the mouth changes, on a flat key colour) into
# one base pose plus small feathered mouth patches taken from the SAME drawing, aligned to the base.
# Swapping only the mouth area (not the whole frame) stops hair and outline jitter between redraws.
# This is the cartoon lip-sync method: base pose = mouth closed, patches = open / round, flipped on syllables.
# Needs ffmpeg + numpy. Cut the strip first with avatar_cut.py (e.g. 3 1 closed,open,oh).
# Usage: python talk_strip.py <cut-dir> <out-dir> <cx> <cy> <w> <h> [names=closed,open,oh] [match=0]
#   Make the box generous (nose to chin, cheek to cheek) so its soft edge falls in skin or beard that matches.
#   match=1 shifts the patch colour to the base on the outer ring; leave it off on dark beards (it greys them).
#   cx,cy,w,h: the mouth box in base-pose pixels (look at the base PNG once; include lips + a margin of beard/skin).
import json, os, subprocess, sys
import numpy as np

cut, out = sys.argv[1], sys.argv[2]
cx, cy, bw, bh = (int(v) for v in sys.argv[3:7])
names = (sys.argv[7] if len(sys.argv) > 7 else 'closed,open,oh').split(',')
match = len(sys.argv) > 8 and sys.argv[8] == '1'
os.makedirs(out, exist_ok=True)

def load(p):
    w, h = map(int, subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', p],
                                   capture_output=True, text=True, check=True).stdout.strip().split(','))
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 'rawvideo', '-pix_fmt', 'rgba', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(h, w, 4).astype(np.float32)

def save(a, p):
    h, w = a.shape[:2]
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{w}x{h}', '-i', '-', '-frames:v', '1', p],
                   input=np.clip(a, 0, 255).astype(np.uint8).tobytes(), check=True)

base = load(os.path.join(cut, names[0] + '.png'))
H, W = base.shape[:2]
save(base, os.path.join(out, names[0] + '.png'))
x0, y0 = cx - bw // 2, cy - bh // 2
yy, xx = np.mgrid[0:bh, 0:bw]
# feathered ellipse: solid in the middle 60 %, fading to 0 at the box edge
r = np.sqrt(((xx - bw / 2) / (bw / 2)) ** 2 + ((yy - bh / 2) / (bh / 2)) ** 2)
feather = np.clip((1 - r) / 0.4, 0, 1)
ring = (r > 0.75) & (r < 1.0)
meta = {'base': names[0], 'w': W, 'h': H, 'box': [x0, y0, bw, bh], 'patches': {}}
gray = lambda a: a[..., :3].mean(2)
for n in names[1:]:
    o = load(os.path.join(cut, n + '.png'))
    pad = np.zeros((H + 40, W + 40, 4), np.float32); hh, ww = min(H, o.shape[0]), min(W, o.shape[1])
    pad[20:20 + hh, 20:20 + ww] = o[:hh, :ww]
    # align on the face around the mouth box (bigger window, mouth itself excluded) within ±12 px
    wy0, wy1, wx0, wx1 = max(0, y0 - bh), min(H, y0 + 2 * bh), max(0, x0 - bw // 2), min(W, x0 + bw + bw // 2)
    ref = gray(base[wy0:wy1, wx0:wx1]); m = np.ones_like(ref); m[y0 - wy0:y0 - wy0 + bh, x0 - wx0:x0 - wx0 + bw] = 0
    best = None
    for dy in range(-12, 13):
        for dx in range(-12, 13):
            c = gray(pad[20 + wy0 + dy:20 + wy1 + dy, 20 + wx0 + dx:20 + wx1 + dx])
            e = (np.abs(c - ref) * m).sum() / m.sum()
            if best is None or e < best[0]: best = (e, dx, dy)
    e, dx, dy = best
    patch = pad[20 + y0 + dy:20 + y0 + dy + bh, 20 + x0 + dx:20 + x0 + dx + bw].copy()
    under = base[y0:y0 + bh, x0:x0 + bw]
    # colour-match the patch to the base on the outer ring so the edge disappears
    if match:
        for ch in range(3): patch[..., ch] += under[..., ch][ring].mean() - patch[..., ch][ring].mean()
    patch[..., 3] = feather * np.minimum(patch[..., 3], under[..., 3])
    save(patch, os.path.join(out, n + '.png'))
    meta['patches'][n] = {'x': x0, 'y': y0, 'w': bw, 'h': bh, 'shift': [dx, dy], 'err': round(float(e), 2)}
    print(f'{n}: aligned by ({dx},{dy}), face error {e:.1f}')
json.dump(meta, open(os.path.join(out, 'talk.json'), 'w'), indent=1)
print('wrote', out)
