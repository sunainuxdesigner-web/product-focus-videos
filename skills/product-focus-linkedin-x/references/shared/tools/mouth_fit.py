# Fit real drawn mouth shapes onto every pose of an avatar, for lip-sync that matches the art.
# Input: a folder of cut poses (avatar_cut.py) and a folder of cut mouth cells (one face drawn 3–5 times with only the
# mouth changing; the first cell must be the closed mouth). For each pose it finds where and how big the mouth is (template
# match of the closed-mouth area, over scales), then writes one small PNG per open mouth shape, scaled, colour-matched to
# that pose and feathered, plus mouths.json with where to place it. In the video, show the pose; when a shape is open,
# draw its patch on top at (x, y). Needs only numpy and ffmpeg.
# Usage: python mouth_fit.py <poses-dir> <mouths-dir> <out-dir> <closed-cell-name> <cx> <cy> <w> <h> [shapes=m_eh,m_ah,m_oo]
#   cx cy: the mouth centre in the closed cell (pixels); w h: the patch size around it (lips plus a little beard).
import json, os, subprocess, sys
import numpy as np

poses_dir, mouths_dir, out = sys.argv[1:4]
closed = sys.argv[4]; cx, cy, pw, ph = map(int, sys.argv[5:9])
shapes = (sys.argv[9] if len(sys.argv) > 9 else 'm_eh,m_ah,m_oo').split(',')
os.makedirs(out, exist_ok=True)

def load(p):
    w, h = map(int, subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height',
                                    '-of', 'csv=p=0', p], capture_output=True, text=True, check=True).stdout.strip().split(','))
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 'rawvideo', '-pix_fmt', 'rgba', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(h, w, 4).astype(np.float32)
def save(a, p):
    h, w = a.shape[:2]
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{w}x{h}', '-i', '-', '-frames:v', '1', p],
                   input=np.clip(a, 0, 255).astype(np.uint8).tobytes(), check=True)
def resize(a, s):                                   # bilinear resize by factor s
    h, w = a.shape[:2]; H, W = max(1, int(round(h * s))), max(1, int(round(w * s)))
    ys = np.clip((np.arange(H) + .5) / s - .5, 0, h - 1); xs = np.clip((np.arange(W) + .5) / s - .5, 0, w - 1)
    y0 = np.floor(ys).astype(int); x0 = np.floor(xs).astype(int); y1 = np.minimum(y0 + 1, h - 1); x1 = np.minimum(x0 + 1, w - 1)
    fy = (ys - y0)[:, None, None]; fx = (xs - x0)[None, :, None]
    return (a[y0][:, x0] * (1 - fy) * (1 - fx) + a[y0][:, x1] * (1 - fy) * fx + a[y1][:, x0] * fy * (1 - fx) + a[y1][:, x1] * fy * fx)
gray = lambda a: a[..., :3] @ np.array([.299, .587, .114], np.float32)

def ncc_search(img, tpl, step=2):
    """best (score, x, y) of tpl (gray) inside img (gray), brute force on a stride, then refined."""
    th, tw = tpl.shape; t = tpl - tpl.mean(); tn = np.sqrt((t * t).sum()) + 1e-6
    best = (-2, 0, 0)
    def at(x, y):
        p = img[y:y + th, x:x + tw]; q = p - p.mean(); return (q * t).sum() / (np.sqrt((q * q).sum()) * tn + 1e-6)
    H, W = img.shape
    for y in range(0, H - th, step):
        for x in range(0, W - tw, step):
            s = at(x, y)
            if s > best[0]: best = (s, x, y)
    s0, bx, by = best
    for y in range(max(0, by - step), min(H - th, by + step) + 1):
        for x in range(max(0, bx - step), min(W - tw, bx + step) + 1):
            s = at(x, y)
            if s > best[0]: best = (s, x, y)
    return best

cells = {n: load(os.path.join(mouths_dir, n + '.png')) for n in [closed] + shapes}
ref = cells[closed]
# the area we search with: nose to chin, wider than the patch, so the match locks onto the face, not just the lips
sw, sh = int(pw * 1.6), int(ph * 2.0)
sx0, sy0 = cx - sw // 2, cy - int(sh * 0.62)
search_tpl = ref[sy0:sy0 + sh, sx0:sx0 + sw]

# register every mouth cell to the closed one (the image AI may shift a cell by a few pixels)
shift = {}
for n in shapes:
    g = gray(cells[n]); win = 24
    s, x, y = ncc_search(g[sy0 - win:sy0 + sh + win, sx0 - win:sx0 + sw + win], gray(search_tpl), 1)
    shift[n] = (x - win, y - win)

