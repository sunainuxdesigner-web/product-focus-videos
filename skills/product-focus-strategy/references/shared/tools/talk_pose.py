# One command per pose: turn a talking strip (the same pose drawn 3 times, only the mouth changing: closed, open, oh,
# side by side on flat magenta) into a ready talking pose for talking-avatar.js:
#   1 cuts the strip (avatar_cut.py, 3 x 1)            2 finds the mouth from where the copies differ
#   3 makes the base + feathered mouth patches (talk_strip.py, generous box, colour-match off)
#   4 finds the eyes and samples the lid skin colour for blinks      5 writes check.png (closed | open | oh, close up)
# Look at check.png before using it: the patch edge must be invisible and nothing but the mouth may change.
# Needs ffmpeg, numpy, scipy.
# Usage: python talk_pose.py <strip.png|webp|jpg> <out-dir> [box-w box-h]   (box defaults scale with the image: 250x200 at 667 px wide)
import json, os, shutil, subprocess, sys, tempfile
import numpy as np
from scipy import ndimage

HERE = os.path.dirname(os.path.abspath(__file__)); PY = sys.executable
strip, out = sys.argv[1], sys.argv[2]
tmp = tempfile.mkdtemp(); cut = os.path.join(tmp, 'cut')
subprocess.run([PY, os.path.join(HERE, 'avatar_cut.py'), strip, cut, '3', '1', 'closed,open,oh'], check=True, capture_output=True)

def load(p):
    w, h = map(int, subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', p],
                                   capture_output=True, text=True, check=True).stdout.strip().split(','))
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 'rawvideo', '-pix_fmt', 'rgba', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(h, w, 4).astype(np.float32)

# 2 · mouth centre: the densest area where open / oh differ from closed, in the middle of the face
base = load(os.path.join(cut, 'closed.png')); g = base[..., :3].mean(2); H, W = g.shape; pts = []
for n in ('open', 'oh'):
    o = load(os.path.join(cut, n + '.png')); hh, ww = min(H, o.shape[0]), min(W, o.shape[1])
    d = np.zeros((H, W)); d[:hh, :ww] = np.abs(o[:hh, :ww, :3].mean(2) - g[:hh, :ww])
    y0, y1, x0, x1 = int(H * .3), int(H * .75), int(W * .2), int(W * .8)
    acc = (d[y0:y1, x0:x1] > 90).astype(float); wy, wx = int(90 * W / 667), int(120 * W / 667)
    cs = np.pad(acc.cumsum(0).cumsum(1), ((1, 0), (1, 0)))
    win = cs[wy:, wx:] - cs[:-wy, wx:] - cs[wy:, :-wx] + cs[:-wy, :-wx]
    iy, ix = np.unravel_index(win.argmax(), win.shape); pts.append((x0 + ix + wx // 2, y0 + iy + wy // 2))
cx, cy = (int(np.mean([p[0] for p in pts])), int(np.mean([p[1] for p in pts])))
k = W / 667; bw = int(sys.argv[3]) if len(sys.argv) > 4 else int(250 * k); bh = int(sys.argv[4]) if len(sys.argv) > 4 else int(200 * k)
bcy = cy + int(15 * k)   # a little below the lips: the box reaches the chin, stays under the nose
# 3 · base + patches
r = subprocess.run([PY, os.path.join(HERE, 'talk_strip.py'), cut, out, str(cx), str(bcy), str(bw), str(bh)], capture_output=True, text=True, check=True)
print(r.stdout.strip())
# 4 · eyes: the whites, then the whole eye opening (not orange skin), then the lid colour from the skin around it
rgb = load(os.path.join(out, 'closed.png'))[..., :3]; eyes = []
for side in (-1, 1):
    ex0, ex1 = (cx - int(130 * k), cx - int(15 * k)) if side < 0 else (cx + int(15 * k), cx + int(130 * k))
    ey0, ey1 = cy - int(200 * k), cy - int(90 * k); sub = rgb[ey0:ey1, ex0:ex1]
    wh = (sub.mean(2) > 170) & (sub.max(2) - sub.min(2) < 60); lab, n = ndimage.label(wh)
    if n == 0: continue
    sz = ndimage.sum(wh, lab, range(1, n + 1)); kk = int(np.argmax(sz)) + 1
    if sz[kk - 1] < 6: continue      # a closed (winking) eye has no white: no blink lid for it
    ys, xs = np.where(lab == kk); x, y = int(ex0 + xs.mean()), int(ey0 + ys.mean())
    e = rgb[y - 16:y + 16, x - 45:x + 45]; m = (e[..., 0] - e[..., 2] < 70); lab2, _ = ndimage.label(m)
    kk2 = lab2[16, 45] or 1; ys, xs = np.where(lab2 == kk2)
    ecx, ecy, ew, eh = int(x - 45 + (xs.min() + xs.max()) / 2), int(y - 16 + ys.mean()), int(xs.max() - xs.min()), int(ys.max() - ys.min())
    ring = rgb[ecy - eh // 2 - 12:ecy + eh // 2 + 12, ecx - ew // 2 - 8:ecx + ew // 2 + 8].reshape(-1, 3)
    ok = ring[(ring[:, 0] - ring[:, 2] > 70) & (ring.mean(1) > 110)]
    col = '#%02X%02X%02X' % tuple(int(v) for v in np.median(ok, 0)) if len(ok) else '#C8784A'
    eyes.append([ecx, ecy, ew, eh, col])
meta = json.load(open(os.path.join(out, 'talk.json'))); meta['eyes'] = eyes; json.dump(meta, open(os.path.join(out, 'talk.json'), 'w'), indent=1)
# 5 · close-up check
x0, y0 = meta['box'][0], meta['box'][1]; crop = f'crop={int(300 * k)}:{int(260 * k)}:{cx - int(150 * k)}:{cy - int(135 * k)}'; cells = []
for n in ('closed', 'open', 'oh'):
    c = os.path.join(tmp, n + '_ck.png'); cells.append(c)
    if n == 'closed': subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(out, 'closed.png'), '-vf', crop, c], check=True)
    else: subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(out, 'closed.png'), '-i', os.path.join(out, n + '.png'),
                          '-filter_complex', f'[0][1]overlay={x0}:{y0},{crop}', c], check=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', *sum([['-i', c] for c in cells], []), '-filter_complex', 'hstack=3', os.path.join(out, 'check.png')], check=True)
shutil.rmtree(tmp)
print(f'mouth at ({cx},{cy}), box {bw}x{bh}, {len(eyes)} eye(s) for blinks; look at {out}/check.png')