def fit(pg, prior=None):
    best = (-2, 0, 0, 1)
    if prior:   # constrained: near the other poses' scale and mouth position (hands or props hide part of the face)
        ps, pmx, pmy = prior
        for s in np.arange(ps - 0.03, ps + 0.031, 0.0075):
            t = gray(resize(search_tpl, s)); th, tw = t.shape
            X = int(pmx - (cx - sx0) * s); Y = int(pmy - (cy - sy0) * s); m = 24
            reg = pg[max(0, Y - m):Y + th + m, max(0, X - m):X + tw + m]
            if reg.shape[0] <= th or reg.shape[1] <= tw: continue
            sc, rx, ry = ncc_search(reg, t, 1)
            if sc > best[0]: best = (sc, max(0, X - m) + rx, max(0, Y - m) + ry, s)
        return best
    # coarse search at half size over the middle of the cell (where a chest-up face's mouth is), then refine at full size
    H, W = pg.shape; wy0, wx0 = int(H * 0.15), int(W * 0.10); win = pg[wy0:int(H * 0.95), wx0:int(W * 0.90)]
    small = resize(win[..., None], 0.5)[..., 0]
    for s in np.arange(0.5, 1.2, 0.05):
        t = gray(resize(search_tpl, s * 0.5))
        if t.shape[0] >= small.shape[0] or t.shape[1] >= small.shape[1]: continue
        sc, x, y = ncc_search(small, t, 2)
        if sc > best[0]: best = (sc, x, y, s)
    _, x, y, s0 = best; best = (-2, 0, 0, 1)
    for s in np.arange(s0 - 0.05, s0 + 0.051, 0.0125):
        t = gray(resize(search_tpl, s)); th, tw = t.shape
        X, Y = wx0 + 2 * x, wy0 + 2 * y; m = 8
        reg = pg[max(0, Y - m):Y + th + m, max(0, X - m):X + tw + m]
        if reg.shape[0] <= th or reg.shape[1] <= tw: continue
        sc, rx, ry = ncc_search(reg, t, 1)
        if sc > best[0]: best = (sc, max(0, X - m) + rx, max(0, Y - m) + ry, s)
    return best

loaded = {}
fits = {}
for f in sorted(os.listdir(poses_dir)):
    if not f.endswith('.png') or f.startswith('check-'):
        continue
    name = f[:-4]; pose = load(os.path.join(poses_dir, f)); pg = gray(pose) * (pose[..., 3] / 255) + 255 * (1 - pose[..., 3] / 255)
    loaded[name] = (pose, pg); fits[name] = fit(pg)
mid = lambda k: float(np.median([v[k] for v in fits.values()]))
ms = float(np.median([v[3] for v in fits.values()]))
mxs = float(np.median([v[1] + (cx - sx0) * v[3] for v in fits.values()])); mys = float(np.median([v[2] + (cy - sy0) * v[3] for v in fits.values()]))
for name, v in fits.items():
    mx_ = v[1] + (cx - sx0) * v[3]; my_ = v[2] + (cy - sy0) * v[3]
    if abs(v[3] - ms) > 0.06 or abs(mx_ - mxs) > 45 or abs(my_ - mys) > 45:
        fits[name] = fit(loaded[name][1], (ms, mxs, mys)); print(f'{name}: refit near the other poses')

meta = {'shapes': shapes, 'poses': {}}
for name in fits:
    pose = loaded[name][0]; sc, x, y, s = fits[name]
    # mouth centre in pose pixels
    mx = x + (cx - sx0) * s; my = y + (cy - sy0) * s
    entry = {'score': round(float(sc), 3), 'scale': round(float(s), 3), 'cx': round(float(mx), 1), 'cy': round(float(my), 1), 'patches': {}}
    for n in shapes:
        dx, dy = shift[n]
        src = cells[n][cy + dy - ph // 2:cy + dy + ph // 2, cx + dx - pw // 2:cx + dx + pw // 2].copy()
        pr = resize(src, s); h, w = pr.shape[:2]
        X0, Y0 = int(round(mx - w / 2)), int(round(my - h / 2))
        under = pose[Y0:Y0 + h, X0:X0 + w]
        if under.shape[:2] != (h, w): continue
        # feathered ellipse
        yy, xx = np.mgrid[0:h, 0:w]; r = np.sqrt(((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2)
        a = np.clip((1 - r) / 0.35, 0, 1)
        # colour match: the patch's outer ring to the pose's same ring
        ring = (r > 0.6) & (r < 1)
        for c in range(3):
            pr[..., c] = pr[..., c] - pr[..., c][ring].mean() + under[..., c][ring].mean()
        pr[..., 3] = a * 255 * (under[..., 3] / 255)
        p = os.path.join(out, f'{name}_{n}.png'); save(pr, p)
        entry['patches'][n] = {'x': X0, 'y': Y0, 'w': w, 'h': h}
    meta['poses'][name] = entry
    print(f'{name}: match {sc:.2f} at scale {s:.3f}, mouth ({mx:.0f}, {my:.0f})' + ('  <- low match, check it' if sc < 0.6 else ''))
json.dump(meta, open(os.path.join(out, 'mouths.json'), 'w'), indent=1)
# check sheet: each pose with its widest shape, cropped round the mouth, for a look before rendering
rows = []
for name, e in meta['poses'].items():
    pose = load(os.path.join(poses_dir, name + '.png')); tiles = []
    for n in [None] + shapes:
        img = pose.copy()
        if n and n in e['patches']:
            q = e['patches'][n]; pt = load(os.path.join(out, f'{name}_{n}.png')); al = pt[..., 3:4] / 255
            reg = img[q['y']:q['y'] + q['h'], q['x']:q['x'] + q['w']]; reg[..., :3] = pt[..., :3] * al + reg[..., :3] * (1 - al)
        c = 90; x0, y0 = int(e['cx']) - c, int(e['cy']) - int(c * 0.8)
        crop = img[max(0, y0):y0 + 2 * c, max(0, x0):x0 + 2 * c]
        tile = np.full((2 * c, 2 * c, 4), 255, np.float32); tile[:crop.shape[0], :crop.shape[1]] = crop; tile[..., 3] = 255
        tiles.append(tile)
    rows.append(np.concatenate(tiles, 1))
save(np.concatenate(rows, 0), os.path.join(out, 'check-mouths.png'))
print('wrote', out, '(look at check-mouths.png: every row is one pose, closed then each shape)')
